#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-08 (создан — задача пользователя: «так как алгоритм серьезно
#   изменился необходимо создать новые скрипты, воркфлоу и трекер
#   (трекер скорее всего 1 общий содержащий все данные которые сейчас
#   разбросаны по разным трекерам)»; единый алгоритм —
#   алгоритмы/00_единый_алгоритм.md: 18 алгоритмов объединены в один,
#   порядок С1→С5→Б1→Б3→С6→С8 — трекеры 0–12 остались источниками
#   детальных списков, единый трекер стал консолидированной точкой
#   входа: снимок цикла + сводки и размеры очередей ВСЕХ трекеров +
#   аудиты, которых нет ни в одном трекере (осиротевшие карточки,
#   каскадная перепроверка зависимых — анализ другого ИИ П3/П5)).
"""ediny_treker.py — ЕДИНЫЙ ТРЕКЕР базы знаний SkyNet: консолидированный
статус всех трекеров и единого цикла в ОДНОМ месте.

Один трекер, содержащий все данные, которые раньше были разбросаны по
трекерам 0–12 (запрос 2026-12-08). Две формы:

  ФАЙЛ «проблемы/единый_трекер.md» (полная): дайджест + выжимки тел всех
  трекеров 0–12 без прозы (bez_prozy: списки, таблицы, статусы) — все
  данные трекеров в одном файле, без лимита GitHub; метка генерации —
  дата (идемпотентность внутри дня — как реестр _полный_цикл.md).

  ISSUE (маркер «skynet-tracker:13», создаёт/обновляет воркфлоу
  ediny-treker.yml через scripts/sync_ediny_treker.sh): дайджест —
  снимок единого цикла (следующий шаг + стадии), сводки и размеры
  очередей каждого трекера, аудиты; тела ≤ GITHUB_LIMIT, полные списки —
  в файлах проблемы/трекер-N-*.md и проблемы/единый_трекер.md.

Состав дайджеста:
  1. Снимок базы: карточек/повреждено по зонам; СЛЕДУЮЩИЙ ШАГ цикла
     (первая стадия в порядке С1→С5→Б1→Б3→С6→С8 с непустой очередью —
     master_cycle.py, реестр результаты/_полный_цикл.md);
  2. Единый цикл: таблица стадий (метрики и очереди — снимок факта);
  3. Трекеры 0–12: тема, разделы и РАЗМЕРЫ очередей каждого трекера
     (числа извлекаются из тел трекеров — сами тела строят
     issue_trackers.py, единая логика, F26), ссылки на полные списки;
  4. Осиротевшие карточки (новый аудит, П5): карточки, на которые не
     ссылается ни одна карточка (по всем типам рёбер —
     cascade_invalidate.py); реализации (результаты/модели) — терминальные
     узлы, из аудита исключены; сигнал «кто должен был сослаться»;
  5. Каскадная перепроверка (новый аудит, П3): зависимые карточки,
     чьи основания (материалы, технологии, стандарты, модели, части)
     изменены ПОЗЖЕ их собственной даты — очередь перепроверки;
  6. Порядок работ: консолидированный (единый цикл + соизменения).

Трекеры 0–12 НЕ заменяются и не удаляются: 1490 ссылок «Трекер N» по
базе, полные списки и методология живут в них; единый трекер — индекс
и консолидация над ними.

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
import issue_trackers as it  # noqa: E402 — тела трекеров 0–12 (единая логика)
import master_cycle as mcyc  # noqa: E402 — снимок единого цикла
import cascade_invalidate as kaskad  # noqa: E402 — рёбра зависимостей + устаревшие

# файл единого трекера (полная форма) в корне папки проблемных списков
PUT_TREKERA = pathlib.Path("проблемы") / "единый_трекер.md"
# маркер issue (по нему sync_ediny_treker.sh находит issue; пробел после
# маркера при поиске отсекает числовые префиксы — приём lib_issues.sh)
MARKER = "skynet-tracker:13"
NOMER = 13
ZAGOLOVOK = ("Единый трекер — консолидированный статус базы: трекеры 0–12 "
             "+ единый цикл С1–С8 + фундамент Б1–Б3 + аудиты")
# сколько позиций показывать в списках дайджеста (полные — файл)
TOP = 25

NOW = _dt.datetime.now(_dt.timezone.utc)
SEGODNYA = NOW.date().isoformat()

# реестры «ссылки на карточку» вне графа cascade_invalidate не нужны:
# аудиты ниже используют только его рёбра

# ── извлечение структуры трекера из его тела ──
RE_RAZDEL = re.compile(r"^##\s+(.+?)\s*$", re.M)
RE_PODRAZDEL = re.compile(r"^###\s+(.+?)\s*\((\d+)\)\s*$", re.M)


def tela_trekerov(b: Baza, root: pathlib.Path) -> dict[int, str]:
    """Тела трекеров 0–12 в issue-режиме (полные списки, без усечения).

    Строятся build-функциями реестра TRACKERY (issue_trackers.py) — та же
    логика, что у воркфлоу трекеров; единый трекер НЕ дублирует сбор
    (F26), а переиспользует готовые тела.
    """
    tela: dict[int, str] = {}
    for n, t in sorted(it.TRACKERY.items()):
        tela[n] = t["build"](b, root)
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
        if not s or "Последнее обновление" in s or "Отчёт сформирован" in s \
                or "обновляется воркфлоу" in s \
                or "Полные списки проблемных файлов" in s \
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
    """Дайджест единого трекера: цикл + трекеры + аудиты + порядок работ.

    ВРЕМЯ (it.METKA_OTCHETA) — только в этой форме (тело issue):
    обновляется каждым прогоном, как метки трекеров 0–12. Файловая
    форма (telo_fayla) подменяет время на дату — идемпотентность
    внутри дня.
    """
    s = d_cikl["сводка"]
    ch: list[str] = [
        f"<!-- {MARKER} -->",
        "",
        f"> **{ZAGOLOVOK}.**",
        "> Единая точка входа в статус базы: снимок цикла, сводки и размеры",
        "> очередей всех трекеров, аудиты. Полные данные — файл",
        f"> `{PUT_TREKERA.as_posix()}` (выжимки трекеров 0–12 без прозы)",
        f"> и `проблемы/трекер-N-*.md`; методология — тела трекеров и",
        f"> `алгоритмы/00_единый_алгоритм.md`. **Последнее обновление:**",
        f"> {it.METKA_OTCHETA}.",
        "",
        "**Правила ведения** (чтобы воркфлоу находил этот issue):",
        f"- маркер `{MARKER}` в первой строке тела — ключ поиска",
        "  (заголовок можно менять);",
        "- обновляется автоматически (воркфлоу «Единый трекер базы»),",
        "  вручную не закрывается; метка «трекер» обязательна;",
        "- трекеры 0–12 — источники детальных списков, не заменяются.",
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
        "## 2. Трекеры базы 0–12: сводки и размеры очередей",
        "",
        "Числа — из тел трекеров (строят `scripts/issue_trackers.py`,",
        "полные списки — в каждом теле и в файле "
        "`проблемы/трекер-N-*.md`):",
        "",
    ]
    for n, telo in sorted(tela.items()):
        razdely, statusy = struktura_trekera(telo)
        t = it.TRACKERY[n]
        spisok = f"проблемы/трекер-{n}-{t['slug']}.md"
        ch.append(f"### Трекер {n} — {t['title'].removeprefix(f'Трекер {n} — ')}")
        ch.append("")
        if statusy:
            ch.extend(f"> {st}" for st in statusy[:2])
        if razdely:
            ryad = " · ".join(f"{z} ({k})" for z, k in razdely[:8])
            ch.append(f"Разделы: {ryad}")
        ch.append(f"Полный список: [`{spisok}`]({spisok})")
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
                  "и файл единого трекера")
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
        "   (директива 2026-12-08: соизменения не накапливаются); сверка:",
        "   `python3 scripts/dependency_map.py --state`.",
        "2. «Следующий шаг» реестра `результаты/_полный_цикл.md` — первая",
        "   стадия в порядке С1→С5→Б1→Б3→С6→С8 с непустой очередью;",
        f"   сейчас: {s['_следующий_шаг']}.",
        "3. Блокирующее: null-долг свойств Б2 (без него С7 некорректен —",
        "   директива 2026-12-07); партиями Трекера 1.",
        "4. Ворота С6/С8 — требования Т01–Т12 сразу при создании карточек;",
        "   нарушители — критический → низкий (Трекер 11).",
        "5. Аудиты этого трекера: осиротевшие (заполнить недостающие связи",
        "   или осознать одиночество) и каскадная перепроверка (пересверить",
        "   зависимых изменённых оснований партиями).",
        "6. Сверка консолидации: `python3 scripts/ediny_treker.py --check`;",
        "   после коммитов воркфлоу пересоздаст этот трекер.",
        "",
        f"_Отчёт сформирован `scripts/ediny_treker.py` {it.METKA_OTCHETA}; "
        "обновляется воркфлоу «Единый трекер базы» (ежедневно 23:20 по Омску "
        "— после трекеров 23:00, до реестра реализаций 23:40; пуш карточек "
        "и скриптов; вручную)._",
        "",
    ]
    telo = "\n".join(ch)
    return telo[:GITHUB_LIMIT]


# ── полная форма (файл) ──

def telo_fayla(b: Baza, root: pathlib.Path, tela: dict[int, str],
               d_cikl: dict, d_k: dict) -> str:
    """Полная форма единого трекера: дайджест + выжимки тел трекеров.

    Метка генерации — дата (не время): повторные прогоны того же дня
    дают тот же файл — идемпотентность коммита (как у реестра
    _полный_цикл.md).
    """
    ch: list[str] = [
        f"<!-- {MARKER} — единый трекер: консолидированный статус базы -->",
        "",
        f"# Единый трекер базы знаний SkyNet — {SEGODNYA}",
        "",
        "> **Все данные трекеров 0–12 в одном файле:** дайджест (цикл,",
        "> сводки, аудиты) + полные выжимки тел трекеров без прозы.",
        "> Пересоздаётся `scripts/ediny_treker.py` (воркфлоу «Единый",
        "> трекер базы»); вручную не редактировать — правки затираются.",
        "> Тела issues и методология — у самих трекеров; этот файл —",
        "> консолидация для чтения и grep.",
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

    # ── полные выжимки трекеров ──
    ch += [
        "## 6. Полные данные трекеров 0–12 (выжимки без прозы)",
        "",
        "Тела трекеров без сводок-пояснений: только заголовки, списки,",
        "таблицы и статусы (bez_prozy — как файлы проблемы/трекер-N-*.md;",
        "здесь — в одном месте).",
        "",
    ]
    for n, telo in sorted(tela.items()):
        t = it.TRACKERY[n]
        ch.append(f"### Трекер {n} — "
                  f"{t['title'].removeprefix(f'Трекер {n} — ')}")
        ch.append("")
        ch.append(it.bez_prozy(telo).rstrip())
        ch.append("")
    # метки времени шапок трекеров (в их телах) → дата: файл
    # идемпотентен внутри дня (повторный прогон — тот же текст)
    return "\n".join(ch).replace(it.METKA_OTCHETA, SEGODNYA)


def sobrat_vse(b: Baza, root: pathlib.Path):
    """Собрать всё: тела трекеров + цикл + каскад (один скан базы)."""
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
    polnyi = telo_fayla(b, root, tela, d_cikl, d_k)

    if args.check:
        if not put.is_file():
            print(f"ПРОВЕРКА: единого трекера нет — {put}; "
                  f"запустите без --check")
            return 1
        if put.read_text(encoding="utf-8") != polnyi:
            print(f"ПРОВЕРКА: единый трекер устарел — {put}; "
                  f"запустите без --check для пересоздания")
            return 1
        print(f"ЕДИНЫЙ ТРЕКЕР: {put} актуален — трекеров 0–12 "
              f"({len(tela)}), стадий {len(d_cikl['стадии'])} "
              f"(С1–С8 + Б1–Б3), следующий шаг: {s['_следующий_шаг']}; "
              f"осиротевших {len(osirotevshie(b, d_k))}, устаревших пар "
              f"{d_k['svodka']['ustarevshih_par']}")
        return 0

    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(polnyi, encoding="utf-8", newline="\n")
    print(f"Единый трекер: {put} — {len(polnyi)} символов; трекеров "
          f"0–12 ({len(tela)}), стадий {len(d_cikl['стадии'])}; "
          f"следующий шаг: {s['_следующий_шаг']}; осиротевших "
          f"{len(osirotevshie(b, d_k))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
