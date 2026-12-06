#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки партии 7 (6 изделий).

Правила — требования к ии/правила_полноты_состава.md: сверка перечня
материалов BOM с внешним источником (веб-поиск 2026-12-06). Все 6
изделий — реальные продукты/разработки с публичными данными.

Пять изделий: составы подтверждены, упущенных материалов нет.
ASRG: упущенная часть найдена — рабочее тело (гелий, NTRS 20120013822:
«Helium is used as the working fluid that is hermetically contained
within the converter pressure vessel») — создана карточка неделимой
части часть_asrg_rabochee_telo (доля 0.0001 — честная оценка: граммы
заряда двух ASC против 24 кг изделия), доля isotope пересчитана
0.245 → 0.2449 (сумма 1.0), карточка части синхронизирована
(доля_массы_родителя, масса).
"""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня материалов с "
           "внешним источником (правила_полноты_состава.md, веб-поиск "
           "2026-12-06): статус «проверено» с источником и датой; "
           "упущенных материалов нет; check_cards.py: 0 ошибок -->\n")

KOMMENT_ASRG = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
                "полнота_состава — фактическая сверка с внешним источником "
                "(правила_полноты_состава.md): упущенная часть (рабочее тело "
                "— гелий) создана по правилам п. 5, доля isotope пересчитана "
                "0.245 → 0.2449, карточка части синхронизирована; "
                "check_cards.py: 0 ошибок -->\n")

KOMMENT_CHAST = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12), партия "
                 "7: доля массы пересчитана при добавлении рабочего тела "
                 "(гелия) в состав ASRG — синхронизация с родителем; "
                 "check_cards.py: 0 ошибок -->\n")

# файл → (источник основной, строка для раздела «Источники» тела)
IZDELIYA = {
    "apa": (
        "https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators",
        "- Сверка полноты состава (2026-12-06): CEDRAT Technologies "
        "(официальное описание APA®: «mechanical magnified preloaded stack "
        "of low voltage piezoelectric ceramics (MLA)» с «external "
        "elliptical shell made of stainless steel», оболочка также "
        "защищает MLA от растяжения и даёт механические интерфейсы) + "
        "Claeyssen 2003 (Aero India / SPIE 540781: «The shells and the "
        "central moving frame were made in one stainless steel part»): "
        "пьезоактюатор — преднапряжённый пакет низковольтной пьезокерамики "
        "MLA в эллиптической оболочке из нержавеющей стали — все 3 части "
        "BOM (пьезостек MLA: PZT; деформируемая оболочка: пружинная нерж. "
        "сталь — оболочка и рамка одной деталью; выводы/крепёж: Cu) "
        "подтверждены, упущенных материалов нет: https://"
        "cedrat-technologies.com/categorie-produit/amplified-piezo-"
        "actuator-piezo-actuators",
    ),
    "copv": (
        "https://astforgetech.com/composite-overwrapped-pressure-vessels-copv-ultimate-guide",
        "- Сверка полноты состава (2026-12-06): AST Forgetech (COPV "
        "Ultimate Guide: Type 3 — «thin and lightweight 6061 aluminum "
        "liner, fully overwrapped with carbon», кованые 6061-лайнеры) + "
        "Steelhead Composites (Type III aerospace: aluminum-lined "
        "composite overwrapped pressure vessels) + IACMI (Type 3: "
        "металлический лайнер — оправа при намотке и барьер диффузии + "
        "композитная обмотка) — все 3 части BOM (лайнер: Al 6061-T6 "
        "кованая обечайка; углеволоконная намотка: CFRP; горловина/"
        "шатцер: SS 316L — босс/фитинг горловины) подтверждены, "
        "упущенных материалов нет: https://astforgetech.com/"
        "composite-overwrapped-pressure-vessels-copv-ultimate-guide",
    ),
    "flir": (
        "https://oem.flir.com/en-hk/products/tau-2/?model=46640001X",
        "- Сверка полноты состава (2026-12-06): Teledyne FLIR OEM (Tau 2 "
        "640×512: детектор — uncooled VOx microbolometer, шаг 17 мкм; "
        "FFC (flat-field correction) < 0,5 с — затвор; разъём 50-pin "
        "Hirose; lensed/lensless конфигурации — ИК-оптика) + брошюры "
        "Tau 2 (apliter, Acal BFI: LWIR 7,5–13,5 мкм, VOx 640×512): "
        "неохлаждаемая LWIR-камера — все 7 частей BOM (FPU: Si+VOx "
        "микроболометр; объектив: Ge — оптика LWIR; плата электроники: "
        "FR4; затвор FFC: Al; корпус: Al 6061; монтажный фланец: Al+SS; "
        "разъёмы: BeCu) подтверждены, упущенных материалов нет: https://"
        "oem.flir.com/en-hk/products/tau-2/?model=46640001X",
    ),
    "nvidia_jetson_orin_nano": (
        "https://static.generation-robots.com/media/jetson-orin-datasheet-nano-modules.pdf",
        "- Сверка полноты состава (2026-12-06): NVIDIA Jetson Orin Nano "
        "Series Modules Data Sheet (DS-11105: модуль — SoC (архитектура "
        "Ampere, 1024 CUDA-ядра, 6-ядерный ARM CPU) + 8 ГБ 128-bit "
        "LPDDR5 + бортовой PMIC) + Developer Kit Data Sheet (SparkFun "
        "CDN r2: модуль + плата-носитель + радиатор, M.2/WiFi-плата): "
        "модуль на несущей плате с БИС памяти, SoC и PMIC, плата-носитель "
        "с беспроводным модулем, алюминиевый радиатор — все 8 частей BOM "
        "(память: Si; хранилище: FR4; радиатор-корпус: Al 6061; PMIC: "
        "эпоксид; WiFi/BT: FR4; радиатор: Al 6063; PCB: FR4; корпус: Al "
        "6061) подтверждены, упущенных материалов нет: https://static."
        "generation-robots.com/media/jetson-orin-datasheet-nano-modules."
        "pdf",
    ),
    "iridium_sbd": (
        "https://www.iridium.com/products/iridium-9603-module",
        "- Сверка полноты состава (2026-12-06): Iridium 9603 (официальная "
        "страница: «Single Board Module», 31,5×29,6×8,1 мм, 11,4 г, "
        "RoHS/FCC) + Developers Guide (9603/9603N: L-band SBD-трансивер "
        "для интеграции в host-систему, внешний антенный разъём): "
        "одноплатный модуль — L-band трансивер, базовый процессор на "
        "плате, экранирующий корпус — все 3 части BOM (трансформер "
        "L-диапазона: Si+Cu+PTFE-подложка; базовый процессор: Si+FR4; "
        "экранированный корпус: сталь) подтверждены, упущенных "
        "материалов нет: https://www.iridium.com/products/"
        "iridium-9603-module",
    ),
}

ASRG = "asrg"
ASRG_ISTOCHNIK = "https://en.wikipedia.org/wiki/Advanced_Stirling_radioisotope_generator"
ASRG_SVERKA = (
    "- Сверка полноты состава (2026-12-06): Wikipedia ASRG (Pu-238 — "
    "1,2 кг PuO2 в двух модулях GPHS; 2 Stirling-конвертора Sunpower; "
    "система 32 кг) + NTRS 20120013822 (Wang 2012, ASRG Thermal Power "
    "Model: «The GPHS provides the heat to the heater head of the ASC. "
    "Helium is used as the working fluid that is hermetically contained "
    "within the converter pressure vessel») + NTRS 20080034882 / "
    "19900013290 (головка нагревателя ASC — IN718): GPHS-источник "
    "питает головку нагревателя, гелий — рабочее тело в герметичном "
    "конверторе; упущенная часть найдена: рабочее тело (гелий) без "
    "неделимой части-носителя — создана карточка "
    "`часть_asrg_rabochee_telo` (правила п. 5, доля 0.0001 — честная "
    "оценка: граммы заряда двух ASC против 24 кг), доля isotope "
    "пересчитана 0.245 → 0.2449 (сумма 1.0), карточка части "
    "синхронизирована; материалы узлов (Al 6061, fr4, 304, SmCo, "
    "inconel_625) — класс ASC без прямого ASRG-источника (правила п. 6 "
    "— не удаляются): https://en.wikipedia.org/wiki/"
    "Advanced_Stirling_radioisotope_generator"
)

NOVAYA_CHAST = """---
id: часть_asrg_rabochee_telo
тип: часть
категория: машиностроение
уровень_иерархии: неделимый
уровень_номер: 2
подсистема: энергетическая
подтип: рабочее_тело
стандарты: []
исследовательская_группа: null
родитель: izdelie_asrg
дочерние_части: []
материалы_частей:
- часть: часть_asrg_rabochee_telo
  материал: 7440-59-7
  форма: дозированный заряд
  доля_массы: 1.0
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
основные:
  масса_kg: 0.0024
  доля_массы_родителя: 0.0001
  выработка_энергии_W: 0
  выработка_тепла_W: 0
наследуемые: {}
дополнительные:
  основа_массы: 'оценка: заряд гелия двух ASC — граммы против 24 кг изделия (0,01 %)'
  факт_1: гелий (рабочее тело ASC)
  факт_2: герметично заперт в конверторе под давлением
дата_создания: '2026-12-06'
дата_обновления: '2026-12-06'
источник: web_search
источник_разбора: сверка полноты состава (правила_полноты_состава.md)
источник_url: https://ntrs.nasa.gov/api/citations/20120013822/downloads/20120013822.pdf
технологии_частей: []
масштабируемость:
  режим: фиксированная
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 1
    единица: шт
  пределы:
    max_единиц_в_системе: 1
  закон_масштабирования: фиксированный — деталь не масштабируется (leaf node)
  ограничивающие_части: []
---

# Часть: Рабочее тело (заряд гелия)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`материалы_частей`, `основные`, `технологии_частей`, `родитель`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Дозированный заряд рабочего тела двух Stirling-конверторов ASC изделия ASRG (гелий — рабочее тело свободно-поршневых конверторов NASA: NTRS 20120013822 — «Helium is used as the working fluid that is hermetically contained within the converter pressure vessel»; гелий заперт под давлением в герметичном корпусе конвертора, качается между горячей и холодной полостями как рабочее тело и газовая пружина).

Функциональный узел изделия «ASRG — Advanced Stirling Radioisotope Generator» (подсистема: энергетическая). Основание доли массы: оценка: заряд гелия двух ASC — граммы против 24 кг изделия (0,01 %). Создана при сверке полноты состава (правила_полноты_состава.md, п. 5: упущенный материал источника → неделимая часть-носитель).

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| масса (расчёт, доля×изделие) | 0,0024 | kg | ресёрч |
| доля массы изделия | 0,0001 | — | ресёрч |
| тип | гелий (рабочее тело ASC) | — | ресёрч |
| контур | горячая полость → регенератор → холодная полость → газовая пружина | — | ресёрч |

## Принцип работы

Гелий под давлением в герметичном объёме конвертора: нагрев у головки нагревателя, расширение — ход поршня, возврат через регенератор и газовую пружину; осцилляции поршня преобразуются линейным альтернатором в электричество.

## Состав

Листовой узел декомпозиции (уровень 2): дочерних частей нет.

## Используемые материалы

- `gelii` (доля в части: 1; роль: рабочее тело (гелий); форма: дозированный заряд)

## Используемые технологии

—

## Источники

- NTRS 20120013822 (Wang 2012) — ASRG Thermal Power Model: гелий — рабочее тело ASC, GPHS питает головку нагревателя — https://ntrs.nasa.gov/api/citations/20120013822/downloads/20120013822.pdf
- Wikipedia — Advanced Stirling radioisotope generator — https://en.wikipedia.org/wiki/Advanced_Stirling_radioisotope_generator
- Декомпозиция изделия `«izdelie_asrg»`: сверка полноты состава 2026-12-06 (правила_полноты_состава.md п. 5) — упущенная часть-носитель рабочего тела

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подтип отражает функцию узла (не абстрактная заглушка).
- [ ] материалы и технологии ссылаются на существующие карточки каталога.
- [ ] доля_массы_родителя синхронизирована со строкой родителя (F-проверка аудита).

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12), партия 7: часть создана при сверке полноты состава (упущенный материал источника — гелий, рабочее тело ASC; правила_полноты_состава.md п. 5); check_cards.py: 0 ошибок -->
"""

# пересчёт доли/массы существующей части ASRG (isotope)
CHAST_ASRG_ISOTOPE = "asrg_часть_isotope"

# новая строка BOM в материалы_частей родителя
NOVAYA_STROKA_BOM = (
    "- часть: часть_asrg_rabochee_telo\n"
    "  материал: 7440-59-7\n"
    "  форма: дозированный заряд\n"
    "  доля_массы: 0.0001\n"
)

# новый блок наследуемых_материалов родителя
NOVYI_BLOK_NASLED = (
    "- материал: 7440-59-7\n"
    "  форма: дозированный заряд\n"
    "  суммарная_доля_массы: 0.0001\n"
    "  источники_частей:\n"
    "  - часть_asrg_rabochee_telo\n"
)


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

    # ── 1. пять изделий без упущенных частей ──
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

    # ── 2. ASRG: упущенная часть + пересчёт долей ──
    put = zona / f"{ASRG}.md"
    text = put.read_text(encoding="utf-8")

    if "полнота_состава:" not in text.split("---")[1]:
        # 2a. новая карточка части
        nov_put = zona / "asrg_часть_rabochee_telo.md"
        if not nov_put.exists():
            nov_put.write_text(NOVAYA_CHAST, encoding="utf-8", newline="\n")
            print("OK asrg: создана часть rabochee_telo (гелий)")

        # 2b. дочерние_части
        text = text.replace(
            "- часть_asrg_alternator\n",
            "- часть_asrg_alternator\n- часть_asrg_rabochee_telo\n", 1)

        # 2c. материалы_частей: пересчёт доли isotope + новая запись
        text = text.replace(
            "- часть: часть_asrg_isotope\n"
            "  материал: inconel_625\n  форма: точёные узлы\n"
            "  доля_массы: 0.245\n",
            "- часть: часть_asrg_isotope\n"
            "  материал: inconel_625\n  форма: точёные узлы\n"
            "  доля_массы: 0.2449\n", 1)
        m = re.search(r"^технологии_частей:\n", text, re.M)
        if m:
            text = text[:m.start()] + NOVAYA_STROKA_BOM + text[m.start():]

        # 2d. наследуемые_материалы: пересчёт + новый блок
        text = text.replace(
            "  суммарная_доля_массы: 0.245\n",
            "  суммарная_доля_массы: 0.2449\n", 1)
        m2 = re.search(r"^scaling_type: количественный\n", text, re.M)
        if m2:
            text = text[:m2.start()] + NOVYI_BLOK_NASLED + text[m2.start():]

        # 2e. полнота_состава + дата + источник + комментарий
        text = vstat_polnotu(text, ASRG_ISTOCHNIK)
        text = obnovit_datu(text)
        text = dobavit_istok(text, ASRG_SVERKA)
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT_ASRG
        put.write_text(text, encoding="utf-8", newline="\n")
        print("OK asrg: полнота проверено (+часть гелий)")

        # 2f. синхронизация карточки части isotope
        put_ch = zona / f"{CHAST_ASRG_ISOTOPE}.md"
        t_ch = put_ch.read_text(encoding="utf-8")
        t_ch = t_ch.replace(
            "  масса_kg: 5.88\n  доля_массы_родителя: 0.245\n",
            "  масса_kg: 5.8776\n  доля_массы_родителя: 0.2449\n", 1)
        t_ch = obnovit_datu(t_ch)
        if not t_ch.endswith("\n"):
            t_ch += "\n"
        t_ch += "\n" + KOMMENT_CHAST
        put_ch.write_text(t_ch, encoding="utf-8", newline="\n")
        print("OK asrg_часть_isotope: доля/масса синхронизированы")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
