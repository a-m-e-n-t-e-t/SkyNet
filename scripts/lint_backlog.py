#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-02 (вечер): пересмотрен против шаблон_модели.md и
# шаблон_реализации_модели.md v11.0 (правило R11) — соизменений не
# требуется: категории линт-долга (A–I) не зависят от изменений этих
# шаблонов; текущий реестр — 0 ошибок, «прочее»-пустых категорий нет.
"""SkyNet — линт-долг: полный реестр ошибок check_cards.py по категориям.

Проверяет базу тем же линтером (scripts/check_cards.py, без --fix — ничего
не изменяет) и раскладывает ВСЕ ошибки по категориям с инструкциями:

  A  Структура файла            — «---» ≠ 2, «---» в теле, битый YAML
     (ранний выход линтера: глубже лежащие ошибки файла не видны —
     «луковое подавление», исправление структуры вскрывает «вторую волну»)
  B  Формат v10/v11             — блок «метаданные», блок-цитата источника,
                                   H1 после «---», раздел «Чек-лист»
  C  Физика v6                  — конструкция {min, max, nominal} вместо
                                   одного значения
  D  Обязательные поля v10.1/v11 — основные.кпд_pct и др., прототип,
                                   структурные_варианты, поля групп
  E  ИИ-производные §12.7       — id «__ii», файл «<оригинал>__ии.md»,
                                   предок/улучшения/real_check, метаданные
  F  Тип и enum ↔ зона           — тип ≠ тип зоны (реализация_модели),
                                   категория/класс/вариант вне enum
  G  Плейсхолдеры «<…>», TODO §24.2
  H  Дубли id (копии реализаций — штатный механизм, не ошибка)
  I  Дубли YAML-ключей            — парсер молча берёт последнее вхождение,
                                   значения первых теряются (данные!)
  M  Пара моно↔поли — справочно: ведётся в Трекере 1 (issue_trackers.py)

Выход:
  python3 scripts/lint_backlog.py                       # сводка в stdout
  python3 scripts/lint_backlog.py --out результаты/_линт_долг.md
                                                        # полный отчёт-реестр
  python3 scripts/lint_backlog.py --json                # машинночитаемо

Полный отчёт коммитит в main воркфлоу lint-backlog.yml; сводка (те же
категории, топ файлов) — тело постоянного issue «Трекер 5 — Линт-долг»
(scripts/issue_trackers.py, build_5). Маркер
<!-- lint-backlog:counts {...} --> в начале отчёта хранит счётчики
прошлого прогона — отчёт и трекер показывают динамику (+новые/−исправлено).
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_cards as cc  # noqa: E402 — единственный источник проверок

TODAY = _dt.date.today().isoformat()
PUT_OTCHYOTA = pathlib.Path("результаты") / "_линт_долг.md"
MARKER = "<!-- lint-backlog:counts "

# ─────────────────────────── категории линт-долга ───────────────────────────
# порядок = порядок проверки маркеров (первое совпадение);
# (код, название, приоритет, как чинить, маркеры-подстроки, инструкция)
KATEGORII: list[tuple[str, str, str, str, tuple[str, ...], str]] = [
    ("A", "Структура файла", "P1", "частично механически",
     ("строка 1 не «---»", "разделителей «---»", "в Markdown-теле есть «---»",
      "YAML front matter не парсится", "front matter — не словарь",
      "не прочитан"),
     "Файл проверяется только до первого структурного сбоя («луковое "
     "подавление»): глубже лежащие ошибки файла линтеру не видны, после "
     "исправления структуры они вскроются — закладывайте «вторую волну». "
     "Уберите декоративный «---» из Markdown-тела (разделы — только «##»; "
     "в копиях реализаций это сепаратор перед «## Декомпозиция»), "
     "почините YAML front matter."),
    ("B", "Формат v10/v11 (метаданные, источники)", "P2", "механически + вручную",
     ("нет единого блока «метаданные»", "в блоке метаданные нет поля",
      "дата должна быть", "после закрывающего «---» нет заголовка",
      "нет блок-цитаты", "нет раздела «Чек-лист»"),
     "Миграция карточки на v10/v11 по шаблону зоны (шаблоны/README): единый "
     "блок «метаданные» (версия_схемы/вариант/версия/статус_реальности/"
     "доступность/статус/ии_перепроектирован/источник/создано/обновлено — "
     "значения из имеющихся полей), блок-цитата «Единый источник данных» "
     "сразу после front matter, заголовок «# …» после «---», раздел "
     "«## Чек-лист» в конце. Блок метаданных вставляется скриптом, "
     "источники и чек-лист — из данных карточки."),
    ("C", "Физика v6: одно свойство — одно значение", "P2", "вручную",
     ("конструкция {min, max, nominal}",),
     "Заменить {min, max, nominal} на одно номинальное значение (v6); "
     "диапазон и условия измерения — в примечание/допуск. Номинал уже есть "
     "внутри конструкции — остаётся сверить его со справочником источника."),
    ("D", "Обязательные поля v10.1/v11", "P3", "вручную",
     ("в основных нет поля", "нет поля «прототип»",
      "структурные_варианты — непустой список",
      "в варианте структурных_вариантов нет поля",
      "id вариантов структурных_вариантов не уникальны",
      "основных вариантов (основной: да)",
      "вне enum (14 значений", "нет блока основных параметров режима",
      "нет блока основных", "нет поля «название»", "нет поля «обозначение»",
      "нет поля «статус_действия»", "специализация — непустой список",
      "счётчик изделий_в_группе",
      "не найден в вариантах материала", "экономика варианта"),
     "Добавить обязательные поля зоны по шаблону v11: технологии — "
     "основные.кпд_pct/производительность_шт_ч/потребление_энергии_kWh/"
     "потребление_воды_L/давление_Pa/время_цикла_s, прототип; материалы — "
     "структурные_варианты (моно↔поли — см. Трекер 1); группы — "
     "название/специализация/статус_действия. Значения — только из "
     "источников карточки."),
    ("E", "ИИ-производные §12.7", "P3", "механически + вручную",
     ("id должен заканчиваться на «__ii»",
      "файл должен называться «<оригинал>__ии.md»", "нет поля «предок»",
      "нет поля «предок_путь»", "улучшения — список",
      "в записи улучшений нет", "real_check",
      "метаданные.версия = ии-улучшенная",
      "метаданные.статус_реальности = ии-улучшенная",
      "метаданные.ии_перепроектирован = да",
      "имя файла должно быть work_NNN.md",
      ": предок «", "предок_путь «"),
     "Привести ИИ-производную к §12.7: файл <оригинал>__ии.md (для изделий "
     "— папка <оригинал>__ии/_index.md), id = <id предка>__ii, поля "
     "предок/предок_путь/улучшения (записи: тип/что/причина/источник)/"
     "real_check (статус/метод), метаданные (версия: ии-улучшенная, "
     "статус_реальности: ии-улучшенная, ии_перепроектирован: да). Часть "
     "значений уже есть в файле под другими именами."),
    ("F", "Тип и enum-значения ↔ зона", "P3", "вручную",
     ("тип = ", "метаданные.вариант = промышленный", "категория = ",
      "класс = ", "метаданные.реальность = ", "тип_модели = ",
      "поле «класс» удалено", "класс = фантастический_материал",
      "нет блока канон_фактов", "химический_состав = не_определён"),
     "Тип фиксирован зоной: результаты/модели/<модель>/<тип реализация>/"
     "<имя>/_index.md → реализация_модели (миграция ~620 старых копий "
     "изделий на шаблон_реализации_модели.md — вместе с категорией B); "
     "реальные данные/изделия/** → изделие|часть|сборка. Категория/класс/"
     "вариант — только из enum шаблона зоны."),
    ("G", "Плейсхолдеры и TODO §24.2", "P1", "вручную",
     ("незаменённый плейсхолдер", "TODO-маркеры"),
     "Заменить заглушки «<…>» значениями источника либо удалить поле; "
     "TODO-маркеры запрещены (§24.2). Если значения нет в источнике — поле "
     "опускается, а не маскируется."),
    ("H", "Дубли id", "P1", "механически",
     ("не уникален", "нет поля id", "id содержит пробелы"),
     "Копии реализаций моделей (результаты/модели/** — карточка изделия "
     "копируется с сохранением id) — штатный механизм, ошибкой не "
     "считаются (Трекер 0). Настоящие дубли: сменить id повтору либо "
     "убрать дубль."),
    ("I", "Дубли YAML-ключей", "P1", "механически",
     ("дубликат YAML-ключа",),
     "Одноимённые ключи в одном отображении: парсер (PyYAML safe_load) "
     "молча берёт ПОСЛЕДНЕЕ вхождение — значения первых теряются без "
     "следа (инцидент: 108 дублей «технологии_частей» в копиях реализаций "
     "— 3/4 записей технологий молча терялись). Списки — слить в один блок "
     "под одним ключом; скаляры — оставить одно значение (подавленное — "
     "комментарием, если данные разные); пустые дубли «{}»/«[]» — удалить. "
     "Инцидент 2026-12-01: 111 вхождений в 39 файлах было замаскировано "
     "(safe_load не сигналит, трекеры не считали), дедуплицировано в PR "
     "fix/unmask-trackers."),
]

# моно↔поли — ведётся Трекером 1 (issue_trackers.py): в линт-долг не входит
KATEGORIYA_MONO_POLI = ("M", "Пара моно↔поли", "—", "—",
                        ("поликристаллический вариант без",
                         "монокристаллический вариант без"),
                        "Ведётся в Трекере 1 (поли без моно / моно без поли): "
                        "при любом кристаллическом варианте обязателен парный "
                        "(реальный или ссылочный «нет»), иначе — «не "
                        "рассматривали».")

PORYADOK = [k[0] for k in KATEGORII]           # A..H
IMENA = {k[0]: k[1] for k in KATEGORII}
IMENA[KATEGORIYA_MONO_POLI[0]] = KATEGORIYA_MONO_POLI[1]
MARKERY = [(k[0], k[4]) for k in KATEGORII] + [(KATEGORIYA_MONO_POLI[0],
                                                KATEGORIYA_MONO_POLI[4])]

PODZONY = {"материалы", "технологии", "изделия", "модели", "произведения",
           "стандарты", "исследовательские_группы"}


# ─────────────────────────── разбор ошибок ───────────────────────────

def zona(rel: str) -> str:
    """Зона базы по пути файла (реальные данные/материалы, результаты/модели…)."""
    parts = rel.split("/")
    if parts[0] == "результаты" and len(parts) > 1 and parts[1] == "модели":
        return "результаты/модели"
    if len(parts) > 1 and parts[1] in PODZONY:
        return f"{parts[0]}/{parts[1]}"
    return parts[0]


def categorize(msg: str) -> str:
    """Код категории по маркерам (первое совпадение); «?» — нераспознано."""
    for kod, markery in MARKERY:
        for m in markery:
            if m in msg:
                return kod
    return "?"


_COLLECT_KESH: dict[str, dict] = {}


def collect(root: pathlib.Path) -> dict:
    """Полный сбор линт-долга: записи, счётчики, зоны, подавление, дельта.

    Ничего не изменяет в базе: check_card всегда с fix=False. Результат
    кэшируется по корню: полный линт базы — десятки секунд, а прогон
    трекеров зовёт collect дважды (--problems и --out оба строят Трекер 5)."""
    kl = str(root)
    if kl in _COLLECT_KESH:
        return _COLLECT_KESH[kl]
    cards = cc.collect_cards(root)
    for c in cards:
        c["_root"] = root

    records: list[dict] = []          # {файл, зона, категория, сообщение}
    fixable: list[str] = []
    for card in cards:
        errs: list[str] = []
        fixes: list[str] = []
        rel = str(card["path"].relative_to(root))
        try:
            cc.check_card(card, False, errs, fixes)
        except OSError as exc:
            errs = [f"{rel}: не прочитан: {exc}"]
        fixable.extend(fixes)
        prefix = f"{rel} ({card['шаблон']}): "
        for e in errs:
            if e.startswith(prefix):
                msg = e[len(prefix):]
            elif e.startswith(f"{rel}: "):
                msg = e[len(rel) + 2:]
            else:                      # сквозные проверки — путь внутри сообщения
                msg = e
                m = re.match(r"^id «[^»]+» не уникален: (.+?) и ", e)
                if m:
                    rel = m.group(1)
                elif ": предок «" in e or ": предок_путь «" in e:
                    rel = e.split(":", 1)[0]
            records.append({"файл": rel, "зона": zona(rel),
                           "категория": categorize(msg), "сообщение": msg})

    for e in cc.cross_check_errors(cards, root):
        rel_k = ""
        m = re.match(r"^id «[^»]+» не уникален: (.+)", e.split(" (id уникален", 1)[0])
        if m:
            spisok = re.sub(r" \(\+\d+\)$", "", m.group(1))
            rel_k = spisok.rsplit(" и ", 1)[0].strip()
        elif ": предок «" in e or ": предок_путь «" in e:
            rel_k = e.split(":", 1)[0].strip()
        records.append({"файл": rel_k, "зона": zona(rel_k) if rel_k else "—",
                        "категория": categorize(e), "сообщение": e})

    po_kategoriyam = Counter(r["категория"] for r in records)
    faily = {kod: len({r["файл"] for r in records if r["категория"] == kod
                       and r["файл"]})
             for kod in PORYADOK}
    po_zonam: dict[str, Counter] = {kod: Counter() for kod in PORYADOK}
    for r in records:
        if r["категория"] in po_zonam:
            po_zonam[r["категория"]][r["зона"]] += 1

    # луковое подавление: файлы категории A прошли не все слои проверок
    podavleno = sum(1 for r in records
                    if r["категория"] == "A" and r["файл"])
    faily_a = faily.get("A", 0)

    data = {
        "дата": TODAY,
        "карточек": len(cards),
        "исправимо": len(fixable),
        "ошибок": len(records),
        "моно_поли": po_kategoriyam.get("M", 0),
        "категории": {kod: {"ошибок": po_kategoriyam.get(kod, 0),
                            "файлов": faily.get(kod, 0)}
                      for kod in PORYADOK},
        "нераспознано": po_kategoriyam.get("?", 0),
        "зоны": {kod: dict(po_zonam[kod]) for kod in PORYADOK},
        "подавлено_файлов": faily_a,
        "записи": records,
    }
    data["динамика"] = dynamics(root, data)
    _COLLECT_KESH[kl] = data
    return data


def dynamics(root: pathlib.Path, data: dict) -> dict | None:
    """Дельта с прошлого отчёта (маркер в результаты/_линт_долг.md)."""
    put = root / PUT_OTCHYOTA
    if not put.is_file():
        return None
    m = re.search(re.escape(MARKER) + r"(\{.*?\}) -->", put.read_text(encoding="utf-8"),
                  re.S)
    if not m:
        return None
    try:
        star = json.loads(m.group(1))
    except json.JSONDecodeError:
        return None
    dyn = {"дата_прошлого": star.get("_дата", "—"),
           "всего": data["ошибок"] - star.get("_всего", data["ошибок"]),
           "исправимо": data["исправимо"] - star.get("_исправимо",
                                                      data["исправимо"]),
           "категории": {}}
    for kod in PORYADOK:
        was = (star.get(kod) or {}).get("ошибок") if isinstance(star.get(kod), dict) \
            else star.get(kod)
        if was is None:
            continue
        dyn["категории"][kod] = data["категории"][kod]["ошибок"] - was
    return dyn


# ─────────────────────────── форматы вывода ───────────────────────────

def _znak(n: int) -> str:
    return f"−{abs(n)}" if n < 0 else f"+{n}"


def svodka_md(data: dict) -> str:
    """Сводные блоки (общие для полного отчёта и тела Трекера 5)."""
    chasti = ["## 1. Сводка по категориям\n",
              "| Код | Категория | Ошибок | Файлов | Приоритет | Как чинить |",
              "|---|---|---:|---:|---|---|"]
    for kod, nazvanie, prioritet, mekh, _, _ in KATEGORII:
        k = data["категории"][kod]
        chasti.append(f"| {kod} | {nazvanie} | {k['ошибок']} | {k['файлов']} "
                      f"| {prioritet} | {mekh} |")
    mp = data["моно_поли"]
    a_h = sum(data["категории"][kod]["ошибок"] for kod in PORYADOK)
    chasti.append(f"| M | Пара моно↔поли (справочно) | {mp} | — | — | "
                  "ведётся в Трекере 1 |")
    chasti.append("")
    chasti.append(f"**Карточек: {data['карточек']}; ошибок линтера всего: "
                  f"{data['ошибок']}** (категории A–I: {a_h}; моно↔поли — "
                  f"Трекер 1: {mp}). Механически исправимое форматом "
                  f"(check_cards.py --fix): {data['исправимо']}.")
    if data["нераспознано"]:
        chasti.append(f"\n⚠ Нераспознанных линтером-категоризатором ошибок: "
                      f"{data['нераспознано']} — расширить таблицу маркеров "
                      f"в lint_backlog.py.")
    chasti.append("")

    # динамика
    dyn = data["динамика"]
    if dyn:
        chasti.append("## 2. Динамика с прошлого отчёта "
                      f"({dyn['дата_прошлого']} → {data['дата']})\n")
        chasti.append(f"- ошибок: **{_znak(dyn['всего'])}**; исправимого "
                      f"форматом: {_znak(dyn['исправимо'])};")
        ryad = ", ".join(f"{kod} {_znak(d)}" for kod, d in dyn["категории"].items()
                         if d) or "без изменений"
        chasti.append(f"- по категориям: {ryad}.")
        chasti.append("")
    else:
        chasti.append("## 2. Динамика с прошлого отчёта\n")
        chasti.append("Первый отчёт (маркер счётчиков появится в этом файле).")
        chasti.append("")

    # зоны
    chasti.append("## 3. Разбивка по зонам базы\n")
    zony = sorted({z for kod in PORYADOK for z in data["зоны"][kod]})
    chasti.append("| Категория | " + " | ".join(zony) + " |")
    chasti.append("|---|" + "---:|" * len(zony))
    for kod in PORYADOK:
        chasti.append(f"| {kod} | " + " | ".join(
            str(data["зоны"][kod].get(z, "")) or "—" for z in zony) + " |")
    chasti.append("")

    # луковое подавление
    chasti.append("## 4. Луковое подавление (категория A)\n")
    chasti.append(
        f"Файлов со сломанной структурой: **{data['подавлено_файлов']}** — "
        "линтер проверяет их только до первого сбоя, глубже лежащие ошибки "
        "не видны и вскроются после исправления структуры («вторая волна»): "
        "число ошибок временно вырастет, это нормально.")
    chasti.append("")
    return "\n".join(chasti)


def kategorii_md(data: dict, top: int | None = None,
                 polnyi_put: str | None = None) -> str:
    """Разделы по категориям: инструкция + таблица файлов.

    top=None — все файлы (полный отчёт-реестр); иначе топ-N + ссылка
    на полный реестр (тело issue ограничено лимитом GitHub).
    """
    chasti: list[str] = []
    for kod, nazvanie, prioritet, mekh, _, instrukciya in KATEGORII:
        k = data["категории"][kod]
        chasti.append(f"## Категория {kod} — {nazvanie} "
                      f"({k['ошибок']} ошибок, {k['файлов']} файлов, {prioritet})\n")
        chasti.append(f"**Как чинить ({mekh}):** {instrukciya}\n")
        po_faily: Counter = Counter()
        primer: dict[str, str] = {}
        for r in data["записи"]:
            if r["категория"] == kod and r["файл"]:
                po_faily[r["файл"]] += 1
                primer.setdefault(r["файл"], r["сообщение"])
        ryady = sorted(po_faily.items(), key=lambda x: (-x[1], x[0]))
        if not ryady:
            chasti.append("— (пусто)\n")
            continue
        chasti.append("| Файл | Ошибок | Пример |")
        chasti.append("|---|---:|---|")
        spisok = ryady if top is None else ryady[:top]
        for f, n in spisok:
            # «|» внутри сообщения (enum'ы «a|b|c») экранируем — иначе рвётся таблица
            pr = primer[f][:120].replace("|", "\\|")
            chasti.append(f"| `{f}` | {n} | {pr} |")
        if top is not None and len(ryady) > top:
            chasti.append(f"\n… ещё {len(ryady) - top} файлов — полный реестр: "
                          f"`{polnyi_put or PUT_OTCHYOTA}`.")
        chasti.append("")
    return "\n".join(chasti)


def full_report_md(data: dict) -> str:
    """Полный отчёт-реестр результаты/_линт_долг.md (маркер + сводка + всё)."""
    schetchiki = {"_дата": data["дата"], "_всего": data["ошибок"],
                  "_исправимо": data["исправимо"],
                  **{kod: {"ошибок": data["категории"][kod]["ошибок"],
                           "файлов": data["категории"][kod]["файлов"]}
                     for kod in PORYADOK}}
    golova = [
        MARKER + json.dumps(schetchiki, ensure_ascii=False, separators=(",", ":"))
        + " -->",
        "",
        "# Линт-долг базы знаний — полный реестр ошибок",
        "",
        f"_Сгенерирован `scripts/lint_backlog.py` {data['дата']}; обновляется "
        "воркфлоу `lint-backlog.yml` (пуш карточек в main, ежедневно "
        "23:00 по Омску — UTC+6, вручную). Правила — `scripts/check_cards.py`; "
        "сводка и приоритеты — issue «Трекер 5 — Линт-долг» (issue_trackers.py)._",
        "",
    ]
    return "\n".join(golova) + "\n" + svodka_md(data) + "\n" + \
        kategorii_md(data, top=None) + "\n" + \
        "## Справочно: пара моно↔поли\n\n" + \
        KATEGORIYA_MONO_POLI[5] + " Категория ведётся в Трекере 1 " \
        "и в счёт линт-долга не входит.\n"


# ─────────────────────────── CLI ───────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description="Линт-долг: категории ошибок "
                                             "check_cards.py и план устранения")
    ap.add_argument("koren", nargs="?", default=str(
        pathlib.Path(__file__).resolve().parent.parent),
                    help="корень базы знаний (по умолчанию — родитель scripts/)")
    ap.add_argument("--out", metavar="ФАЙЛ",
                    help=f"записать полный отчёт (по умолчанию {PUT_OTCHYOTA})")
    ap.add_argument("--json", action="store_true",
                    help="машинночитаемая сводка в stdout")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve()
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    data = collect(root)
    if args.json:
        print(json.dumps({k: v for k, v in data.items() if k != "записи"},
                         ensure_ascii=False, indent=1))
        return 0
    if args.out:
        put = pathlib.Path(args.out)
        put.parent.mkdir(parents=True, exist_ok=True)
        put.write_text(full_report_md(data), encoding="utf-8", newline="\n")
        print(f"Отчёт записан: {put} "
              f"({put.stat().st_size // 1024} КБ, {data['ошибок']} ошибок)")
        return 0
    print(svodka_md(data))
    print("Полный реестр: python3 scripts/lint_backlog.py --out "
          f"'{PUT_OTCHYOTA}' (коммитит воркфлоу lint-backlog.yml)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
