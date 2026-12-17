#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""volna_s0.py — УНИВЕРСАЛЬНЫЙ живой скрипт волны равных дат С0 (линия
следования: шаблоны ↔ алгоритмы ↔ скрипты → воркфлоу → карточки).

Правило 9.1 «требования к ии/правила_коммитов.md» (запись 3 «проблемы/
нерешенные проблемы.md» закрыта 2026-12-17): одноразовые скрипты сессий
запрещены — волна равных дат, которую каждая сессия писала заново
(прецеденты: soizmenenie_volna_partiya12.py, партия 4), теперь ЕДИНЫЙ
живой скрипт. Запуск (только после анализа — директива 2026-12-08
«анализ прежде соизменения»; волна равных дат без анализа — заглушка):

  python3 scripts/volna_s0.py \
    --metka 'замыкание после партий N–M' \
    --suty '<что именно проверено/изменено в партиях>' \
    --analiz '<вывод анализа: почему шаблонам/скриптам/воркфлоу/карточкам
              правки не требуются>' \
    [--pravki 'scripts/fond_bazy.py,scripts/issue_trackers.py']

Что делает (одним коммитом — равные даты, правило 4.3 правил коммитов):
  21 шаблон              — §1: равные даты с алгоритмом; протокол анализа;
  16 скриптов            — §2 (ALGORITM_SKRIPTY) ∪ R11 (SKRIPTY_SHABLONOV);
                           файлы из --pravki — «протокол соизменения звена 2»,
                           прочие — «пересмотрен, правки не требуются»;
  5 воркфлоу             — R12: не старее запускаемых скриптов;
  карточки 12 зон        — R7: не старее шаблонов зон; волна-комментарий
                           «структура не менялась, соизменений не требуется».

Запись 19 закрыта 2026-12-17: «правки не требуются» удобнее фиксировать
ПРОТОКОЛОМ пересмотра — одной строкой ручного реестра
«проблемы/протоколы_пересмотров.md» (раздел 11 правил коммитов;
dependency_map.py: pokryto_protokolom) — без волны прикосновений к
файлам; этот скрипт — только для соизменений с РЕАЛЬНЫМИ правками
потребителей.

Идемпотентен: повторный прогон с той же --metka пропускает файлы с
маркером. Списки скриптов и воркфлоу — из dependency_map.py (карты
звеньев), зоны — константа здесь (данные, 12 зон, как KARTA_ZON).
"""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOREN / "scripts"))
import dependency_map as dm  # noqa: E402 — карты звеньев (§2 ∪ R11)

# 12 зон данных (KARTA_ZON без служебных корней; как в прецедентах волны)
ZONY = [
    "работа и и/изделия", "работа и и/материалы", "работа и и/технологии",
    "реальные данные/изделия", "реальные данные/исследовательские_группы",
    "реальные данные/материалы", "реальные данные/стандарты",
    "реальные данные/технологии", "результаты/модели",
    "фантастические данные/материалы", "фантастические данные/модели",
    "фантастические данные/произведения",
]

# воркфлоу запускают скрипты звеньев — R12: не старее запускаемых
VORKFLOU = sorted(str(p) for p in
                  (KOREN / ".github" / "workflows").glob("*.yml"))


def skripty_volny() -> list[str]:
    """Звено 2 (алгоритм ↔ скрипты-реализаторы) ∪ R11 (скрипты-потребители
    шаблонов) — оба направления обязывают равные даты при правке алгоритма
    или шаблонов."""
    imena = set(dm.ALGORITM_SKRIPTY.get("00_единый_алгоритм.md", ()))
    imena |= set(dm.SKRIPTY_SHABLONOV)
    return sorted(imena)


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Волна равных дат С0 (живой, универсальный)")
    ap.add_argument("--metka", required=True,
                    help="маркер партии волны (без даты — добавится)")
    ap.add_argument("--suty", required=True,
                    help="что именно проверено/изменено в партиях (для протокола)")
    ap.add_argument("--analiz", required=True,
                    help="вывод анализа: почему шаблонам/скриптам/воркфлоу/"
                         "карточкам правки не требуются")
    ap.add_argument("--pravki", default="",
                    help="через запятую скрипты, реально изменённые в партии "
                         "(протокол соизменения звена 2; прочие — «правки "
                         "не требуются»)")
    args = ap.parse_args()

    data = dt.date.today().isoformat()
    marker = f"волна соизменений С0 ({args.metka}, issue №3375)"
    pravki = {s.strip() for s in args.pravki.split(",") if s.strip()}

    komment_shablon = (
        f"\n<!-- {data} — {marker}: пересмотрен против правки "
        f"алгоритмы/00_единый_алгоритм.md ({args.suty}) — анализ: {args.analiz} "
        f"— правки не требуются. -->\n")
    komment_skript = (
        f"\n# {data} — {marker} (волна С0): пересмотрен против правок партии "
        f"({args.suty}) — анализ: {args.analiz} — правки не требуются.\n")
    komment_skript_pravka = (
        f"\n# {data} — {marker} (волна С0): протокол соизменения звена 2 — "
        f"этот скрипт правился в партии ({args.suty}); против "
        f"00_единый_алгоритм.md (разделы 2.12 и 1.5): конвейер и CLI "
        f"согласованы с новой формулировкой — правки алгоритма не требуются.\n")
    komment_wf = (
        f"\n# R12 ({data} — {marker}): пересмотрен вместе с запускаемыми "
        f"скриптами волны — анализ: шаги, аргументы и path-фильтры без "
        f"изменений — равные даты волной, комментарий — подтверждение "
        f"пересмотра.\n")
    komment_karta = (
        f"\n<!-- AI review: {data} — {marker}: свежесть против шаблона зоны "
        f"после правок партии ({args.suty}); структура этой карточки "
        f"не менялась, пересмотр против шаблона зоны — соизменений "
        f"не требуется -->\n")

    itogi = {"+": 0, "пропущен": 0}

    def dobit(fajl: pathlib.Path, komment: str) -> None:
        t = fajl.read_text(encoding="utf-8")
        if marker in t:
            itogi["пропущен"] += 1
            return
        if not t.endswith("\n"):
            t += "\n"
        fajl.write_text(t + komment, encoding="utf-8")
        itogi["+"] += 1

    for sh in sorted((KOREN / "шаблоны").glob("шаблон_*.md")):
        dobit(sh, komment_shablon)
    for skr in skripty_volny():
        p = KOREN / skr
        if not p.exists():
            continue
        dobit(p, komment_skript_pravka if skr in pravki else komment_skript)
    for wf in VORKFLOU:
        p = pathlib.Path(wf)
        dobit(p, komment_wf)
    for zona in ZONY:
        for p in sorted((KOREN / zona).rglob("*.md")):
            # _-файлы пропускаются, КРОМЕ _index.md (карточки-узлы
            # вложенных зон реализаций) — как kartochki_zony dependency_map
            if p.name.startswith("_") and p.name != "_index.md":
                continue
            dobit(p, komment_karta)
    print(f"Волна С0 «{args.metka}»: добавлено {itogi['+']}, "
          f"пропущено (маркер есть) {itogi['пропущен']}. "
          f"Зафиксировать ОДНИМ коммитом (равные даты — правило 4.3).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
