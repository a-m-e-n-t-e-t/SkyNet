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
     (раздел 6.4 алгоритма, п. 4).
  C. Ссылочная дисциплина (конвенция раздела 0 алгоритма): в разделах 0–9
     «§N»/«§N.M» — только внешний документ требований; внутренние ссылки —
     «раздел N.N». Внутреннее «§N» (N ≤ 10, вне whitelist §0.2/§9/§10.2) —
     ошибка. Ссылки вида «Трекер N §M» (разделы единого трекера) —
     легитимное отдельное пространство, не ошибка.
  D. Шапка алгоритма (до «## 1.») не упоминает «Трекер N» как контролёра —
     контролёр: единый трекер (директива 2026-12-08).
  E. Триггеры воркфлоу: фильтры веток push/pull_request — только списочные
     формы: блочная («branches:» на своей строке) или инлайн
     («branches: [main]»); строковый скаляр без скобок — МЁРТВЫЙ
     триггер (ловушка «строка без скобки», требования к ии/README;
     проверка дешёвая и закрывает класс: промах в редакторе — и пуш
     перестаёт запускать воркфлоу молча).

Запуск: python3 scripts/audit_konsistentsii.py  (exit 1 при расхождении).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
PUT_ALGORITM = KOREN / "алгоритмы" / "00_единый_алгоритм.md"
PUT_VORKFLOU = KOREN / ".github" / "workflows"

sys.path.insert(0, str(KOREN / "scripts"))
import konstanty as k  # noqa: E402 — EDINYI_TSIKL, источник стадий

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
    """B. Число воркфлоу ↔ раздел 6.4."""
    text = PUT_ALGORITM.read_text(encoding="utf-8")
    m = re.search(r"Воркфлоу\**\s*—\s*(\d+)\s*штук", text)
    problemy = []
    fakt = len(list(PUT_VORKFLOU.glob("*.yml")))
    if not m:
        problemy.append(
            "B. В разделе 6.4 не найдено «Воркфлоу — N штук» "
            "(формулировка изменена? обновить аудит)")
    else:
        v_doc = int(m.group(1))
        if v_doc != fakt:
            problemy.append(
                f"B. Раздел 6.4 заявляет {v_doc} воркфлоу, в "
                f".github/workflows/ — {fakt}; добавить/убрать воркфлоу "
                "без соизменения §6.4 нельзя (правило R12)")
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
        # (перенос «(Трекер 0\n§4–§6: …»)
        kontekst = (stroki[i - 2] if i >= 2 else "") + " " + line
        if re.search(r"[Тт]рекер", kontekst):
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


def main() -> int:
    print("=== АУДИТ КОНСИСТЕНТНОСТИ: алгоритм ↔ konstanty ↔ воркфлоу ===")
    problemy: list[str] = []
    for shag in (_shag_a, _shag_b, _shag_c, _shag_d, _shag_e):
        problemy.extend(shag())
    if problemy:
        print(f"=== РАСХОЖДЕНИЯ: {len(problemy)} ===")
        for p in problemy:
            print(f"  ! {p}")
        return 1
    print("=== РАСХОЖДЕНИЙ НЕТ (стадии, воркфлоу, ссылки, триггеры "
          "согласованы) ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
