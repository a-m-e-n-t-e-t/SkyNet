#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция 2026-12-04: разбиение групп-карточек и слияние дубликатов (CAS-аудит).

Директива пользователя: «выяви все причины, почему материалы не имеют CAS-номера;
среди них есть вместо 1 материала группы — разбить на разные карточки материалов»
+ «кас стал отдельным полем, проверь и разбей карточки».

Операции:
1. РАЗБИВКА групп (несколько материалов в одной карточке):
   - pe_pp → pe (CAS 9002-88-4, keep_name) + вариант в 9003-07-0 (PP);
   - cnt → swcnt + mwcnt (CAS 308068-56-6 общий — файлы по именам);
   - pbte_teg → pbte_te1010 + pbsnte_te2003 + tags-85;
2. УТОЧНЕНИЕ групповых имён до конкретного материала карточки:
   - aramid → 25035-37-4 (пара-арамид PPTA/Kevlar; ChemicalBook);
   - 3m_novec → 756-13-8 (Novec 649, FK-5-1-12; SDS 3M);
   - mxene → ti3c2tx (данные карточки — Ti₃C₂Tx);
   - magnitoelastomery → magnitoreologicheskii_elastomer (данные — MRE);
   - copper_alloy → cuchr1zr (данные — CuCr1Zr/CW106C);
   - elastomernaya_matritsa → pdms_elastomer (данные — Sylgard 184);
   - liquid_metal_polyalloy → zhidkometallicheskii_elastomer (Galinstan на PDMS);
3. СЛИЯНИЕ дубликатов (удаление + перенос уникальных данных + правка ссылок):
   - ysz_electrolyte → 8ysz; aluminum_6063 → al_6063-t5;
   - zhidkokristallicheskii_elastomer → lce; halve_p_vdf-trfe-cfe → p_vdf-trfe-cfe;
   - titanium_alloy → ti-6al-4v (+STA-вариант); tungsten_alloy → w-ni-fe;
   - sma → nitinol; ti-6al-4v_poroshok → ti-6al-4v (+LPBF-вариант);
4. Ссылки по всей базе: пути, id, BOM «материал:», бэктики.
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cas_split_content import (  # noqa: E402
    PE_FM, PP_VARIANT, PP_PRIMENENIYA,
    SWCNT_FM, MWCNT_FM, PBSNTE_FM, TAGS_FM,
)

KOREN = pathlib.Path(__file__).resolve().parent.parent
MAT = KOREN / "реальные данные" / "материалы"

# ── переименования: стем → (новый стем, новое значение cas-строки) ──
RENAMES = {
    "aramid": ("25035-37-4",
               "cas: '25035-37-4'   # пара-арамид PPTA (Kevlar 29/49); ChemicalBook 25035-37-4 — мета-арамид (Nomex, CAS 25765-47-3) — отдельный материал"),
    "3m_novec": ("756-13-8",
                 "cas: '756-13-8'   # Novec 649 — фторкетон C₆F₁₂O (FK-5-1-12); SDS 3M; в семействе Novec у каждой марки свой CAS"),
    "mxene": ("ti3c2tx",
              "cas: null   # данные карточки — конкретный карбид Ti₃C₂Tx; класс MXene — единого CAS-номера нет"),
    "magnitoelastomery": ("magnitoreologicheskii_elastomer",
                          "cas: null   # магнитореологический эластомер (MRE) — композит: частицы карбонильного железа в силиконовом эластомере; единого CAS-номера нет"),
    "copper_alloy": ("cuchr1zr",
                     "cas: null   # CuCr1Zr (EN CW106C / UNS C18400) — дисперсионно-твердеющий сплав; единого CAS-номера нет"),
    "elastomernaya_matritsa": ("pdms_elastomer",
                               "cas: '63148-62-9'   # PDMS-эластомерная система (эталон Sylgard 184); субстанция ПДМС — каноническая карточка 63148-62-9 (масло)"),
    "liquid_metal_polyalloy": ("zhidkometallicheskii_elastomer",
                               "cas: null   # композит: плёнка жидкого сплава Galinstan на PDMS-эластомере; единого CAS-номера нет"),
}

# ── слияния: стем → канонический стем ──
MERGES = {
    "ysz_electrolyte": "8ysz",
    "aluminum_6063": "al_6063-t5",
    "zhidkokristallicheskii_elastomer": "lce",
    "halve_p_vdf-trfe-cfe": "p_vdf-trfe-cfe",
    "titanium_alloy": "ti-6al-4v",
    "tungsten_alloy": "w-ni-fe",
    "sma": "nitinol",
    "ti-6al-4v_poroshok": "ti-6al-4v",
}

# ── разбиения: стем группы → стем-приёмник ссылок по умолчанию ──
SPLITS = {"pe_pp": "pe", "cnt": None, "pbte_teg": "pbte_te1010"}

# ── переименования вариант-id (BOM изделий: материалы_частей.вариант_id) ──
# конвенция CAS-карточек: вариант-id человекочитаемый (uhmwpe-аморфный, ti-поликристаллический)
VARIANT_MAP = {
    "aramid-volokno-kevlar": "ppta-volokno-kevlar",
    "copper-alloy-cw106c": "cuchr1zr-поликристаллический",
    "copper_alloy-монокристаллический": "cuchr1zr-монокристаллический",
    "aluminum_6063-поликрис": "al_6063_t5-поликрис",
}

DELETES = ["pe_pp", "cnt", "pbte_teg"] + list(MERGES)

# ── дополнительные правки cas-строк при переименованиях (не только cas) ──
DOP_ZAMENY = {
    "aramid": [
        ("химический_состав: '(—NH—C₆H₄—NH—CO—C₆H₄—CO—)ₙ — ароматический полиамид (aramid)'",
         "химический_состав: '(—NH—C₆H₄—NH—CO—C₆H₄—CO—)ₙ — пара-арамид PPTA (poly(p-phenylene terephthalamide); Kevlar 29/49, Twaron)'"),
        ("# aramid\n", "# 25035-37-4 (пара-арамид PPTA, Kevlar)\n"),
    ],
    "3m_novec": [
        ("химический_состав: 3M Novec\n",
         "химический_состав: 3M Novec 649 — фторкетон C₆F₁₂O (FK-5-1-12), инженерная термическая жидкость\n"),
        ("# 3m_novec\n", "# 756-13-8 (Novec 649)\n"),
    ],
}

# ── перенос уникальных данных слияний (вставки в канонические карточки) ──
YSZ_DOP = """  чистая_c_ZrO2_без_стабилизации:
    описание: 'нестабилизированный диоксид циркония: ионная проводимость высокая только при T > 2000 °C; при комнатной температуре не стабильна'
    свойства: {ионная_проводимость: 'высокая только при T > 2000 °C', стабильность: 'не стабильна при комнатной T'}
    применение: 'не электролит — без стабилизации Y₂O₃ (источник: слитая карточка ysz_electrolyte, 2026-12-04)'
"""
PVDF_DOP = """  релаксорный_терполимер_нанодомены:
    структура: 'CFE-модифицированный P(VDF-TrFE-CFE): нанометровые полярные домены вместо макроскопических сегнетоэлектрических — размытый релаксорный переход, slim-гистерезис, высокая εr'
    свойства:
      диэлектрическая_проницаемость: 'K > 50 у КТ (широкий температурный диапазон)'
      электрострикционная_деформация_процентов: 7
    применение: 'HASEL-актуаторы и гидростатические электрострикционные приводы (источник: слитая карточка halve_p_vdf-trfe-cfe, 2026-12-04)'
  классический_сегнетоэлектрик_pvdf_trfe:
    структура: 'сополимер P(VDF-TrFE) без CFE-звеньев: длиннопериодное сегнетоэлектрическое упорядочение — выраженный гистерезис и коэрцитивное поле'
    свойства: {плотность_kg_m3: 1879}
    применение: 'классические сегнетоэлектрические плёнки (источник: слитая карточка halve_p_vdf-trfe-cfe, 2026-12-04)'
  плёнка_с_уменьшенными_кристаллитами:
    структура: 'тонкая плёнка с уменьшенным размером кристаллитов (управляемая кристаллизация): усиленная электрокалорическая прочность'
    свойства:
      эффект: 'усиление ECE при уменьшении размера кристаллитов'
    применение: 'твердотельное электрокалорическое охлаждение (источник: слитая карточка halve_p_vdf-trfe-cfe, 2026-12-04)'
    источник_url: 'https://www.sciencedirect.com/science/article/pii/S2352847819300395'
"""
LCE_DOP = ("    # legacy (из слитой карточки zhidkokristallicheskii_elastomer, 2026-12-04): "
           "напряжение актуации 0.33 МПа; деформация актуации 43 % — другой источник (в этой карточке 60 %)\n")

AL_STANDARTY_DOP = "  - 'EN 755-9 (EN AW-6063)'\n  - 'IEC 61215 (PV-модули: квалификационные испытания рамы)'\n"

STA_VARIANT = """- id: ti64-starenie-sta
  вариант: поликристаллический
  основной: нет
  существует: да
  описание: 'Закалка + старение (STA): тонкая вторичная α в β — повышенная прочность ценой пластичности; ответственные узлы'
  механические:
    плотность_кг_м3: 4430
    предел_прочности_МПа: null
    предел_текучести_МПа: null
    модуль_юна_ГПа: 114
    коэффициент_пуассона: 0.34
    относительное_удлинение_pct: null
    ударная_вязкость_Дж_см2: null
    усталостная_прочность_МПа: null
    твердость_hv: null
    твердость_hrc: null
    твердость_мооса: null
    коэффициент_демпфирования: null
  термические:
    температура_плавления_C: 1650
    теплопроводность_вт_м_к: 6.7
    теплоёмкость_Дж_кг_К: 560
    ктр_1_К: 0.0000086
    минимальная_рабочая_температура_C: null
    максимальная_рабочая_температура_C: null
  электрические_магнитные:
    электропроводность_S_м: null
    магнитная_проницаемость: null
  прочее:
    пористость_pct: null
  химическая_стойкость:
    вода_и_влажность: 4
    кислоты: 3
    щёлочи: 3
    солевой_туман: 4
    растворители_и_топливо: 4
    высокотемпературное_окисление: 3
    уф_излучение: 4
    радиация: 4
    биоповреждения: 4
    скорость_коррозии_мм_год: null
  экономика:
    цена_usd_kg: 20
    форма_поставки: поковка/пруток
    условия_цены: 'заготовка Grade 5 (та же марка): 20–45 USD/kg (Pakshal Steel, 2026); STA — дополнительная термообработка'
  источник_url: 'https://en.wikipedia.org/wiki/Ti-6Al-4V'

"""

LPBF_VARIANT = """- id: ti-6al-4v-lpbf-poroshok
  вариант: поликристаллический
  основной: нет
  существует: да
  описание: 'Газово-атомизированный сферический порошок Ti-6Al-4V (Grade 5 / ELI) для LPBF/DMLS/EBM: отпечатанное тело — мартенситная α′-структура, после отжига — α+β-бимодальная; относительная плотность отпечатка 99,8 %; прочность LPBF ELI после термообработки — 975–1040 МПа'
  кристаллография:
    сингония: гексагональная
    структурный_тип: ГПУ α-Ti + ОЦК β-Ti (мартенсит α′ после LPBF)
    пространственная_группа: P6_3/mmc
    размер_зерна_мкм: 45
    текстура: нет
  механические:
    плотность_кг_м3: null
    предел_прочности_МПа: 1040   # LPBF ELI после термообработки (IdealTech)
    предел_текучести_МПа: 975   # LPBF ELI после термообработки (IdealTech)
    модуль_юна_ГПа: null
    коэффициент_пуассона: null
    относительное_удлинение_pct: null
    ударная_вязкость_Дж_см2: null
    усталостная_прочность_МПа: null
    твердость_hv: null
    твердость_hrc: null
    твердость_мооса: null
    коэффициент_демпфирования: null
  термические:
    температура_плавления_C: null
    теплопроводность_вт_м_к: null
    теплоёмкость_Дж_кг_К: null
    ктр_1_К: null
    минимальная_рабочая_температура_C: null
    максимальная_рабочая_температура_C: null
  химическая_стойкость:
    вода_и_влажность: 4
    кислоты: 1
    щёлочи: 4
    солевой_туман: 4
    растворители_и_топливо: 4
    высокотемпературное_окисление: 3
    уф_излучение: 4
    радиация: 4
    биоповреждения: 4
  экономика:
    цена_usd_kg: null
    форма_поставки: порошок для AM (сферический, газовое распыление; типовые фракции по машине)
    условия_цены: AM-порошок; значения прочности — для LPBF ELI после термообработки
  источник_url: https://idealtech.us/wp-content/uploads/2019/04/Titanium.pdf

"""


def vstavka_pered(text: str, pattern: str, block: str, pred: str = "") -> str:
    """Вставить block перед строкой, найденной по pattern (regex)."""
    m = re.search(pattern, text, re.M)
    if not m:
        raise SystemExit(f"ОШИБКА: якорь {pattern!r} не найден{pred}")
    return text[:m.start()] + block + text[m.start():]


def perenos_unikalnogo() -> None:
    """Перенос уникальных данных слитых карточек в канонические."""
    # 8ysz ← сравнение «чистая c-ZrO₂» (из ysz_electrolyte)
    p = MAT / "8ysz.md"
    t = p.read_text(encoding="utf-8")
    if "чистая_c_ZrO2_без_стабилизации" not in t:
        t = vstavka_pered(t, r"^метаданные:", YSZ_DOP, " (8ysz)")
        p.write_text(t, encoding="utf-8")
        print("  8ysz ← сравнение «чистая c-ZrO₂» (из ysz_electrolyte)")

    # p_vdf-trfe-cfe ← сравнения (из halve)
    p = MAT / "p_vdf-trfe-cfe.md"
    t = p.read_text(encoding="utf-8")
    if "релаксорный_терполимер_нанодомены" not in t:
        t = vstavka_pered(t, r"^метаданные:", PVDF_DOP, " (p_vdf-trfe-cfe)")
        p.write_text(t, encoding="utf-8")
        print("  p_vdf-trfe-cfe ← сравнения «нанодомены»/«классический»/«плёнка» (из halve)")

    # lce ← legacy-значение (из zhidkokristallicheskii_elastomer)
    p = MAT / "lce.md"
    t = p.read_text(encoding="utf-8")
    if "zhidkokristallicheskii_elastomer" not in t:
        t = vstavka_pered(t, r"^применения_структур:", LCE_DOP, " (lce)")
        p.write_text(t, encoding="utf-8")
        print("  lce ← legacy: напряжение актуации (из zhidkokristallicheskii_elastomer)")

    # al_6063-t5 ← стандарты EN 755-9, IEC 61215 (из aluminum_6063)
    p = MAT / "al_6063-t5.md"
    t = p.read_text(encoding="utf-8")
    if "EN 755-9" not in t:
        t = vstavka_pered(t, r"^метаданные:", AL_STANDARTY_DOP, " (al_6063-t5 стандарты)")
        p.write_text(t, encoding="utf-8")
        print("  al_6063-t5 ← стандарты EN 755-9, IEC 61215 (из aluminum_6063)")

    # ti-6al-4v ← STA-вариант (из titanium_alloy) + LPBF-вариант (из ti-6al-4v_poroshok)
    p = MAT / "ti-6al-4v.md"
    t = p.read_text(encoding="utf-8")
    if "ti64-starenie-sta" not in t:
        t = vstavka_pered(t, r"^применения_структур:", STA_VARIANT, " (ti-6al-4v STA)")
        print("  ti-6al-4v ← STA-вариант (из titanium_alloy)")
    if "ti-6al-4v-lpbf-poroshok" not in t:
        t = vstavka_pered(t, r"^применения_структур:", LPBF_VARIANT, " (ti-6al-4v LPBF)")
        print("  ti-6al-4v ← LPBF-вариант (из ti-6al-4v_poroshok)")
    p.write_text(t, encoding="utf-8")


def pereimenovanija() -> None:
    for stem, (nov, cas_line) in RENAMES.items():
        put = MAT / f"{stem}.md"
        t = put.read_text(encoding="utf-8")
        t = re.sub(r"^id:\s*material_\S+\s*$",
                   f"id: material_{nov}", t, count=1, flags=re.M)
        t = re.sub(r"^cas:.*$", cas_line, t, count=1, flags=re.M)
        for st, nov_t in DOP_ZAMENY.get(stem, []):
            if st in t:
                t = t.replace(st, nov_t)
        novy_put = MAT / f"{nov}.md"
        if novy_put.exists():
            raise SystemExit(f"ОШИБКА: {novy_put} уже существует")
        novy_put.write_text(t, encoding="utf-8")
        put.unlink()
        print(f"  {stem}.md → {nov}.md")


def novye_kartochki() -> None:
    # pe + swcnt + mwcnt + pbsnte_te2003 + tags-85 — из content-модуля
    for stem, content in [("pe", PE_FM), ("swcnt", SWCNT_FM), ("mwcnt", MWCNT_FM),
                          ("pbsnte_te2003", PBSNTE_FM), ("tags-85", TAGS_FM)]:
        put = MAT / f"{stem}.md"
        if put.exists():
            raise SystemExit(f"ОШИБКА: {put} уже существует")
        put.write_text(content, encoding="utf-8")
        print(f"  + {stem}.md")

    # pbte_te1010 — из pbte_teg (патчи id/cas/состава/титула/тела)
    t = (MAT / "pbte_teg.md").read_text(encoding="utf-8")
    t = t.replace("id: material_pbte_teg", "id: material_pbte_te1010")
    t = re.sub(r"^cas:.*$",
               "cas: null   # легированный PbTe-сплав TE1010 (n-нога ТЭГ) — сплав, единого CAS-номера нет",
               t, count=1, flags=re.M)
    t = t.replace(
        "химический_состав: 'Термоэлектрическая пара PbTe/TAGS-85: n-нога — легированный PbTe-сплав TE1010; "
        "p-нога — двухсегментная: PbSnTe-сплав TE2003 у горячего спая + TAGS-85 ((GeTe)0.85(AgSbTe2)0.15 — "
        "теллурид-антимонид-германий-серебро) у холодного спая'",
        "химический_состав: 'Легированный PbTe-сплав TE1010 (n-нога термоэлектрической пары ТЭГ; "
        "p-нога — двухсегментная: PbSnTe-сплав TE2003 у горячего спая + TAGS-85 у холодного спая — отдельные карточки)'")
    t = t.replace("# pbte_teg\n", "# pbte_te1010 (легированный PbTe, TE1010)\n")
    # тело: уточнение описания пары + ссылка на новые карточки
    t = t.replace(
        "Штатный термоэлектрический материал генераторов MMRTG (Curiosity, Perseverance): "
        "пара из n-ноги PbTe-сплава TE1010 и сегментированной p-ноги TE2003 (PbSnTe) + TAGS-85 — "
        "(GeTe)0.85(AgSbTe2)0.15 (Beyond NERVA; LPI/USRA: 16 модулей × 48 пар = 768 пар на генератор).",
        "Легированный PbTe-сплав TE1010 — n-нога термоэлектрической пары генераторов MMRTG "
        "(Curiosity, Perseverance); сегментированная p-нога — `pbsnte_te2003` (горячий сегмент) + "
        "`tags-85` (холодный сегмент) — отдельные карточки (разбиение группы pbte_teg, 2026-12-04). "
        "Beyond NERVA; LPI/USRA: 16 модулей × 48 пар = 768 пар на генератор.")
    (MAT / "pbte_te1010.md").write_text(t, encoding="utf-8")
    print("  + pbte_te1010.md (из pbte_teg, n-нога)")

    # PP-вариант + применения — в 9003-07-0
    p = MAT / "9003-07-0.md"
    t = p.read_text(encoding="utf-8")
    if "polypropylene-мембрана" not in t:
        t = vstavka_pered(t, r"^применения_структур:", PP_VARIANT, " (9003-07-0 вариант)")
        t = vstavka_pered(t, r"^исследовательская_группа:", PP_PRIMENENIYA,
                          " (9003-07-0 применения)")
        p.write_text(t, encoding="utf-8")
        print("  9003-07-0 ← вариант «мембрана» + применения (PP-часть из pe_pp)")


def udalenija() -> None:
    for stem in DELETES:
        put = MAT / f"{stem}.md"
        if put.exists():
            put.unlink()
            print(f"  − {stem}.md")


def specpravki() -> None:
    """Точечные правки, не покрываемые общим обновлением ссылок."""
    # mmrtg: термопары используют 3 материала (n-нога + 2 сегмента p-ноги)
    p = KOREN / "реальные данные" / "изделия" / "mmrtg_часть_thermocouples.md"
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "| материал | pbte_teg | — | pbte_teg.md |",
        "| материал | pbte_te1010 + pbsnte_te2003 + tags-85 | — | см. карточки материалов (разбиение pbte_teg, 2026-12-04) |")
    t = t.replace(
        "- `pbte_teg` (форма: mmrtg_couple) → [`pbte_teg`](../материалы/pbte_teg.md)",
        "- `pbte_te1010` (форма: n-ноги термоэлементов) → [`pbte_te1010`](../материалы/pbte_te1010.md)\n"
        "- `pbsnte_te2003` (форма: p-ноги, горячий сегмент) → [`pbsnte_te2003`](../материалы/pbsnte_te2003.md)\n"
        "- `tags-85` (форма: p-ноги, холодный сегмент) → [`tags-85`](../материалы/tags-85.md)")
    p.write_text(t, encoding="utf-8")
    print("  mmrtg_часть_thermocouples.md ← 3 материала пары")

    p = KOREN / "реальные данные" / "изделия" / "mmrtg.md"
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "- `pbte_teg` (форма: термоэлементы) → [`pbte_teg`](../материалы/pbte_teg.md)",
        "- `pbte_te1010` (форма: термоэлементы, n-ноги) → [`pbte_te1010`](../материалы/pbte_te1010.md)\n"
        "- `pbsnte_te2003` (форма: термоэлементы, p-ноги, горячий сегмент) → [`pbsnte_te2003`](../материалы/pbsnte_te2003.md)\n"
        "- `tags-85` (форма: термоэлементы, p-ноги, холодный сегмент) → [`tags-85`](../материалы/tags-85.md)")
    p.write_text(t, encoding="utf-8")
    print("  mmrtg.md ← 3 материала пары")

    # rev9 endoskeleton: ссылка cfrp_t1100g ошибочно вела на cnt (CFRP ≠ CNT)
    p = (KOREN / "результаты" / "модели" / "rev9" / "доработанная ии реализация"
         / "часть_rev9_endoskeleton" / "_index.md")
    t = p.read_text(encoding="utf-8")
    t = t.replace(
        "- `cfrp_t1100g` → [`cnt.md`](../../../../../реальные данные/материалы/cnt.md)",
        "- `cfrp_t1100g` → [`carbon_fiber_composite.md`](../../../../../реальные данные/материалы/carbon_fiber_composite.md)"
        "   <!-- правка 2026-12-04: ссылка ошибочно вела на cnt (CFRP-композит ≠ углеродные нанотрубки) -->")
    p.write_text(t, encoding="utf-8")
    print("  rev9_endoskeleton ← исправлена ссылка cfrp_t1100g (cnt → carbon_fiber_composite)")


def obnovit_ssylki() -> None:
    """Обновление ссылок по всей базе (пути, id, BOM, бэктики)."""
    zameny: dict[str, str] = {}
    zameny.update({st: nov for st, (nov, _) in RENAMES.items()})
    zameny.update(MERGES)
    zameny.update({st: nov for st, nov in SPLITS.items() if nov})
    gr = r"[A-Za-z0-9_-]"
    zameny_path = [(f"материалы/{st}.md", f"материалы/{nov}.md")
                   for st, nov in zameny.items()]
    zameny_id = [(re.compile(rf"(?<!{gr})material_{re.escape(st)}(?!{gr})"),
                  f"material_{nov}") for st, nov in zameny.items()]
    zameny_bom = [(re.compile(rf"^(\s*(?:-\s*)?материал:\s*)(material_)?{re.escape(st)}(\s*(?:#.*)?)$",
                               re.M),
                    (lambda mm, nov=nov: mm.group(1)
                     + (f"material_{nov}" if mm.group(2) else nov) + mm.group(3)))
                   for st, nov in zameny.items()]
    zameny_bt = [(f"`{st}`", f"`{nov}`") for st, nov in zameny.items()]
    zameny_var = [(re.compile(rf"(?<!{gr}){re.escape(vid)}(?!{gr})"), nov)
                  for vid, nov in VARIANT_MAP.items()]
    izmeneno = 0
    for p in KOREN.rglob("*.md"):
        if ".git" in p.parts or "проблемы" in p.parts:
            continue
        t = p.read_text(encoding="utf-8")
        t0 = t
        for st, nov in zameny_path:
            if st in t:
                t = t.replace(st, nov)
        for rx, nov in zameny_id:
            t = rx.sub(nov, t)
        for rx, zamena in zameny_bom:
            t = rx.sub(zamena, t)
        for st, nov in zameny_bt:
            if st in t:
                t = t.replace(st, nov)
        for rx, nov in zameny_var:
            t = rx.sub(nov, t)
        if t != t0:
            p.write_text(t, encoding="utf-8")
            izmeneno += 1
    print(f"  ссылки обновлены в {izmeneno} файлах "
          f"(переименования {len(zameny)} стемов + варианты {len(VARIANT_MAP)})")


def main() -> None:
    print("1. Перенос уникальных данных слияний:")
    perenos_unikalnogo()
    print("2. Переименования (уточнение групповых имён):")
    pereimenovanija()
    print("3. Новые карточки разбиений:")
    novye_kartochki()
    print("4. Удаления (группы + дубликаты):")
    udalenija()
    print("5. Точечные правки:")
    specpravki()
    print("6. Обновление ссылок:")
    obnovit_ssylki()
    print("Готово.")


if __name__ == "__main__":
    main()
