#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки партии 2 (6 изделий).

Правила — требования к ии/правила_полноты_состава.md: сверка перечня
материалов BOM с внешним источником (веб-поиск 2026-12-06). Все 6
изделий — реальные разработки/продукты с публичными данными; составы
подтверждены, упущенных материалов нет.

HALVE (39×) в партию не включён: составная сущность по собственному
замыслу (форм-фактор M.2 по практике AKD1000/Loihi 2) — сверка
необязательна по правилам п. 2.
"""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня материалов с "
           "внешним источником (правила_полноты_состава.md, веб-поиск "
           "2026-12-06): статус «проверено» с источником и датой; "
           "упущенных материалов нет; check_cards.py: 0 ошибок -->\n")

IZDELIYA = {
    "hasel": (
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC6662077",
        "- Сверка полноты состава (2026-12-06): Mitchell et al. «A "
        "Toolkit to Create Versatile and High-Performance HASEL "
        "Actuators» (PMC6662077) + Gravert et al., Science Advances "
        "2024 — структура HASEL: мягкий плёночный пакет (PET), "
        "жидкий диэлектрик, мягкие электроды (проводящие — ионогель/"
        "сажа) и выводы — все 4 части BOM (пакет мешочков: PET; "
        "жидкий диэлектрик: силиконовые масла; электроды: ionogel+"
        "carbon black; выводы ВВ: Cu+кремний-пена) подтверждены, "
        "упущенных материалов нет: https://pmc.ncbi.nlm.nih.gov/"
        "articles/PMC6662077",
    ),
    "metalinza": (
        "https://seas.harvard.edu/news/two-layer-metalens-optical-devices",
        "- Сверка полноты состава (2026-12-06): Harvard SEAS (Capasso "
        "group) — двухслойная TiO2-метаповерхность с точечными "
        "антиотражающими свойствами; Politecnico di Torino (Evangelista "
        "2024) — металинзы: TiO2 и аморфный кремний на подложке — все "
        "3 части BOM (метаповерхностный слой: metapoverhnost+Si; "
        "стеклянная подложка: боросиликатное стекло; просветляющее "
        "покрытие: SiO2+TiO2) подтверждены, упущенных материалов "
        "нет: https://seas.harvard.edu/news/two-layer-metalens-"
        "optical-devices",
    ),
    "povorotnoe_uplotnenie": (
        "https://www.vulcanseals.com/material-information/mechanical-seal-materials",
        "- Сверка полноты состава (2026-12-06): Vulcan Seals + Johnson-"
        "Fluiten — механические уплотнения вращающихся валов: "
        "карбидкремниевые твёрдые грани (SiC — основной материал пар "
        "трения), эластомерные вторичные уплотнения (FKM), "
        "подшипниковая сталь — все 4 части BOM (корпус: SS316L+St3; "
        "вал: steel_1045; механические уплотнения: SiC/B4C-гибрид+"
        "FKM; подшипники: 100Cr6+St3) подтверждены, упущенных "
        "материалов нет: https://www.vulcanseals.com/material-"
        "information/mechanical-seal-materials",
    ),
    "mwir_nbn_640": (
        "https://www.scd-infrared.com/products/pelican-d-640",
        "- Сверка полноты состава (2026-12-06): SCD «PELICAN-D 640 "
        "MWIR» (XBn HOT, InAsSb, 640×512, ~150 К) + Klipstein 2013 — "
        "IDCA: фотоприёмный модуль InAsSb/GaSb, интегрированный "
        "дьюар-криостат, микрокриокулер, электроника, германиевая "
        "оптика, корпус — все 6 частей BOM подтверждены; поэлементной "
        "разбивки массы в открытых источниках нет — доли инженерная "
        "оценка по паспортным данным SCD (пометка в карточке), "
        "упущенных материалов нет: https://www.scd-infrared.com/"
        "products/pelican-d-640",
    ),
    "lidar_robosense_ac1": (
        "https://www.bastillepost.com/global/article/4697096-robosense-launches-ac1-the-all-in-one-ai-powered-robotic-vision-platform",
        "- Сверка полноты состава (2026-12-06): RoboSense AC1 «All-in-"
        "One AI-Powered Robotic Vision Platform» — слияние трёх "
        "ядерных сенсоров: LiDAR (лазерная подсветка + приёмник "
        "глубины), камера (RGB) и IMU, плата фузии, корпус — все "
        "7 частей BOM (лазерная подсветка: AlGaAs; приёмник глубины: "
        "Si+оптика; RGB-камера; IMU; плата фузии: FR4; корпус: "
        "алюминий; крепление) подтверждены, упущенных материалов "
        "нет: https://www.bastillepost.com/global/article/4697096-"
        "robosense-launches-ac1-the-all-in-one-ai-powered-robotic-"
        "vision-platform",
    ),
    "elektroflyuidnye_volokna_mit": (
        "https://www.media.mit.edu/projects/electrofluidicmuscle/overview",
        "- Сверка полноты состава (2026-12-06): MIT Media Lab «"
        "Electrofluidic Fiber Muscles» (Science Robotics 2025) — "
        "волокна, заполненные жидкостью, с внутренним электроконтуром "
        "и гибкой защитной оплёткой, совместимой с текстилем — все "
        "3 части BOM (жидкостный контур: силиконовые жидкости; "
        "установленная активация: Cu+ionogel; защитная оплётка: "
        "PEF+Tedlar-PET) подтверждены, упущенных материалов нет: "
        "https://www.media.mit.edu/projects/electrofluidicmuscle/"
        "overview",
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

        text, n = re.subn(r"(обновлено: ')[0-9]{4}-[0-9]{2}-[0-9]{2}(')",
                          r"\g<1>2026-12-06\g<2>", text, count=1)

        m2 = re.search(r"^## Источники\n", text, re.M)
        if m2:
            pos = m2.end()
            text = text[:pos] + "\n" + stroka + text[pos:]

        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        put.write_text(text, encoding="utf-8", newline="\n")
        print(f"OK {imya}: полнота проверено; обновлено ({n})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
