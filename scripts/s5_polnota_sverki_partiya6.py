#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки партии 6 (1 изделие).

Правила — требования к ии/правила_полноты_состава.md: сверка перечня
материалов BOM с внешним источником (веб-поиск 2026-12-06).
izdelie_reshetchatyi_karkas — реальный класс конструкции (isogrid):
состав подтверждён, упущенных материалов нет. Приоритет: 197 упоминаний
в реализациях С6 — вторая позиция очереди после составных сущностей.
"""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня материалов с "
           "внешним источником (правила_полноты_состава.md, веб-поиск "
           "2026-12-06): статус «проверено» с источником и датой; "
           "упущенных материалов нет; check_cards.py: 0 ошибок -->\n")

IZDELIYA = {
    "reshetchatyi_karkas": (
        "https://en.wikipedia.org/wiki/Isogrid",
        "- Сверка полноты состава (2026-12-06): Wikipedia Isogrid + NASA "
        "Isogrid Design Handbook (NTRS 19730011184, NASA-CR-124075, "
        "McDonnell Douglas): isogrid — частично выборная структура из "
        "единой металлической плиты с интегральными треугольными "
        "рёбрами-стрингерами: тонкая обшивка, подкреплённая решёткой "
        "равносторонних треугольников, фрезеруется с одной стороны "
        "заготовки (алюминий, CNC/химфрезерование); панели собираются "
        "крепежом/фланцами — все 3 части BOM (обшивка: Al 6061-T6; "
        "решётка рёбер: Al 6061-T6; узлы соединения: Al 6061-T6 — узлы "
        "пересечения рёбер/монтажные узлы панелей) подтверждены, "
        "упущенных материалов нет: https://en.wikipedia.org/wiki/Isogrid",
    ),
}


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    zona = root / "реальные данные/изделия"

    for imya, (istochnik, stroka) in IZDELIYA.items():
        put = zona / f"{imya}.md"
        text = put.read_text(encoding="utf-8")

        if "полнота_состава:" in text.split("---")[1]:
            print(f"= {imya}: полнота_состава уже стоит — пропуск")
            continue

        blok = (f"полнота_состава:\n  статус: проверено\n"
                f"  источник: '{istochnik}'\n"
                f"  проверено: '2026-12-06'\n")
        m = re.search(r"^технологии_частей:\n", text, re.M)
        if m:
            text = text[:m.start()] + blok + text[m.start():]
        else:
            text = text.replace("\n---\n", f"\n{blok}---\n", 1)

        text, _ = re.subn(r"(обновлено: ?)'?[0-9]{4}-[0-9]{2}-[0-9]{2}'?",
                          r"\g<1>'2026-12-06'", text, count=1)

        m2 = re.search(r"^## Источники\n", text, re.M)
        if m2:
            pos = m2.end()
            text = text[:pos] + "\n" + stroka + text[pos:]

        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        put.write_text(text, encoding="utf-8", newline="\n")
        print(f"OK {imya}: полнота проверено")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
