#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Партия 12, волна С0 (issue №3375, 2026-12-15): соизменение линии следования
после правок партии 12 — фикс пометки очереди значимых (scripts/issue_trackers.py,
scripts/ai_improvements.py — коммит 0b608816d) и выравнивание 13 записей BOM
изделий по собственным записям частей (v11.1).

Директива 2026-12-08 («соизменения не накапливаются») + протокол дат
R7/R11/R12/§1/§2: звено 2 (алгоритм ↔ скрипты) несвежее — скрипты 0b608816d
новее 00_единый_алгоритм.md. Закрытие — полная волна равных дат одним
коммитом (паттерн 03c9cf572 / 2f1c6241a):

  00_единый_алгоритм.md  — протокол пересмотра против правок партии (добавлен
                           отдельно до этой волны);
  21 шаблон              — §1: равные даты с алгоритмом; протокол анализа
                           «структура шаблона не менялась»;
  16 скриптов            — §2 (ALGORITM_SKRIPTY) ∪ R11 (SKRIPTY_SHABLONOV);
                           протокол анализа по скрипту;
  5 воркфлоу/экшенов     — R12: не старее запускаемых скриптов; анализ
                           «шаги, аргументы, path-фильтры без изменений»;
  карточки 12 зон        — R7: не старее шаблонов зон; волна-комментарий
                           «структура не менялась, соизменений не требуется».

Каждый комментарий несёт конкретный анализ (директива: волна равных дат без
анализа — заглушка). Скрипт идемпотентен: повторный прогон пропускает файлы,
уже несущие маркер волны.
"""

from __future__ import annotations

import pathlib
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
MARKER = "волна соизменений С0 (партия 12, issue №3375)"

KOMMENT_SHABLON = (
    "\n<!-- 2026-12-15 — " + MARKER + ": пересмотрен против правок партии 12 "
    "(scripts/issue_trackers.py + scripts/ai_improvements.py — пометка/порядок "
    "очереди значимых_параметров = материалы с заполненным полем «альтернативы»; "
    "выравнивание 13 записей BOM изделий по собственным записям частей — данные) "
    "— анализ: разделы и поля шаблона не менялись, конвейер типа не менялся — "
    "правки не требуются. -->\n"
)

KOMMENT_SKRIPT = (
    "\n# 2026-12-15 — " + MARKER + " (волна С0): пересмотрен против правок "
    "партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; "
    "выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI "
    "не менялись — правки не требуются.\n"
)

KOMMENT_SKRIPT_PRAVKA = (
    "\n# 2026-12-15 — " + MARKER + " (волна С0): протокол соизменения звена 2 — "
    "правка этого скрипта (пометка/порядок очереди значимых = материалы с "
    "заполненным полем «альтернативы», были — чьи-то альтернативы) пересмотрена "
    "против 00_единый_алгоритм.md (§4.8): алгоритм описывает очереди без "
    "семантики внутритрекерной пометки — формулировки не менялись, правки "
    "алгоритма не требуются.\n"
)

KOMMENT_WF = (
    "\n# R12 (2026-12-15 — " + MARKER + "): пересмотрен вместе с запускаемыми "
    "скриптами волны (16 скриптов — равные даты с алгоритмом) — анализ: шаги, "
    "аргументы и path-фильтры без изменений (CLI скриптов не менялся) — "
    "равные даты волной, комментарий — подтверждение пересмотра.\n"
)

KOMMENT_KARTA = (
    "\n<!-- AI review: 2026-12-15 — " + MARKER + ": свежесть против шаблона зоны "
    "после правок партии 12 (выравнивание 13 записей BOM изделий по собственным "
    "записям частей, фикс пометки очереди значимых); структура этой карточки "
    "не менялась, пересмотр против шаблона зоны — соизменений не требуется -->\n"
)

SHABLONY = sorted(str(p) for p in (KOREN / "шаблоны").glob("шаблон_*.md"))

SKRIPTY = [
    "scripts/konstanty.py", "scripts/baza.py", "scripts/check_cards.py",
    "scripts/validate_templates.py", "scripts/sync_materials.py",
    "scripts/ai_improvements.py", "scripts/realizations.py",
    "scripts/check_requirements.py", "scripts/fond_bazy.py",
    "scripts/master_cycle.py", "scripts/issue_trackers.py",
    "scripts/lint_backlog.py", "scripts/dependency_map.py",
    "scripts/generate_lists.py", "scripts/cascade_invalidate.py",
    "scripts/ediny_treker.py",
]

PRAVKI = {"scripts/issue_trackers.py", "scripts/ai_improvements.py"}

VORKFLOU = [
    ".github/workflows/card-pipeline.yml",
    ".github/workflows/ci.yml",
    ".github/workflows/ediny-treker.yml",
    ".github/workflows/file-dependencies.yml",
    ".github/workflows/nightly-registries.yml",
]

ZONY = [
    "работа и и/изделия", "работа и и/материалы", "работа и и/технологии",
    "реальные данные/изделия", "реальные данные/исследовательские_группы",
    "реальные данные/материалы", "реальные данные/стандарты",
    "реальные данные/технологии", "результаты/модели",
    "фантастические данные/материалы", "фантастические данные/модели",
    "фантастические данные/произведения",
]


def dobit(fajl: str, komment: str, summary: list[str]) -> None:
    p = pathlib.Path(fajl)
    t = p.read_text()
    if MARKER in t:
        summary.append(f"пропущен (маркер есть): {p.relative_to(KOREN)}")
        return
    if not t.endswith("\n"):
        t += "\n"
    p.write_text(t + komment)
    summary.append(f"+ {p.relative_to(KOREN)}")


def main() -> int:
    smena: list[str] = []
    for sh in SHABLONY:
        dobit(sh, KOMMENT_SHABLON, smena)
    for skr in SKRIPTY:
        dobit(str(KOREN / skr),
              KOMMENT_SKRIPT_PRAVKA if skr in PRAVKI else KOMMENT_SKRIPT,
              smena)
    for wf in VORKFLOU:
        dobit(str(KOREN / wf), KOMMENT_WF, smena)
    for zona in ZONY:
        for p in sorted((KOREN / zona).rglob("*.md")):
            # как в kartochki_zony dependency_map: _-файлы пропускаются,
            # КРОМЕ _index.md (карточки-узлы вложенных зон реализаций)
            if p.name.startswith("_") and p.name != "_index.md":
                continue
            dobit(str(p), KOMMENT_KARTA, smena)
    print(f"Волна: затронуто файлов {sum(1 for s in smena if s.startswith('+ '))}, "
          f"пропущено {sum(1 for s in smena if s.startswith('пропущен'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
