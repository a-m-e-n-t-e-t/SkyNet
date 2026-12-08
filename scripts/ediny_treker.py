#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-08 (ЗАМЕНА трекеров 0–12 — директива пользователя: «единый трекер
#   должен был стать заменой существующим трекерам а не агрегатором.
#   исправь»): единый трекер перестал быть консолидацией НАД трекерами —
#   он И ЕСТЬ трекер: проблемы/единый_трекер.md несёт ПОЛНЫЕ данные всех
#   разделов 0–12 (бывших трекеров) в одном файле (режим файла issue_
#   trackers.py: bez_prozy, без лимитов тел issues); файлы трекер-N-*.md
#   удалены, трекер-issues 0–12 закрыты (sync_ediny_treker.sh закрывает их
#   с комментарием-миграцией), воркфлоу issue-trackers.yml и scripts/
#   sync_issue_trackers.sh удалены. Разделы названы по трекерам 0–12 —
#   ссылки «Трекер N» в карточках базы (1490) остаются валидными.
#   Соизменён вместе с scripts/issue_trackers.py (библиотека build-функций
#   для разделов; --problems/--out удалены), scripts/sync_ediny_treker.sh
#   (закрытие старых трекер-issues), .github/workflows/ediny-treker.yml
#   (единственный трекерный воркфлоу) и алгоритмы/00_единый_алгоритм.md
#   (§1.5/§5.1/§6.1) — линия следования одним коммитом.
"""ediny_treker.py — ЕДИНЫЙ ТРЕКЕР базы знаний SkyNet: ЗАМЕНА трекеров
0–12 (не агрегатор — директива 2026-12-08).

Один трекер, содержащий ВСЕ данные, которые раньше были разбросаны по
трекерам 0–12 и их файлам проблемы/трекер-N-*.md. Две формы:

  ФАЙЛ «проблемы/единый_трекер.md» (полная): дайджест + ПОЛНЫЕ данные
  всех разделов 0–12 — те же тела, что писались в файлы трекеров
  (режим файла issue_trackers.py: списки, таблицы, статусы — без прозы,
  без лимитов GitHub; бывшие файлы удалены — данные перенесены сюда);
  разделы названы по трекерам: «Трекер N — <тема>»; метка генерации —
  дата (идемпотентность внутри дня — как реестр _полный_цикл.md).

  ISSUE (маркер «skynet-tracker:13», создаёт/обновляет воркфлоу
  ediny-treker.yml через scripts/sync_ediny_treker.sh): дайджест —
  снимок единого цикла (следующий шаг + стадии), сводки и размеры
  очередей каждого раздела, аудиты; тела ≤ GITHUB_LIMIT, полные данные —
  в файле. Бывшие трекер-issues 0–12 закрыты (sync_ediny_treker.sh
  закрывает их автоматически с комментарием-миграцией, если открыты).

Состав дайджеста:
  1. Снимок базы: карточек/повреждено по зонам; СЛЕДУЮЩИЙ ШАГ цикла
     (первая стадия в порядке С1→С5→Б1→Б3→С6→С8 с непустой очередью —
     master_cycle.py, реестр результаты/_полный_цикл.md);
  2. Единый цикл: таблица стадий (метрики и очереди — снимок факта);
  3. Разделы 0–12 (бывшие трекеры): тема, разделы и РАЗМЕРЫ очередей
     (числа извлекаются из полных тел разделов — тела строят
     build-функции issue_trackers.py, единая логика, F26);
  4. Осиротевшие карточки (аудит): карточки, на которые не ссылается ни
     одна карточка (по всем типам рёбер — cascade_invalidate.py);
     реализации (результаты/модели) — терминальные узлы, исключены;
  5. Каскадная перепроверка (аудит): зависимые карточки, чьи основания
     изменены ПОЗЖЕ их собственной даты — очередь перепроверки;
  6. Порядок работ: консолидированный (соизменения — анализ прежде
     правок, директива 2026-12-08 + единый цикл).

Соизменения (задачи-взаимосвязи R1–R12) — очередь воркфлоу
file-dependencies.yml (dependency_map.py), НЕ этого трекера; порядок
работ ссылается на них как первоочередные.

Использование:
  python3 scripts/ediny_treker.py --report     # дайджест (тело issue) в stdout
  python3 scripts/ediny_treker.py --out ФАЙЛ   # полная форма в файл
  python3 scripts/ediny_treker.py --check      # сверка файла с базой
"""
from __future__ import annotations

import argparse
import datetime as _dt
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from baza import Baza  # noqa: E402 — единый скан базы
from konstanty import GITHUB_LIMIT, ZONY  # noqa: E402 — зоны, лимит
import issue_trackers as it  # noqa: E402 — build-функции разделов 0–12
import master_cycle as mcyc  # noqa: E402 — снимок единого цикла
import cascade_invalidate as kaskad  # noqa: E402 — рёбра зависимостей + устаревшие

# файл единого трекера (полная форма) в корне папки проблемных списков
PUT_TREKERA = pathlib.Path("проблемы") / "единый_трекер.md"
# README папки проблемы/ — индекс разделов единого трекера
PUT_README = pathlib.Path("проблемы") / "README.md"
# маркер issue (по нему sync_ediny_treker.sh находит issue; пробел после
# маркера при поиске отсекает числовые префиксы — приём lib_issues.sh)
MARKER = "skynet-tracker:13"
NOMER = 13
ZAGOLOVOK = ("Единый трекер — единственный трекер базы: разделы 0–12 "
             "(замена трекеров) + единый цикл С1–С8 + фундамент Б1–Б3 + "
             "аудиты")
# сколько позиций показывать в списках дайджеста (полные — разделы файла)
TOP = 25

NOW = _dt.datetime.now(_dt.timezone.utc)
SEGODNYA = NOW.date().isoformat()

# реестры «ссылки на карточку» вне графа cascade_invalidate не нужны:
# аудиты ниже используют только его рёбра

# ── извлечение структуры раздела из его тела ──
RE_RAZDEL = re.compile(r"^##\s+(.+?)\s*$", re.M)
RE_PODRAZDEL = re.compile(r"^###\s+(.+?)\s*\((\d+)\)\s*$", re.M)


def tela_trekerov(b: Baza, root: pathlib.Path) -> dict[int, str]:
    """ПОЛНЫЕ тела разделов 0–12 в режиме файла — все данные бывших
    трекеров (те же тела, что писались в файлы проблемы/трекер-N-*.md).

    Строятся build-функциями реестра TRACKERY (issue_trackers.py) в
    режиме файла (REZHIM_FAYLA: без лимита тела issue GitHub) с выжимкой
    без прозы (bez_prozy) — единая логика, единый трекер не дублирует
    сбор (F26), а переиспользует готовые тела.
    """
    tela: dict[int, str] = {}
    for n, t in sorted(it.TRACKERY.items()):
        it.REZHIM_FAYLA = True
        try:
            tela[n] = it.bez_prozy(t["build"](b, root))
        finally:
            it.REZHIM_FAYLA = False
    return tela


def struktura_trekera(telo: str) -> tuple[list[tuple[str, str]], list[str]]:
    """([(заголовок раздела, размер очереди)], [строки-статусы]) из тела.

    Размер очереди раздела — число строк-позиций («- …») до следующего
    заголовка; у табличных разделов — число строк-таблиц. Статусы —
    короткие строки с **жирным** (сводки-счётчики, «Повреждений нет.»).
    """
    razdely: list[tuple[str, str]] = []
    statusy: list[str] = []
    tek_zag: str | None = None
    tek_n = 0
    stroki = telo.splitlines()
    for ln in stroki:
        m = re.match(r"^#{2,3}\s+(.+?)\s*(?:\((\d+)\))?\s*$", ln)
        if m:
            if tek_zag is not None:
                razdely.append((tek_zag, str(tek_n)))
            tek_zag = m.group(1)
            tek_n = int(m.group(2) or 0)
            continue
        if tek_zag is not None:
            if ln.startswith("- ") or ln.lstrip().startswith("- "):
                tek_n += 1
            elif ln.startswith("|") and not set(ln.strip()) <= {"|", "-", ":", " "}:
                tek_n += 1
    if tek_zag is not None:
        razdely.append((tek_zag, str(tek_n)))
    for ln in stroki:
        s = ln.strip()
        if not s or s.startswith(">") \
                or "Последнее обновление" in s or "Отчёт сформирован" in s \
                or "обновляется воркфлоу" in s \
                or "Полные списки проблемных файлов" in s \
                or "Полный список файлов с проблемами" in s \
                or "Раздел единого трекера" in s \
                or "Метка генерации" in s \
                or "дубликат-выжимка" in s or "Постоянный трекер" in s \
                or "Правила ведения" in s:
            continue
        if 0 < len(s) <= 120 and "**" in s and not s.startswith("|") \
                and not s.startswith("-") and not s.startswith("#"):
            statusy.append(s)
        if len(statusy) >= 3:
            break
    return razdely, statusy


def osirotevshie(b: Baza, d_k: dict) -> list[dict]:
    """Карточки без ВХОДЯЩИХ рёбер (на них не ссылается ни одна карточка).

    Реализации (результаты/модели) — терминальные узлы конвейера С6
    (на _index.md ссылок не предусмотрено структурой) — исключены,
    чтобы аудит показывал реальные пробелы связности. Карточка без
    входящих — НЕ мусор: сигнал «кто должен был сослаться и не сослал»
    (например, материал вне BOM ни одного изделия).
    """
    return [c for c in b.cards
            if c["zone"] != "результаты/модели"
            and d_k["vhozhdeniya"].get(c["rel"], 0) == 0]


# ── дайджест (тело issue) ──

def telo_daizhzhesta(b: Baza, root: pathlib.Path, tela: dict[int, str],
                     d_cikl: dict, d_k: dict) -> str:
    """Дайджест единого трекера: цикл + разделы 0–12 + аудиты + порядок.

    ВРЕМЯ (it.METKA_OTCHETA) — только в этой форме (тело issue):
    обновляется каждым прогоном. Файловая форма (telo_fayla) подменяет
    время на дату — идемпотентность внутри дня.
    """
    s = d_cikl["сводка"]
    ch: list[str] = [
        f"<!-- {MARKER} -->",
        "",
        f"> **{ZAGOLOVOK}.**",
        "> Единый трекер — ЗАМЕНА трекеров 0–12 (директива 2026-12-08):",
        "> все данные бывших трекеров — разделы этого трекера; этот issue —",
        f"> дайджест, полные данные — файл `{PUT_TREKERA.as_posix()}`",
        "> (дайджест + полные тела разделов 0–12). Разделы названы по",
        "> трекерам — ссылки «Трекер N» в карточках базы валидны.",
        "> **Последнее обновление:**",
        f"> {it.METKA_OTCHETA}.",
        "",
        "**Правила ведения** (чтобы воркфлоу находил этот issue):",
        f"- маркер `{MARKER}` в первой строке тела — ключ поиска",
        "  (заголовок можно менять);",
        "- обновляется автоматически (воркфлоу «Единый трекер базы»),",
        "  вручную не закрывается; метка «трекер» обязательна;",
        "- бывшие трекер-issues 0–12 закрыты (замена); их данные —",
        f"  разделы файла `{PUT_TREKERA.as_posix()}`.",
        "",
        f"Карточек: **{len(b.cards)}** (повреждено: **{len(b.broken)}**); "
        f"зон: **{len(ZONY)}**; моделей: **{s['_моделей']}**; "
        f"изделий: **{s['_изделий']}**; материалов: **{s['_materialov']}**; "
        f"технологий: **{s['_tehnologiy']}**.",
        "",
        f"**Следующий шаг цикла (порядок С1→С5→Б1→Б3→С6→С8): "
        f"{s['_следующий_шаг']}.**",
        "",
        "## 1. Единый цикл: стадии (метрики и очереди — снимок факта)",
        "",
        "| Стадия | Что делает | Метрики | В очереди |",
        "|---|---|---|---:|",
    ]
    for st in d_cikl["стадии"]:
        metr = "; ".join(f"{k}: {v}" for k, v in st["значения"][:4])
        if len(st["значения"]) > 4:
            metr += "; …"
        ch.append(f"| **{st['id']}** {st['стадия']} | {st['шаг']} | "
                  f"{metr} | {sum(len(o[1]) for o in st['очереди'])} |")
    ch += [
        "",
        "## 2. Разделы 0–12 (бывшие трекеры): сводки и размеры очередей",
        "",
        "Числа — из полных тел разделов (строят build-функции",
        "`scripts/issue_trackers.py`; полные данные — разделы файла",
        f"`{PUT_TREKERA.as_posix()}`):",
        "",
    ]
    for n, telo in sorted(tela.items()):
        razdely, statusy = struktura_trekera(telo)
        t = it.TRACKERY[n]
        ch.append(f"### Трекер {n} — {t['title'].removeprefix(f'Трекер {n} — ')}")
        ch.append("")
        if statusy:
            ch.extend(f"> {st}" for st in statusy[:2])
        if razdely:
            ryad = " · ".join(f"{z} ({k})" for z, k in razdely[:8])
            ch.append(f"Разделы: {ryad}")
        ch.append(f"Полные данные: раздел «Трекер {n}» файла "
                  f"`{PUT_TREKERA.as_posix()}`")
        ch.append("")

    # ── аудит: осиротевшие ──
    osirot = osirotevshie(b, d_k)
    po_zonam = Counter(c["zone"] for c in osirot)
    ch += [
        "## 3. Осиротевшие карточки (аудит: без входящих ссылок)",
        "",
        "Карточки, на которые не ссылается ни одна другая карточка (по id/stem,",
        "материалам BOM и телам, md-ссылкам, базовая_модель, стандартам,",
        "используемым_*, альтернативам). Реализации (результаты/модели) —",
        "терминальные узлы, исключены. Это не приговор, а сигнал: кто должен",
        "был сослаться и не сослал (материал вне BOM, стандарт без цитат…).",
        "",
        f"Осиротевших: **{len(osirot)}** из {len(b.cards) - sum(1 for c in b.cards if c['zone'] == 'результаты/модели')} "
        "карточек зон данных.",
        "",
        "| Зона | Осиротевших |",
        "|---|---:|",
    ]
    for zona, n in po_zonam.most_common():
        ch.append(f"| {zona} | {n} |")
    ryad = [f"- `{c['rel']}`" for c in
            sorted(osirot, key=lambda x: x["rel"])[:TOP]]
    ch.append("")
    ch.extend(ryad)
    if len(osirot) > TOP:
        ch.append(f"- … ещё {len(osirot) - TOP} — полный список: "
                  f"`python3 scripts/cascade_invalidate.py --report` "
                  "и раздел 4 файла единого трекера")
    ch.append("")

    # ── аудит: каскадная перепроверка ──
    sv = d_k["svodka"]
    ch += [
        "## 4. Каскадная перепроверка зависимых (аудит)",
        "",
        f"Рёбер зависимостей: **{sv['reber_vsego']}** "
        f"({', '.join(f'{t}: {n}' for t, n in sv['reber_po_tipam'].items())}).",
        f"Устаревших пар (основание новее зависимого — перепроверить): "
        f"**{sv['ustarevshih_par']}**.",
        "",
    ]
    if sv["top_osnovaniy"]:
        ch += ["| Основание (изменено позже) | Устаревших зависимых |",
               "|---|---:|"]
        for cel, n in sv["top_osnovaniy"][:15]:
            ch.append(f"| `{cel}` | {n} |")
        ch.append("")
    ch += [
        "Диагностика одного основания: `python3 scripts/cascade_invalidate.py",
        "--card <путь>`; полный отчёт: `--report`.",
        "",

        "## 5. Порядок работ (консолидированный)",
        "",
        "1. Открытые задачи [взаимосвязь] — соизменения R1–R12 первоочередны",
        "   (директива 2026-12-08: соизменения не накапливаются); порядок",
        "   исполнения — АНАЛИЗ ПРЕЖДЕ ПРАВОК (директива 2026-12-08:",
        "   сначала анализ что изменилось и взаимосвязи, потом соизменение;",
        "   задача закрывается только с протоколом анализа — маркер",
        "   skynet-dep-анализ:КЛЮЧ в комментарии задачи). Сверка:",
        "   `python3 scripts/dependency_map.py --state`.",
        "2. «Следующий шаг» реестра `результаты/_полный_цикл.md` — первая",
        "   стадия в порядке С1→С5→Б1→Б3→С6→С8 с непустой очередью;",
        f"   сейчас: {s['_следующий_шаг']}.",
        "3. Блокирующее: null-долг свойств Б2 (без него С7 некорректен —",
        "   директива 2026-12-07); партиями раздела «Трекер 1».",
        "4. Ворота С6/С8 — требования Т01–Т12 сразу при создании карточек;",
        "   нарушители — критический → низкий (раздел «Трекер 11»).",
        "5. Аудиты этого трекера: осиротевшие (заполнить недостающие связи",
        "   или осознать одиночество) и каскадная перепроверка (пересверить",
        "   зависимых изменённых оснований партиями).",
        "6. Сверка консолидации: `python3 scripts/ediny_treker.py --check`;",
        "   после коммитов воркфлоу пересоздаст этот трекер.",
        "",
        f"_Отчёт сформирован `scripts/ediny_treker.py` {it.METKA_OTCHETA}; "
        "обновляется воркфлоу «Единый трекер базы» (ежедневно 23:20 по Омску "
        "— после сводных списков 23:00, до реестра реализаций 23:40; пуш "
        "карточек и скриптов; вручную)._",
        "",
    ]
    telo = "\n".join(ch)
    return telo[:GITHUB_LIMIT]


# ── полная форма (файл) ──

def _telo_razdela(n: int, telo: str) -> list[str]:
    """Раздел «Трекер N» для полной формы: маркер + заголовок раздела +
    содержимое тела без маркера/h1 файловой шапки (шапка заменяется
    заголовком раздела единого трекера; блок-цитата файла остаётся)."""
    lines = telo.splitlines()
    i = 0
    # пропустить маркер-комментарий и пустые строки
    while i < len(lines) and (not lines[i].strip()
                              or lines[i].lstrip().startswith("<!--")):
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        i += 1                      # h1 файловой шапки → заголовок раздела
    telo2 = "\n".join(lines[i:]).lstrip("\n")
    t = it.TRACKERY[n]
    return [
        f"<!-- skynet-tracker:{n} — раздел единого трекера "
        f"(полный список; бывший трекер {n}) -->",
        "",
        f"## Трекер {n} — {t['title'].removeprefix(f'Трекер {n} — ')}",
        "",
        telo2,
    ]


def telo_fayla(b: Baza, root: pathlib.Path, tela: dict[int, str],
               d_cikl: dict, d_k: dict) -> str:
    """Полная форма единого трекера: дайджест + ПОЛНЫЕ данные разделов.

    Метка генерации — дата (не время): повторные прогоны того же дня
    дают тот же файл — идемпотентность коммита (как у реестра
    _полный_цикл.md).
    """
    ch: list[str] = [
        f"<!-- {MARKER} — единый трекер: единственный трекер базы "
        f"(замена трекеров 0–12) -->",
        "",
        f"# Единый трекер базы знаний SkyNet — {SEGODNYA}",
        "",
        "> **Единый трекер — ЗАМЕНА трекеров 0–12 (директива 2026-12-08).**",
        "> Все данные бывших трекеров — в разделах этого файла; этот файл —",
        "> единственный трекер базы. Пересоздаётся `scripts/ediny_treker.py`",
        "> (воркфлоу «Единый трекер базы»); вручную не редактировать —",
        "> правки затираются. Разделы названы по трекерам 0–12 — ссылки",
        "> «Трекер N» в карточках базы (1490) остаются валидными.",
        f"> **Дата генерации:** {SEGODNYA}",
        "",
    ]
    # дайджест без маркера issue (он уже в шапке файла); метка времени
    # дайджеста → дата: файл идемпотентен внутри дня (как реестр
    # _полный_цикл.md), время остаётся только в теле issue
    daizhzhest = telo_daizhzhesta(b, root, tela, d_cikl, d_k)
    daizhzhest = re.sub(r"^<!-- skynet-tracker:13 -->\n+",
                        "", daizhzhest, count=1, flags=re.M)
    daizhzhest = daizhzhest.replace(it.METKA_OTCHETA, SEGODNYA)
    ch.append(daizhzhest.rstrip())
    ch.append("")

    # ── полные данные разделов 0–12 ──
    ch += [
        "## 6. Полные данные разделов 0–12 (бывшие трекеры: все списки)",
        "",
        "Тела разделов — режим файла `scripts/issue_trackers.py` (bez_prozy:",
        "только заголовки, списки, таблицы и статусы) без лимита тел issues.",
        "Разделы названы по бывшим трекерам 0–12.",
        "",
    ]
    for n, telo in sorted(tela.items()):
        ch.extend(_telo_razdela(n, telo))
        ch.append("")
    # метки времени шапок разделов (в их телах) → дата: файл
    # идемпотентен внутри дня (повторный прогон — тот же текст)
    return "\n".join(ch).replace(it.METKA_OTCHETA, SEGODNYA)


def readme_papki(tela: dict[int, str]) -> str:
    """README папки проблемы/ — индекс единого трекера (замена
    индекса трекер-N-файлов; генерация перенесена из issue_trackers.py)."""
    tablitsa = "\n".join(
        f"| {n} | {it.TRACKERY[n]['title'].removeprefix(f'Трекер {n} — ')} "
        f"| {len(telo.encode('utf-8'))} байт |"
        for n, telo in sorted(tela.items()))
    return "\n".join([
        "# проблемы/ — единый трекер базы: полный статус и списки",
        "",
        "Папку пересоздаёт автоматика: каждый прогон воркфлоу «Единый",
        "трекер базы» (пуш карточек и скриптов-сборщиков в main, ежедневно",
        "23:20 по Омску — UTC+6, ручной запуск) выполняет",
        "`scripts/ediny_treker.py --out` и коммитит файл в main",
        "(push от GITHUB_TOKEN не перезапускает воркфлоу — циклов нет).",
        "",
        "- **`единый_трекер.md` — ЕДИНСТВЕННЫЙ трекер базы** (директива",
        "  2026-12-08: замена трекеров 0–12, не агрегатор): дайджест",
        "  (следующий шаг цикла, сводки и размеры разделов, аудиты",
        "  осиротевших карточек и каскадной перепроверки) + ПОЛНЫЕ данные",
        "  всех разделов 0–12 в одном файле — списки, таблицы, статусы",
        "  без прозы и без лимитов тел issues;",
        "- разделы названы по бывшим трекерам 0–12 — ссылки «Трекер N» в",
        "  карточках базы (1490) остаются валидными: это разделы единого",
        "  трекера; файлы трекер-N-*.md удалены (данные перенесены);",
        "- issue единого трекера (маркер `skynet-tracker:13`, метка",
        "  «трекер») — дайджест со ссылкой на файл; бывшие трекер-issues",
        "  0–12 закрыты автоматически (sync_ediny_treker.sh);",
        "- вручную не редактировать: следующая генерация затрёт правки;",
        "- починили карточку — она исчезнет из раздела при следующем",
        "  прогоне;",
        "- правила для ИИ по коммитам и диагностике CI —",
        "  [`требования к ии/правила_коммитов.md`]"
        "(../требования%20к%20ии/правила_коммитов.md)",
        "  (маркеры пропуска CI — только в авто-коммитах commit_if_changed.sh;",
        "  фильтр branches: списком работает, строка ain] была мёртвым",
        "  триггером — исправлена 2026-12-06, различать парсером, а не rg);",
        "- правила для ИИ по полноте состава изделий (сверка с внешним",
        "  источником через веб-поиск, очередь — раздел «Трекер 2») —",
        "  [`требования к ии/правила_полноты_состава.md`]"
        "(../требования%20к%20ии/правила_полноты_состава.md)",
        "  (статус «проверено» — только после фактической сверки).",
        "",
        "| Раздел | Тема | Полный список |",
        "|---|---|---|",
        tablitsa,
        "",
        f"_Индекс пересоздаётся вместе с единым трекером: "
        f"`scripts/ediny_treker.py`, {it.METKA_OTCHETA}._",
        "",
    ]).replace(it.METKA_OTCHETA, SEGODNYA)


def sobrat_vse(b: Baza, root: pathlib.Path):
    """Собрать всё: полные тела разделов + цикл + каскад (один скан базы)."""
    tela = tela_trekerov(b, root)
    d_cikl = mcyc.sobrat_dannye(b)
    d_k = kaskad.sobrat_dannye(b)
    return tela, d_cikl, d_k


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--report", action="store_true",
                    help="дайджест (тело issue) в stdout")
    ap.add_argument("--out", nargs="?", const=str(PUT_TREKERA), metavar="ФАЙЛ",
                    help="записать полную форму в файл (по умолчанию — "
                         "проблемы/единый_трекер.md; без значения)")
    ap.add_argument("--check", action="store_true",
                    help="сверка файла единого трекера с базой "
                         "(код выхода 1 — устарел)")
    ap.add_argument("koren", nargs="?", help="корень базы (по умолчанию — "
                     "родитель scripts/)")

    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve() if args.koren else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    b = Baza(root)
    print(f"База: {root}; карточек: {len(b.cards)}", file=sys.stderr)
    tela, d_cikl, d_k = sobrat_vse(b, root)
    s = d_cikl["сводка"]

    if args.report:
        print(telo_daizhzhesta(b, root, tela, d_cikl, d_k))
        return 0

    put = pathlib.Path(args.out).resolve() if args.out \
        else root / PUT_TREKERA
    put_readme = put.parent / "README.md"
    polnyi = telo_fayla(b, root, tela, d_cikl, d_k)
    readme = readme_papki(tela)

    if args.check:
        ustarshie = []
        if not put.is_file():
            ustarshie.append(f"нет файла — {put}")
        elif put.read_text(encoding="utf-8") != polnyi:
            ustarshie.append(f"устарел — {put}")
        if not put_readme.is_file():
            ustarshie.append(f"нет README — {put_readme}")
        elif put_readme.read_text(encoding="utf-8") != readme:
            ustarshie.append(f"README устарел — {put_readme}")
        if ustarshie:
            print("ПРОВЕРКА: единый трекер не актуален — "
                  + "; ".join(ustarshie)
                  + "; запустите без --check для пересоздания")
            return 1
        print(f"ЕДИНЫЙ ТРЕКЕР: {put} актуален — разделов 0–12 "
              f"({len(tela)}), стадий {len(d_cikl['стадии'])} "
              f"(С1–С8 + Б1–Б3), следующий шаг: {s['_следующий_шаг']}; "
              f"осиротевших {len(osirotevshie(b, d_k))}, устаревших пар "
              f"{d_k['svodka']['ustarevshih_par']}")
        return 0

    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(polnyi, encoding="utf-8", newline="\n")
    put_readme.write_text(readme, encoding="utf-8", newline="\n")
    print(f"Единый трекер: {put} — {len(polnyi)} символов; разделов "
          f"0–12 ({len(tela)}), стадий {len(d_cikl['стадии'])}; "
          f"следующий шаг: {s['_следующий_шаг']}; осиротевших "
          f"{len(osirotevshie(b, d_k))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
