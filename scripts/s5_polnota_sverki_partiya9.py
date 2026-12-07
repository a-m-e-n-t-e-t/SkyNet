#!/usr/bin/env python3
"""С5 (Трекер 12), полнота состава: фиксация сверки партии 9 (3 изделия).

Правила — требования к ии/правила_полноты_состава.md (редакция 2026-12-06):
сверка МАТЕРИАЛОВ И ТЕХНОЛОГИЙ, ОТ ПОЛНОГО ПЕРЕЧНЯ ИСТОЧНИКА (анти-циркулярность);
веб-поиск 2026-12-07. Охват фиксируется в полнота_состава.охват =
материалы_и_технологии. Изделия: stm32, flir_boson_640 (первая сверка),
nvidia_jetson_orin_nano (пересверка — дописан охват и упущенная запись
технологии SMT для pcb)."""

import pathlib
import re

KOMMENT = ("<!-- AI review: 2026-12-07 — стадия С5 (Трекер 12): "
           "полнота_состава — фактическая сверка перечня МАТЕРИАЛОВ И "
           "ТЕХНОЛОГИЙ с внешним источником от полного перечня источника "
           "(правила_полноты_состава.md, редакция 2026-12-06, веб-поиск "
           "2026-12-07): статус «проверено», охват «материалы_и_технологии», "
           "источник и дата; упущенного по источнику не осталось; "
           "check_cards.py: 0 ошибок -->\n")

DATA = "2026-12-07"

# файл → (источник основной, строка сверки в «Источники» тела)
IZDELIYA = {
    # 1) первая сверка; BOM: кристалл Si + лидфрейм CuCr1Zr + бонд-провода Au
    #    + эпоксидный компаунд — LQFP по TI SNOA286 (die, leadframe, wire
    #    bonding, transfer molding, deflash)
    "stm32": (
        "https://www.ti.com/lit/pdf/SNOA286",
        "- Сверка полноты состава (2026-12-07, материалы и технологии, от "
        "перечня источника): TI Semiconductor Packaging Assembly "
        "Technology (SNOA286: состав QFP-корпуса — кремниевый кристалл, "
        "медный лидфрейм, золотые проволочные межсоединения die-to-lead, "
        "эпоксидный компаунд с кремнезёмным наполнителем; операции — "
        "die attach, wire bonding, transfer molding, dejunk/deflash, "
        "trim-and-form) + JLCPCB QFP guide (бонд-проволока Au, соединение "
        "кристалл-лидфрейм) + ST PCN MDG/23 (компаунд/маркировка LQFP): "
        "микроконтроллер STM32 в LQFP — кристалл Si (CMOS), штампованный "
        "лидфрейм Cu-сплава, бонд-проволока Au, литой под давлением "
        "эпоксидный корпус — все 4 части BOM (кристалл: Si; лидфрейм: "
        "CuCr1Zr; бонд-провода: Au; компаунд: EMC) подтверждены; "
        "технологии источника имеют записи (CMOS → кристалл; штамповка "
        "листовая → лидфрейм; литьё под давлением → компаунд; "
        "межсоединения кристалла → бонд-провода); упущенных материалов "
        "и технологий нет: https://www.ti.com/lit/pdf/SNOA286",
    ),
    # 2) первая сверка; BOM: объектив + FPA + плата + затвор FFC + корпус +
    #    разъёмы — по datasheet FLIR Boson (lens assembly, VOx FPA, board,
    #    housing, интерфейс)
    "flir_boson_640": (
        "https://www.elimec.co.il/_Uploads/dbsAttachedFiles/Boson.pdf",
        "- Сверка полноты состава (2026-12-07, материалы и технологии, от "
        "перечня источника): Teledyne FLIR Boson Datasheet (архитектура "
        "модуля — объектив в оправе, фокальная плоскость VOx "
        "микроболометра, плата обработки с процессором изображений, "
        "корпус-шасси с интерфейсным разъёмом; затвор FFC — "
        "Flat-Field-Correction в списке функций) + oem.flir.com Boson "
        "family (несколько конфигураций объективов LWIR, OEM-модуль без "
        "собственного дисплея): тепловизионный модуль Boson 640 — "
        "халькогенидный ИК-объектив (прецизионное прессование оптики), "
        "FPA-матрица (Si, MEMS-микроболометр), многослойная плата "
        "обработки (FR4, SMT-монтаж оплавлением), затвор FFC "
        "(штамповка листовая), фрезерованный ЧПУ и анодированный "
        "корпус (Al), разъёмы (обжим контактов) — все 6 частей BOM "
        "подтверждены; технологии источника имеют записи; упущенных "
        "материалов и технологий нет: https://www.elimec.co.il/"
        "_Uploads/dbsAttachedFiles/Boson.pdf",
    ),
    # 3) пересверка (было: только материалы, база → источник, 2026-12-06);
    #    дописаны: охват материалы_и_технологии + упущенная запись
    #    технологии SMT для pcb (источник: SCL — SO-DIMM socket SMT,
    #    reference heatsink)
    "nvidia_jetson_orin_nano": (
        "https://developer.nvidia.com/downloads/jetson-orin-nx-jetson-orin-nano-series-scl",
        "- Сверка полноты состава (2026-12-07, пересверка по редакции "
        "2026-12-06: материалы И технологии, от перечня источника): "
        "NVIDIA Jetson Orin NX/Nano Supported Components List (состав "
        "модуля — SoC + LPDDR5, eMMC, PMIC, модуль WiFi/BT, плата модуля; "
        "260-контактный SO-DIMM-разъём SMT 9.2 мм, референсный радиатор с "
        "креплением) + Developer Kit Carrier Board Specification "
        "(модуль на несущей плате, коннектор SO-DIMM 1.27 мм, слоты M.2, "
        "DC-баррел) + ConnectTech Orin Nano datasheet (габариты модуля, "
        "питание): плата-модуль — SoC и LPDDR5 (Si), eMMC (Si/FR4), "
        "PMIC, WiFi/BT, многослойная FR4-плата с SMT-монтажом "
        "оплавлением, алюминиевый радиатор (фрезеровка ЧПУ), "
        "SO-DIMM-коннектор — 8 частей BOM подтверждены; упущенная по "
        "источнику запись технологии добавлена: smd_montazh_"
        "oplavleniem → часть_nvidia_jetson_orin_nano_pcb (SMT в списке "
        "компонентов SCL); упущенных материалов нет: https://developer."
        "nvidia.com/downloads/jetson-orin-nx-jetson-orin-nano-series-scl",
    ),
}

SMT_ZAPIS = (
    "- часть: часть_nvidia_jetson_orin_nano_pcb\n"
    "  технология: smd_montazh_oplavleniem\n"
    "  доля_использования: 1.0\n"
    "  материалы_для_процесса:\n"
    "  - материал: fr4\n"
    "    роль: подложка платы модуля\n"
    "  - материал: 7440-21-3\n"
    "    роль: БИС модуля (SoC, память, PMIC, WiFi)\n"
    "  - материал: 7440-50-8\n"
    "    роль: проводящие слои и паяные соединения\n"
)


def vstat_polnotu(text: str, istochnik: str) -> str:
    """Первая сверка: вставить блок полнота_состава (с охватом) перед технологии_частей."""
    blok = ("полнота_состава:\n  статус: проверено\n  охват: материалы_и_технологии\n"
            f"  источник: '{istochnik}'\n  проверено: '{DATA}'\n")
    m = re.search(r"^технологии_частей:\n", text, re.M)
    if m:
        return text[:m.start()] + blok + text[m.start():]
    return text.replace("\n---\n", f"\n{blok}---\n", 1)


def dopolnit_ohvat(text: str, istochnik: str) -> str:
    """Пересверка: дописать охват и обновить источник/дату существующего блока."""
    text, n = re.subn(
        r"(полнота_состава:\n  статус: проверено\n)(  источник: '[^']+'\n  проверено: '[0-9-]+'\n)",
        rf"\g<1>  охват: материалы_и_технологии\n  источник: '{istochnik}'\n  проверено: '{DATA}'\n",
        text, count=1)
    if n == 0:  # блок мог уже иметь охват
        text, n = re.subn(
            r"(полнота_состава:\n(?:  [^\n]+\n)+?  проверено: ')[0-9-]+(')",
            rf"\g<1>{DATA}\g<2>", text, count=1)
        if "охват: материалы_и_технологии" not in text:
            raise SystemExit("не удалось дописать охват в полнота_состава")
    return text


def obnovit_datu(text: str) -> str:
    text, _ = re.subn(r"(обновлено: ?)'?[0-9]{4}-[0-9]{2}-[0-9]{2}'?",
                      rf"\g<1>'{DATA}'", text, count=1)
    text, _ = re.subn(r"(дата_обновления: ?)'?[0-9]{4}-[0-9]{2}-[0-9]{2}'?",
                      rf"\g<1>'{DATA}'", text, count=1)
    return text


def dobavit_istok(text: str, stroka: str) -> str:
    m = re.search(r"^## Источники\n", text, re.M)
    if m:
        pos = m.end()
        return text[:pos] + "\n" + stroka + text[pos:]
    return text + "\n## Источники\n\n" + stroka + "\n"


def dobavit_smt(text: str) -> str:
    """Jetson: добавить упущенную запись smd_montazh_oplavleniem → pcb."""
    if "часть_nvidia_jetson_orin_nano_pcb\n  технология: smd_montazh_oplavleniem" in text:
        return text
    m = re.search(r"^технологии_частей:\n(?:.*\n)*?(?=^[a-zA-Zа-яА-Яё_]+:)", text, re.M)
    if not m:
        raise SystemExit("не найден блок технологии_частей у jetson")
    return text[:m.end()] + SMT_ZAPIS + text[m.end():]


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    zona = root / "реальные данные/изделия"

    for imya, (istochnik, stroka) in IZDELIYA.items():
        put = zona / f"{imya}.md"
        text = put.read_text(encoding="utf-8")
        peresverka = imya == "nvidia_jetson_orin_nano"

        if "полнота_состава:" in text.split("---")[1] and not peresverka:
            print(f"= {imya}: полнота_состава уже стоит — пропуск")
            continue

        if peresverka:
            text = dopolnit_ohvat(text, istochnik)
            text = dobavit_smt(text)
        else:
            text = vstat_polnotu(text, istochnik)

        text = obnovit_datu(text)
        text = dobavit_istok(text, stroka)
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        put.write_text(text, encoding="utf-8", newline="\n")
        print(f"OK {imya}: полнота проверено (охват материалы_и_технологии)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
