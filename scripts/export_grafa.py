# 2026-12-23 (слияние генераторов — запись «файлы в корне папки результаты неполные дубли единого трекера», проблема/нерешенные проблемы.md, issue №3375): текст шапки реестра (reestr_md) и docstring переведены с воркфлоу «Ночной цикл реестров» (джоба graf-zavisimostei) на единый ночной прогон «Единый трекер базы» (ediny_treker.py --vse-reestry, воркфлоу ediny-treker.yml); данные и CLI этого скрипта НЕ менялись (reestr_md(b, d_k) получает уже собранный каскад — кеш @kesh_sobralki).
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-20 (улучшение 3 «проблемы/реестр_улучшений.md» — симметрия рёбер графа АП12, закрыто; issue №3375): соизменение R12 равными датами с cascade_invalidate.py — в сводку маркера добавлен ключ _odnostoronnih_alternativ, в реестр — строка сводки и раздел «Симметрия рёбер: односторонние альтернативы (АП12)» (список пар A → B без обратного — сигнал недобора аналогов); данные собирает каскад (simmetriya) — своя логика не добавлена.
# 2026-12-20 (улучшение 4 «проблемы/реестр_улучшений.md» — экспорт графа зависимостей, закрыто; issue №3375): создан — обёртка над собранным (А2-9 — анализ/2026-12-10_анализ_ии_улучшений.md; П14 — анализ/2026-12-08_анализ_аудита_другого_ии.md: «карта взаимосвязей уже есть — dependency_map.py; граф карточек собирает cascade_invalidate.py — экспорт тривиально добавить позже»): данные графа собирает cascade_invalidate.py (рёбра всех типов: id/stem, материал, md-ссылка, базовая_модель, стандарт, используемые_*, альтернатива) — новый генератор слоя 4 пишет ежедневный реестр «результаты/_граф_зависимостей.md» (машиночитаемый маркер-сводка + полный список рёбер «зависимый → основание» по типам + топ оснований перепроверки — снимок для внешних инструментов графа и для навигации «кто зависит от чего»); воркфлоу «Ночной цикл реестров» — новая джоба graf-zavisimostei последней в цепочке (needs polnyi-cikl — порядок коммитов реестров сохранён; path-фильтр: + export_grafa.py, + cascade_invalidate.py — соизменение R12 равными датами); scripts/README.md — строка классификации (слой 4, генератор); строка №4 реестра улучшений удалена этим же коммитом (летопись — этот комментарий, анализ и git).
"""export_grafa.py — экспорт графа зависимостей карточек в реестр.

Обёртка над собранным (улучшение №4 реестра улучшений, issue №3375):
данные уже собирает cascade_invalidate.py — sobrat_dannye(b) строит
рёбра всех типов (id/stem, материал, md-ссылка, базовая_модель,
стандарт, используемые_*, альтернатива); этот генератор пишет их в
ежедневный реестр «результаты/_граф_зависимостей.md»: машиночитаемый
маркер-сводка + полный список рёбер «зависимый → основание» + топ
оснований перепроверки. Снимок для внешних инструментов графа
(GraphML/Neo4j/анализ — А2-9/П14) и навигации «кто зависит от чего».

Контракт слоя 4 (генератор реестра — как lint_backlog.py):

  - CLI: --out <путь> (по умолчанию результаты/_граф_зависимостей.md),
    --json — машиночитаемая сводка в stdout без файла;
  - идемпотентно: повторный прогон по той же базе даёт тот же файл
    (даты не входят в тело — только в маркер с датой прогона);
  - пересоздаёт воркфлоу «Единый трекер базы» (ediny-treker.yml —
    единый ночной прогон реестров и трекера ediny_treker.py
    --vse-reestry, слияние генераторов 2026-12-23; по пушу карточек
    workflow_run после конвейера; вручную — workflow_dispatch);
  - руками не редактировать — правки затираются следующим прогоном.

Использование:
  python3 scripts/export_grafa.py --out "результаты/_граф_зависимостей.md"
  python3 scripts/export_grafa.py --json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import date

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from baza import Baza                       # noqa: E402 — единый скан базы
from cascade_invalidate import sobrat_dannye  # noqa: E402 — сбор рёбер графа

PUT_OTCHYOTA = "результаты/_граф_зависимостей.md"
MARKER = "graf-zavisimostei:reestr"
# сколько оснований показывать в топе перепроверки (полный список — маркер)
TOP_V_VYVODE = 25


def _svodka(d: dict) -> dict:
    """Машиночитаемая сводка для маркера и --json."""
    s = d["svodka"]
    return {
        "_дата": str(date.today()),
        "_kartochek": s["kartochek"],
        "_s_datami": s["s_datami"],
        "_reber": s["reber_vsego"],
        "_reber_po_tipam": s["reber_po_tipam"],
        "_osnovaniy_s_zavisimymi": s["osnovaniy_s_zavisimymi"],
        "_ustarevshih_par": s["ustarevshih_par"],
        "_odnostoronnih_alternativ": s["odnostoronnih_alternativ"],
        "_top_osnovaniy": s["top_osnovaniy"][:TOP_V_VYVODE],
    }


def reestr_md(b: Baza, d: dict) -> tuple[str, dict]:
    """Полный реестр графа зависимостей (markdown) + сводка маркера."""
    s = d["svodka"]
    sv = _svodka(d)
    ch: list[str] = [
        f"<!-- {MARKER} {json.dumps(sv, ensure_ascii=False)} -->",
        "",
        "# Граф зависимостей карточек — экспорт реестра",
        "",
        "_Сгенерирован `scripts/export_grafa.py` (улучшение №4 реестра "
        "улучшений — А2-9/П14, issue №3375); пересоздаётся воркфлоу "
        "«Единый трекер базы» `ediny-treker.yml` — единый ночной прогон "
        "реестров и трекера `ediny_treker.py --vse-reestry` (слияние "
        "генераторов 2026-12-23; по пушу карточек — workflow_run после "
        "конвейера, по после-исправленному состоянию; ежедневно 23:00 по "
        "Омску — UTC+6; вручную — workflow_dispatch). Данные собирает "
        "`cascade_invalidate.py`: рёбра всех типов, направление "
        "«зависимый → основание» — при изменении основания зависимого "
        "перепроверить (каскадная перепроверка; полные данные аудита — "
        "единый трекер, раздел «Каскадная перепроверка»). Снимок для "
        "внешних инструментов графа (GraphML/Neo4j/анализ) — руками не "
        "редактировать: правки затираются прогоном._",
        "",
        "## Сводка",
        "",
        "| Метрика | Значение |",
        "|---|---:|",
        f"| карточек | {s['kartochek']} |",
        f"| с полем метаданные.обновлено | {s['s_datami']} |",
        f"| рёбер зависимостей | {s['reber_vsego']} |",
        f"| оснований с зависимыми | {s['osnovaniy_s_zavisimymi']} |",
        f"| устаревших пар (основание новее — перепроверить зависимого) "
        f"| {s['ustarevshih_par']} |",
        f"| односторонних альтернатив (АП12 — улучшение 3) "
        f"| {s['odnostoronnih_alternativ']} |",
        "",
        "Рёбра по типам:",
        "",
        "| Тип ребра | Рёбер |",
        "|---|---:|",
    ]
    for tip, n in s["reber_po_tipam"].items():
        ch.append(f"| {tip} | {n} |")
    ch += [
        "",
        "## Топ оснований перепроверки",
        "",
        f"Основания с наибольшим числом устаревших зависимых (первые "
        f"{TOP_V_VYVODE}; полный список — маркер-сводка в начале файла):",
        "",
        "| Основание | Устаревших зависимых |",
        "|---|---:|",
    ]
    for cel, n in sv["_top_osnovaniy"]:
        ch.append(f"| `{cel}` | {n} |")
    ch += [
        "",
        "## Симметрия рёбер: односторонние альтернативы (АП12)",
        "",
        "Единственный семантически симметричный тип ребра — «альтернатива» "
        "(взаимные аналоги — директива полного подбора 2026-12-16); "
        "остальные типы направлены по схеме (зависимый → основание) — "
        "симметрия не требуется. Односторонняя альтернатива A → B без "
        "обратного B → A — сигнал недобора аналогов (полное обоснование "
        "и очередь подбора — карточки, поле «альтернативы»):",
        "",
        "| A (ссылается) | B (цель) |",
        "|---|---|",
    ]
    for src, cel in d.get("simmetriya") or []:
        ch.append(f"| `{src}` | `{cel}` |")
    if not (d.get("simmetriya") or []):
        ch.append("| — | односторонних нет |")
    ch += [
        "",
        "## Рёбра графа (зависимый → основание)",
        "",
        f"Полный список {s['reber_vsego']} рёбер — по типам из сбора "
        "каскада; сортировка: зависимый → основание → тип. Формат строки "
        "таблицы: `зависимый` (файл-источник ссылки) → `основание` "
        "(файл-цель); тип ребра — конвенция сбора (см. докстринг "
        "`cascade_invalidate.py`).",
        "",
        "| Зависимый | Основание | Тип ребра |",
        "|---|---|---|",
    ]
    # рёбра: {rel_основания: [(rel_зависимого, тип)]} → плоский список
    pary: list[tuple[str, str, str]] = []
    for cel, spisok in d["rebra"].items():
        for rel_src, tip in spisok:
            pary.append((rel_src, cel, tip))
    pary.sort()
    for rel_src, cel, tip in pary:
        ch.append(f"| `{rel_src}` | `{cel}` | {tip} |")
    ch.append("")
    return "\n".join(ch), sv


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Экспорт графа зависимостей карточек в реестр "
                    "(улучшение №4 — обёртка над собранным каскадом)")
    ap.add_argument("koren", nargs="?", default=str(
        pathlib.Path(__file__).resolve().parent.parent),
                    help="корень базы знаний (по умолчанию — родитель scripts/)")
    ap.add_argument("--out", metavar="ФАЙЛ",
                    help=f"записать реестр (по умолчанию {PUT_OTCHYOTA})")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемая сводка в stdout (файл не пишется)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve()
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    b = Baza(root)
    print(f"База: {root}; карточек: {len(b.cards)}", file=sys.stderr)
    d = sobrat_dannye(b)

    if args.json:
        print(json.dumps(_svodka(d), ensure_ascii=False, indent=1))
        return 0

    tekst, _sv = reestr_md(b, d)
    put = pathlib.Path(args.out) if args.out else root / PUT_OTCHYOTA
    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(tekst, encoding="utf-8", newline="\n")
    print(f"Реестр графа записан: {put} ({put.stat().st_size // 1024} КБ, "
          f"рёбер: {d['svodka']['reber_vsego']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
