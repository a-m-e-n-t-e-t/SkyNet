#!/usr/bin/env python3
"""Аудит консистентности: алгоритм ↔ konstanty.py ↔ воркфлоу.

Интеграция анализа Алисы от 2026-12-10, п. 14 «автотест консистентности
документа» (анализ/2026-12-10_анализ_полного_прочтения.md): аудиты
консистентности прежде делались вручную по запросу (запросы
2026-12-08/09 — история в git log алгоритма); расхождения документа и констант обнаруживались только человеком
(инцидент: шапка алгоритма называла контролёром «Трекер 12» ПОСЛЕ
замены трекеров 0–12 единым трекером — директива 2026-12-08; шапку
правили 2026-12-10). Скрипт закрывает класс: прогон в CI (ci.yml),
расхождение — красный прогон, а не ожидание ручного аудита.

Проверки (снимок факта; граница автоматизации — раздел 1.4 алгоритма):
  A. Стадии: заголовки «### 4.N <ID> —» раздела 4 алгоритма ↔ состав
     и порядок EDINYI_TSIKL (konstanty.py: Б1–Б3 между С5 и С6).
  B. Воркфлоу: число *.yml в .github/workflows ↔ «Воркфлоу — N штук»
     (раздел 6 п. 4 алгоритма).
  C. Ссылочная дисциплина (конвенция раздела 0 алгоритма): в разделах 0–9
     «§N»/«§N.M» — только внешний документ требований; внутренние ссылки —
     «раздел N.N». Внутреннее «§N» (N ≤ 10, вне whitelist §0.2/§9/§10.2) —
     ошибка. Ссылки вида «Трекер N §M» (разделы единого трекера) и
     стадийные подсекции «СN/БN … §M» — «линия следования §N» в С0
     (разделы стадии С0 после консолидации 2026-12-28, директива
     2026-12-24 «1 трекер на стадию») — легитимное отдельное
     пространство, не ошибка.
  D. Шапка алгоритма (до «## 1.») не упоминает «Трекер N» как контролёра —
     контролёр: единый трекер (директива 2026-12-08).
  E. Триггеры воркфлоу: фильтры веток push/pull_request — только списочные
     формы: блочная («branches:» на своей строке) или инлайн
     («branches: [main]»); строковый скаляр без скобок — МЁРТВЫЙ
     триггер (ловушка «строка без скобки», требования к ии/README;
     проверка дешёвая и закрывает класс: промах в редакторе — и пуш
     перестаёт запускать воркфлоу молча).
  F. Числа навигации AGENTS.md ↔ факт скана (улучшение 26, 2026-12-19,
     инцидент-класс «устаревшие числа в навигации» — директива владельца
     «числа навигации врут»): заявленные числа — карточек (допуск 5 % —
     база растёт активно, точное равенство держать невозможно), зон данных
     и воркфлоу (точные) — против факта скана baza.Baza (канонический
     счётчик трекеров — «Карточек: N» дайджеста). Расхождение — красный
     прогон: число навигации устарело — обновить.
  H. CAS-словарь миграции scripts/cas_mapping_1.json ↔ база (запись 4.8):
     схема списка, формат cas N-N-N, каждый cas живёт в поле cas базы
     (исторический слепок: стемы целей могут не существовать после
     переименований — сверка по значению, не по имени), записи без cas
     несут reason.
  G. Расписание ночного прогона — ОДИНАКОВЫЙ cron в ediny-treker.yml и
     file-dependencies.yml (запись 4.6 «проблемы/нерешенные проблемы.md»,
     2026-12-29): замысел — синхронный ночной прогон трекера и взаимосвязей
     (23:00 Омска = 17:00 UTC); копипаста cron-строки рассинхронизируется
     молча — теперь ловится прогоном; кросс-ссылки — в комментариях строк
     обоих воркфлоу.
  I. Пиннинги внешних actions ↔ эталон .github/README.md (запись 5
     «нерешенные проблемы.md», 2026-12-30; класс П7 — supply chain,
     пиннинг по SHA; правила подъёма — .github/README.md, запись 4.5):
     каждый uses: внешнего действия во всех YAML .github/ пиннингуется
     SHA-40 и SHA совпадает с эталонной таблицей (воркфлоу и таблица не
     расходятся — R12); тег-пиннинг — ошибка; строка таблицы без
     использования — устаревший эталон.

Запуск: python3 scripts/audit_konsistentsii.py  (exit 1 при расхождении).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
PUT_ALGORITM = KOREN / "алгоритмы" / "00_единый_алгоритм.md"
PUT_VORKFLOU = KOREN / ".github" / "workflows"
PUT_AGENTS = KOREN / "AGENTS.md"

sys.path.insert(0, str(KOREN / "scripts"))
import konstanty as k  # noqa: E402 — EDINYI_TSIKL, источник стадий

# допуск расхождения числа карточек (улучшение 26): база растёт активно
# (2260 → 2972 за неделю), точное равенство навигации держать невозможно;
# дрейф больше 5 % — число устарело настолько, что вводит в заблуждение
DOPUSK_KARTOCH = 0.05

# внешний whitelist: §N.M со старшим N ≤ 10, которые живут во внешнем
# документе требований (не внутренние разделы алгоритма)
VNESHNIE_WHITELIST = {"0.2", "9", "10.2"}


def _shag_a() -> list[str]:
    """A. Стадии раздела 4 ↔ EDINYI_TSIKL."""
    text = PUT_ALGORITM.read_text(encoding="utf-8")
    ids_doc = re.findall(r"^### 4\.\d+\s+([СБ]\d)\s+—", text, re.M)
    ids_konst = [s["id"] for s in k.EDINYI_TSIKL]
    problemy = []
    if ids_doc != ids_konst:
        problemy.append(
            f"A. Стадии раздела 4 ({' → '.join(ids_doc)}) ≠ EDINYI_TSIKL "
            f"({' → '.join(ids_konst)}) — соизменение алгоритма и konstanty.py "
            "не выполнено (правило R11, §7 границ)")
    return problemy


def _shag_b() -> list[str]:
    """B. Число воркфлоу ↔ раздел 6 п. 4."""
    text = PUT_ALGORITM.read_text(encoding="utf-8")
    m = re.search(r"Воркфлоу\**\s*—\s*(\d+)\s*штук", text)
    problemy = []
    fakt = len(list(PUT_VORKFLOU.glob("*.yml")))
    if not m:
        problemy.append(
            "B. В разделе 6 п. 4 не найдено «Воркфлоу — N штук» "
            "(формулировка изменена? обновить аудит)")
    else:
        v_doc = int(m.group(1))
        if v_doc != fakt:
            problemy.append(
                f"B. Раздел 6 п. 4 заявляет {v_doc} воркфлоу, в "
                f".github/workflows/ — {fakt}; добавить/убрать воркфлоу "
                "без соизменения раздела 6 п. 4 нельзя (правило R12)")
    return problemy


def _shag_c() -> list[str]:
    """C. Ссылочная дисциплина §/раздел в разделах 0–9."""
    text = PUT_ALGORITM.read_text(encoding="utf-8")
    norm = text.split("## 10. ")[0]
    stroki = norm.split("\n")
    problemy = []
    for i, line in enumerate(stroki, 1):
        # строки ссылок на разделы трекера — отдельное пространство
        # («Трекер N §M»); упоминание трекера может стоять строкой выше
        # (перенос «(Трекер 0\n§4–§6: …»); стадийные подсекции СN/БN —
        # «С0 — конфликты структуры §1–§3», «линия следования §N»
        # (разделы стадии С0 после консолидации 2026-12-28 — преемники
        # «Трекер N §M», директива 2026-12-24; докстринг C)
        kontekst = (stroki[i - 2] if i >= 2 else "") + " " + line
        if re.search(r"[Тт]рекер|линия следования|[СБ][0-9]", kontekst):
            continue
        for m in re.finditer(r"§(\d+(?:\.\d+)?)", line):
            num = m.group(1)
            head = num.split(".")[0]
            if head.isdigit() and int(head) <= 10 \
                    and num not in VNESHNIE_WHITELIST:
                problemy.append(
                    f"C. строка {i}: «{m.group(0)}» — похоже на ссылку на "
                    "ВНУТРЕННИЙ раздел (конвенция раздела 0: внутренние — "
                    "«раздел N.N», «§» — только внешний документ требований)")
    return problemy


def _shag_d() -> list[str]:
    """D. Шапка не называет контролёром старый трекер."""
    text = PUT_ALGORITM.read_text(encoding="utf-8")
    shapka = text.split("## 1. ")[0]
    problemy = []
    if "Трекер 12" in shapka or "Трекера 12" in shapka:
        problemy.append(
            "D. Шапка алгоритма называет контролёром «Трекер 12» — "
            "устарело: контролёр — единый трекер (директива 2026-12-08)")
    return problemy


def _shag_e() -> list[str]:
    """E. Триггеры воркфлоу: списочные формы фильтров веток."""
    problemy = []
    for put in sorted(PUT_VORKFLOU.glob("*.yml")):
        text = put.read_text(encoding="utf-8")
        m = re.search(r"^on:(.*?)(?=^jobs:|^permissions:|^concurrency:)",
                      text, re.S | re.M)
        if not m:
            continue
        on_block = m.group(1)
        # блочная форма: «branches:» один на строке (значения ниже);
        # инлайн-список «branches: [main]» — валиден;
        # строковый скаляр без скобок («branches: main]» и т.п.) —
        # МЁРТВЫЙ триггер (ловушка «строка без скобки», требования к
        # ии/README, уточнение 2026-12-06; отличается от инлайна
        # отсутствием «[»)
        for sm in re.finditer(r"^[ \t]*branches:[ \t]*(\S.*)$", on_block, re.M):
            znach = sm.group(1).strip()
            if not znach.startswith("["):
                problemy.append(
                    f"E. {put.name}: строковый скаляр в фильтре веток "
                    f"«{sm.group(0).strip()}» — МЁРТВЫЙ push/pull_request-"
                    "триггер (ловушка «строка без скобки», требования к ии/"
                    "README; исправить: «branches: [main]» или блочная форма)")
    return problemy


def _shag_f() -> list[str]:
    """F. Числа навигации AGENTS.md ↔ факт скана (улучшение 26).

    Допуск 5 % (DOPUSK_KARTOCH) — НАМЕРЕНИЕ, не компромисс: база растёт
    активно (2260 → 2972 за неделю на момент улучшения 26), точное
    равенство в ручном AGENTS.md не держится; дрейф > 5 % — число
    устарело настолько, что вводит в заблуждение (запись 4.3
    «проблемы/нерешенные проблемы.md», 2026-12-29: порог документирован
    здесь; факт-числа скана всегда печатаются в выводе main — для
    ручной сверки без ожидания красного прогона; сужение до точного
    равенства — вместе с автоматизацией снимка чисел ночным прогоном).
    """
    if not PUT_AGENTS.is_file():
        return []
    text = PUT_AGENTS.read_text(encoding="utf-8")
    problemy: list[str] = []
    # факт скана — baza.Baza (канонический счётчик трекеров: дайджест
    # единого трекера «Карточек: N» — issue_trackers.py:3644 по len(b.cards));
    # один скан на прогон — _baza() (ревизия §8: без второго парсинга)
    global _FAKT_NAVIGATSII
    fakt = len(_baza().cards)
    m = re.search(r"~?(\d{3,5})\s*карточ", text)
    if not m:
        problemy.append(
            "F. В AGENTS.md не найдено «~N карточек» (формулировка изменена? "
            "обновить аудит)")
    else:
        zayavl = int(m.group(1))
        dreyf = abs(zayavl - fakt) / max(fakt, 1)
        if dreyf > DOPUSK_KARTOCH:
            problemy.append(
                f"F. AGENTS.md заявляет ~{zayavl} карточек, факт скана {fakt} "
                f"(дрейф {dreyf:.0%} > 5 %) — обновить число навигации "
                "(улучшение 26: числа навигации не должны врать)")
    m = re.search(r"(\d+)\s*зон данных", text)
    fakt_zon = len({z[0] for z in k.KARTA_ZON})
    # факт-числа — для печати в main (запись 4.3: ручная сверка без
    # ожидания красного прогона); один скан — кэшируется на модуль
    _FAKT_NAVIGATSII = {"карточек": fakt, "зон": fakt_zon,
                        "воркфлоу": len(list(PUT_VORKFLOU.glob("*.yml")))}
    if not m:
        problemy.append(
            "F. В AGENTS.md не найдено «N зон данных» (формулировка изменена? "
            "обновить аудит)")
    else:
        zayavl_zon = int(m.group(1))
        if zayavl_zon != fakt_zon:
            problemy.append(
                f"F. AGENTS.md заявляет {zayavl_zon} зон данных, факт "
                f"{fakt_zon} (KARTA_ZON) — обновить число навигации")
    m = re.search(r"\|(\s*`?\.github/workflows/`?\s*\|\s*)(\d+)\s*воркфлоу", text)
    fakt_vf = len(list(PUT_VORKFLOU.glob("*.yml")))
    if not m:
        problemy.append(
            "F. В AGENTS.md не найдено «N воркфлоу» (формулировка изменена? "
            "обновить аудит)")
    else:
        zayavl_vf = int(m.group(2))
        if zayavl_vf != fakt_vf:
            problemy.append(
                f"F. AGENTS.md заявляет {zayavl_vf} воркфлоу, факт {fakt_vf} "
                "(.github/workflows/*.yml) — обновить число навигации")
    return problemy


def _shag_g() -> list[str]:
    """G. Cron ночного прогона — равенство строк двух воркфлоу (запись 4.6)."""
    problemy: list[str] = []
    cron: dict[str, str] = {}
    for imja in ("ediny-treker.yml", "file-dependencies.yml"):
        put = PUT_VORKFLOU / imja
        if not put.is_file():
            continue
        m = re.search(r"^\s*-\s*cron:\s*[\"']([^\"']+)[\"']",
                      put.read_text(encoding="utf-8"), re.M)
        if m:
            cron[imja] = m.group(1)
    if len(cron) == 2 \
            and cron["ediny-treker.yml"] != cron["file-dependencies.yml"]:
        problemy.append(
            f"G. Рассинхрон ночного расписания: ediny-treker.yml cron "
            f"«{cron['ediny-treker.yml']}» ≠ file-dependencies.yml cron "
            f"«{cron['file-dependencies.yml']}» — ночной прогон трекера и "
            "взаимосвязей задуман синхронным (23:00 Омска = 17:00 UTC); "
            "синхронизировать строки (запись 4.6 «проблемы/нерешенные "
            "проблемы.md», 2026-12-29)")
    return problemy


# факт-числа навигации (заполняет _shag_f — один скан базы; запись 4.3)
_FAKT_NAVIGATSII: dict[str, int] | None = None


def _baza():
    """Скан базы — ОДИН на прогон аудита (ревизия §8, 2026-12-29: шаги F
    и H прежде строили по своей копии Baza — два полных скана)."""
    global _BAZA_KESH
    if _BAZA_KESH is None:
        import baza as baza_mod  # noqa: PLC0415
        _BAZA_KESH = baza_mod.Baza(KOREN)
    return _BAZA_KESH


_BAZA_KESH = None


def _shag_h() -> list[str]:
    """H. CAS-словарь миграции (запись 4.8 «проблемы/нерешенные
    проблемы.md», 2026-12-29): scripts/cas_mapping_1.json — исторический
    слепок миграции (стемы ДО переименований/слияний — 32 из 60 целей
    уже не существуют; «хранится как источник данных» — scripts/README).
    Согласованность С БАЗОЙ, а не со старыми именами: (1) схема — список
    записей с ключом stem; (2) каждый cas — формат N-N-N; (3) каждый cas
    ЖИВЁТ в поле cas ≥ 1 карточки базы (значение внесено — не потеряно
    при переименованиях); (4) запись без cas несёт reason (терминальное
    обоснование — смеси/сплавы/торговые марки)."""
    put = KOREN / "scripts" / "cas_mapping_1.json"
    if not put.is_file():
        return ["H. scripts/cas_mapping_1.json не найден — схема данных "
                "миграции утрачена (запись 4.8)"]
    problemy: list[str] = []
    import json as _json  # noqa: PLC0415 — только этому шагу нужен
    try:
        d = _json.loads(put.read_text(encoding="utf-8"))
    except (ValueError, OSError) as e:
        return [f"H. cas_mapping_1.json не читается/не JSON: {e} (запись 4.8)"]
    if not isinstance(d, list) or not d \
            or not all(isinstance(z, dict) and z.get("stem") for z in d):
        return ["H. cas_mapping_1.json: ожидается список записей с ключом "
                "stem (запись 4.8)"]
    import re as _re  # noqa: PLC0415
    b = _baza()
    casy_bazy: set[str] = set()
    for c in b.cards:
        cas = str((c["fm"] or {}).get("cas") or "").strip()
        if cas and cas != "None":
            casy_bazy.add(cas)
    for z in d:
        stem = str(z.get("stem"))
        cas = str(z.get("cas") or "").strip()
        if cas:
            if not _re.fullmatch(r"\d{2,7}-\d{2}-\d", cas):
                problemy.append(f"H. cas_mapping_1.json: {stem}: cas "
                                f"«{cas}» не формата N-N-N (запись 4.8)")
            elif cas not in casy_bazy:
                problemy.append(
                    f"H. cas_mapping_1.json: {stem}: cas «{cas}» не живёт "
                    "в поле cas ни одной карточки — значение миграции "
                    "потеряно при переименованиях/слияниях (запись 4.8)")
        elif not z.get("reason"):
            problemy.append(f"H. cas_mapping_1.json: {stem}: нет ни cas, "
                            "ни reason (терминальное обоснование) — "
                            "запись 4.8")
    return problemy


def _sobrat_uses(uzel) -> list:
    """Рекурсивный сбор всех значений ключа uses: (jobs → steps →
    composite action.yml — одна обёртка на оба случая)."""
    najdeno: list = []
    if isinstance(uzel, dict):
        for klyuch, znach in uzel.items():
            if klyuch == "uses" and isinstance(znach, str):
                najdeno.append(znach.strip())
            else:
                najdeno.extend(_sobrat_uses(znach))
    elif isinstance(uzel, list):
        for element in uzel:
            najdeno.extend(_sobrat_uses(element))
    return najdeno


def _shag_i() -> list[str]:
    """I. Пиннинги внешних actions ↔ эталон .github/README.md (запись 5
    «нерешенные проблемы.md», 2026-12-30; класс П7 — supply chain,
    пиннинг по SHA — таблица-эталон .github/README.md, запись 4.5).
    Ловит: (1) тег-пиннинг (без SHA-40); (2) SHA вне таблицы — воркфлоу
    подняли, таблицу забыли (R12); (3) действие вне таблицы;
    (4) строку таблицы без использования — устаревший эталон."""
    readme = KOREN / ".github" / "README.md"
    if not readme.is_file():
        return ["I. .github/README.md (эталон пиннинга) не найден (запись 4.5)"]
    etalon: dict = {}
    for stroka in readme.read_text(encoding="utf-8").splitlines():
        m = re.match(
            r"\|\s*`([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)`\s*\|.*?`([0-9a-f]{40})`",
            stroka)
        if m:
            etalon[m.group(1)] = m.group(2)
    if not etalon:
        return ["I. эталонная таблица пиннинга в .github/README.md пуста — "
                "ожидается | `owner/repo` | версия | `<sha40>` | (запись 4.5)"]
    import yaml as _yaml  # noqa: PLC0415 — только этому шагу нужен
    problemy: list[str] = []
    ispolzovanie: dict = {}
    fajly = sorted(PUT_VORKFLOU.glob("*.yml")) + sorted(
        (KOREN / ".github" / "actions").glob("**/*.yml"))
    for put in fajly:
        try:
            derevo = _yaml.safe_load(put.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001 — любой сбой парсинга = расхождение
            problemy.append(f"I. {put.name}: YAML не парсится: {e}")
            continue
        for uses in _sobrat_uses(derevo):
            if uses.startswith(("./", "docker://")):
                continue  # локальные composite-экшены и docker-образы — вне эталона
            imya, _, pin = uses.partition("@")
            if imya not in etalon:
                problemy.append(f"I. {put.name}: {uses} — действие вне эталонной "
                                "таблицы .github/README.md (запись 4.5)")
                continue
            ispolzovanie[imya] = ispolzovanie.get(imya, 0) + 1
            pin = pin.strip().lower()
            if len(pin) != 40 or not all(c in "0123456789abcdef" for c in pin):
                problemy.append(f"I. {put.name}: {imya} пиннингуется не SHA-40 "
                                f"(«{pin}») — класс П7 supply chain (запись 4.5)")
            elif pin != etalon[imya]:
                problemy.append(f"I. {put.name}: SHA {imya} расходится с эталоном "
                                ".github/README.md — воркфлоу и таблицу поднимают "
                                "одной волной (R12, запись 4.5)")
    for imya in etalon:
        if ispolzovanie.get(imya, 0) == 0:
            problemy.append(f"I. эталон .github/README.md: {imya} не используется "
                            "ни в одном YAML .github/ — строка таблицы устарела (R12)")
    return problemy


def main() -> int:
    import argparse  # noqa: PLC0415 — только CLI нужен
    import json as _json  # noqa: PLC0415 — только CLI-режиму --json нужен
    ap = argparse.ArgumentParser(
        description="Аудит консистентности: алгоритм ↔ konstanty ↔ воркфлоу "
                    "(exit 1 при расхождении)")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемый отчёт JSON в stdout (ключи "
                         "snake_case — конвенция У2), без текстовой сводки "
                         "(запись 3.8 «нерешенные проблемы», 2026-12-31)")
    args = ap.parse_args()

    if not args.json:
        print("=== АУДИТ КОНСИСТЕНТНОСТИ: алгоритм ↔ konstanty ↔ воркфлоу ===")
    problemy: list[str] = []
    for shag in (_shag_a, _shag_b, _shag_c, _shag_d, _shag_e, _shag_f,
                 _shag_g, _shag_h, _shag_i):
        problemy.extend(shag())

    if args.json:
        # факт скана — всегда в выводе (запись 4.3, 2026-12-29);
        # ключи факта — латиницей snake_case (конвенция У2)
        fakty = None
        if _FAKT_NAVIGATSII:
            fakty = {"cards": _FAKT_NAVIGATSII["карточек"],
                     "zones": _FAKT_NAVIGATSII["зон"],
                     "workflows": _FAKT_NAVIGATSII["воркфлоу"]}
        print(_json.dumps(
            {"facts": fakty, "problems_total": len(problemy),
             "problems": problemy},
            ensure_ascii=False, indent=1))
        return 1 if problemy else 0

    # факт скана — всегда в выводе (запись 4.3 «нерешенные проблемы.md»,
    # 2026-12-29: ручная сверка чисел AGENTS.md без красного прогона;
    # допуск 5 % по карточкам — намерение, документировано в _shag_f)
    if _FAKT_NAVIGATSII:
        ch = _FAKT_NAVIGATSII
        print(f"ФАКТ СКАНА: карточек {ch['карточек']} (допуск AGENTS.md "
              f"±5 %), зон данных {ch['зон']}, воркфлоу {ch['воркфлоу']}")
    if problemy:
        print(f"=== РАСХОЖДЕНИЯ: {len(problemy)} ===")
        for p in problemy:
            print(f"  ! {p}")
        return 1
    print("=== РАСХОЖДЕНИЙ НЕТ (стадии, воркфлоу, ссылки, триггеры, "
          "числа навигации, пиннинги согласованы) ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-31 (запись 3.8 «проблемы/нерешенные проблемы.md»; раунд 73, issue №3375): CLI --json — машиночитаемый отчёт (facts/problems; snake_case — конвенция У2); текстовый вывод по умолчанию и коды возврата (0/1) не менялись.
