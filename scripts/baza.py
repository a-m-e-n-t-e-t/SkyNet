# 2026-12-18 (ревизия автоматики — правило 8 «требования к ии/правила_коммитов.md», запись 3 «нерешенные проблемы.md»): шапка укомпакована — датированные протоколы пересмотров старше последних 3 удалены (полная история — git log этого файла и реестр проблемы/протоколы_пересмотров.md, правило 11); ниже — последние записи. Логика кода не менялась.
# 2026-12-17 (волна С0 — замыкание после партии 4 «вещества без CAS», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5 — извлечение CAS единым хелпером _cas_fm и очередь веществ без CAS — fond_bazy.py) — анализ: конвейеры и CLI этого скрипта от очереди веществ без CAS не зависят — правки не требуются.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — равные даты после fix CI, issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (конвенция ссылок «§»→«раздел N.N» — стиль, содержание не затронуто) — анализ: конвейеры и CLI этого скрипта от стиля ссылок не зависят — правки не требуются.
#!/usr/bin/env python3
"""baza.py — ЕДИНЫЙ скан базы знаний SkyNet: front matter + класс Baza.

Раньше класс Baza был зашит в два скрипта независимо (issue_trackers.py,
dependency_map.py) — ~120 строк в каждом с одним и тем же обходом зон и
индексами, но с разными именами одинаковых методов (material_stems ↔
material_keys, tech_known ↔ tech_keys) и РАЗНЫМ отношением к повреждённым
файлам: dependency_map молча парсил YAML с дублями ключей (safe_load берёт
последнее вхождение — маскировка), issue_trackers считал такой файл
повреждённым. Теперь один класс: повреждённые (дубли ключей, битый YAML)
всегда попадают в broken и не индексируются — маскировки нет ни в одном
потребителе (категория I линт-долга).

Состав:
  • load_fm_dupes — YAML-загрузчик с подсчётом дублей ключей (перенос из
    check_cards.py; check_cards ре-экспортирует для обратной совместимости);
  • read_fm — строгий парсер front matter: дубли ключей = повреждение;
  • find_minmaxnominal — запрет v6 {min, max, nominal} (общий для
    check_cards.py и validate_templates.py);
  • class Baza — скан зон (konstanty.ZONY), карточки, повреждённые,
    индексы (by_rel, by_id, id_refs, md_links), выборки по зонам/типам,
    стемы материалов/технологий/групп, живые обратные ссылки на материалы.
"""
from __future__ import annotations

import functools
import pathlib
import re
import sys
from collections import defaultdict

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
# 2026-12-10 (П5 — закрытие инверсии слоёв; аудит скриптов,
#   анализ/2026-12-10_анализ_слияния_воркфлоу.md): утилиты ссылок
#   (ID_RE, REF_RE, ALIASES, PARENT_KEYS, COMPANION_KEYS, ref_to_stem,
#   resolve_alias, is_id_shaped, heading_stem, backtick_stem,
#   iter_analog_bodies, walk_struct_refs, scan_zone_files) переехали
#   сюда из sync_materials.py — baza.py (слой 1, базовый сканер) больше
#   НЕ импортирует sync_materials (инверсия «baza → sync_materials»
#   была открытой проблемой П5 с 2026-12-05); sync_materials реэкспортирует
#   их для потребителей (*), у себя парсит front matter строгим
#   baza.parse_fm/read_fm (мягкий парсер удалён).

# id-подобная ссылка: строчные латиница/цифры/._- (§15a.1, конвенция имён)
ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{1,78}[a-z0-9]$|^[a-z0-9]$")
# ссылка вида material_<имя> в тексте карточки (front matter + тело)
REF_RE = re.compile(r"material_[a-z0-9][a-z0-9._-]*")
# заголовки разделов тела карточки, где альтернативы/аналоги — машиночитаемые
# ссылки в бэктиках (конвенция шаблона материала, раздел «Аналоги и
# заменители»); «## …» — до следующего заголовка того же уровня
ANALOG_TITLE_RE = re.compile(r"аналог|заменител|альтернатив", re.I)
HEADING2_RE = re.compile(r"^##[^\n]*$", re.M)
BACKTICK_RE = re.compile(r"`([^`\n]+)`")

# Подтверждённые синонимы ссылок → канонические карточки (образец:
# migrate_aliases.py старой системы; пары «старая система» помечены).
# Ссылка-синоним НЕ создаёт пустой шаблон, а резолвится в каноническую
# карточку; если канонической карточки тоже нет — шаблон создаётся для
# канонического имени.
ALIASES = {
    "barium_titanate": "12047-27-7",             # BaTiO₃ — титанат бария
    "bearing_steel_52100": "100cr6",          # 52100 (ASTM A295) = 100Cr6 (DIN/EN)
    "cp-ti": "7440-32-6",                     # CP-Ti — тот же CAS, что титан (партия 1 слияния дублей, 2026-12-06)
    "gst_chalcogenide": "gst",                # Ge₂Sb₂Te₅ (GST-225), халькогенид
    "lithium_metal": "7439-93-2",               # металлический литий
    "monocrystalline_si": "7440-21-3",               # моно-CZ/FZ — структурный вариант si
    "silicon": "7440-21-3",                          # кремний — обобщающая ссылка
    "silicon_wafer": "7440-21-3",                    # пластина — форма поставки si
    "silicon_carbide": "409-21-2",   # SiC — карточка 4H-SiC/политипы
    "sic": "409-21-2",               # SiC — короткий стем (партия 25, issue №3375: иначе sync_materials создаёт дубль-заглушку рядом с карточкой 409-21-2)
    "mgb2": "12007-25-9",             # MgB2 — короткий стем (партия 26, issue №3375: полный аудит заглушек на дубли веществ — иначе sync_materials создаёт дубль-заглушку рядом с карточкой 12007-25-9 «mgb2_sverhprovodnik»)
    "h-3": "10028-17-8",
    "eva": "24937-78-8",
    "polycarbonate": "25037-45-0",      # PC — тот же CAS (партия слияний по записи № 2, 2026-12-26)
    "cacl2_6h2o": "7774-34-7",          # CaCl₂·6H₂O — тот же CAS (партия слияний по записи № 2, 2026-12-26)
    "tsellyuloza": "9004-34-6",         # целлюлоза — то же вещество (партия слияний по записи № 2, 2026-12-26)
    "nafion": "66796-30-3",             # Nafion — то же вещество (партия слияний по записи № 2, 2026-12-26)
    "pu238_oxide": "12059-95-9",        # PuO₂-238 — то же вещество (партия слияний по записи № 2, 2026-12-26)               # EVA — тот же CAS (партия слияний по записи № 2, 2026-12-26)               # T₂ — тот же CAS, что тритий (партия слияний по записи № 2, 2026-12-26)
    "nafion_117": "66796-30-3",             # Nafion 117 — марка/толщина (перенаправлен при слиянии nafion → 66796-30-3, 2026-12-26)
    "ni63_metal": "ni-63",                    # металлический Ni-63
    "ni_ysz_cermet": "ni-ysz",                # пара migrate_aliases (старая система)
    "pcm": "pcm_rt35",                        # в базе один PCM — RT35
    "pvdf-trfe-ctfe": "p_vdf-trfe-ctfe",      # пара migrate_aliases (старая система)
    "pp_membrane": "9003-07-0",           # канонический_id старой карточки
    "stainless_steel_304": "ss_aisi_304",     # нержавеющая AISI 304
    "stainless_steel_316": "ss_316l",         # 316 → карточка 316L
    "uo2_pellets": "1344-57-6",                      # пеллеты — форма поставки UO₂
    "ybco_bulk": "107539-20-8",                      # bulk-керамика — форма
    "uglevolokno": "karbon",                  # пара migrate_aliases (старая система):
    #   углеволокно PAN Toray T300 — канонический пары karbon; обе карточки
    #   отсутствуют в базе → создаётся один шаблон karbon
    # партия 2 слияния дублей по CAS (запрос 2026-12-06, прецедент cp-ti → 7440-32-6):
    # слитые карточки-имена резолвятся в канонические карточки субстанций
    "oksid_alyuminiya": "1344-28-1",          # Al₂O₃ 99.5 % — вариант карточки оксида алюминия
    "sapfir_ar": "1344-28-1",                 # сапфир (монокристалл α-Al₂O₃) — вариант той же субстанции
    "epon_828": "25068-38-6",                 # марка EPON 828 — DGEBA, тот же CAS
    "mwcnt": "308068-56-6",                   # многостенные УНТ — карточка субстанции CNT
    "swcnt": "308068-56-6",                   # одностенные УНТ — карточка субстанции CNT
    "pdms_elastomer": "63148-62-9",           # PDMS-эластомер (Sylgard 184) — сшитая форма ПДМС
    "silikon_40_50_shore_a": "63394-02-5",    # VMQ 40–50 Shore A — вариант силиконовой резины
    "aluminum_1100": "7429-90-5",             # марка 1100 — алюминий, тот же CAS
    "pe": "9002-88-4",                        # PE-мембраны — вариант полиэтилена
    "aluminum": "7429-90-5",                  # алюминий — обобщающая ссылка (CSV-имя)
    # партия курирования висячих ссылок Б2 (Трекер 1 «Упомянуты в базе,
    # карточки нет вовсе» + Трекер 3/1 + Т03 — «Следующий шаг» единого
    # цикла, 2026-12-12): 20 ссылок-синонимов из используемые_материалы
    # реализаций резолвятся в существующие карточки (дубль не создаётся).
    # Подтверждение каждой пары — H1-заголовок карточки-цели и/или
    # резолв в теле карточки-источника (образец: «- `cuchr1zr` →
    # [copper_alloy](…cuchr1zr.md)»).
    "copper": "7440-50-8",                    # медь Cu — CAS 7440-50-8 (H1 карточки)
    "ptfe": "9002-84-0",                      # ПТФЭ — CAS 9002-84-0 (H1 карточки)
    "batio3": "12047-27-7",                   # титанат бария BaTiO3 — CAS 12047-27-7
    "nickel": "7440-02-0",                    # никель Ni — CAS 7440-02-0
    "tungsten": "7440-33-7",                  # вольфрам W — CAS 7440-33-7
    "quartz": "14808-60-7",                   # кварц SiO2 — CAS 14808-60-7
    "poliimid": "25036-53-7",                 # полиимид — CAS 25036-53-7
    "cellulose": "9004-34-6",                 # целлюлоза — CAS 9004-34-6
    "activated_carbon": "7440-44-0",          # активированный уголь — CAS 7440-44-0
    "peek": "31694-16-3",                     # ПЭЭК — CAS 31694-16-3
    "poliuretan": "9009-54-5",                # полиуретан — CAS 9009-54-5
    "copper_alloy": "cuchr1zr",               # медный сплав — CuCr1Zr (резолв в телах halve/sic_mosfet)
    "tungsten_alloy": "w-ni-fe",              # вольфрамовый тяжёлый сплав (резолв в теле hk_aerial)
    "inconel_718_turbine": "inconel_718",     # турбинный вариант Inconel 718 — та же субстанция
    "ysz_electrolyte": "8ysz",                # YSZ-электролит — ZrO2+8Y2O3 (резолв в теле TOTE)
    "ionnaya_zhidkost_emim_tfsi": "174899-82-2",  # [EMIM][TFSI] — CAS 174899-82-2
    "halve_p_vdf-trfe-cfe": "p_vdf-trfe-cfe", # P(VDF-TrFE-CFE) релаксор — резолв в теле hasel
    "liquid_metal_polyalloy": "zhidkometallicheskii_elastomer",  # Galinstan+silicone (H1 карточки)
    "rha_steel_class_a": "rha_steel",         # RHA класс A — та же сталь, классы — термообработка
    "rha_steel_class_b": "rha_steel",         # RHA класс B — та же сталь (MIL-DTL-12560)
    "si": "7440-21-3",                        # кремний — двухсимвольный id не проходит is_id_shaped
    # (сбор ссылок его игнорирует, а Т03 показывает «карточки нет»; резолв в
    # карточку Si CAS 7440-21-3 — та же субстанция, что и алиас silicon)
    "anticorrosive_steel": "ss_316l",          # антикоррозионная сталь морского базирования
    # (внешний слой брони подводных моделей mk_sub/hk_submarine/hydrobot/
    # mk_naval) — обобщающая ссылка на нержавеющую 316L (Mo-сталь для морской
    # воды; прецедент stainless_steel_316 → ss_316l); пустая заглушка-дубль
    # anticorrosive_steel.md удалена (сливать нечего — авто-заглушка)
    "12005-67-3": "am241_oxide",               # диоксид америция AmO₂, CAS 12005-67-3 —
    # слитые карточки-дубли одной субстанции (партия слияния дублей по CAS,
    # 2026-12-18, issue №3375): каноническая карточка am241_oxide
    # (изотоп-специфичная ²⁴¹Am, 3 варианта, статус верифицировано,
    # обёртка kompozit_amo2__ии переключена предком на неё); карточка-дубль
    # 12005-67-3.md удалена — уникальные значения (E/ν — Lu et al. 2012,
    # k/Cp — Uchida/Nishi, КТР-причина — IAEA Pub1415) и источники
    # перенесены в каноническую; химстойкость дубля (без комментариев)
    # не переносилась — канонические значения с комментариями сохранены
    # миграция материалов из зоны изделий (запись «в папке изделия есть
    # материалы», «проблемы/нерешенные проблемы.md», 2026-12-21; партия 2,
    # issue №3375): 12 карточек-«форм и марок субстанций» удалены из
    # реальные данные/изделия/ — стемы закреплены алиасами на канонические
    # карточки материалов (алгоритм §2.2 п. 3: закрытие кандидата — алиас +
    # удаление одной из карточек решением сессии); карточки-«формы»
    # ссылок не имели (0 машиночитаемых ссылок), алиасы страхуют будущие
    # ссылки от дублей-заглушек (прецеденты sic/mgb2, партия 25/26)
    "mylar": "25038-59-9",                     # Mylar — торговая марка ПЭТ-плёнки
    "tedlar": "24937-78-8",                    # Tedlar — торговая марка PVF-плёнки
    "spectra": "9002-88-4",                    # Spectra — марка UHMWPE-волокна (PE)
    "uhmwpe_dyneema": "9002-88-4",             # Dyneema — марка UHMWPE-волокна (PE)
    "copper_wire": "7440-50-8",                # медная проволока — форма поставки меди
    "iron_powder": "7439-89-6",                # железный порошок — форма поставки железа
    "gold_coating": "7440-57-5",               # золотое покрытие — форма применения золота
    "tungsten_electrodes": "7440-33-7",        # W-электроды — форма поставки вольфрама
    "anodisc_47": "1344-28-1",                 # Anodisc 47 — анодная Al₂O₃-мембрана (прецедент pp_membrane)
    "tin_metal": "tin",                        # чистое олово (matte Sn) — карточка tin
    "ndfeb_magnity": "ndfeb",                  # NdFeB-магниты — карточка NdFeB
    "ceramic_capacitors": "ceramic_mlcc",      # керамические конденсаторы — керамика MLCC
    # партия 3 той же миграции (2026-12-22, issue №3375): точные субстанции
    # с подтверждением вариантами карточек-целей
    "kevlar_49": "25035-37-4",                 # Kevlar 49 — марка PPTA-волокна (вариант ppta-volokno-kevlar; подтверждено карточкой aramidnyi_kompozit: «Kevlar 29/49, Twaron — волокно 25035-37-4»)
    "cfrp_t800s": "karbon",                    # CFRP T800S — углепластик (марка волокна Toray; вариант cfrp-laminat карточки karbon)
    "cfrp_t1100g": "karbon",                   # CFRP T1100G — углепластик (марка волокна Toray TORAYCA; вариант cfrp-laminat)
    # партия 4 той же миграции (2026-12-22, issue №3375): формы субстанций —
    # карточки удалены, субстанции покрыты карточками/заглушками материалов
    "cnt_volokno": "308068-56-6",               # CNT-волокно (прядь) — форма субстанции CNT (прецедент mwcnt/swcnt)
    "peek_volokno": "31694-16-3",               # PEEK-волокно — форма субстанции PEEK
    "pcm_thermal": "cacl2_6h2o",                # PCM (CaCl₂·6H₂O, антарктицит) — субстанция = заглушка cacl2_6h2o
    "epotek_301_2": "epotek_301-2",             # EPO-TEK 301-2 — карточка материалов (дефисный стем; вариант epotek3012-otverzhdennyi закрывает ссылку sic_mosfet)
    "silicone_textile_composite": "silicone-textile_composite",  # силикон-текстиль композит — карточка материалов (дефисный стем)
    # партия CN-2 слияния стем-дублей имени (issue №3375, 2026-12-26): заглушки
    # natriya_gidroksid/etanol удалены — одна субстанция одна карточка (директива
    # 2026-12-06, прецедент партии слияния по CAS); остаточные упоминания стемов
    # (комментарии слияния в карточках 1310-58-3/67-56-1) и будущие ссылки
    # резолвятся в заполненные CAS-карточки
    "natriya_gidroksid": "1310-73-2",         # NaOH — стем-имя → карточка CAS
    "etanol": "64-17-5",                      # этанол — стем-имя → карточка CAS
    # партия CN-3 слияния именных дубликатов (issue №3375, 2026-12-26): заглушки
    # nerzhaveiushaia_stal_316/lipf6 удалены — ссылки их карточек-источников
    # переключены на существующие канонические карточки; алиасы страхуют
    # будущие ссылки (прецеденты stainless_steel_316/anticorrosive_steel)
    "nerzhaveiushaia_stal_316": "ss_316l",    # нерж. 316 — та же субстанция, что 316L
    "lipf6": "lipf6_ec_dmc",                  # LiPF6 — электролит EC/DMC (карточка-стандарт Li-ion)
    # партия CN-4 (issue №3375, 2026-12-26): стем оболочки Galinstan в материалах — имя
    # ИЗДЕЛИЯ (izdelie_zhidkometallicheskaya_obolochka_galinstan), не вещества; материал
    # домена — композит zhidkometallicheskii_elastomer (полнота состава карточки изделия:
    # «состав и свойства — домен карточки материала zhidkometallicheskii_elastomer»);
    # материал-заглушка удалена, прецедент liquid_metal_polyalloy
    "zhidkometallicheskaya_obolochka_galinstan": "zhidkometallicheskii_elastomer",  # оболочка — композит жидкий металл+эластомер
    # партия CN-6 (issue №3375, 2026-12-26): заглушка ptfe_kompozit_vtulki — пустой
    # дубль имени заполненной карточки-формы DU (тело удалённой карточки-формы
    # называло себя «PTFE-композит втулки (DU)» — то же, что ptfe_kompozit_du_vtulki);
    # обе — сироты миграции партии 4 без машиночитаемых ссылок
    "ptfe_kompozit_vtulki": "ptfe_kompozit_du_vtulki",  # PTFE-композит втулки — карточка DU
    # фикс партии CN-8 (issue №3375, 2026-12-26): заглушка beryllium_copper — дубль имени
    # заполненной карточки becu (верифицировано, C17200, mono+poly); дубликат-карточка,
    # созданный партией CN-8, удалён; стем альтернатив фосфорной бронзы переключён на becu
    "beryllium_copper": "becu",               # BeCu C17200 — карточка becu
}

# родительские ключи YAML, под которыми живут списки ссылок на материалы
PARENT_KEYS = {
    "материалы_частей",                 # BOM изделия/части (§12.6)
    "материалы_для_процесса",           # материалы процесса в части и технологии
    "типичные_материалы_процесса",      # вариант написания в старых карточках
    "типичные_материалы_для_процесса",
    "наследуемые_материалы",            # агрегат по частям (§12.6)
    "материалы",                        # обобщённый список
}
# ключи-спутники, подтверждающие, что «материал: …» — ссылка (а не описание)
COMPANION_KEYS = {"часть", "роль", "форма", "доля_массы", "суммарная_доля_массы",
                  "источники_частей", "форма_хранения"}


def ref_to_stem(ref) -> str:
    """Ссылка → стем файла: нижний регистр, пробелы → _, без префикса material_."""
    s = str(ref).strip().lower().replace(" ", "_").rstrip("._-")
    return s[len("material_"):] if s.startswith("material_") else s


def resolve_alias(stem: str) -> str:
    """Стем → канонический стем по ALIASES (цепочки ограничены глубиной 3)."""
    for _ in range(3):
        nxt = ALIASES.get(stem)
        if not nxt or nxt == stem:
            return stem
        stem = nxt
    return stem


def is_id_shaped(ref) -> bool:
    return bool(ID_RE.match(ref_to_stem(ref)))


def heading_stem(text: str) -> str:
    """Стем заголовка «# <имя>» — публичное имя карточки: заголовок ≠ стем
    файла («# batio3» в 12047-27-7.md, «# ptfe» в 9002-84-0.md). Пусто, если
    заголовок не id-подобный («# Активированный уголь …» — свободный текст)."""
    m = re.search(r"^# (.+)$", text, re.M)
    if not m:
        return ""
    h = ref_to_stem(m.group(1))
    return h if ID_RE.match(h) else ""


def backtick_stem(tok: str) -> str:
    """Токен из бэктиков → стем: `путь/id.md` → последний сегмент пути,
    суффикс .md и префикс material_ отрезаются (см. ref_to_stem)."""
    t = tok.strip().lower()
    if "/" in t:
        t = t.rsplit("/", 1)[-1]
    if t.endswith(".md"):
        t = t[:-3]
    return ref_to_stem(t)


def iter_analog_bodies(text: str):
    """Тела альтернативных разделов «## …» (заголовок матчит ANALOG_TITLE_RE:
    «Аналоги и заменители» и вариации) — до следующего заголовка уровня 2."""
    heads = [(m.start(), m.end()) for m in HEADING2_RE.finditer(text)]
    for i, (s, e) in enumerate(heads):
        if ANALOG_TITLE_RE.search(text[s:e]):
            end = heads[i + 1][0] if i + 1 < len(heads) else len(text)
            yield text[e:end]


def walk_struct_refs(node, parent_key: str, out: list):
    """Рекурсивный обход front matter: словари с ключом «материал» — ссылки.

    Условие: значение id-подобное И (родительский ключ из PARENT_KEYS
    или в словаре есть ключ-спутник). Свободный текст («Ti-6Al-4V (Grade 5)»)
    отсекается проверкой формы id.
    """
    if isinstance(node, dict):
        if "материал" in node and isinstance(node["материал"], (str, int, float)):
            ref = str(node["материал"]).strip()
            if ref and is_id_shaped(ref) and (
                    parent_key in PARENT_KEYS or (COMPANION_KEYS & set(node.keys()))):
                out.append({"ref": ref, "поле": parent_key or "материал",
                            "часть": str(node.get("часть") or "")})
        for key, val in node.items():
            if key == "материал":
                continue
            walk_struct_refs(val, str(key), out)
    elif isinstance(node, list):
        for item in node:
            walk_struct_refs(item, parent_key, out)


def scan_zone_files(zone: pathlib.Path, recursive: bool):
    """Карточки зоны: файлы *.md, кроме сводных _*.md (кроме _index.md — карточки)."""
    if not zone.is_dir():
        return []
    it = zone.rglob("*.md") if recursive else zone.glob("*.md")
    return [p for p in sorted(it)
            if not (p.name.startswith("_") and p.name != "_index.md")]


def kesh_sobralki(func):
    """Декоратор-кэш сборщика sobrat_dannye(b) по корню базы (П6, 2026-12-10,
    аудит скриптов — анализ/2026-12-10_анализ_слияния_воркфлоу.md).

    Один прогон ediny_treker.py собирал одни и те же данные 2–3 раза:
    aim/rlz/treq — в build_9/10/11 и дважды внутри mcyc.sobrat_dannye
    (её зовут ediny_treker и build_12); fond_bazy — 2 раза; каскад — 3 раза
    (ediny_treker + 2 раза master_cycle). Мемоизирован был только
    lint_backlog.collect. Результат детерминирован состоянием базы и
    потребителями не мутируется (проверено ревью всех вызовов) — кэш по
    корню безопасен. Слой 1 (baza) — доступен всем сборщикам.
    """
    kesh: dict = {}

    @functools.wraps(func)
    def obertka(b):
        kl = str(b.root)
        if kl not in kesh:
            kesh[kl] = func(b)
        return kesh[kl]

    return obertka


from konstanty import TIPY_UZLOV, ZONY, ZONY_IZDELIYA  # noqa: E402 — канонические карты/enum'ы


# ── дубли YAML-ключей: safe_load молча берёт ПОСЛЕДНЕЕ вхождение —
#    значения первых теряются без следа (инцидент «замаскированных проблем»:
#    108 дублей технологии_частей в копиях реализаций — 3/4 записей молча
#    терялись). Загрузчик с подсчётом дублей на каждом уровне отображений.
# БАЗА ЗАГРУЗЧИКА — C-парсер libyaml (yaml.CSafeLoader, ~10× быстрее
#    Pure-Python SafeLoader: YAML-конструктор — узкое место всех прогонов,
#    cProfile полного прогона трекеров: ~90% времени — PyYAML; wheel PyYAML
#    в GitHub Actions и обычные venv собираются с libyaml). Отсутствие
#    libyaml — прозрачный откат на yaml.SafeLoader без изменения поведения
#    (данные и дубли идентичны; сверено на всех 1968 файлах базы).
_BAZA_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


class _DupeKeyLoader(_BAZA_LOADER):
    """SafeLoader, собирающий дубли ключей (данные — как у safe_load)."""
    def __init__(self, *a, **kw):
        self.dup_keys: list[str] = []
        super().__init__(*a, **kw)


def _construct_mapping_no_dupes(loader, node, deep=False):
    seen: set = set()
    for k_node, _ in node.value:
        key = loader.construct_object(k_node, deep=deep)
        if key in seen:
            loader.dup_keys.append(str(key))
        else:
            seen.add(key)
    return _BAZA_LOADER.construct_mapping(loader, node, deep)


_DupeKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping_no_dupes)


def load_fm_dupes(text: str):
    """front matter → (данные, [дубли ключей]); данные — как у safe_load."""
    loader = _DupeKeyLoader(text)
    try:
        data = loader.get_single_data()
    finally:
        loader.dispose()
    return data, loader.dup_keys


# ── защита от YAML-искажений типов (анализ другого ИИ 2026-12-07, П2;
#    подтверждено кодом): PyYAML (YAML 1.1) молча превращает строковые
#    значения в другие типы — on/off/yes/no → bool, 007 → 7 (восьмеричное),
#    1.0 → float. ИИ-сессия, написавшая `id: on` или `ref: 007`, получает
#    булево/число вместо строки — ссылки на карточку тихо ломаются
#    (str(True)="True", str(7)="7" — стем не резолвится). Инвариант базы:
#    ЗНАЧЕНИЯ ПОЛЕЙ-ССЫЛОК — ВСЕГДА СТРОКИ; числа и булевы легитимны
#    только в свойствах (масса_kg, ии_перепроектирован.статус —
#    сверено сканом 2026-12-08: 610 булевых значений базы — все в
#    не-ссылочных полях, 0 не-строковых id). Нарушение — повреждение
#    (как дубли ключей): файл попадает в broken, Трекер 0 показывает
#    причину; чинится заключением значения в кавычки: id: "007".
SSYLOCHNYE_KLYUCHI = {"id", "родитель", "ref", "технология",
                      "исследовательская_группа"}
SSYLOCHNYE_SPISKI = {"дочерние_части", "модели_в_произведении",
                     "альтернативы", "стандарты"}


def _iskazhenie_tipov(fm) -> str | None:
    """YAML-искажение типа в полях-ссылках → причина повреждения; None — чисто."""
    if not isinstance(fm, dict):
        return None
    id_ = fm.get("id")
    if id_ is not None and not isinstance(id_, str):
        return (f"YAML-искажение типа: id — {type(id_).__name__} {id_!r} "
                "(PyYAML превратил строку в булево/число: id: on → True, "
                "id: 007 → 7; строковые значения ссылок заключайте в кавычки)")

    def walk(node, put: str) -> str | None:
        if isinstance(node, dict):
            for k, v in node.items():
                sled = f"{put}.{k}" if put else str(k)
                if isinstance(v, bool) and k in SSYLOCHNYE_KLYUCHI:
                    return (f"YAML-искажение типа: {sled} — булево {v!r} "
                            "(PyYAML: on/off/yes/no → bool; строковые значения "
                            "ссылок заключайте в кавычки)")
                if k in SSYLOCHNYE_SPISKI and isinstance(v, list):
                    for j, el in enumerate(v):
                        if isinstance(el, bool):
                            return (f"YAML-искажение типа: {sled}[{j}] — булево "
                                    f"{el!r} (PyYAML: on/off/yes/no → bool; "
                                    "строковые значения ссылок заключайте в кавычки)")
                r = walk(v, sled)
                if r:
                    return r
        elif isinstance(node, list):
            for i, el in enumerate(node):
                r = walk(el, f"{put}[{i}]")
                if r:
                    return r
        return None

    return walk(fm, "")


def parse_fm(text: str):
    """front matter из ТЕКСТА файла; (None, причина) при повреждении.

    Выделено из read_fm (2026-12-08, анализ другого ИИ П1 — двойное
    чтение): скан базы читает файл один раз и передаёт текст сюда;
    тело (кэш карточки «text») используется поиском ссылок без повторных
    обращений к диску.

    Дубли YAML-ключей — повреждение (PyYAML молча берёт последнее
    вхождение, значения первых теряются — см. категорию I линт-долга):
    такие файлы попадают в broken и не индексируются, пока дубли
    не устранены. YAML-искажения типов полей-ссылок — повреждение
    (см. _iskazhenie_tipov выше).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "нет «---» в первой строке"
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            try:
                fm, dups = load_fm_dupes("\n".join(lines[1:i]))
                if dups:
                    po: dict[str, int] = {}
                    for k in dups:
                        po[k] = po.get(k, 0) + 1
                    spisok = ", ".join(f"«{k}» × {n}" for k, n in sorted(po.items()))
                    return None, (f"дубликат YAML-ключа — {spisok} (парсер молча "
                                  "берёт последнее вхождение, значения остальных "
                                  "теряются; категория I линт-долга)")
                if fm is not None:
                    iskazhenie = _iskazhenie_tipov(fm)
                    if iskazhenie:
                        return None, iskazhenie
                return fm or {}, None
            except yaml.YAMLError as e:
                return None, f"YAML не парсится: {str(e).splitlines()[0]}"
    return None, "нет закрывающего «---»"


def read_fm(path: pathlib.Path):
    """front matter карточки; (None, причина) при повреждении.

    Обёртка parse_fm: читает файл и парсит его текст. Внутри скана базы
    (Baza) текст читается один раз и хранится в карточке (кэш «text»,
    анализ другого ИИ П1); этот вход — для точечных чтений (трекеры,
    списки).
    """
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as e:
        return None, f"не читается: {e}"
    return parse_fm(text)


def find_minmaxnominal(node, prefix=""):
    """v6: рекурсивный запрет конструкции {min, max, nominal} (одно
    свойство — одно значение). Не флагует легитимные конструкции:
    {min, target} (требования модели), {l, w, h} (габариты),
    {computed_from} (вычислимые агрегаты), пределы {min: {…}, max: {…}}
    (масштабируемость)."""
    found: list[str] = []
    if isinstance(node, dict):
        if set(node.keys()) == {"min", "max", "nominal"}:
            found.append(prefix or "<корень>")
        for k, v in node.items():
            if isinstance(v, (dict, list)):
                found += find_minmaxnominal(v, f"{prefix}.{k}" if prefix else str(k))
    elif isinstance(node, list):
        for i, item in enumerate(node):
            if isinstance(item, (dict, list)):
                found += find_minmaxnominal(item, f"{prefix}[{i}]")
    return found


# ═══════════════════════════ скан базы ═══════════════════════════

class Baza:
    """Скан базы знаний: карточки, повреждённые файлы, индексы ссылок.

    Единый класс для трекеров (issue_trackers.py) и задач взаимосвязей
    (dependency_map.py). Дорогие индексы (id_refs, md_links) строятся
    лениво — при первом обращении: трекерам они не нужны, задачам — да.
    """

    def __init__(self, root: pathlib.Path):
        self.root = root
        self.cards = []        # dict(path, rel, zone, fm, id, тип)
        self.broken = []       # (rel, причина) — повреждённые файлы
        for zone, rec in ZONY:
            zp = root / zone
            if not zp.is_dir():
                continue
            it = zp.rglob("*.md") if rec else zp.glob("*.md")
            for p in sorted(it):
                # _index.md — карточки реализаций моделей (результаты/модели/,
                # единственная рекурсивная зона после уплощения зон изделий
                # 2026-12-04); в плоских зонах _index.md нет — условие
                # вырождается в отсечение сводных списков _*.md
                if p.name.startswith("_") and p.name != "_index.md":
                    continue                                   # сводные списки
                try:
                    text = p.read_text(encoding="utf-8")
                except OSError as e:
                    self.broken.append((p.relative_to(root).as_posix(),
                                         f"не читается: {e}"))
                    continue
                # файл читается ОДИН раз (анализ другого ИИ 2026-12-07, П1 —
                # двойное чтение): front matter и тело (кэш «text») — из
                # одного чтения; поиск ссылок (collect_material_refs,
                # md_links) работает по кэшу, без обращений к диску
                fm, err = parse_fm(text)
                if fm is None:
                    self.broken.append((p.relative_to(root).as_posix(), err))
                    continue
                mid = str(fm.get("id") or "").strip()
                self.cards.append({
                    "path": p,
                    "rel": p.relative_to(root).as_posix(),
                    "zone": zone,
                    "fm": fm,
                    "id": mid if mid and mid != "None" else "",
                    "тип": str(fm.get("тип") or ""),
                    "text": text,
                })
        # индексы
        self.by_rel = {c["rel"]: c for c in self.cards}
        self.by_id = defaultdict(list)      # id → [карточки]: дубли видны (Трекер 0)
        for c in self.cards:
            if c["id"]:
                self.by_id[c["id"]].append(c)
        self._id_refs: dict[str, dict[str, set]] | None = None
        self._md_links: dict[str, set[str]] | None = None

    # ── выборки ──
    def zone(self, *zones) -> list[dict]:
        return [c for c in self.cards if c["zone"] in zones]

    def tip(self, t, zones=None) -> list[dict]:
        return [c for c in self.cards if c["тип"] == t
                and (zones is None or c["zone"] in zones)]

    def in_rezultaty(self, c) -> bool:
        return c["zone"] == "результаты/модели"

    def card_by_id(self, id_: str) -> dict | None:
        """Первая карточка с id (для дубликатов — детально в Трекере 0)."""
        cs = self.by_id.get(id_)
        return cs[0] if cs else None

    # ── Трекер 0 §1–§3: конфликты структуры — ЕДИНОЕ место сбора ──
    # (улучшение 34, фаза 1 — запись владельца 2026-12-19 в
    # «проблемы/нерешенные проблемы.md»: ошибки Трекера 0 не видны
    # ни в одном шаге цикла; сбор вынесен из рендера build_0 сюда —
    # одно место логики, правило 9.1 правил коммитов; потребители —
    # issue_trackers.build_0 (рендер) и master_cycle.py (очередь С0))
    def konflikty_struktury(self) -> dict:
        """§1 повреждённый YAML, §2 конфликты id, §3 рассинхрон id ↔ файл/тип.

        §4–§6 (иерархия BOM, циклы, уровни) остаются в build_0 — они уже
        присутствуют в С5 реестра единого цикла (master_cycle.py).
        """
        # §1 повреждённый front matter (self.broken — скан зон)
        povrezhdenija: list[tuple[str, str]] = list(self.broken)
        # §2 дубликаты id: копии реализаций — штатный механизм (не ошибка),
        # настоящие конфликты — один id у нескольких карточек вне реализаций
        konflikty_id: list[tuple[str, list[dict]]] = []
        kopii_realizacii: list[tuple[str, list[dict], list[dict]]] = []
        for mid, cs in sorted(self.by_id.items()):
            if len(cs) < 2:
                continue
            orig = [c for c in cs if not self.in_rezultaty(c)]
            kopi = [c for c in cs if self.in_rezultaty(c)]
            if kopi and len(orig) <= 1:
                kopii_realizacii.append((mid, orig, kopi))
            else:
                konflikty_id.append((mid, cs))
        # §3 рассинхрон: id ↔ имя файла (плоская зона), тип ↔ префикс id
        ras: list[str] = []
        for c in self.zone("реальные данные/материалы"):
            if c["id"] and c["id"] != f"material_{c['path'].stem}":
                ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ "
                           f"`material_{c['path'].stem}`")
        for c in self.zone("реальные данные/изделия"):
            if not c["id"] or c["тип"] not in TIPY_UZLOV:
                continue
            stem = c["path"].stem
            if c["тип"] == "изделие":
                if c["id"] != f"izdelie_{stem}":
                    ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ "
                               f"`izdelie_{stem}`")
            elif c["id"] != "часть_" + stem.replace("_часть_", "_", 1):
                ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ `часть_` "
                           f"из `{stem}` (конвенция "
                           "`<изделие>_часть_<имя>.md`)")
            if c["тип"] == "изделие" and c["id"].startswith("часть_"):
                ras.append(f"- `{c['rel']}`: тип `изделие`, а id "
                           f"`{c['id']}` — часть без декомпозиции")
            if c["тип"] == "часть" and c["id"].startswith("izdelie_"):
                ras.append(f"- `{c['rel']}`: тип `часть`, а id "
                           f"`{c['id']}` — изделие")
        return {"povrezhdenija": povrezhdenija,
                "konflikty_id": konflikty_id,
                "kopii_realizacii": kopii_realizacii,
                "rassinhron": ras}

    # ── стемы: известные ключи по типам (резолвинг ссылок) ──
    def material_stems(self) -> set[str]:
        """Известные материалы: стемы файлов + id (все три зоны материалов)."""
        known = set()
        for zone in ("реальные данные/материалы",
                     "фантастические данные/материалы",
                     "работа и и/материалы"):
            for c in self.zone(zone):
                known.add(c["path"].stem)
                if c["id"]:
                    known.add(ref_to_stem(c["id"]))
        return known

    def tech_stems(self) -> set[str]:
        """Известные технологии: стемы файлов + id."""
        known = set()
        for zone in ("реальные данные/технологии", "работа и и/технологии"):
            for c in self.zone(zone):
                known.add(c["path"].stem)
                if c["id"]:
                    known.add(ref_to_stem(c["id"]))
        return known

    def group_stems(self) -> set[str]:
        """Известные исследовательские группы: стемы, id и id без префикса."""
        known = set()
        for c in self.zone("реальные данные/исследовательские_группы"):
            known.add(c["path"].stem)
            if c["id"]:
                known.add(c["id"])
                known.add(c["id"].removeprefix("group_"))
        return known

    def model_ids(self) -> set[str]:
        return {c["id"] for c in self.tip("модель_SkyNet") if c["id"]}

    # ── живые обратные ссылки на материалы (приоритеты заполнения) ──
    def collect_material_refs(self) -> dict[str, set[str]]:
        """Живые обратные ссылки на материалы: стем → откуда ссылаются.

        Считаются ссылки на ВСЕ материалы (включая существующие карточки —
        для приоритета заполнения стабов); висячие определяются на месте:
        стем не входит в material_stems().
        """
        refs: dict[str, set[str]] = defaultdict(set)

        def add(ref, src_rel):
            stem = ref_to_stem(ref)
            if not stem or not is_id_shaped(ref):
                return
            stem = resolve_alias(stem)
            refs[stem].add(src_rel)

        for zone in ZONY_IZDELIYA:
            for c in self.zone(zone):
                struct: list = []
                walk_struct_refs(c["fm"], "", struct)
                for r in struct:
                    add(r["ref"], c["rel"])
                # кэш «text» — файл уже прочитан сканом (П1); повторных
                # чтений с диска нет
                for m in REF_RE.findall(c["text"].lower()):
                    add(m, c["rel"])
        for zone in ("реальные данные/технологии", "работа и и/технологии",
                     "реальные данные/материалы", "работа и и/материалы"):
            for c in self.zone(zone):
                struct = []
                walk_struct_refs(c["fm"], "", struct)
                for r in struct:
                    add(r["ref"], c["rel"])
                own = str((c["fm"] or {}).get("id") or "")
                for m in REF_RE.findall(c["text"].lower()):
                    if ref_to_stem(m) != ref_to_stem(own):
                        add(m, c["rel"])
        # 2026-12-09 (аудит соответствия — «не попадающие в единый цикл
        # очереди»): используемые_материалы реализаций (результаты/
        # модели) прежде не сканировались — 33 висячих стема (400+
        # ссылок) не попадали в приоритет заполнения Б2/Трекера 1 и
        # висячие Трекера 3 (граф зависимостей их видел — ребро 6
        # cascade_invalidate.py). Сканируются ТОЛЬКО используемые_
        # материалы: используемые_изделия/технологии — не материалы
        # (их стемы иначе ложно попадут в «материалы без карточек»
        # Трекера 3), базовая_модель — модель. Тела не сканируются:
        # машиночитаемое поле — единственный источник. Заглушки
        # sync_materials.py из реализаций НЕ создаются (часть ссылок —
        # устройства в поле материалов: gps_ins_an_vsn_8… — курирование:
        # карточка по 3.1, алиас ALIASES или правка поля; Т03).
        for c in self.zone("результаты/модели"):
            for m in (c["fm"] or {}).get("используемые_материалы") or []:
                add(m, c["rel"])
        return refs

    # ── индексы ссылок (лениво: нужны только задачам взаимосвязей) ──
    @property
    def id_refs(self) -> dict[str, dict[str, set]]:
        """Ключ → {файл-источник: {поля front matter/тела}} (обратные
        ссылки id/stem-ключей)."""
        if self._id_refs is None:
            self._id_refs = {}
            for c in self.cards:
                for key, fields in self.collect_refs(c).items():
                    self._id_refs.setdefault(key, {}).setdefault(c["rel"], fields)
        return self._id_refs

    @property
    def md_links(self) -> dict[str, set[str]]:
        """md-ссылки тел карточек: цель (repo-относительный путь) → источники."""
        if self._md_links is None:
            self._md_links = {}
            RE_MD = re.compile(r"\]\(([^)#\s]+?\.md)\)")
            for c in self.cards:
                # кэш «text» — файл уже прочитан сканом (П1, без повторных
                # чтений с диска); ошибки чтения невозможны (скан отсеял)
                for m in RE_MD.finditer(c["text"]):
                    t = m.group(1)
                    if t.lower().startswith(("http://", "https://", "/")):
                        continue
                    tgt = (c["path"].parent / t).resolve()
                    try:
                        rel = tgt.relative_to(self.root.resolve()).as_posix()
                    except ValueError:
                        continue                   # за пределами базы
                    self._md_links.setdefault(rel, set()).add(c["rel"])
        return self._md_links

    # ── ссылки одного файла: ключ → {поле front matter/тела} ──
    def collect_refs(self, c: dict) -> dict[str, set[str]]:
        out: dict[str, set[str]] = {}
        fm = c["fm"]
        izdelie = c["zone"] in ZONY_IZDELIYA

        def add(key: str, pole: str):
            if key:
                out.setdefault(key, set()).add(pole)

        if izdelie:
            for ch in fm.get("дочерние_части") or []:
                add(str(ch), "дочерние_части")
            par = str(fm.get("родитель") or "")
            if par not in ("", "None", "null"):
                add(par, "родитель")
            # материалы и технологии — стемы (резолвинг как в трекере 3)
            struct: list = []
            walk_struct_refs(fm, "", struct)
            for r in struct:
                stem = ref_to_stem(str(r["ref"]))
                if stem:
                    add(resolve_alias(stem), "материалы (BOM/процессы)")
            for tp in fm.get("технологии_частей") or []:
                t = str(tp.get("технология") or "")
                if t and is_id_shaped(t):
                    add(ref_to_stem(t).removeprefix("tekhnologia_"),
                        "технологии_частей")
            g = str(fm.get("исследовательская_группа") or "")
            if g not in ("", "None", "null", "требует_верификации") \
                    and is_id_shaped(g):
                add(g, "исследовательская_группа")
        if c["zone"] == "фантастические данные/произведения":
            for m in fm.get("модели_в_произведении") or []:
                add(str(m), "модели_в_произведении")
        return out

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (R11, волна С0 — директива полного подбора, issue №3375): пересмотрен против шаблоны/шаблон_материала.md (правка — конвенция заполнения поля «альтернативы»: аналоги без карточек указываются стемами, заглушки §15a.2; стандарты не отсекают ИИ-альтернативы; поля и версия_схемы не менялись) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): пересмотрен против правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)) — анализ: правка алгоритма — раздел 4.0 (описание С0 без разделов тела) и konstanty.py STADIYA_SOIZMENENY: конвейеры карточек, структура шаблонов и обязательные поля не менялись (перераспределение очередей между стадиями — логика master_cycle.py, не шаблоны и не карточки) — правки не требуются.
