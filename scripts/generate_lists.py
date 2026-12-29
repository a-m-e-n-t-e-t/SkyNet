# 2026-12-17 (волна С0 — замыкание после партии 4 «вещества без CAS», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5 — извлечение CAS единым хелпером _cas_fm и очередь веществ без CAS — fond_bazy.py) — анализ: конвейеры и CLI этого скрипта от очереди веществ без CAS не зависят — правки не требуются.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — равные даты после fix CI, issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (конвенция ссылок «§»→«раздел N.N» — стиль, содержание не затронуто) — анализ: конвейеры и CLI этого скрипта от стиля ссылок не зависят — правки не требуются.
# 2026-12-24 (партия AE — улучшение №25/№29 реестра, соизменение R11/R12, issue №3375): поле шапки списков версия_схемы → версия_списка (термин У2 глоссария AGENTS.md: версия_списка — сводным спискам, версия_схемы — только карточкам), значения сведены к 1.1 (было: списки 1.0, реестр 1.1 — рассинхрон с шаблонами v1.1); шаблоны списков соизменены тем же коммитом; чтений поля скриптами нет (Трекер 4 — счётчики/обновлено)
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-15 (волна С0 — равные даты звеньев, issue №3375): пересмотрен против алгоритмы/00_единый_алгоритм.md после расширения enum классов материалов (+ «липид», партия Б2) — анализ: конвейер и структуры этого скрипта от enum класса материалов не зависят — правки не требуются
# 2026-12-15 (волна Б2 — расширение enum классов, issue №3375): пересмотрен вместе с шаблоном материала и шаблоном списка материалов (+ значение «липид» — классы веществ-липидов LNP: холестерин/DSPC/ALC-0315/ALC-0159; версия_схемы не меняется — прецедент опц. полей 2026-12-14) — анализ: секция «липид» списка материалов — автогенерация по KLASSY_MATERIALOV уже перегенерирована (прогон --check: актуально) — соизменений логики не требуется
# 2026-12-15 (волна С0 — соизменение после фикса очереди С6 в
#   master_cycle.py, issue №3375): пересмотрен против
#   алгоритмы/00_единый_алгоритм.md (уточнение очереди С6 «процент < 100»
#   + порядок EDINYI_TSIKL в шапке) — анализ: сводные списки зон не зависят от очередей стадий и порядка EDINYI_TSIKL — соизменений логики
#   не требуется
# 2026-12-14 (волна С0 — дрейф схемы, R11/R12, issue №3375): пересмотрен вместе с 10 карточными шаблонами (добавлено опц. поле «проверка_на_галлюцинации» — отдельный цикл проверки на галлюцинации, не цикл свежести; дрейф Трекера 7 §3 закрыт) — анализ: сводные списки поле не включают (структура списков не менялась)
# 2026-12-08 (Job ID 565515 «Оптимизация автоматизации» — звено 2
#   «алгоритмы ↔ скрипты», пересмотр против правки §2.10 единого алгоритма):
#   из блока инструкций валидации §2.10 удалена строка несуществующего
#   scripts/pre-commit-hook.py (скрипта нет с 78cd9c161); списки и сверка --check от блока §2.10 не зависят —
#   правки не требуются.

# 2026-12-08 (волна «правильный порядок выполнения» — звено 2 «алгоритмы ↔
#   скрипты»): пересмотрен против алгоритмы/00_единый_алгоритм.md (§10, п. 12)
#   — правки не требуются, потому что: волна изменила тексты автоматики
#   (issue_trackers.py/ediny_treker.py) и карту звена 2 (dependency_map.py);
#   структура 14 списков и реестра не менялась, формат записей — §5.1
#   без изменений.
# 2026-12-08 (волна консолидации статуса, звено 2/R11/R12): пересмотрен против алгоритмы/00_единый_алгоритм.md (§1.5/§5.1 — единый трекер ediny_treker.py, аудиты cascade_invalidate.py) — реализуемые конвейеры и зашитые структуры не затронуты, изменений не требуется.
# 2026-12-08 (волна «соизменения не накапливаются», запрос пользователя:
#   «проверь, мне кажется, что соизменения при работе с трекером 12
#   не происходят, а накапливаются»): пересмотрен против
#   алгоритмы/00_единый_алгоритм.md и шаблонов (звено 2 «алгоритмы ↔
#   скрипты» и R11 — потребитель шаблонов) — реализуемые конвейеры и
#   зашитые структуры соответствуют, изменений не требуется.
# 2026-12-07 (единый алгоритм — запрос пользователя: «вместо множества алгоритмов создай 1 и оптимизируй его (порядок выполнения, дублирование и так далее); одна из проблем — разделы Б1–Б3 должны быть между разделами С4–С7; замени существующие алгоритмы на 1 общий на GitHub»):
#   соизменён вместе с алгоритмы/ (18 файлов 00–17 объединены в
#   00_единый_алгоритм.md; соответствие старых номеров — раздел 0) и
#   scripts/konstanty.py (EDINYI_TSIKL: фундамент Б1–Б3 перенесён внутрь
#   цикла — между С5 и С6; поля «алгоритмы» стадий → 00_единый_алгоритм.md).
# 2026-12-04 (плоские изделия, запрос пользователя): пересмотрен по
# «файлы изделий и их частей нужно переместить в 1 папку и автоматически
# переименовать файлы (формат имени файла части <имя_изделия>_часть_<имя
# части>)» — ВНЕСЕНЫ соизменения: сбор карточек зон изделий — плоский
# glob (изделие — <имя>.md, часть/сборка — <изделие>_часть_<имя>.md,
# обёртки — <оригинал>__ии.md и <изделие>__ии_часть_<имя>__ии.md;
# миграция scripts/migrate_ploskie_izdeliya.py); признак части — маркер
# «_часть_» в имени файла (раньше — «p.name != _index.md»); host_of —
# только тип «изделие» (папок _index.md больше нет); цитата списка
# изделий и путь частей в сводном реестре — плоская зона.
# 2026-12-04 (R11, синхронизация+быстродействие): пересмотрен против
# шаблон_материала.md/шаблон_ии_улучшения.md (правки ссылок — комментарий-только)
# — соизменение ВНЕСЕНО: парсинг front matter (read_frontmatter → baza.read_fm)
# ускорен переводом дубли-детектора baza.py на C-парсер libyaml (~10× быстрее
# Pure-Python; выход идентичен, сверено на всей базе); ссылка на раздел
# enum-синхронизации обновлена §4 → §6 (перенумерация Трекера 6 после линии
# следования, PR #3283).
# 2026-12-03: пересмотрен против алгоритмы/11_алгоритм_списков.md (звено 2): карта списков синхронизирована (enum-секции из konstanty.py; классы 14, категории 6) — реализация соответствует карте, соизменений не требуется.
"""SkyNet — генератор и сверщик сводных списков базы знаний (шаблоны №10–19).

Использование:
  python3 scripts/generate_lists.py [КОРЕНЬ]          # обновить списки в КОРНЕ базы знаний
  python3 scripts/generate_lists.py --check [КОРЕНЬ]  # CI-сверка списков с карточками (exit 1 при расхождении)

В режиме --check даты «обновлено» (ISO ГГГГ-ММ-ДД) при сравнении нормализуются:
ежедневный дрейф поля не считается расхождением (иначе CI падал бы каждые сутки).

КОРЕНЬ по умолчанию — родитель папки scripts/ (клон базы знаний).
Генерирует/сверяет 14 сводных файлов:
  реальные данные/материалы/_список_материалов.md    + зеркало работа и и/материалы/
  реальные данные/изделия/_список_изделий.md         + зеркало работа и и/изделия/
  реальные данные/изделия/_список_частей.md
  реальные данные/технологии/_список_технологий.md   + зеркало работа и и/технологии/
  реальные данные/стандарты/_список_стандартов.md
  реальные данные/исследовательские_группы/_список_исследовательских_групп.md
  фантастические данные/_список_моделей.md
  фантастические данные/произведения/_список_произведений.md
  фантастические данные/материалы/_список_фантастических_материалов.md
  результаты/модели/_список_реализаций.md
  _сводный_реестр.md (корень)

Правила (шаблоны/шаблон_списка_*.md, шаблоны/шаблон_сводного_реестра.md):
  • список = только навигация (F26): id/название/путь + навигационные колонки;
  • счётчики — в front matter (машиночитаемо; сумма секций = «всего»);
  • все секции классификационного enum присутствуют, включая пустые «(0)»;
  • сортировка — по алфавиту id (произведения — по номеру work_NNN);
  • генератор обновляет списки в том же коммите, что и карточки зоны.
Поле «генератор» в каждом списке указывается честно; списки с генератором
«вручную» в --check сверяются только по вхождению id карточек зоны.
"""
from __future__ import annotations

import pathlib
import re
import sys

# Единый источник enum'ов и подсистем (konstanty.py; унификация: раньше
# копии здесь не сверялись ни с кем — дыра маскировки, закрыта вместе с
# проверкой Трекера 6 §6).
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from konstanty import (KATEGORII_PROIZVEDENII,
    KATEGORII_STANDARTOV,
    KATEGORII_TEHNOLOGII,
    KLASSY_MATERIALOV,
    PODSISTEMY,
    TIPY_MODELEI,
    TIPY_REALIZACII,
    VERISYA_SPISKA,
    segodnya,  # единая инъекция даты (запись 4.2 «нерешенные проблемы.md»)
)
import baza as bz  # noqa: E402 — строгий парсер front matter

GENERATOR = "scripts/generate_lists.py"
TODAY = segodnya()   # единая инъекция даты (запись 4.2)


# ─────────────────────────── базовые утилиты ───────────────────────────

def read_frontmatter(path: pathlib.Path):
    """front matter; None при отсутствии/повреждении (baza.read_fm — дубли
    YAML-ключей считаются повреждением: карточка выпадает из списков, пока
    дубли не устранены, вместо молчаливой маскировки последним значением)."""
    fm, _prichina = bz.read_fm(path)
    return fm


def h1_title(path: pathlib.Path) -> str:
    """Первый заголовок «# …» файла (название карточки)."""
    try:
        m = re.search(r"^# (.+)$", path.read_text(encoding="utf-8"), flags=re.M)
    except OSError:
        m = None
    return m.group(1).strip() if m else ""


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def to_int(s) -> int:
    try:
        return int(str(s).strip())
    except (TypeError, ValueError):
        return 0


def norm(s) -> str:
    return str(s).strip().lower().replace(" ", "_")


def cell(v) -> str:
    """Значение ячейки Markdown-таблицы (экранирование «|», иначе ломается строка)."""
    return str(v).replace("|", "\\|")


_RE_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def norm_dates(s: str) -> str:
    """Сверка без учёта дат: ежедневный дрейф поля «обновлено» не должен валить CI."""
    return _RE_ISO_DATE.sub("<ДАТА>", s)


# ─────────────────────────── обход базы знаний ───────────────────────────

def collect_cards(root: pathlib.Path) -> dict:
    """Собирает карточки по видам; ЕДИНЫЙ скан — baza.Baza (записи 2.4/3.1
    «нерешенные проблемы.md», 2026-12-29): множество файлов совпадает с
    check_cards.collect_cards и трекерами (cheklist/cascade/export_grafa
    работают через Baza — разъезд охватов 4341 vs 4368 устранён);
    реализации — ВСЕ _index.md зоны результаты/модели (прежде глубина
    ровно 4: 22 корневые «доработанная ии реализация» и 5 карточек
    частей выпадали из списков и сводного реестра).

    front matter — из единого скана (строгий парсер baza.parse_fm — дубли
    YAML-ключей и повреждения: файл в b.broken, в списки не попадает,
    как и прежде при read_frontmatter → None); порядок внутри вида —
    сортировка Baza по зоне (прежний порядок сохранён)."""
    cards = {k: [] for k in ("материал", "изделие", "часть", "технология", "стандарт",
                             "группа", "модель", "произведение", "реализация",
                             "фант_материал",
                             "ии_материал", "ии_технология", "ии_изделие")}
    # зона → (вид, домен); изделия и реализации — особые ветки ниже
    zona_kind = {
        "реальные данные/материалы": ("материал", "реальные данные"),
        "реальные данные/технологии": ("технология", "реальные данные"),
        "реальные данные/стандарты": ("стандарт", "реальные данные"),
        "реальные данные/исследовательские_группы": ("группа", "реальные данные"),
        "фантастические данные/модели": ("модель", "фантастические данные"),
        "фантастические данные/произведения": ("произведение", "фантастические данные"),
        "фантастические данные/материалы": ("фант_материал", "фантастические данные"),
        "работа и и/материалы": ("ии_материал", "работа и и"),
        "работа и и/технологии": ("ии_технология", "работа и и"),
        # обёртки, их части и ПОЛНЫЕ ИИ-сборки — один вид «ии_изделие»
        # (как прежде; различение классов — check_cards/сборщики по «предок»)
        "работа и и/изделия": ("ии_изделие", "работа и и"),
    }
    b = bz.Baza(root)
    for c in b.cards:
        fm = c["fm"]
        if not isinstance(fm, dict):
            continue            # непарсируемый front matter — b.broken
        zone = c["zone"]
        rid = str(fm.get("id") or "")
        if zone == "реальные данные/изделия":
            # зона плоская с 2026-12-04 (миграция migrate_ploskie_izdeliya.py):
            # изделие — <имя>.md, часть/сборка — <изделие>_часть_<имя>.md;
            # часть — по любому признаку (§12.6): id-префикс, родитель,
            # уровень 2–4 или маркер «_часть_» в имени плоского файла
            is_part = (rid.startswith("часть_") or bool(fm.get("родитель"))
                       or to_int(fm.get("уровень_номер")) > 1
                       or "_часть_" in c["path"].name)
            cards["часть" if is_part else "изделие"].append(
                {"path": c["path"], "fm": fm, "domain": "реальные данные",
                 "id": rid, "title": h1_title(c["path"])})
        elif zone == "результаты/модели":
            cards["реализация"].append(
                {"path": c["path"], "fm": fm, "domain": "результаты",
                 "id": rid, "title": h1_title(c["path"])})
        elif zone in zona_kind:
            kind, domain = zona_kind[zone]
            cards[kind].append({"path": c["path"], "fm": fm, "domain": domain,
                                "id": rid, "title": h1_title(c["path"])})
    return cards


def model_index(cards: dict, root: pathlib.Path) -> dict:
    """Индекс моделей: file_stem → {id, тип, категория, канон, N_произведений}.

    Источник 1 — карточки моделей (фантастические данные/модели/*.md).
    Источник 2 (карточек нет) — таблица существующего _список_моделей.md;
    старый формат v0 с колонкой «класс» читается по правилу миграции v3
    (класс → тип_модели).
    """
    idx: dict = {}
    for rec in cards["модель"]:
        fm = rec["fm"]
        idx[rec["path"].stem] = {
            "id": rec["id"] or f"SkyNet-{rec['path'].stem}",
            "тип": fm.get("тип_модели"),
            "категория": fm.get("категория"),
            "канон": fm.get("канон_источник", ""),
            "N_произведений": len(as_list(fm.get("произведения"))),
        }
    if not idx:
        p = root / "фантастические данные" / "_список_моделей.md"
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            # тип модели из секций нового формата (## <тип> (N)) — таблица тип не несёт
            section_tip: dict[str, str] = {}
            cur_tip = None
            for ln in text.splitlines():
                m_sec = re.match(r"^## (\S+) \(\d+\)$", ln.strip())
                if m_sec:
                    cur_tip = m_sec.group(1)
                    continue
                if not ln.startswith("|"):
                    continue
                cells = [c.strip().replace("\\|", "|")
                         for c in ln.strip().strip("|").split("|")]
                if len(cells) < 6 or not cells[0].strip("`").startswith("SkyNet-"):
                    continue
                mid, fname = cells[0].strip("`"), cells[1].strip("`")
                stem = fname[:-3] if fname.endswith(".md") else fname
                if len(cells) >= 7:  # v0: id|файл|класс|тип_модели|канон|N|статус
                    tip_v0, klass_v0 = cells[3], cells[2]
                    kategor = None
                    if tip_v0 not in TIPY_MODELEI and klass_v0 in TIPY_MODELEI:
                        # миграция v0→v3: колонки переставлены — «жидкий_металл» и пр.
                        # это значения КАТЕГОРИИ, не тип_модели (§11.0)
                        tip_v0, kategor = klass_v0, tip_v0
                    idx[stem] = {"id": mid, "тип": tip_v0, "категория": kategor,
                                 "канон": cells[4], "N_произведений": to_int(cells[5])}
                else:               # новый: id|файл|категория|канон|N|обёртка_ии
                    idx[stem] = {"id": mid, "тип": section_tip.get(stem),
                                 "категория": cells[2],
                                 "канон": cells[3], "N_произведений": to_int(cells[4])}
                if cur_tip:
                    section_tip[stem] = cur_tip
                    idx[stem]["тип"] = cur_tip
    return idx


# ─────────────────────────── конструкторы списков ───────────────────────────

def fm_block(oxvat: str, domen: str, schetchiki: dict,
             tip: str = "список", versiya: str = VERISYA_SPISKA) -> str:
    # versiya — ЭТАЛОН konstanty.VERISYA_SPISKA (запись 3.5: прежде
    # зашитая строка расходилась с шаблонами списков при смене версии)
    lines = ["---", "метаданные:", f"  версия_списка: {versiya}",
             f"  тип_файла: {tip}", f"  генератор: {GENERATOR}",
             f"  охват: {oxvat}", f"  домен: {domen}", f"  обновлено: {TODAY}",
             "  счётчики:"]
    for k, v in schetchiki.items():
        lines.append(f"    {k}: {v}")
    lines.append("---")
    return "\n".join(lines)


def checklist() -> str:
    return ("## Чек-лист (перед коммитом)\n\n"
            f"- [x] Список сгенерирован `{GENERATOR}`: счётчики = числу записей секций; сумма секций = `всего`.\n"
            "- [x] Каждая карточка зоны присутствует в списке; каждая запись ведёт к существующему файлу.\n"
            f"- [x] `обновлено` = {TODAY}; `генератор` = `{GENERATOR}` (честно).\n")


def page(title: str, blockquote: str, sections) -> str:
    return f"# {title}\n\n> {blockquote}\n\n" + "\n\n".join(sections) + "\n\n" + checklist()


def bullet_sections(recs, enum_values, field, rel_of=lambda r: r["path"].name):
    """Секции «- id — Название → путь» по enum; возвращает (тело, счётчики)."""
    schet = {"всего": len(recs)}
    sections = []
    for value in enum_values:
        rows = sorted((r for r in recs if str(r["fm"].get(field)) == value),
                      key=lambda r: r["id"])
        schet[value] = len(rows)
        body = ("\n".join(f"- `{r['id']}` — {r['title'] or r['id']} → `{rel_of(r)}`"
                          for r in rows) if rows else "- — нет —")
        sections.append(f"## {value} ({len(rows)})\n\n{body}")
    return sections, schet


def build_materials(recs):
    sections, schet = bullet_sections(recs, KLASSY_MATERIALOV, "класс")
    front = fm_block("реальные данные/материалы/", "реальные данные", schet)
    quote = ("**Единый источник данных.** Свойства, варианты структуры и цены — в карточках "
             "материалов (`material_<имя>.md`); GitHub отрендерит front matter таблицей. "
             "Список — только навигация: id, название, путь (F26).")
    return front, page("SkyNet — Список материалов", quote, sections)


def build_materials_mirror(recs):
    sections, _ = bullet_sections(recs, KLASSY_MATERIALOV, "класс")
    schet = {"всего": len(recs)}
    for value in KLASSY_MATERIALOV:
        schet[value] = sum(1 for r in recs if str(r["fm"].get("класс")) == value)
    front = fm_block("работа и и/материалы/", "работа и и", schet)
    quote = ("**Единый источник данных.** Свойства — в карточках-предках (`<оригинал>.md`, "
             "реальные данные/); обёртки — только дельты §12.7. Список — только навигация: "
             "id, название, путь (F26).")
    return front, page("SkyNet — Список материалов (зеркало: работа и и)", quote, sections)


def build_technologies(recs):
    sections, schet = bullet_sections(recs, KATEGORII_TEHNOLOGII, "категория")
    front = fm_block("реальные данные/технологии/", "реальные данные", schet)
    quote = ("**Единый источник данных.** Параметры режима, оборудование и материалы — "
             "в карточках технологий (`tekhnologia_<имя>.md`); GitHub отрендерит front matter "
             "таблицей. Список — только навигация: id, название, путь (F26).")
    return front, page("SkyNet — Список технологий", quote, sections)


def build_technologies_mirror(recs):
    sections, _ = bullet_sections(recs, KATEGORII_TEHNOLOGII, "категория")
    schet = {"всего": len(recs)}
    for value in KATEGORII_TEHNOLOGII:
        schet[value] = sum(1 for r in recs if str(r["fm"].get("категория")) == value)
    front = fm_block("работа и и/технологии/", "работа и и", schet)
    quote = ("**Единый источник данных.** Свойства — в карточках-предках (`<оригинал>.md`, "
             "реальные данные/); обёртки — только дельты §12.7. Список — только навигация: "
             "id, название, путь (F26).")
    return front, page("SkyNet — Список технологий (зеркало: работа и и)", quote, sections)


def build_products(recs, zone_dir, mirror=False):
    def rel(r):
        return str(r["path"].relative_to(zone_dir))
    sections, schet = bullet_sections(recs, PODSISTEMY, "подсистема", rel_of=rel)
    if mirror:
        for value in PODSISTEMY:
            schet[value] = sum(1 for r in recs if str(r["fm"].get("подсистема")) == value)
        front = fm_block("работа и и/изделия/", "работа и и", schet)
        quote = ("**Единый источник данных.** Свойства — в карточках-предках (реальные данные/); "
                 "обёртки и части — только дельты §12.7. Список — только навигация (F26).")
        title = "SkyNet — Список изделий (зеркало: работа и и)"
    else:
        front = fm_block("реальные данные/изделия/", "реальные данные", schet)
        quote = ("**Единый источник данных.** Классификация, B-BOM и масса — в карточках изделий "
                 "(`<имя>.md`, плоская зона); GitHub отрендерит front matter таблицей. Список — только "
                 "навигация: id, название, путь (F26).")
        title = "SkyNet — Список изделий (плоский индекс)"
    return front, page(title, quote, sections)


def build_parts(cards, zone_dir):
    """Ведомость частей (уровни 2–4): ## <подсистема> → ### <изделие> → части."""
    by_id = {r["id"]: r for r in
             cards["часть"] + cards["изделие"] + cards["ии_изделие"] if r["id"]}

    def host_of(part):
        seen, cur = set(), part
        while True:
            parent = str(cur["fm"].get("родитель") or "")
            if parent not in by_id or parent in seen:
                return None
            seen.add(parent)
            cur = by_id[parent]
            if cur["fm"].get("тип") == "изделие":
                return cur

    parts = sorted(cards["часть"], key=lambda r: r["id"])
    groups: dict[str, dict] = {}
    for part in parts:
        host = host_of(part)
        key = host["id"] if host else "—_без_родителя"
        groups.setdefault(key, {"host": host, "parts": []})["parts"].append(part)

    def pod_of(host):
        return str((host["fm"].get("подсистема") if host else None) or "прочее")

    schet = {"всего_частей": len(parts),
             "изделий_с_декомпозицией": len(groups),
             "уровней": {2: 0, 3: 0, 4: 0}}
    sections = []
    for pod in PODSISTEMY:
        host_ids = [h for h, g in groups.items() if pod_of(g["host"]) == pod]
        if not host_ids:
            continue
        pod_sections = [f"## {pod} ({len(host_ids)} изделий)"]
        for hid in sorted(host_ids):
            pod_sections.append(f"### {hid} (уровень 1)")
            for part in groups[hid]["parts"]:
                lvl = to_int(part["fm"].get("уровень_номер") or 2)
                lvl = lvl if lvl in (2, 3, 4) else 2
                schet["уровней"][lvl] += 1
                rel = str(part["path"].relative_to(zone_dir))
                pod_sections.append(f"- `{part['id']}` (уровень {lvl}) — "
                                     f"{part['title'] or part['id']} → `{rel}`")
        sections.append("\n\n".join(pod_sections))
    if not sections:
        sections = ["## прочее (0 изделий)\n\n- — нет —"]
    front = fm_block("реальные данные/изделия/", "реальные данные", schet)
    quote = ("**Единый источник данных.** B-BOM — в карточках изделий: `дочерние_части`, "
             "`материалы_частей` (с `оптимальная_структура`, F62), `наследуемые_материалы`, "
             "`технологии_частей`. Ведомость — только навигация: где лежит каждая часть и её "
             "уровень (F26).")
    return front, page("SkyNet — Ведомость частей изделий", quote, sections)


def build_standards(cards):
    """Список стандартов: 2 секции категории; N_ссылок — обратные ссылки поля «стандарты»."""
    ref_counts: dict[str, int] = {}
    unmatched: list[str] = []
    known = {norm(r["id"]): r for r in cards["стандарт"]}
    known.update({norm(r["path"].stem): r for r in cards["стандарт"]})
    for kind in ("материал", "изделие", "часть", "технология",
                 "ии_материал", "ии_изделие", "ии_технология"):
        for rec in cards[kind]:
            for ref in as_list(rec["fm"].get("стандарты")):
                key = norm(ref)
                if key in known:
                    ref_counts[key] = ref_counts.get(key, 0) + 1
                else:
                    unmatched.append(f"{rec['id']}: «{ref}»")

    def refs_of(r):
        return ref_counts.get(norm(r["id"]), 0) + ref_counts.get(norm(r["path"].stem), 0)

    schet = {"всего": len(cards["стандарт"])}
    sections = []
    for value in KATEGORII_STANDARTOV:
        rows = sorted((r for r in cards["стандарт"]
                       if str(r["fm"].get("категория")) == value),
                      key=lambda r: r["id"])
        schet[value] = len(rows)
        if rows:
            body = ["| id | имя_файла | обозначение | организация | N_ссылок |",
                    "|---|---|---|---|---:|"]
            for r in rows:
                body.append(f"| {r['id']} | `{r['path'].name}` | "
                            f"{cell(r['fm'].get('обозначение') or '—')} | "
                            f"{cell(r['fm'].get('организация') or '—')} | {refs_of(r)} |")
        else:
            body = ["- — нет —"]
        sections.append(f"## {value} ({len(rows)})\n\n" + "\n".join(body))
    schet["с_ссылками"] = sum(1 for r in cards["стандарт"] if refs_of(r))
    front = fm_block("реальные данные/стандарты/", "реальные данные", schet)
    quote = ("**Единый источник данных.** Организация, область применения и требования — "
             "в карточках стандартов (`standart_<имя>.md`). Список — только навигация: id, "
             "файл, организация, счётчик ссылок (F26).")
    return front, page("SkyNet — Список стандартов", quote, sections), sorted(set(unmatched))


def build_groups(cards):
    """Группы: единая секция (в §10.2 нет enum); N_материалов — по полю F7."""
    mat_by_group: dict[str, int] = {}
    for rec in cards["материал"]:
        g = str(rec["fm"].get("исследовательская_группа") or "")
        if g:
            mat_by_group[g] = mat_by_group.get(g, 0) + 1
    izd_by_group: dict[str, int] = {}
    for rec in cards["изделие"]:
        g = str(rec["fm"].get("исследовательская_группа") or "")
        if g:
            izd_by_group[g] = izd_by_group.get(g, 0) + 1
    rows = sorted(cards["группа"], key=lambda r: r["id"])
    body = ["| id | имя_файла | локация | N_материалов | N_изделий |",
            "|---|---|---|---:|---:|"]
    for r in rows:
        body.append(f"| {r['id']} | `{r['path'].name}` | "
                    f"{str(r['fm'].get('локация') or '—')} | "
                    f"{mat_by_group.get(r['id'], 0)} | {izd_by_group.get(r['id'], 0)} |")
    if not rows:
        body = ["- — нет —"]
    schet = {"всего": len(rows),
             "групп_с_материалами": sum(1 for r in rows if mat_by_group.get(r["id"])),
             "групп_без_материалов": sum(1 for r in rows if not mat_by_group.get(r["id"]))}
    front = fm_block("реальные данные/исследовательские_группы/",
                     "реальные данные", schet)
    quote = ("**Единый источник данных.** Название, локация и специализация — в карточках "
             "групп (`group_<имя>.md`). Список — только навигация: id, файл, локация, "
             "счётчики связей (F26).")
    return front, page("SkyNet — Список исследовательских групп", quote,
                       [f"## группы ({len(rows)})\n\n" + "\n".join(body)])


def build_fant_materials(cards):
    """Фантастические материалы (§12.3a): единая секция; вдохновлён_реальным, N_произведений."""
    work_counts: dict[str, int] = {}
    for rec in cards["произведение"]:
        for mid in as_list(rec["fm"].get("материалы_в_произведении")):   # v11.0 — кросс-связи
            work_counts[str(mid)] = work_counts.get(str(mid), 0) + 1
    rows = sorted(cards["фант_материал"], key=lambda r: r["id"])
    body = ["| id | имя_файла | вдохновлён_реальным | N_произведений |", "|---|---|---|---:|"]
    for r in rows:
        body.append(f"| {r['id']} | `{r['path'].name}` | "
                    f"{cell(r['fm'].get('вдохновлён_реальным') or '—')} | "
                    f"{work_counts.get(r['id'], 0)} |")
    if not rows:
        body = ["- — нет —"]
    schet = {"всего": len(rows),
             "с_реальным_аналогом": sum(1 for r in rows if r["fm"].get("вдохновлён_реальным"))}
    front = fm_block("фантастические данные/материалы/", "фантастические данные", schet)
    quote = ("**Единый источник данных.** Канон-факты, фантастические свойства и реальный "
             "аналог-вдохновение — в карточках (`material_<имя>.md`, §12.3a). Список — только "
             "навигация (F26).")
    return front, page("SkyNet — Список фантастических материалов (канон)", quote,
                       [f"## фантастические материалы ({len(rows)})\n\n" + "\n".join(body)])


def build_works(cards):
    """Произведения: 6 секций категорий §9; сортировка по номеру work_NNN."""
    def work_num(r):
        m = re.search(r"(\d+)", r["id"])
        return (to_int(m.group(1)) if m else 0, r["id"])
    schet = {"всего": len(cards["произведение"]), "канон": 0}
    sections = []
    for value in KATEGORII_PROIZVEDENII:
        rows = sorted((r for r in cards["произведение"]
                       if str(r["fm"].get("категория")) == value), key=work_num)
        schet[value] = len(rows)
        if rows:
            body = ["| id | имя_файла | каноничность | N_моделей |", "|---|---|---|---:|"]
            for r in rows:
                if str(r["fm"].get("каноничность")) == "canon":
                    schet["канон"] += 1
                body.append(f"| {r['id']} | `{r['path'].name}` | "
                            f"{str(r['fm'].get('каноничность') or '—')} | "
                            f"{len(as_list(r['fm'].get('модели_в_произведении')))} |")
        else:
            body = ["- — нет —"]
        sections.append(f"## {value} ({len(rows)})\n\n" + "\n".join(body))
    front = fm_block("фантастические данные/произведения/",
                     "фантастические данные", schet)
    quote = ("**Единый источник данных.** Метаданные произведения — в карточках "
             "(`work_NNN.md`). Список — только навигация и классификация канона (F26).")
    return front, page("SkyNet — Список произведений канона", quote, sections)


def build_models(cards, midx):
    """Модели: 7 секций типов §11.0; колонки id|файл|категория|канон|N_произведений|обёртка_ии."""
    wii_ids = {r["id"] for r in cards["ии_изделие"]}
    work_counts: dict[str, int] = {}
    for rec in cards["произведение"]:
        for mid in as_list(rec["fm"].get("модели_в_произведении")):
            work_counts[str(mid)] = work_counts.get(str(mid), 0) + 1
    entries, dropped = [], []
    by_stem = {r["path"].stem: r for r in cards["модель"]}   # O(1) вместо линейного поиска
    for stem, info in midx.items():
        rec = by_stem.get(stem)
        tip_val = info.get("тип")
        if rec is not None and not tip_val:
            tip_val = rec["fm"].get("тип_модели")
        if str(tip_val) not in TIPY_MODELEI:
            dropped.append(f"{info.get('id') or stem} (тип={tip_val!r} вне §11.0)")
            continue
        entries.append((info.get("id") or f"SkyNet-{stem}", stem, info, tip_val))
    schet = {"всего": 0, "обёрток_ии": 0}
    sections = []
    for tip in TIPY_MODELEI:
        rows = []
        for mid, stem, info, tip_val in entries:
            if str(tip_val) != tip:
                continue
            wrapper = f"izdelie_{mid}" if f"izdelie_{mid}" in wii_ids else "—"
            if wrapper != "—":
                schet["обёрток_ии"] += 1
            n_works = (work_counts.get(mid)
                       or to_int(info.get("N_произведений") or 0))
            rows.append((mid, stem, info, wrapper, n_works))
        rows.sort(key=lambda t: t[0])
        schet[tip] = len(rows)
        schet["всего"] += len(rows)
        if rows:
            body = ["| id | имя_файла | категория | канон_источник | N_произведений | обёртка_ии |",
                    "|---|---|---|---|---:|---|"]
            for mid, stem, info, wrapper, n in rows:
                body.append(f"| {mid} | `{stem}.md` | {cell(info.get('категория') or '—')} | "
                            f"{cell(info.get('канон') or '—')} | {n} | {wrapper} |")
        else:
            body = ["- — нет —"]
        sections.append(f"## {tip} ({len(rows)})\n\n" + "\n".join(body))
    front = fm_block("фантастические данные/ (карточки моделей)",
                     "фантастические данные", schet)
    quote = ("**Единый источник данных.** Спецификации (§12.4) и связи — в карточках моделей; "
             "список — только навигация и классификация модели (F26). Колонка «класс» удалена "
             "(v3 — дубль «тип_модели»); сумма секций = «всего» (вне §11.0 — в диагностике).")
    return front, page("SkyNet — Список моделей (плоский индекс)", quote, sections), dropped


def build_realizations(cards, midx, root):
    """Ведомость реализаций: ## <модель> (N) → ### <тип> реализация → записи."""
    res = root / "результаты" / "модели"
    schet = {"всего": 0, "моделей_с_реализациями": 0,
             "реальная": 0, "фантастическая": 0, "доработанная_ии": 0}
    sections = []
    if res.is_dir():
        for model_dir in sorted(p for p in res.iterdir() if p.is_dir()):
            model_id = midx.get(model_dir.name, {}).get("id") or model_dir.name
            pod_sections = []
            total = 0
            for type_dir, key in TIPY_REALIZACII:
                tdir = model_dir / type_dir
                # все _index.md типа ЛЮБОЙ глубины (записи 2.4/3.1): корневая
                # карточка «доработанная ии реализация»/_index.md и её части
                # (часть_*/…/_index.md) — те же карточки реализации; отбор
                # по принадлежности каталогу типа, а не parent.parent
                recs = sorted((r for r in cards["реализация"]
                               if r["path"].is_relative_to(tdir)), key=lambda r: r["id"])
                schet[key] += len(recs)
                total += len(recs)
                if recs:
                    body = "\n".join(
                        f"- `{r['id']}` — {r['title'] or r['id']} → "
                        f"`{type_dir}/{r['path'].relative_to(tdir).as_posix()}`" for r in recs)
                else:
                    body = "- — нет —"
                pod_sections.append(f"### {type_dir} ({len(recs)})\n\n{body}")
            schet["всего"] += total
            if total:
                schet["моделей_с_реализациями"] += 1
            sections.append(f"## {model_id} ({total})\n\n" + "\n\n".join(pod_sections))
    if not sections:
        sections = ["## — нет моделей с реализациями (0) —\n\n- — нет —"]
    front = fm_block("результаты/модели/", "результаты", schet)
    quote = ("**Единый источник данных.** Состав, покрытие_функций, масса и цена — в карточках "
             "реализаций (`_index.md`, §12.5). Ведомость — только навигация: где лежит каждая "
             "реализация и её тип (F26).")
    return front, page("SkyNet — Ведомость реализаций моделей", quote, sections)


def zone_latest(recs) -> str:
    latest = ""
    for r in recs:
        d = str(r["fm"].get("дата_обновления") or "")
        if not d and isinstance(r["fm"].get("метаданные"), dict):
            d = str(r["fm"]["метаданные"].get("обновлено") or "")   # v10/v11 — единый блок метаданных
        if d > latest:
            latest = d
    return latest


def build_registry(cards, root, list_paths):
    """Сводный реестр: счётчики доменов × типы + покрытие списками."""
    rows = [
        ("реальные данные", "изделие", cards["изделие"], "реальные данные/изделия/"),
        ("реальные данные", "часть", cards["часть"], "реальные данные/изделия/ (<изделие>_часть_<имя>.md)"),
        ("реальные данные", "материал", cards["материал"], "реальные данные/материалы/"),
        ("реальные данные", "технология", cards["технология"], "реальные данные/технологии/"),
        ("реальные данные", "стандарт", cards["стандарт"], "реальные данные/стандарты/"),
        ("реальные данные", "исследовательская_группа", cards["группа"],
         "реальные данные/исследовательские_группы/"),
        ("фантастические данные", "модель_SkyNet", cards["модель"],
         "фантастические данные/модели/"),
        ("фантастические данные", "материал (фантастический, §12.3a)", cards["фант_материал"],
         "фантастические данные/материалы/"),
        ("фантастические данные", "произведение", cards["произведение"],
         "фантастические данные/произведения/"),
        ("работа и и", "изделие (обёртки и части)", cards["ии_изделие"], "работа и и/изделия/"),
        ("работа и и", "материал", cards["ии_материал"], "работа и и/материалы/"),
        ("работа и и", "технология", cards["ии_технология"], "работа и и/технологии/"),
        ("результаты", "реализация_модели", cards["реализация"],
         "результаты/модели/<модель>/<тип> реализация/"),
    ]
    total = sum(len(r[2]) for r in rows)
    dom_types = ["| Домен | Тип карточки | Карточек | Доля % | Путь |",
                 "|---|---|---:|---:|---|"]
    for dom, tip, recs, path in rows:
        share = (len(recs) / total * 100) if total else 0
        dom_types.append(f"| {dom} | {tip} | {len(recs)} | {share:.1f}% | `{path}` |")
    dom_types.append(f"| **ИТОГО** | | **{total}** | **100.0%** | |")

    cov_rows = ["| Список | Путь | Обновлено | Генератор | Статус |", "|---|---|---|---|---|"]
    for name, rel, zone_recs in list_paths:
        p = root / rel
        if not p.is_file():
            cov_rows.append(f"| {name} | `{rel}` | — | — | отсутствует |")
            continue
        fm = read_frontmatter(p) or {}
        meta = fm.get("метаданные") if isinstance(fm, dict) else None
        meta = meta if isinstance(meta, dict) else {}
        upd = str(meta.get("обновлено") or "—")
        gen = str(meta.get("генератор") or "вручную")
        latest = zone_latest(zone_recs)
        status = "актуален" if (upd != "—" and (not latest or upd >= latest)) else "отстал"
        cov_rows.append(f"| {name} | `{rel}` | {upd} | {gen} | {status} |")
    for name, rel in AUX_LISTS:  # вспомогательные сводные файлы (если существуют)
        p = root / rel
        if not p.is_file():
            continue
        fm = read_frontmatter(p) or {}
        meta = fm.get("метаданные") if isinstance(fm, dict) else None
        meta = meta if isinstance(meta, dict) else {}
        upd = str(meta.get("обновлено") or "—")
        cov_rows.append(f"| {name} | `{rel}` | {upd} | вручную | актуален |")

    n_cov = len(cov_rows) - 2   # строки покрытия без шапки и разделителя
    front = fm_block("весь репозиторий базы знаний", "весь репозиторий",
                     {"всего_карточек": total, "всего_списков": n_cov},
                     tip="реестр")
    quote = ("**Единый источник данных.** Свойства карточек — в самих карточках; навигация "
             "внутри зоны — в списках `_список_*.md`. Реестр — верхний уровень: сколько каких "
             "карточек в каждом домене и какие списки их покрывают (F26).")
    body = ["## Домены и типы\n\n" + "\n".join(dom_types),
            "## Покрытие списками\n\n" + "\n".join(cov_rows)]
    return front, page("SkyNet — Сводный реестр базы знаний", quote, body)


# ─────────────────────────── запись и сверка ───────────────────────────

AUX_LISTS = [
    ("Индекс подсистем", "реальные данные/изделия/_индекс_подсистем.md"),
    ("Иерархия изделий", "реальные данные/изделия/_иерархия_изделий.md"),
    ("Реестр произведений (нумерация §9)", "фантастические данные/_реестр_произведений.md"),
    ("Индекс произведений (тематический)", "фантастические данные/_индекс_произведений.md"),
    ("Индекс канона", "фантастические данные/_индекс.md"),
]


def process(name: str, rel: str, built, zone: list, root: pathlib.Path,
            check: bool) -> int:
    """Запись (generate) или сверка (check) одного сводного файла. Возвращает 0/1."""
    front, body = built
    content = front + "\n\n" + body
    target = root / rel
    if check:
        if not target.is_file():
            print(f"  ! {name}: ОТСУТСТВУЕТ ({rel})")
            return 1
        meta = read_frontmatter(target) or {}
        meta = meta.get("метаданные") if isinstance(meta, dict) else None
        gen = str((meta or {}).get("генератор") or "")
        text = target.read_text(encoding="utf-8")
        if gen == GENERATOR:
            if text == content:
                print(f"  = {name}: АКТУАЛЕН ({rel})")
                return 0
            if norm_dates(text) == norm_dates(content):
                print(f"  = {name}: АКТУАЛЕН ({rel}; отличается только дата «обновлено»)")
                return 0
            print(f"  ! {name}: ОТЛИЧАЕТСЯ от карточек ({rel}) — обновите генератором")
            return 1
        missing = [r["id"] for r in zone if f"`{r['id']}`" not in text]
        if missing:
            shown = ", ".join(missing[:5])
            print(f"  ! {name} (вручную): нет записей: {shown}"
                  f"{' …' if len(missing) > 5 else ''}")
            return 1
        print(f"  = {name} (вручную): все карточки зоны входят ({rel})")
        return 0
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"  + {name}: записан ({rel})")
    return 0


def main() -> int:
    check = "--check" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--check"]
    root = pathlib.Path(args[0]).resolve() if args else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"ОШИБКА: корень базы знаний не найден: {root}")
        return 2

    cards = collect_cards(root)
    midx = model_index(cards, root)
    rd_izd = root / "реальные данные" / "изделия"
    wii_izd = root / "работа и и" / "изделия"

    std_front, std_page, unmatched_refs = build_standards(cards)
    mod_front, mod_page, mod_dropped = build_models(cards, midx)
    # фаза 1: 12 списков (реестр — фаза 3, после записи, из факта на диске)
    lists = {
        "Список материалов": ("реальные данные/материалы/_список_материалов.md",
                               build_materials(cards["материал"]), cards["материал"]),
        "Зеркало: материалы": ("работа и и/материалы/_список_материалов.md",
                               build_materials_mirror(cards["ии_материал"]),
                               cards["ии_материал"]),
        "Список изделий": ("реальные данные/изделия/_список_изделий.md",
                           build_products(cards["изделие"], rd_izd), cards["изделие"]),
        "Зеркало: изделия": ("работа и и/изделия/_список_изделий.md",
                             build_products(cards["ии_изделие"], wii_izd, mirror=True),
                             cards["ии_изделие"]),
        "Ведомость частей": ("реальные данные/изделия/_список_частей.md",
                             build_parts(cards, rd_izd), cards["часть"]),
        "Список технологий": ("реальные данные/технологии/_список_технологий.md",
                              build_technologies(cards["технология"]), cards["технология"]),
        "Зеркало: технологии": ("работа и и/технологии/_список_технологий.md",
                                build_technologies_mirror(cards["ии_технология"]),
                                cards["ии_технология"]),
        "Список стандартов": ("реальные данные/стандарты/_список_стандартов.md",
                              (std_front, std_page), cards["стандарт"]),
        "Список групп": ("реальные данные/исследовательские_группы/"
                         "_список_исследовательских_групп.md",
                         build_groups(cards), cards["группа"]),
        "Список моделей": ("фантастические данные/_список_моделей.md",
                           (mod_front, mod_page), cards["модель"]),
        "Список произведений": ("фантастические данные/произведения/_список_произведений.md",
                               build_works(cards), cards["произведение"]),
        "Список фантастических материалов": (
            "фантастические данные/материалы/_список_фантастических_материалов.md",
            build_fant_materials(cards), cards["фант_материал"]),
        "Ведомость реализаций": ("результаты/модели/_список_реализаций.md",
                                 build_realizations(cards, midx, root), cards["реализация"]),
    }

    print(f"КОРЕНЬ: {root}")
    print("Карточек: " + ", ".join(f"{k}={len(v)}" for k, v in cards.items() if v))
    print()

    # фаза 2: запись/сверка 12 списков
    problems = 0
    for name, (rel, built, zone) in lists.items():
        problems += process(name, rel, built, zone, root, check)

    # фаза 3: реестр — из фактического состояния списков на диске (после фазы 2)
    registry = build_registry(cards, root,
                              [(n, rel, zone) for n, (rel, _b, zone) in lists.items()])
    problems += process("Сводный реестр", "_сводный_реестр.md", registry, [], root, check)

    if unmatched_refs:
        print("\nДИАГНОСТИКА — ссылки на стандарты без карточек (нормализовать id):")
        for ref in unmatched_refs[:10]:
            print(f"  ? {ref}")
        if len(unmatched_refs) > 10:
            print(f"  … всего {len(unmatched_refs)}")
    if mod_dropped:
        print("\nДИАГНОСТИКА — модели вне канонических типов §11.0 (исправить тип_модели):")
        for d in mod_dropped[:10]:
            print(f"  ? {d}")
        if len(mod_dropped) > 10:
            print(f"  … всего {len(mod_dropped)}")

    print()
    if check:
        print("СВЕРКА:", "ОШИБКИ" if problems else "ВСЁ АКТУАЛЬНО")
        return 1 if problems else 0
    print(f"Готово: {len(lists) + 1} списков обновлено ({TODAY}); "
          "закоммитьте вместе с карточками (§15a.2).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — партия 23, issue №3375): пересмотрен против алгоритмы/00_единый_алгоритм.md (правка — директива полного подбора §3.1 этап 4 / §4.8 этап 2: аналоги без карточек стемами, стандарты не отсекают ИИ-альтернативы) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения поля «альтернативы» и правил отбора С7 не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): пересмотрен против правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)) — анализ: правка алгоритма — раздел 4.0 (описание С0 без разделов тела) и konstanty.py STADIYA_SOIZMENENY: конвейеры карточек, структура шаблонов и обязательные поля не менялись (перераспределение очередей между стадиями — логика master_cycle.py, не шаблоны и не карточки) — правки не требуются.
