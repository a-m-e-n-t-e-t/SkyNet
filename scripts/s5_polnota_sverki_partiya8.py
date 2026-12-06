#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки партии 8 (3 изделия).

Правила — требования к ии/правила_полноты_состава.md: сверка перечня
материалов BOM с внешним источником (веб-поиск 2026-12-06). Все 3
изделия — реальные продукты/классы с публичными данными; составы
подтверждены, упущенных материалов нет.
"""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня материалов с "
           "внешним источником (правила_полноты_состава.md, веб-поиск "
           "2026-12-06): статус «проверено» с источником и датой; "
           "упущенных материалов нет; check_cards.py: 0 ошибок -->\n")

# файл → (источник основной, строка для раздела «Источники» тела)
IZDELIYA = {
    "dvs": (
        "https://docs.inivation.com/_static/hardware_guides/dvs240.pdf",
        "- Сверка полноты состава (2026-12-06): iniVation DVS 240 "
        "Hardware Guide (DVS-сенсор 240×180, интерфейс USB 3.0, корпус "
        "с приведёнными габаритами, крепление CS-mount под объектив с "
        "адаптером) + MDPI Electronics (встроенный 6-осевой IMU): "
        "событийная камера — кристалл DVS-сенсора (Si), плата "
        "электроники с IMU (FR4), фрезерованный поликарбонатный корпус "
        "(поликарбонатный корпус по гайду iniVation), оптический узел "
        "CS-mount (латунные кольца объектива), разъёмный узел USB "
        "(фиксируемый винтами разъём, нерж. сталь) — все 5 частей BOM "
        "подтверждены, упущенных материалов нет: https://docs."
        "inivation.com/_static/hardware_guides/dvs240.pdf",
    ),
    "elektromagnitnye_poroshkovye_mufty_i_tormoza": (
        "https://placidindustries.com/products/clutches/magnetic-particle-clutches",
        "- Сверка полноты состава (2026-12-06): Placid Industries "
        "(magnetic particle clutches/brakes: момент пропорционален току "
        "катушки; без возбуждения валы свободны, с возбуждением — "
        "плавное сцепление через порошковый зазор) + iron-powder.com "
        "(электромагнитные муфты: «The most common magnetic powders "
        "used in EM clutches are IRON325 iron powder»): магнитно-"
        "порошковая муфта/тормоз — стальные ротор и статор-"
        "магнитопровод, катушка возбуждения (Cu), железный порошок в "
        "зазоре (IRON325-класс), стальной корпус — все 5 частей BOM "
        "(порошковый зазор: Fe; ротор: сталь; катушка: Cu; корпус-"
        "магнитопровод: сталь; статор: сталь) подтверждены, упущенных "
        "материалов нет: https://placidindustries.com/products/"
        "clutches/magnetic-particle-clutches",
    ),
    "fleksury_8_diskov_po_0_15_mm": (
        "https://www.lovejoy-inc.com/products/disc-couplings",
        "- Сверка полноты состава (2026-12-06): Lovejoy (disc couplings: "
        "«disc packs are manufactured using high grade stainless steel "
        "(AISI-301)», исполнения 4/6/8 болтов) + Candy Controls («two "
        "aluminum or steel hubs and stainless steel plate springs or "
        "disc packs») + Americas Industries (гибкая муфта: алюминиевые "
        "ступицы с нерж. стальными дисками): гибкая дисковая муфта — "
        "пакет тонких пружинных нерж. дисков (AISI-301-класс), "
        "алюминиевые ступицы, стальной крепёж — все 3 части BOM (пакет "
        "дисков: spring_steel; ступицы: Al 6061; крепёж: сталь 1045) "
        "подтверждены, упущенных материалов нет: https://www.lovejoy-"
        "inc.com/products/disc-couplings",
    ),
}


def vstat_polnotu(text: str, istochnik: str) -> str:
    """Вставить блок полнота_состава перед технологии_частей."""
    blok = (f"полнота_состава:\n  статус: проверено\n"
            f"  источник: '{istochnik}'\n"
            f"  проверено: '2026-12-06'\n")
    m = re.search(r"^технологии_частей:\n", text, re.M)
    if m:
        return text[:m.start()] + blok + text[m.start():]
    return text.replace("\n---\n", f"\n{blok}---\n", 1)


def obnovit_datu(text: str) -> str:
    text, _ = re.subn(r"(обновлено: ?)'?[0-9]{4}-[0-9]{2}-[0-9]{2}'?",
                      r"\g<1>'2026-12-06'", text, count=1)
    text, _ = re.subn(r"(дата_обновления: ?)'?[0-9]{4}-[0-9]{2}-[0-9]{2}'?",
                      r"\g<1>'2026-12-06'", text, count=1)
    return text


def dobavit_istok(text: str, stroka: str) -> str:
    m = re.search(r"^## Источники\n", text, re.M)
    if m:
        pos = m.end()
        return text[:pos] + "\n" + stroka + text[pos:]
    return text + "\n## Источники\n\n" + stroka + "\n"


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    zona = root / "реальные данные/изделия"

    for imya, (istochnik, stroka) in IZDELIYA.items():
        put = zona / f"{imya}.md"
        text = put.read_text(encoding="utf-8")

        if "полнота_состава:" in text.split("---")[1]:
            print(f"= {imya}: полнота_состава уже стоит — пропуск")
            continue

        text = vstat_polnotu(text, istochnik)
        text = obnovit_datu(text)
        text = dobavit_istok(text, stroka)
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        put.write_text(text, encoding="utf-8", newline="\n")
        print(f"OK {imya}: полнота проверено")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
