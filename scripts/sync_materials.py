#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-08 (волна консолидации статуса, звено 2/R11/R12): пересмотрен против алгоритмы/00_единый_алгоритм.md (§1.5/§5.1 — единый трекер ediny_treker.py, аудиты cascade_invalidate.py) — реализуемые конвейеры и зашитые структуры не затронуты, изменений не требуется.
# 2026-12-08 (волна «соизменения не накапливаются», запрос пользователя:
#   «проверь, мне кажется, что соизменения при работе с трекером 12
#   не происходят, а накапливаются»): пересмотрен против
#   алгоритмы/00_единый_алгоритм.md и шаблонов (звено 2 «алгоритмы ↔
#   скрипты» и R11 — потребитель шаблонов) — реализуемые конвейеры и
#   зашитые структуры соответствуют, изменений не требуется.
# 2026-12-07 (единый алгоритм — запрос пользователя: «вместо множества алгоритмов создай 1 и оптимизируй его; разделы Б1–Б3 должны быть между разделами С4–С7; замени существующие алгоритмы на 1 общий на GitHub»):
#   пересмотрен вместе с шаблоны/ (комментарии пересмотра против
#   алгоритмы/00_единый_алгоритм.md — 18 файлов 00–17 объединены в один)
#   и scripts/konstanty.py (EDINYI_TSIKL: фундамент Б1–Б3 между С5 и С6):
#   структура шаблонов и правила этого скрипта не изменились — правок
#   не требуется (подтверждение пересмотра — этим коммитом).
# 2026-12-04 (плоские изделия, запрос пользователя): пересмотрен по
# «файлы изделий и их частей нужно переместить в 1 папку и автоматически
# переименовать файлы» — ВНЕСЕНО соизменение: сбор карточек-компонентов —
# по полю подсистема=компоненты плоской зоны изделий (изделия/компоненты/
# <класс>/<имя>/ упразднены миграцией migrate_ploskie_izdeliya.py; класс —
# в дополнительные.класс_компонента); scan_zone_files — без изменений
# (рекурсивность зон — из konstanty.KARTA_ZON, зоны изделий плоские).
# 2026-12-04 (поле альтернативы, запрос пользователя): в шаблон_материала.md
#   добавлено опц. YAML-поле «альтернативы» (машиночитаемый перечень
#   аналогов/заменителей: KAS-номер или стем файла) — соизменение ВНЕСЕНО:
#   зона 2в дополнена сбором значений этого поля (тот же проход по файлам:
#   front matter уже прочитан); поле читает и ai_improvements.py (очередь
#   кандидатов ИИ-улучшений изделий, алгоритм 13) — перечню больше НЕ
#   нужно разбирать бэктики текста раздела «Аналоги и заменители».
# 2026-12-04 (альтернативы, соизменение шаблона): раздел «Аналоги и
# заменители» шаблона материала дополнен конвенцией машиночитаемых ссылок —
# соизменение ВНЕСЕНО: сбор зоны 2в расширен бэктик-токенами альтернативных
# разделов (`id`, `id.md`, `путь/id.md`) + id-подобные заголовки карточек
# («# batio3» в 12047-27-7.md — заголовок ≠ стем файла) резолвятся как
# публичные имена; read_frontmatter разложен на parse_frontmatter(text) —
# текст карточки читается один раз (быстродействие; поведение то же).
# 2026-12-04 (R11, синхронизация+быстродействие): пересмотрен против
# шаблон_материала.md/шаблон_ии_улучшения.md (правки ссылок — комментарий-только)
# — соизменение ВНЕСЕНО: read_frontmatter переведён с yaml.safe_load на
# C-парсер libyaml (~10× быстрее Pure-Python; данные идентичны, откат на
# SafeLoader при отсутствии libyaml — без изменения поведения).
# 2026-12-03 (правило null, R11): пересмотрен против шаблоны/шаблон_материала.md после добавления примечания директивы «нет данных ≠ ответ» к правилу null — соизменений не требуется: заглушки касаются полей id/cas/класс — примечание к правилу null на структуру заглушек не влияет.
"""SkyNet — синхронизация зоны материалов со ссылками базы знаний.

Список материалов (`_список_материалов.md`) строится `scripts/generate_lists.py`
из КАРТОЧЕК `реальные данные/материалы/*.md`. Этот скрипт дополняет зону материалов
карточками, на которые ССЫЛАЮТСЯ другие карточки базы, но которых ещё нет (§15a.2):

  • изделия и части (плоские зоны с 2026-12-04: `реальные данные/изделия/*.md`,
    `работа и и/изделия/*.md` — <имя>.md и <изделие>_часть_<имя>.md):
      - `материалы_частей[].материал`                     — BOM части (F26, F62)
      - `технологии_частей[].материалы_для_процесса[].материал`
      - `наследуемые_материалы[].материал`
      - ссылки вида `material_<имя>` в тексте карточки     — «смотри …»
  • технологии (`реальные данные/технологии/*.md`, `работа и и/технологии/*.md`):
      - `материалы_для_процесса[].материал`, `типичные_материалы_для_процесса[].материал`
      - ссылки вида `material_<имя>` в тексте карточки
  • альтернативы и аналоги материалов (`реальные данные/материалы/*.md`,
    `работа и и/материалы/*.md`):
      - YAML-поле «альтернативы» — машиночитаемый перечень (шаблон v10.3,
        запрос 2026-12-04): значения — KAS-номер или стем файла; карточки
        нет → пустой шаблон (§15a.2);
      - ссылки вида `material_<имя>` в front matter и теле карточки
        (разделы «Аналоги и заменители», альтернативы применения, «см. …»);
      - машиночитаемые ссылки в бэктиках в альтернативных разделах тела
        (заголовок «## …» содержит «аналог», «заменител» или «альтернатив»;
        конвенция шаблона материала): `` `id` ``, `` `id.md` ``,
        `` `путь/id.md` `` — одиночный id-подобный токен; карточки нет →
        пустой шаблон (id-подобные заголовки карточек «# batio3» считаются
        публичными именами — заголовок ≠ стем файла, дубль не создаётся).

Для КАЖДОЙ ссылки без карточки автоматически создаётся пустой шаблон
`реальные данные/материалы/<имя>.md` (`статус: пустой_шаблон`, класс по умолчанию
`прочее`) с обратными ссылками — в каких карточках и в каких полях материал
упомянут. Затем `scripts/generate_lists.py` включает шаблон в список материалов:
список дополняется автоматически, «висячих» ссылок в BOM не остаётся.

В CI конвейер встроен в `.github/workflows/update-lists.yml` (пуш карточек →
синхронизация → генерация списков → коммит). Скрипт идемпотентен: повторный
запрос ничего не меняет.

Использование:
  python3 scripts/sync_materials.py [КОРЕНЬ]          # создать пустые шаблоны
  python3 scripts/sync_materials.py --check [КОРЕНЬ]  # только отчёт, без записи
                                                       # (код выхода 1 — есть пробелы)
"""
from __future__ import annotations

import datetime as _dt
import pathlib
import re
import sys

import yaml

# C-парсер libyaml (~10× быстрее Pure-Python safe_load — YAML-парсинг
# доминирует в полных прогонах по всем ~2000 карточкам; откат на SafeLoader
# при отсутствии libyaml, данные идентичны)
_YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

TODAY = _dt.date.today().isoformat()
GENERATOR = "scripts/sync_materials.py"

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

# Подтверждённые синонимы ссылок → канонические карточки (образец: migrate_aliases.py
# старой системы; пары «старая система» помечены). Ссылка-синоним НЕ создаёт
# пустой шаблон, а резолвится в каноническую карточку; если канонической
# карточки тоже нет — шаблон создаётся для канонического имени.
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
    "nafion_117": "nafion",                   # Nafion 117 — марка/толщина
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


def parse_frontmatter(text: str):
    """YAML front matter из текста карточки (блок между 1-й и 2-й строкой
    «---»); None при ошибке формата. Выделен из read_frontmatter — текст
    читается один раз и используется повторно (заголовок, REF_RE, разделы)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            try:
                return yaml.load("\n".join(lines[1:i]),
                                 Loader=_YAML_LOADER) or {}
            except yaml.YAMLError:
                return None
    return None


def read_frontmatter(path: pathlib.Path):
    """YAML front matter карточки по пути; None при ошибке чтения."""
    try:
        return parse_frontmatter(path.read_text(encoding="utf-8"))
    except OSError:
        return None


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


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check_only = "--check" in sys.argv
    root = pathlib.Path(args[0]).resolve() if args else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    mat_dir = root / "реальные данные" / "материалы"

    # ── 1. существующие материалы: стемы файлов + id карточек + публичные
    #       имена (id-подобные заголовки «# batio3» — заголовок ≠ стем файла)
    known: set[str] = set()
    for p in scan_zone_files(mat_dir, recursive=False):
        known.add(p.stem)
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text) or {}
        mid = str(fm.get("id") or "")
        if mid:
            known.add(mid)
            known.add(ref_to_stem(mid))
        h = heading_stem(text)          # публичное имя — дубль не создаётся
        if h:
            known.add(h)
    n_cards = len(scan_zone_files(mat_dir, recursive=False))
    # фантастические (canon) материалы и обёртки §12.7 (работа и и/материалы) —
    # не «висячая» ссылка: карточка существует, пустой шаблон не создаём
    for zone in (root / "фантастические данные" / "материалы",
                 root / "работа и и" / "материалы"):
        for p in scan_zone_files(zone, recursive=False):
            known.add(ref_to_stem(p.stem))
            fm_w = read_frontmatter(p) or {}
            wid = str(fm_w.get("id") or "")
            if wid:
                known.add(wid)
                known.add(ref_to_stem(wid))
    # карточки-компоненты (материал-подобные, подсистема=компоненты; до
    # уплощения 2026-12-04 жили в изделия/компоненты/<класс>/<имя>/, теперь —
    # плоские файлы; класс — в дополнительные.класс_компонента) — не
    # материалы, но содержат описание материала; в шаблоне даём ссылку
    # для заполнения
    komponenty: dict[str, str] = {}
    izd_zone = root / "реальные данные" / "изделия"
    if izd_zone.is_dir():
        for p in sorted(izd_zone.glob("*.md")):
            if p.name.startswith("_"):
                continue
            fm_k = read_frontmatter(p) or {}
            if str(fm_k.get("подсистема")) != "компоненты":
                continue
            komponenty.setdefault(p.stem, str(p.relative_to(root)))
            kid = ref_to_stem(str(fm_k.get("id") or ""))
            if kid:
                komponenty.setdefault(kid, str(p.relative_to(root)))

    # ── 2. сбор ссылок ──────────────────────────────────────────────────────
    refs: dict[str, list[dict]] = {}   # стем → откуда ссылаются
    resolved: dict[str, str] = {}      # синоним → канонический (для диагностики)

    def add_ref(ref: str, источник: pathlib.Path, поле: str, часть: str = ""):
        stem = ref_to_stem(ref)
        if not stem or not is_id_shaped(ref):
            return
        if stem in known or ref in known:
            return
        canon = resolve_alias(stem)
        if canon != stem:
            resolved[stem] = canon
            if canon in known:
                return                       # каноническая карточка есть
            stem = canon                    # иначе — шаблон для канонического имени
        if stem in known:
            return
        place = {"файл": str(источник.relative_to(root)), "поле": поле, "часть": часть}
        lst = refs.setdefault(stem, [])
        if place not in lst:
            lst.append(place)

    # 2а. изделия и части: структурные ссылки BOM + material_* в тексте
    for zone in (root / "реальные данные" / "изделия", root / "работа и и" / "изделия"):
        for p in scan_zone_files(zone, recursive=True):
            fm = read_frontmatter(p)
            if fm is None:
                continue
            struct: list = []
            walk_struct_refs(fm, "", struct)
            for r in struct:
                add_ref(r["ref"], p, r["поле"], r["часть"])
            for m in REF_RE.findall(p.read_text(encoding="utf-8").lower()):
                add_ref(m, p, "ссылка в тексте")

    # 2б. технологии: материалы процессов + material_* в тексте
    for zone in (root / "реальные данные" / "технологии", root / "работа и и" / "технологии"):
        for p in scan_zone_files(zone, recursive=False):
            fm = read_frontmatter(p)
            if fm is None:
                continue
            struct: list = []
            walk_struct_refs(fm, "", struct)
            for r in struct:
                add_ref(r["ref"], p, r["поле"])
            for m in REF_RE.findall(p.read_text(encoding="utf-8").lower()):
                add_ref(m, p, "ссылка в тексте")

    # 2в. альтернативы/аналоги материалов: material_* в тексте карточек
    #     материалов + машиночитаемые ссылки в бэктиках из альтернативных
    #     разделов («Аналоги и заменители» и вариации — ANALOG_TITLE_RE):
    #     `id`, `id.md`, `путь/id.md` (конвенция шаблона материала) +
    #     YAML-поле «альтернативы» (машиночитаемый перечень — запрос
    #     2026-12-04, тот же проход: front matter уже прочитан)
    for zone in (mat_dir, root / "работа и и" / "материалы"):
        for p in scan_zone_files(zone, recursive=False):
            text = p.read_text(encoding="utf-8")
            fm = parse_frontmatter(text) or {}
            own = str(fm.get("id") or "")
            for m in REF_RE.findall(text.lower()):
                if ref_to_stem(m) == ref_to_stem(own):
                    continue          # карточка ссылается на себя
                add_ref(m, p, "альтернатива/аналог")
            for ref in fm.get("альтернативы") or []:
                ref = str(ref).strip()
                if not ref or ref_to_stem(ref) == ref_to_stem(own):
                    continue          # пусто / карточка ссылается на себя
                add_ref(ref, p, "альтернативы (YAML-поле)")
            for body in iter_analog_bodies(text):
                for tok in BACKTICK_RE.findall(body):
                    stem = backtick_stem(tok)
                    if not stem or not ID_RE.match(stem):
                        continue      # не id-подобная ссылка
                    if stem == ref_to_stem(own):
                        continue      # карточка ссылается на себя
                    add_ref(stem, p, "альтернатива/аналог")

    # ── 3. отчёт и создание пустых шаблонов ─────────────────────────────────
    print(f"Материалов в зоне: {n_cards}; ссылок без карточки: {len(refs)}")
    if resolved:
        print(f"Синонимы → канонические карточки: {len(resolved)}")
        for syn, canon in sorted(resolved.items())[:20]:
            print(f"    {syn} → {canon}")
        if len(resolved) > 20:
            print(f"    … всего {len(resolved)}")
    if not refs:
        print("СИНХРОНИЗАЦИЯ: пробелов нет — все ссылки ведут на карточки")
        return 0

    created, skipped = [], []
    for stem in sorted(refs):
        if len(stem) > 80:
            skipped.append(stem)
            continue
        places = refs[stem]
        if check_only:
            continue
        komponent = komponenty.get(stem)
        (mat_dir / f"{stem}.md").write_text(stub_text(stem, places, komponent),
                                           encoding="utf-8")
        created.append(stem)

    for stem in sorted(refs)[:60]:
        n = len(refs[stem])
        first = refs[stem][0]
        print(f"  ? {stem} — {n} ссылок, например: {first['файл']} ({first['поле']})")
    if len(refs) > 60:
        print(f"  … всего {len(refs)}")

    if check_only:
        print(f"ПРОВЕРКА: {len(refs)} материалов упомянуты без карточки — "
              f"запустите без --check для создания пустых шаблонов")
        return 1
    if skipped:
        print(f"  ! пропущено (имя длиннее 80): {', '.join(skipped)}")
    print(f"Создано пустых шаблонов: {len(created)} → реальные данные/материалы/")
    print("Далее: python3 scripts/generate_lists.py (списки включат новые карточки)")
    return 0


def stub_text(stem: str, places: list[dict], komponent: str | None = None) -> str:
    """Пустой шаблон карточки материала по мотивам шаблоны/шаблон_материала.md (v10.3)."""
    lines_refs = []
    for pl in places[:40]:
        part = f", часть `{pl['часть']}`" if pl.get("часть") else ""
        lines_refs.append(f"- `{pl['файл']}` — {pl['поле']}{part}")
    if len(places) > 40:
        lines_refs.append(f"- … ещё {len(places) - 40} ссылок")
    body_refs = "\n".join(lines_refs)
    section_komp = ""
    if komponent:
        section_komp = f"""
## Родственная карточка (компонент)

В базе есть карточка-компонент с данным материалом — использовать её данные при
заполнении: [`{komponent}`]({pathlib.Path(komponent).as_posix()})
"""

    return f"""---
id: material_{stem}
cas: null                        # авто-заглушка: заполнить при извлечении (номер N-N-N или причина «нет данных ≠ ответ»)
тип: материал
класс: прочее                    # авто: класс не установлен при создании — уточнить
химический_состав: null          # заполнить (реальный состав; НЕ выдумывать)
исследовательская_группа: требует_верификации
стандарты: []
структурные_варианты:            # авто-заглушка F5: один неопределённый вариант до заполнения
  - id: {stem}-nezapolnen        # авто: заменить фактическими вариантами (id = <имя>-<структура>)
    вариант: не_определён
    основной: да
    существует: да
    описание: 'авто-заглушка: заполнить структурную форму материала'
метаданные:
  версия_схемы: 10.3
  версия_данных: реальная
  реальность: реальный
  доступность_tlr: null
  статус: пустой_шаблон          # заполнить: извлечено | верифицировано | оптимизировано
  ии_перепроектирован: нет
  источник:
    тип: вывод_ии
    разбор: автоссылка           # карточка создана автоматически из ссылок базы
    url: null
    проверено: null
  создано: {TODAY}
  обновлено: {TODAY}
---

# {stem} (пустой шаблон)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Карточка — авто-заглушка: числовых значений пока нет, заполнить по шаблону v10.3.

> **Пустой шаблон, создан автоматически** скриптом `{GENERATOR}`:
> материал упомянут в других карточках базы, но карточки с данными ещё нет.
> Заполните по `шаблоны/шаблон_материала.md` (v10.3) и смените
> `метаданные.статус`: `пустой_шаблон` → `извлечено`.

## Упомянут в (обратные ссылки, авто)

{body_refs}
{section_komp}
## Чек-лист заполнения

- [ ] `класс`: заменить `прочее` на фактический (металл|сплав|керамика|композит|полупроводник|полимер|радиоизотоп|газ|жидкость|углерод|электролит|ионная_жидкость|кристаллогидрат|прочее — enum 14, v10.2; синхронно с `KLASSY_MATERIALOV` в check_cards.py, правило R11)
- [ ] `cas`: заполнить (номер N-N-N или null с причиной — директива «нет данных ≠ ответ»)
- [ ] `структурные_варианты`: заменить авто-вариант `nezapolnen` фактическими: ≥1 вариант, ровно один `основной: да` (F5)
- [ ] свойства варианта: механические/термические/электрические + `химическая_стойкость` (v10.3: 9 сред — значения ТОЛЬКО ЧИСЛА 0–5, НЕ текст; миграция высокая→4, средняя→3, низкая→1, нестойкий→0)
- [ ] `экономика` варианта: `цена_usd_kg`, `форма_поставки`
- [ ] `исследовательская_группа`: верифицировать
- [ ] `метаданные.статус`: `пустой_шаблон` → `извлечено`
"""


if __name__ == "__main__":
    sys.exit(main())
