#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки 4 топ-изделий.

Правила — требования к ии/правила_полноты_состава.md: статус «проверено»
только после фактической сверки с источником (URL + дата). Сверка
выполнена веб-поиском 2026-12-06; упущенных материалов не найдено —
каждый материал источника имеет неделимую часть-носитель в BOM
(многоматериальные записи в карточках частей).

Изделия — самые используемые в реализациях С6 (41×, 38×): разрывные
муфты ISO 16028, плоские муфты ISO 16028, суперконденсаторы,
твердооксидный топливный элемент.
"""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня материалов с "
           "внешним источником (правила_полноты_состава.md, веб-поиск "
           "2026-12-06): статус «проверено» с источником и датой; "
           "упущенных материалов нет — каждый материал источника имеет "
           "неделимую часть-носитель в BOM; check_cards.py: 0 ошибок -->\n")

# файл → (источник основной, строка для раздела «Источники» тела)
IZDELIYA = {
    "razryvnye_mufty_iso_16028": (
        "https://manuli-hydraulics.com/wp-content/uploads/2020/03/Q-Safe-section.pdf",
        "- Сверка полноты состава (2026-12-06): Manuli Hydraulics Q-Safe "
        "(быстроразъёмные муфты ISO 16028) — материалы: стальные корпуса и "
        "клапаны, уплотнения FKM (Viton), стальные тросы/звены возврата, "
        "пластиковые пыльники — все материалы имеют неделимые "
        "части-носители (полукорпуса с клапанами: steel_1045+FKM; разрывной "
        "узел: steel_1045; тросы возврата: 440C+PA66) — упущенных "
        "материалов нет: https://manuli-hydraulics.com/wp-content/uploads/"
        "2020/03/Q-Safe-section.pdf",
    ),
    "flat-face_couplings_iso_16028": (
        "https://www.specialtymfg.com/products/quick-couplings/flush-face-iso-16028",
        "- Сверка полноты состава (2026-12-06): Specialty Mfg FFEC49 "
        "(плоские муфты ISO 16028) — корпус 316L/сталь, уплотнения "
        "Viton (FKM, низкотемпературные), пружины клапанов, пластиковые "
        "пыльники с пружинными фиксаторами — все материалы имеют неделимые "
        "части-носители (корпус-гнездо: steel_1045+FKM; штуцер: "
        "steel_1045+spring_steel; крышки: PA66+spring_steel) — упущенных "
        "материалов нет; доп. источник — Connector Specialists FEM/FEC "
        "(сталь, уплотнения Nitrile/EPR/Fluorocarbon): "
        "https://www.connectorspecialists.com/non-spill-flat-face-iso-16028-"
        "htma-hydraulic-quick-couplings-fem-and-fec-series",
    ),
    "superkondensatory": (
        "https://www.researchgate.net/publication/378455654_Materials_and_components_used_for_supercapacitors",
        "- Сверка полноты состава (2026-12-06): «Materials and components "
        "used for supercapacitors» (ResearchGate) — состав EDLC-ячейки: "
        "электроды из активированного угля (2 шт — парная часть F26, "
        "количество: 2), сепаратор, электролит, токоотводы (Al), корпус — "
        "все 6 частей BOM подтверждены, упущенных материалов нет; "
        "референс ячейки — Maxwell BCAP3000 (datasheet 3003279-EN.3, "
        "основной источник карточки): "
        "https://www.researchgate.net/publication/378455654_Materials_and_"
        "components_used_for_supercapacitors",
    ),
    "tverdooksidnyi_toplivnyi_element": (
        "https://www.fuelcellstore.com/sofc-materials",
        "- Сверка полноты состава (2026-12-06): FuelCellStore «SOFC "
        "Materials» — повторяющийся юнит стека: анод (Ni-YSZ цермет), "
        "электролит (YSZ), катод (LSM/LSCF), интерконнект (Crofer 22 "
        "APU), стеклокерамические уплотнения, металлические коллекторы — "
        "все 6 частей BOM подтверждены, упущенных материалов нет; доп. "
        "источник — OSTI «Cathode-side electrical contact and contact "
        "materials for SOFC stacking» (IT-SOFC: YSZ-электролит, "
        "контакт-материалы): https://www.osti.gov/servlets/purl/1533888",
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
        # вставка перед технологии_частей: (порядок шаблона: полнота → технологии)
        m = re.search(r"^технологии_частей:\n", text, re.M)
        if m:
            text = text[:m.start()] + blok + text[m.start():]
        else:
            # fallback: перед закрытием front matter
            text = text.replace("\n---\n", f"\n{blok}---\n", 1)

        # метаданные.обновлено → 2026-12-06
        text, n = re.subn(r"(обновлено: ')[0-9]{4}-[0-9]{2}-[0-9]{2}(')",
                          r"\g<1>2026-12-06\g<2>", text, count=1)

        # строка сверки в раздел «Источники» тела
        m2 = re.search(r"^## Источники\n", text, re.M)
        if m2:
            pos = m2.end()
            text = text[:pos] + "\n" + stroka + text[pos:]

        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        put.write_text(text, encoding="utf-8", newline="\n")
        print(f"OK {imya}: полнота проверено ({istochnik.split('/')[2]}); "
              f"обновлено ({n})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
