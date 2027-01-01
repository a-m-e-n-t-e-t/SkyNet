#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — правила соизменений R1–R12: константы отчёта, тела задач,
карты связей и правила (вынос из dependency_map.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 10), issue №3375: связная группа
«правила R1–R12» вынесена из dependency_map.py БЕЗ смены поведения —
тела дословны (машинная построчная сверка кусков с git-оригиналом —
0 различий; исключение — две записи self-описаний SKRIPTY_SHABLONOV,
обновлённые соизменением шага 10), летопись-комментарии перенесены
вместе с кодом. Состав: константы отчёта (NOW/TODAY/METKA_OTCHETA/
METKA_LABEL/GITHUB_LIMIT/MAX_TASKS/TOP_FILES/REPO_URL), класс Narushenie
(тело задачи: Шаг 1 — Анализ ДО правок, Шаг 2 — Соизменение; директива
2026-12-08), хелперы git/chto_izmenilos, правила R10 (pravilo_md_ssylki,
pravilo_id), R2+R6 (bom_problemy, pravilo_bom), карты ALGORITMY/
TEMPLATY_ALGORITMY/SPISKOVYE_SHABLONY/SKRIPTY_SHABLONOV/SHABLON_SKRIPTY/
SHABLON_ALGORITM/ALGORITM_SKRIPTY, хелперы algo_ssylka/algo_blok/
check_cards_oshibki/wf_skripty/skripty_importy/requirements/kartochki_
zony/ustarevshie_s_protokolami/ustarevshie_kartochki, правила R7
(shablon_narushenie, pravilo_shablon, pravilo_shablon_sostoyanie),
R8+R9 (pravilo_skripty), R11 (shablon_skripty_narushenie,
pravilo_shablon_skripty), R12 (vorkflou_narushenie,
pravilo_skripty_vorkflou, pravilo_svezhest_sostoyanie), state-правила
(pravilo_spiski, pravilo_bom_sostoyanie, pravilo_skripty_sostoyanie) и
pereproverit (перепроверка открытых задач — закрытие).

Зависимости замкнуты (pathlib/re/subprocess/sys + konstanty/baza/
sync_materials/daty_istorii/protokoly_peresmotra) — обратной
зависимости от dependency_map нет, вынос обошёлся без модуля-геттера
(прецеденты: daty_istorii/protokoly_peresmotra — шаги 8–9,
dolgi_maskirovka/mono_poli_materialov/dubli_fonda_b2/diapazony_
standarty — шаги 4–7, razbor_kartochek/treker7_sootvetstvie/
treker1_materialy — шаги 1–3, fond_bazy — 2026-12-06). CLI
(--push/--state/--graph/--out/--open-keys/--protokoly), PRAVILA,
graph() и re-экспорты daty_istorii/protokoly_peresmotra остались в
dependency_map.py — потребители через ре-экспорт имён: внутренние
вызовы (_main, vgruzit), внешние dm.* — issue_trackers.py
(chto_izmenilos, kartochki_zony, wf_skripty, SHABLON_ALGORITM,
SHABLON_SKRIPTY, ALGORITM_SKRIPTY), master_cycle.py (те же + wf_skripty),
volna_s0.py (SKRIPTY_SHABLONOV, ALGORITM_SKRIPTY), tests/test_smoke.py.
Без CLI.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

# sync_materials — единственный источник ALIASES и правил формы id-ссылок
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_materials as sm  # noqa: E402
# единый скан базы и константы (унификация: класс Baza, карты зон и enum'ы
# раньше были копиями в dependency_map.py и issue_trackers.py)
import konstanty                          # noqa: E402 — GITHUB_LIMIT
from baza import Baza                   # noqa: E402 — до унификации был локальным
from konstanty import (tekushchii_moment,  # единая инъекция (запись 4.2)
          # noqa: E402 — каноническая карта зон
    GITHUB_LIMIT,
    TEMPLATY_ZONY,
    ZONY,
    ZONY_IZDELIYA,
)
# протокол дат R7/R11/R12 (шаг 8) и реестр протоколов пересмотра (шаг 9) —
# выносы из dependency_map.py этой записи; dependency_map ре-экспортирует
# их имена внешним потребителям dm.*
from daty_istorii import daty_failov                    # noqa: E402
from protokoly_peresmotra import pokryto_protokolom     # noqa: E402

# дата-время последнего обновления задачи: в теле — полностью, в имени
# GitHub-метки — короткий вариант (серия «задача обновлена …»; метку ставит
# sync_dependency_issues.sh — см. updated.txt); UTC, как расписания воркфлоу
NOW = tekushchii_moment()   # единая инъекция даты/времени (запись 4.2)
TODAY = NOW.date().isoformat()
METKA_OTCHETA = NOW.strftime("%Y-%m-%d %H:%M:%S UTC")
METKA_LABEL = NOW.strftime("задача обновлена %Y-%m-%d %H:%MZ")
GITHUB_LIMIT = konstanty.GITHUB_LIMIT   # практический предел тела issue
MAX_TASKS = 25                # задачи за один прогон (антифлуд; остальное — в след.)
TOP_FILES = 15                # файлов в списке задачи


def _repo_url() -> str:
    """Web-база ссылок на файлы (remote origin): '' без сети/гита."""
    try:
        r = subprocess.run(
            ["git", "-c", "core.quotepath=false", "-C",
             str(pathlib.Path(__file__).resolve().parent.parent),
             "remote", "get-url", "origin"],
            capture_output=True, text=True, timeout=30, check=False)  # PLW1510: код возврата обрабатывается вручную
        url = (r.stdout or "").strip()
    except (OSError, subprocess.SubprocessError):
        return ""
    m = re.match(r"(?:https://github\.com/|git@github\.com:)"
                 r"([^/]+/[^/]+?)(?:\.git)?$", url)
    return f"https://github.com/{m.group(1)}" if m else ""


REPO_URL = _repo_url()        # абсолютные ссылки на алгоритмы в телах задач


# ═══════════════════════════ нарушения → задачи ═══════════════════════════

class Narushenie:
    """Одно нарушенное соизменение — будущая задача (issue)."""

    def __init__(self, key: str, title: str, kategoriya: str, prichina: str,
                 trebuetsya: list[str], files: list[str], kak: str,
                 vazhnost: str = "средняя",
                 algoritmy: list[str] | None = None,
                 analiz: list[str] | None = None):
        self.key = key
        self.title = title
        self.kategoriya = kategoriya
        self.prichina = prichina
        self.trebuetsya = trebuetsya   # строки-требования
        self.files = files             # файлы, которые требуется изменить
        self.kak = kak                  # как исправить
        self.vazhnost = vazhnost
        # алгоритмы, которыми выполнять задачу (имена файлов алгоритмы/)
        self.algoritmy = [a for a in (algoritmy or []) if a in ALGORITMY]
        # факты «что изменилось» для Шага 1 (анализ прежде соизменения,
        # директива 2026-12-08): анализатор собирает их сам — даты,
        # коммиты, зашитые структуры; вывод публикует исполнитель
        self.analiz = analiz or []

    def body(self) -> str:
        """Тело задачи: Шаг 1 — Анализ (ДО правок), Шаг 2 — Соизменение.

        Директива 2026-12-08 (запрос пользователя: «сначала анализ что
        изменилось и взаимосвязи, а только потом соизменение»): задача
        выполняется в два шага; закрытие требует восстановления
        взаимосвязи И опубликованного протокола анализа (маркер
        skynet-dep-анализ:КЛЮЧ в комментарии — заглушки-волны равных
        дат задачу больше не закрывают)."""
        lines = [
            f"<!-- skynet-dep:{self.key} -->",
            f"## {self.kategoriya} — {self.title}",
            "",
            f"**Важность:** {self.vazhnost} · **Категория:** {self.kategoriya} "
            f"· **последнее обновление:** {METKA_OTCHETA}",
            "",
            "## Шаг 1 — Анализ (выполнить ДО правок)",
            "",
            "Прежде чем соизменять, проанализируйте, ЧТО изменилось и какие "
            "взаимосвязи это затрагивает (директива 2026-12-08: сначала "
            "анализ, потом соизменение). Соизменение без записанного "
            "анализа — заглушка и задачу не закрывает (инцидент «волна "
            "равных дат» c4382b571: равные даты закрыли задачи без "
            "анализа).",
            "",
        ]
        if self.analiz:
            lines += ["**Факты для анализа** (собрано анализатором):"]
            lines += [f"- {a}" for a in self.analiz]
            lines.append("")
        lines += [
            "**Протокол анализа** — вывод опубликуйте комментарием к этой "
            "задаче (до или вместе с правками), заполнив шаблон:",
            "",
            f"<!-- skynet-dep-анализ:{self.key} -->",
            "- что изменилось в X: <факты по диффу>",
            "- взаимосвязи: <что связывает X и Y / что зашито в Y>",
            "- что проверено в Y: <какие места Y сверены с изменениями>",
            "- вывод: <что изменено / правки не требуются, потому что …>",
            "",
            "## Шаг 2 — Соизменение (правки по результату анализа)",
            "",
            "### Почему задача возникла (взаимосвязь)",
            "",
            self.prichina,
            "",
            "### Требуется выполнить",
            "",
        ]
        lines += [f"- {t}" for t in self.trebuetsya]
        if self.files:
            lines += ["", "### Файлы, которые требуется изменить", ""]
            shown = self.files[:TOP_FILES]
            lines += [f"- `{f}`" for f in shown]
            if len(self.files) > len(shown):
                lines.append(f"- … и ещё {len(self.files) - len(shown)} "
                             f"(всего {len(self.files)})")
        # каким алгоритмом выполнять задачу — обязательный раздел задач
        lines += algo_blok(self.algoritmy)
        lines += ["", "### Как выполнить", "", self.kak, "",
                  "_Задача создана автоматически воркфлоу "
                  "«Взаимосвязи файлов» (file-dependencies.yml). Закроется "
                  "самостоятельно, когда взаимосвязь будет восстановлена "
                  "И протокол анализа опубликован комментарием с маркером "
                  f"`skynet-dep-анализ:{self.key}`._"]
        return "\n".join(lines)[:GITHUB_LIMIT]


def git(root: pathlib.Path, *args: str) -> str:
    # core.quotepath=false — кириллические пути без восьмеричного экранирования
    r = subprocess.run(["git", "-c", "core.quotepath=false", "-C", str(root), *args],
                       capture_output=True, text=True, timeout=120, check=False)  # PLW1510: код возврата обрабатывается вручную
    return r.stdout if r.returncode == 0 else ""


def chto_izmenilos(root: pathlib.Path, put: str, top: int = 5) -> list[str]:
    """Коммиты, изменившие путь (свежие сверху) — факты «что изменилось
    в X» для Шага 1 задач (анализ прежде соизменения, директива
    2026-12-08): исполнитель видит, ЧТО именно менялось, и анализирует
    затронутые взаимосвязи, вместо выравнивания дат вслепую."""
    vyvod = git(root, "log", "--format=%h %ad %s", "--date=short", "--", put)
    return [s.strip() for s in vyvod.splitlines() if s.strip()][:top]


# ─────────────────────────── R10: переименования ───────────────────────────

def pravilo_md_ssylki(before: Baza, root: pathlib.Path, changed: set,
                       udalennye: set) -> list:
    """Удалён путь → ссылающиеся по md-ссылкам файлы обязаны быть изменены."""
    n = []
    for old in sorted(udalennye):
        if not old.endswith(".md"):
            continue                                   # ссылки только на .md
        if (root / old).exists():
            continue          # путь возвращён в том же дифе (D+A = перемещение)
        istochniki = before.md_links.get(old)
        if not istochniki:
            continue
        ne_obnovleny = sorted(istochniki - changed)
        if not ne_obnovleny:
            continue
        n.append(Narushenie(
            key=f"md:{old}",
            title=f"удалён/переименован файл — обновить md-ссылки "
                   f"в {len(ne_obnovleny)} файлах",
            kategoriya="Битые md-ссылки",
            prichina=(f"Файл `{old}` удалён или переименован, но файлы со "
                      f"ссылками на него в этом же изменении не обновлены "
                      f"(правило R10 карты взаимосвязей)."),
            trebuetsya=["Заменить ссылки на старый путь во всех файлах ниже "
                        "(или вернуть файл на место)."],
            files=ne_obnovleny,
            kak=f"Найти в каждом файле ссылку на `{old}` и заменить её "
                f"на актуальный путь цели. Проверка: "
                f"`python3 scripts/dependency_map.py --state`.",
            vazhnost="высокая",
            algoritmy=["00_единый_алгоритм.md"]))
    return n


# ─────────────────────────── R10: id-ссылки ───────────────────────────

def pravilo_id(before: Baza, after: Baza, changed: set, udalennye: set,
               mod_id: list[tuple[str, str]]) -> list:
    """Исчез/изменился id (или стем) карточки → ссылающиеся файлы — обновить.

    Ключ задачи — семантический якорь (id или стем), на который ссылались:
    по нему же выполняется перепроверка при закрытии задачи."""
    n = []
    mat_keys = after.material_stems()
    tech_keys = after.tech_stems()

    def rezolvitsya(key: str) -> bool:
        """Ключ резолвится карточкой текущего дерева — ссылки не битые."""
        return key in after.by_id or key in mat_keys or key in tech_keys

    # 1) удалённые карточки: их id/стем всё ещё кто-то referencing в before,
    #    но в after ссылок уже нет (обновили) или остались (не обновили)
    for old_rel in sorted(udalennye):
        c = before.by_rel.get(old_rel)
        if not c:
            continue
        kandidaty = [k for k in (c["id"], c["path"].stem,
                                sm.ref_to_stem(c["id"]) if c["id"] else "")
                    if k]
        for key in kandidaty:
            if rezolvitsya(key):
                continue     # карточка переехала (D+A): ссылки по-прежнему живы
            isto = before.id_refs.get(key, {})
            ne_obnovleny = sorted({r for r in isto if r not in changed})
            if not ne_obnovleny:
                continue
            n.append(Narushenie(
                key=f"id:{key}",
                title=f"карточка удалена — обновить {len(ne_obnovleny)} "
                      f"ссылающихся карточек",
                kategoriya="Битые id-ссылки",
                prichina=(f"Карточка `{old_rel}` (id `{c['id']}`) удалена, "
                          f"однако в том же изменении не обновлены карточки, "
                          f"ссылавшиеся на неё по ключу `{key}` "
                          f"(правило R10)."),
                trebuetsya=["Убрать/заменить ссылки на удалённую карточку "
                            "в перечисленных файлах."],
                files=ne_obnovleny,
                kak="Если удаление ошибочно — вернуть карточку; иначе заменить "
                    "ссылки на актуальную цель.",
                vazhnost="высокая",
                algoritmy=["00_единый_алгоритм.md"]))
            break                                        # одна задача на файл
    # 2) id изменён в существующей карточке
    for rel, old_id in mod_id:
        c = after.by_rel.get(rel)
        if not c:
            continue
        for key in (old_id, sm.ref_to_stem(old_id)):
            isto = before.id_refs.get(key, {})
            ne_obnovleny = sorted({r for r in isto
                                   if r != rel and r not in changed})
            if not ne_obnovleny:
                continue
            n.append(Narushenie(
                key=f"id:{key}",
                title=f"id изменён ({old_id} → {c['id']}) — обновить "
                      f"{len(ne_obnovleny)} карточек",
                kategoriya="Битые id-ссылки",
                prichina=(f"В `{rel}` id изменён с `{old_id}` на `{c['id']}`, "
                          f"ссылки на старый id не обновлены (правило R10)."),
                trebuetsya=[f"Заменить `{old_id}` на `{c['id']}` в "
                            f"перечисленных файлах."],
                files=ne_obnovleny,
                kak="Ссылки на старый id ломают BOM и списки: заменить поле "
                    "ссылки на новый id.",
                vazhnost="высокая",
                algoritmy=["00_единый_алгоритм.md"]))
    return n


# ─────────────────────── R2+R6: BOM изменённых карточек ───────────────────────

def bom_problemy(after: Baza, rel: str) -> tuple[list[str], list[str]]:
    """Проблемы согласованности BOM одной карточки (R2/R6):
    (требования, файлы). Пусто — карточка согласована."""
    c = after.by_rel.get(rel)
    if c is None or c["zone"] not in ZONY_IZDELIYA:
        return [], []
    fm = c["fm"]
    trebovaniya, fajly = [], []
    # R2: карточки дочерних частей
    # имя файла части (плоская зона с 2026-12-04): <изделие>_часть_<имя>.md —
    # <изделие> — стем файла этой карточки, <имя> — id части без префикса
    # «часть_<изделие>_» (обёртки — без «__ии» в базовом префиксе)
    moj_stem = c["path"].stem
    baza_stem = moj_stem.removesuffix("__ии")
    for ch in fm.get("дочерние_части") or []:
        if str(ch) not in after.by_id:
            imya = str(ch)
            for pref in (f"часть_{moj_stem}_", f"часть_{baza_stem}_", "часть_"):
                if imya.startswith(pref):
                    imya = imya[len(pref):]
                    break
            trebovaniya.append(f"создать карточку части `{ch}` (нет в базе)")
            fajly.append(f"{c['zone']}/{moj_stem}_часть_{imya}.md")
    # R2: родитель ссылается назад
    par = str(fm.get("родитель") or "")
    if par not in ("", "None", "null"):
        p = after.card_by_id(par)
        if p is None:
            trebovaniya.append(f"создать/вернуть карточку родителя `{par}` "
                                f"(на неё ссылается `родитель`)")
        elif c["id"] and c["id"] not in (p["fm"].get("дочерние_части") or []):
            trebovaniya.append(f"добавить `{c['id']}` в `дочерние_части` "
                                f"родителя `{p['rel']}`")
            fajly.append(p["rel"])
    # R6: доли массы родитель ↔ часть
    for mp in fm.get("материалы_частей") or []:
        ch_id = str(mp.get("часть") or "")
        dolya = mp.get("доля_массы")
        ch = after.card_by_id(ch_id)
        if ch and isinstance(dolya, (int, float)):
            d = ch["fm"].get("доля_массы_родителя")
            if isinstance(d, (int, float)) and \
                    abs(float(dolya) - float(d)) > 0.011:
                trebovaniya.append(
                    f"согласовать долю массы `{ch_id}`: "
                    f"у родителя {dolya}, у части {d}")
                fajly.append(ch["rel"])
    # R6: сумма долей (только если доли вообще указаны)
    dolee = [float(mp.get("доля_массы")) for mp in
             (fm.get("материалы_частей") or [])
             if isinstance(mp.get("доля_массы"), (int, float))]
    if dolee and abs(sum(dolee) - 1.0) > 0.02:
        trebovaniya.append(f"сумма долей массы = {sum(dolee):.3f} "
                           f"(ожидается 1.0, допуск 0.02)")
    return trebovaniya, fajly


def pravilo_bom(after: Baza, izmenennye: set) -> list:
    """Изменённая карточка изделия/части: дети существуют, родитель ссылается
    назад, доли массы согласованы в обе стороны (R2, R6)."""
    n = []
    zatronutye = {rel for rel in izmenennye if rel in after.by_rel}
    # плюс родители изменённых частей
    for rel in list(zatronutye):
        par = str(after.by_rel[rel]["fm"].get("родитель") or "")
        p = after.card_by_id(par)
        if p:
            zatronutye.add(p["rel"])
    for rel in sorted(zatronutye):
        trebovaniya, fajly = bom_problemy(after, rel)
        if not trebovaniya:
            continue
        n.append(Narushenie(
            key=f"bom:{rel}",
            title=f"изменения карточки требуют "
                  f"{len(trebovaniya)} соизменений BOM",
            kategoriya="Согласованность BOM",
            prichina=(f"Карточка `{rel}` изменена (правила R2/R6): иерархия "
                      f"и доли массы связаны ссылками `дочерние_части` / "
                      f"`родитель` / `материалы_частей`, их согласованность "
                      f"не восстановлена."),
            trebuetsya=trebovaniya,
            files=fajly,
            kak="Создать недостающие карточки частей по "
                "шаблоны/шаблон_изделия.md, дополнить `дочерние_части` "
                "родителя, согласовать доли массы (сумма долей = 1).",
            vazhnost="высокая",
            algoritmy=["00_единый_алгоритм.md"]))
    return n


# ─────────────────────── R7: шаблон → карточки типа ───────────────────────

# шаблон → зоны, карточки которых обязаны ему соответствовать (check_cards.py)
# и шаблон → алгоритм выполнения (алгоритмы/README.md, состав 00–12)
# TEMPLATY_ZONY (шаблон → зоны) — из konstanty.py (KARTA_ZON)

# ── алгоритмы выполнения задач (алгоритмы/) ─────────────────────────────────
# ключ — имя файла алгоритма; описание печатается в теле задачи.
# Каждая задача ОБЯЗАНА ссылаться на алгоритм, которым её выполнять
# (запрос 2026-12-07: 18 файлов 00–17 объединены в один —
#  алгоритмы/00_единый_алгоритм.md; соответствие старых номеров —
#  раздел 0 единого алгоритма).
ALGORITMY = {
    "00_единый_алгоритм.md":
        "ЕДИНЫЙ алгоритм работы базы (объединение 00–17, запрос 2026-12-07): "
        "порядок стадий С1–С8 с фундаментом Б1–Б3 между С5 и С6, "
        "универсальный конвейер карточки, конвейеры 10 типов, ворота "
        "Т01–Т12, горизонтали (списки, соизменения R1–R12, качество, "
        "коммиты), управление (трекеры, реестры, воркфлоу)",
}

# шаблон → алгоритм, по которому приводятся карточки типа в соответствие
TEMPLATY_ALGORITMY = {f"шаблоны/{imya}": "00_единый_алгоритм.md"
                       for imya in (
    "шаблон_материала.md", "шаблон_технологии.md",
    "шаблон_стандарта.md", "шаблон_исследовательской_группы.md",
    "шаблон_изделия.md", "шаблон_модели.md", "шаблон_произведения.md",
    "шаблон_фантастического_материала.md",
    "шаблон_ии_улучшения.md", "шаблон_реализации_модели.md")}

# запрос 2026-12-07 (объединение 00–17 в 00_единый_алгоритм.md):
# каждый карточный шаблон связан с единым алгоритмом — конвейер его
# типа — раздел 3 единого алгоритма (3.1 материал, 3.2 изделие,
# 3.3 технология, 3.4 модель, 3.5 реализация, 3.6 стандарт, 3.7 группа,
# 3.8 произведение, 3.9 фантастический материал, 3.10 обёртка §12.7).

# ── R11: шаблон → скрипты-потребители (куда зашита структура шаблона) ──
# Списковые шаблоны: структура генерируемых сводных списков (R1).
SPISKOVYE_SHABLONY = tuple(
    f"шаблоны/{imya}"
    for imya in (
        "шаблон_списка_материалов.md", "шаблон_списка_технологий.md",
        "шаблон_списка_стандартов.md",
        "шаблон_списка_исследовательских_групп.md",
        "шаблон_списка_изделий.md", "шаблон_списка_частей.md",
        "шаблон_списка_моделей.md", "шаблон_списка_произведений.md",
        "шаблон_списка_фантастических_материалов.md",
        "шаблон_списка_реализаций.md", "шаблон_сводного_реестра.md"))

# скрипт → (шаблоны, что именно зашито): изменение шаблона обязывает
# пересмотреть скрипт-потребитель (правило R11). Карточные шаблоны —
# TEMPLATY_ZONY; списковые — SPISKOVYE_SHABLONY.
SKRIPTY_SHABLONOV = {
    "scripts/konstanty.py": (
        tuple(TEMPLATY_ZONY),
        "единый источник констант: enum'ы полей (класс/вариант/сингония/"
        "категории…) и каноническая карта зон KARTA_ZON (производные ZONY, "
        "TEMPLATY_ZONY, SHABLONY_SOOTVETSTVIYA)"),
    "scripts/baza.py": (
        tuple(TEMPLATY_ZONY),
        "скан базы Baza: обход зон по KARTA_ZON, read_fm (структура "
        "front matter «---» карточных шаблонов)"),
    "scripts/check_cards.py": (
        tuple(TEMPLATY_ZONY),
        "структурные правила зон (enum'ы и карта зон — scripts/konstanty.py; "
        "скан — scripts/baza.py)"),
    "scripts/validate_templates.py": (
        tuple(TEMPLATY_ZONY) + SPISKOVYE_SHABLONY,
        "правила валидации шаблонов v10/v11 (состав, чек-лист, метаданные, "
        "структурные правила; enum-списки — scripts/konstanty.py)"),
    "scripts/sync_materials.py": (
        ("шаблоны/шаблон_материала.md",),
        "формат пустых заглушек материалов (класс-enum в чек-листе, поля; "
        "v10.3 — версия_схемы 10.3, чек-лист: химическая_стойкость — числа 0–5) "
        "+ конвенция машиночитаемых ссылок раздела «Аналоги и заменители» "
        "(id в бэктиках, `<id>.md` — пустой шаблон по ссылке; публичные имена "
        "карточек — id-подобные заголовки «# batio3» — заголовок ≠ стем файла) "
        "+ YAML-поле «альтернативы» (машиночитаемый перечень — KAS-номер или "
        "стем файла; сбор значений в зоне 2в, тот же проход; запрос 2026-12-04)"),
    "scripts/ai_improvements.py": (
        ("шаблоны/шаблон_материала.md",
         "шаблоны/шаблон_ии_улучшения.md",
         "шаблоны/шаблон_изделия.md"),
        "сбор кандидатов ИИ-улучшений изделий (запрос 2026-12-04): YAML-поле "
        "«альтернативы» карточек материалов (формат значений — KAS-номер/стем "
        "файла) × BOM изделий → раздел «Реестр 2» единого трекера (бывший "
        "файл-очередь результаты/_ии_улучшения_изделий.md слит без потерь "
        "2026-12-23); v11.1 (запрос пользователя 2026-12-04, тот же день): "
        "+ значимые_параметры собственных записей неделимых частей (шаблон "
        "изделия v11.1: параметр → направление улучшения, канон "
        "PARAMETRY_MATERIALA — konstanty.py) → ПРОГНОЗ кандидата по числовым "
        "свойствам основных вариантов; обёртки НЕ создаёт (обоснование — "
        "раздел 3.10 единого алгоритма); тот же сбор — Трекер 9 (issue_trackers.py)"),
    "scripts/realizations.py": (
        ("шаблоны/шаблон_модели.md", "шаблоны/шаблон_реализации_модели.md"),
        "сбор прогресса реализаций моделей (запрос 2026-12-04): "
        "expected_subsystems карточек моделей (шаблон модели) × "
        "подсистемы_покрыты/покрытие_функций_pct карточек реализаций (шаблон "
        "реализации) → ПРОЦЕНТ ВЫПОЛНЕНИЯ КАЖДОЙ МОДЕЛИ — реестр результаты/"
        "_реализации_моделей.md; конвейер создания — раздел 4.4 единого "
        "алгоритма; тот же сбор — Трекер 10 (issue_trackers.py)"),
    "scripts/check_requirements.py": (
        ("шаблоны/шаблон_модели.md", "шаблоны/шаблон_реализации_модели.md"),
        "соответствие реализаций моделей требованиям Т01–Т12 (запрос "
        "2026-12-04): expected_subsystems, физика_канон, "
        "реализация_промышленная/реализация_ии карточек моделей (шаблон "
        "модели) × подсистемы_покрыты, используемые_*, метаданные, "
        "основные/наследуемые/дополнительные карточек реализаций (шаблон "
        "реализации) → раздел «Реестр 4» единого трекера (бывший файл "
        "результаты/_требования_реализаций.md слит без потерь 2026-12-23); "
        "реестр требований — konstanty.py TREBOVANIYA_REALIZACII; конвейер — "
        "раздел 4.9 единого алгоритма; тот же сбор — Трекер 11 "
        "(issue_trackers.py)"),
    "scripts/fond_bazy.py": (
        ("шаблоны/шаблон_материала.md", "шаблоны/шаблон_технологии.md",
         "шаблоны/шаблон_изделия.md", "шаблоны/шаблон_стандарта.md"),
        "сборщик фундамента базы — стадии Б1–Б3 единого алгоритма (запрос "
        "2026-12-06): null-долг и дубли по CAS Трекера 1 (перенос из "
        "issue_trackers.py БЕЗ изменения алгоритма — одно место логики, "
        "F26: структурные_варианты[].существует/блоки свойств/цена — "
        "заполненность; cas — N-N-N/без номера; названия/ALIASES — "
        "дедупликация), cas-статистика, заглушки по обратным ссылкам, "
        "висячие ссылки на стандарты (НОВЫЙ пробел Трекера 3)/группы/"
        "технологии (технологии_частей, исследовательская_группа, стандарты "
        "материалов/технологий/изделий); тот же сбор — стадии Б1–Б3 реестра "
        "единого цикла (master_cycle.py) и Трекер 12"),
    "scripts/master_cycle.py": (
        ("шаблоны/шаблон_произведения.md", "шаблоны/шаблон_модели.md",
         "шаблоны/шаблон_изделия.md",
         "шаблоны/шаблон_реализации_модели.md"),
        "реестр ЕДИНОГО цикла работы базы — стадии Б1–Б3 (фундамент — "
        "fond_bazy.py) + С1–С8 (запрос 2026-12-06, единый алгоритм; "
        "интеграция существующих конвейеров в один цикл): произведения × "
        "ссылки моделей (С1); функции, физика_канон, expected_subsystems моделей "
        "(С2/С3); категории/уровень_иерархии/дочерние_части/полнота_состава "
        "изделий (С4/С5); используемые_изделия/базовая_модель/метаданные.вариант "
        "реализаций (С4/С8) → раздел «Реестр 5» единого трекера (бывший файл "
        "результаты/_полный_цикл.md слит без потерь 2026-12-23); стадии — "
        "konstanty.py STADII_POLNOGO_TSIKLA (единый источник); сборщики С6–С8 "
        "импортируются (realizations.py, check_requirements.py, "
        "ai_improvements.py); конвейер — единый алгоритм, разделы 1 и 4; "
        "тот же сбор — Трекер 12 (issue_trackers.py)"),
    "scripts/razbor_kartochek.py": (
        tuple(TEMPLATY_ZONY),
        "разбор карточек против шаблона зоны — RE_OBYAZATELNO_USLOVNO, "
        "razbor_shablona/razdely_tela/_ssylki_bom/net_razdely_kartochki/"
        "diff_kartochki (вынесен из issue_trackers.py 2026-12-31, запись 3.9 "
        "«нерешенных проблем»; потребители — ре-экспорт в issue_trackers.py, "
        "вызовы master_cycle.py; контракт: маркеры «# →» обязательности, "
        "разделы «##», метаданные.версия_схема)"),
    "scripts/treker1_materialy.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 1 — материалы: null-долг/дубли CAS/заглушки/наихудшие значения — "
        "build_1 (вынесен из issue_trackers.py 2026-12-31, запись 3.9 «нерешенных "
        "проблем», шаг 3; потребители — ре-экспорт в issue_trackers.py, реестр "
        "TRACKERY; режим рендера — через модуль-геттер `it.` в момент вызова; "
        "сбор — scripts/fond_bazy.py, константы — scripts/konstanty.py)"),
    "scripts/treker7_sootvetstvie.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 7 — соответствие карточек шаблонам зон: _dannye_7/"
        "_chasti_7_*/build_7/telo_7_dreif/telo_7_tela (вынесен из "
        "issue_trackers.py 2026-12-31, запись 3.9 «нерешенных проблем», шаг 2; "
        "потребители — ре-экспорт в issue_trackers.py, реестры TRACKERY/"
        "CHASTI_TREKEROV; режим рендера трекера — через модуль-геттер `it.` "
        "в момент вызова; сбор — scripts/razbor_kartochek.py, зоны — "
        "scripts/konstanty.py)"),
    "scripts/treker10_realizacii.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 10 — реализации моделей: проценты выполнения — build_10/telo_10_s2/s3/s6/TELA_CHASTEY_10 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 12; потребители — ре-экспорт в issue_trackers.py, реестры TRACKERY/TELA_CHASTEY_10, ediny_treker.py — tela_razdelov; режим рендера трекера — через модуль-геттер `it.` в момент вызова; сбор — scripts/realizations.py (кэш F26), константы — scripts/konstanty.py)"),
    "scripts/treker2_dekompoziciya.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 2 — декомпозиция изделий: сводки/сверки/доли массы/долги — build_2 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 13; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера — через модуль-геттер `it.` в момент вызова; сбор — scripts/fond_bazy.py — замаскированные сверки и долги сверки (dolgi_maskirovka.py), константы — scripts/konstanty.py)"),
    "scripts/treker3_visyachie_ssyilki.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 3 — висячие ссылки: материалы/технологии/группы/модели, битые md-ссылки, упомянутые стандарты — build_3 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 14; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера — через модуль-геттер `it.` в момент вызова; сбор — scripts/baza.py (ссылки и стемы), scripts/fond_bazy.py — упомянутые стандарты (запись 9, ре-экспорт diapazony_standarty.py), scripts/sync_materials.py — стемы технологий; константы — scripts/konstanty.py)"),
    "scripts/treker6_svezhost.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 6 — свежесть взаимосвязей по датам файлов: линия следования R7/R11/R12 и enum-синхронизация §6 — ENUM_SOOTVETSTVIYA/enum_iz_shablona/build_6 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 15; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера — через модуль-геттер `it.` в момент вызова; сбор — scripts/dependency_map.py — даты файлов (daty_istorii.py), протоколы (protokoly_peresmotra.py), карты (pravila_sozmenenij.py), scripts/check_cards.py — enum-константы §6; константы — scripts/konstanty.py)"),
    "scripts/treker9_ii_uluchsheniya.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 9 — ИИ-улучшения изделий: подбор альтернатив — build_9 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 16; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера и режим REZHIM_FAYLA — через модуль-геттер `it.` в момент вызова; сбор — scripts/ai_improvements.py — sobrat_dannye/reestr_md; константы — scripts/konstanty.py)"),
    "scripts/treker11_trebovaniya.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 11 — требования к реализациям моделей: соответствие Т01–Т13 — build_11 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 17; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера и режим REZHIM_FAYLA — через модуль-геттер `it.` в момент вызова; сбор — scripts/check_requirements.py — sobrat_dannye; константа категорий — scripts/konstanty.py KATEGORII_TREBOVANII)"),
    "scripts/treker12_polnyi_cikl.py": (
        tuple(TEMPLATY_ZONY),
        "Трекер 12 — единый цикл базы: фундамент Б1–Б3 + полный цикл С1–С8 — build_12 (вынесен из issue_trackers.py 2027-01-01, запись 3.9 «нерешенных проблем», шаг 18; потребители — ре-экспорт в issue_trackers.py, реестр TRACKERY; хелперы рендера и режим REZHIM_FAYLA — через модуль-геттер `it.` в момент вызова; сбор — scripts/master_cycle.py — sobrat_dannye, круговой импорт разрешается лениво)"),
    "scripts/issue_trackers.py": (
        tuple(TEMPLATY_ZONY),
        "разделы единого трекера по полям карточных шаблонов — заголовки "
        "по стадиям, бывшие трекеры 0–12 (библиотека "
        "build-функций для ediny_treker.py; блок разбора карточек — "
        "ре-экспорт из scripts/razbor_kartochek.py 2026-12-31; группа "
        "Трекера 7 — ре-экспорт из scripts/treker7_sootvetstvie.py "
        "2026-12-31; build_1 (Трекер 1) — ре-экспорт из "
        "scripts/treker1_materialy.py 2026-12-31; Трекер 10 — ре-экспорт "
        "из scripts/treker10_realizacii.py 2027-01-01; Трекер 2 — "
        "ре-экспорт из scripts/treker2_dekompoziciya.py 2027-01-01; "
        "Трекер 3 — ре-экспорт из scripts/treker3_visyachie_ssyilki.py "
        "2027-01-01 (шестой ре-экспорт); Трекер 6 — ре-экспорт из "
        "scripts/treker6_svezhost.py 2027-01-01 (седьмой ре-экспорт); "
        "Трекер 9 — ре-экспорт из scripts/treker9_ii_uluchsheniya.py "
        "2027-01-01 (восьмой ре-экспорт); Трекер 11 — ре-экспорт из "
        "scripts/treker11_trebovaniya.py 2027-01-01 (девятый "
        "ре-экспорт); Трекер 12 — ре-экспорт из "
        "scripts/treker12_polnyi_cikl.py 2027-01-01 (десятый "
        "ре-экспорт); скан базы — "
        "scripts/baza.py; константы — scripts/konstanty.py; v11.1: неделимость, "
        "отбрасывание_при_интеграции, полнота_состава — Трекер 2, "
        "значимые_параметры/прогноз — Трекер 9; Трекер 10 — проценты выполнения "
        "моделей, сбор — realizations.py; Трекер 11 — соответствие реализаций "
        "требованиям Т01–Т12, сбор — check_requirements.py)"),
    "scripts/lint_backlog.py": (
        tuple(TEMPLATY_ZONY),
        "категории линт-долга по разделам карточных шаблонов (проверки — "
        "check_cards.py, константы — scripts/konstanty.py)"),
    "scripts/pravila_sozmenenij.py": (
        tuple(TEMPLATY_ZONY),
        "правила соизменений R1–R12: константы отчёта, Narushenie (тела "
        "задач), карты ALGORITMY/TEMPLATY_ALGORITMY/SPISKOVYE_SHABLONY/"
        "SKRIPTY_SHABLONOV/SHABLON_SKRIPTY/SHABLON_ALGORITM/ALGORITM_SKRIPTY "
        "и pravilo_* + bom_problemy + pereproverit (вынесен из "
        "dependency_map.py 2026-12-31, запись 3.9 «нерешенных проблем», "
        "шаг 10; потребители — ре-экспорт имён в dependency_map.py — CLI "
        "--push/--state/--graph/--out; сам модуль без CLI)"),
    "scripts/dependency_map.py": (
        tuple(TEMPLATY_ZONY),
        "CLI правил соизменений (--push/--state/--graph/--out/--open-keys/"
        "--protokoly): PRAVILA, graph(), выгрузка задач; правила R1–R12, "
        "Narushenie и карты — ре-экспорт из scripts/pravila_sozmenenij.py "
        "(вынос 2026-12-31, запись 3.9, шаг 10); карта шаблон → зоны — "
        "scripts/konstanty.py"),
    "scripts/generate_lists.py": (
        SPISKOVYE_SHABLONY,
        "структура генерируемых сводных списков и реестра (enum-разделы — "
        "scripts/konstanty.py)"),
}

# обратная карта: шаблон → скрипты-потребители (для R11/Трекера 6)
SHABLON_SKRIPTY: dict[str, list[str]] = {}
for _skr, (_shb, _poc) in SKRIPTY_SHABLONOV.items():
    for _s in _shb:
        SHABLON_SKRIPTY.setdefault(_s, []).append(_skr)

# ── линия следования Трекера 6 (запрос 2026-12-03): шаблоны → алгоритмы →
# скрипты → воркфлоу → карточки. Звенья-синхронизации (обе стороны ссылаются
# на содержание друг друга) проверяются в ОБЕИХ НАПРАВЛЕНИЯХ: старее любая
# сторона — она и не пересматривалась (подтверждение пересмотра —
# соизменение: дата файла не старее). Звенья-потребления (R11/R12/R7)
# проверяются по направлению обязательства. Сводка — issue_trackers.py,
# Трекер 6 §1/§2; методология — алгоритмы/12_алгоритм_взаимосвязей.md. ──

# Звено 1 «шаблоны ↔ алгоритмы»: шаблон типа ↔ алгоритм типа
# (TEMPLATY_ALGORITMY), списковые шаблоны и реестр ↔ алгоритм списков.
SHABLON_ALGORITM: dict[str, str] = dict(TEMPLATY_ALGORITMY)
for _sp in SPISKOVYE_SHABLONY:
    SHABLON_ALGORITM.setdefault(_sp, "00_единый_алгоритм.md")

# Звено 2 «алгоритмы ↔ скрипты»: алгоритм ↔ скрипт-реализатор (процесс —
# реализация; документация следует за кодом, код — за процессом). Начальная
# карта — пары с однозначной реализацией; 00 — универсальный конвейер
# (не один файл), 01–10 реализуются конвейером в целом (check_cards.py +
# генерация/синхронизация) — пары добавляются по мере фиксации реализаций.
# запрос 2026-12-07 (объединение 00–17): единый алгоритм ↔
# скрипты-реализаторы его конвейеров (списки — 5.1, взаимосвязи — 5.2,
# ИИ-улучшения — 4.10, реализации — 4.9, требования — 4.11,
# фундамент и цикл — 1.5; трекеры — раздел 6).
ALGORITM_SKRIPTY: dict[str, tuple[str, ...]] = {
    "00_единый_алгоритм.md": ("scripts/generate_lists.py",
                               "scripts/dependency_map.py",
                               "scripts/ai_improvements.py",
                               "scripts/realizations.py",
                               "scripts/check_requirements.py",
                               "scripts/fond_bazy.py",
                               "scripts/master_cycle.py",
                               "scripts/issue_trackers.py",
                               "scripts/ediny_treker.py",
                               "scripts/cascade_invalidate.py"),
}
# 2026-12-08 (волна «правильный порядок выполнения» — задача пользователя:
#   «оптимизируй общий трекер, скрипты и воркфлоу…»): звено 2 дополнено
#   реализаторами §1.5/§6.1 единого алгоритма: ediny_treker.py (единый
#   трекер: снимок цикла + сводки разделов + аудиты осиротевших и
#   каскадной перепроверки) и cascade_invalidate.py (граф зависимостей
#   + каскадная перепроверка + осиротевшие). Раньше пары не были
#   зафиксированы — изменение алгоритма не обязывало пересматривать эти
#   скрипты (протокол дат звена 2 их не контролировал).


def algo_ssylka(imya: str) -> str:
    """Ссылка на алгоритм для тела задачи: абсолютная (web) при наличии
    remote, иначе относительный путь (локальный запуск)."""
    rel = f"алгоритмы/{imya}"
    return f"[`{rel}`]({REPO_URL + '/blob/HEAD/' + rel if REPO_URL else rel})"


def algo_blok(imena: list[str]) -> list[str]:
    """Раздел «Алгоритмы выполнения» для тела задачи."""
    if not imena:
        return []
    lines = ["", "### Алгоритмы выполнения", "",
             "Выполнять задачу по алгоритмам (порядок — как перечислено):", ""]
    lines += [f"- {algo_ssylka(i)} — {ALGORITMY.get(i, 'см. алгоритмы/README.md')}"
              for i in imena if i in ALGORITMY]
    return lines


def check_cards_oshibki(root: pathlib.Path) -> dict[str, int]:
    """Прогон check_cards.py (без --fix): зона → число строк с ошибками.

    Результат кэшируется на уровне модуля: диф- и state-режимы и перепроверка
    зовут прогон по нескольку раз — второго запуска не нужно."""
    if root in _OSH_KESH:
        return _OSH_KESH[root]
    try:
        r = subprocess.run(
            [sys.executable, str(root / "scripts" / "check_cards.py")],
            capture_output=True, text=True, timeout=600, cwd=str(root), check=False)  # PLW1510: код возврата обрабатывается вручную
        vyvod = r.stdout or r.stderr or ""
    except (OSError, subprocess.SubprocessError):
        return {}
    zony: dict[str, int] = {}
    for ln in vyvod.splitlines():
        m = re.match(r"\s*!\s*(.+?)\s*[(:]", ln)
        if not m:
            continue
        put = m.group(1).strip()
        for zona in ZONY:
            if put.startswith(zona[0] + "/"):
                zony[zona[0]] = zony.get(zona[0], 0) + 1
                break
    _OSH_KESH[root] = zony
    return zony


_OSH_KESH: dict[pathlib.Path, dict[str, int]] = {}


def ustarevshie_s_protokolami(root: pathlib.Path, sh: str
                               ) -> tuple[list[str], list[str]]:
    """R7: (непересмотренные без протокола, покрытые протоколом) —
    карточки старее шаблона, разделённые реестром протоколов
    (покрытые не считаются нарушением свежести)."""
    bez, s_protokolom = [], []
    for r in ustarevshie_kartochki(root, sh):
        if pokryto_protokolom(root, "R7", sh, r):
            s_protokolom.append(r)
        else:
            bez.append(r)
    return bez, s_protokolom


def kartochki_zony(root: pathlib.Path, zona: str) -> list[str]:
    """Карточки зоны (repo-относительные пути).

    Как Baza: сводные списки _*.md — не карточки, но _index.md — карточка
    (реализации моделей хранятся в _index.md; зоны изделий с 2026-12-04
    плоские — <имя>.md и <изделие>_часть_<имя>.md)."""
    zp = root / zona
    if not zp.is_dir():
        return []
    rec = dict(ZONY).get(zona, False)
    it = zp.rglob("*.md") if rec else zp.glob("*.md")
    return [p.relative_to(root).as_posix() for p in sorted(it)
            if not (p.name.startswith("_") and p.name != "_index.md")]


def ustarevshie_kartochki(root: pathlib.Path, sh: str) -> list[str]:
    """Карточки зон шаблона, не обновлявшиеся после его изменения (R7).

    Сравнение по датам файлов: карточка старее шаблона = не пересматривалась
    после изменения шаблона — её соответствие новой структуре не подтверждено
    (check_cards.py ловит только то, что знает сам скрипт — это и есть
    замаскированная проблема, которую закрывает протокол дат)."""
    daty = daty_failov(root)
    d_sh = daty.get(sh)
    if not d_sh:
        return []
    out = []
    for zona in TEMPLATY_ZONY.get(sh, ()):
        for rel in kartochki_zony(root, zona):
            d = daty.get(rel)
            if d and d < d_sh:
                out.append(rel)
    return sorted(out)


def shablon_narushenie(root: pathlib.Path, sh: str, diff: bool) -> Narushenie:
    """Задача R7 по шаблону: несоответствие карточек (check_cards) и/или
    неподтверждённая свежесть (даты файлов). Общий конструктор для диф- и
    state-режимов — текст различается только причиной."""
    zony = TEMPLATY_ZONY[sh]
    osh = check_cards_oshibki(root)
    ochibok = sum(osh.get(z, 0) for z in zony)
    # протоколы пересмотра (запись 19, 2026-12-17): карточки, покрытые
    # реестром, НЕ считаются непересмотренными — задача создаётся только
    # на непокрытые (пересмотр без правок подтверждён протоколом)
    ustarevshie, pokrytye = ustarevshie_s_protokolami(root, sh)
    # факты «что изменилось» (Шаг 1 — анализ прежде соизменения): коммиты
    # шаблона — исполнитель анализирует их диффы, а не равняет даты волной
    komity = chto_izmenilos(root, sh)
    analiz = [f"изменения `{sh}` — последние коммиты (дифф каждого: "
              f"`git diff <хэш>^ -- '{sh}'`):"]
    if komity:
        analiz += [f"- {k}" for k in komity]
    else:
        analiz.append("- коммитов нет (файл не запушен) — анализ по локальному диффу")
    analiz.append(
        f"взаимосвязь: в карточках зон "
        f"{', '.join(f'`{z}`' for z in zony)} структура обязана следовать "
        f"шаблону; карточек, не обновлявшихся после его изменения: "
        f"**{len(ustarevshie)}**")
    if diff:
        prichina = (f"Изменён `{sh}` (правило R7): карточки зон "
                    f"{', '.join(f'`{z}`' for z in zony)} обязаны "
                    f"соответствовать шаблону И быть пересмотренными после "
                    f"его изменения; форматные дефекты чинит автоматически "
                    f"конвейер карточек card-pipeline.yml "
                    f"(джоба fix-cards), структурные — вручную.")
    else:
        prichina = (f"Шаблон `{sh}` (правило R7): {len(ustarevshie)} карточек "
                    f"зон {', '.join(f'`{z}`' for z in zony)} не обновлялись "
                    f"после его изменения (сравнение по датам файлов) — их "
                    f"соответствие структуре шаблона не подтверждено"
                    + ("; есть и ошибки check_cards.py"
                       if ochibok else "") + ".")
    return Narushenie(
        key=f"shablon:{sh}",
        title=f"шаблон {pathlib.Path(sh).name} изменён — привести "
              "карточки типа в соответствие",
        kategoriya="Шаблон → карточки",
        prichina=prichina,
        trebuetsya=[
            "прогнать `python3 scripts/check_cards.py` и убрать "
            "структурные ошибки (обязательные поля, enum, разделы)",
            f"ошибок в карточках зон сейчас: {ochibok} "
            f"(после автоисправлений см. CI)",
            f"карточек, не обновлявшихся после изменения шаблона "
            f"(по датам файлов): {len(ustarevshie)} — пересмотреть их по "
            f"новому шаблону (сводка и список — Трекер 6 §5)",
            "задача закрывается автоматически, когда и ошибки check_cards, "
            "и непересмотренные карточки обнулятся (сравнение по датам)"],
        files=ustarevshie[:TOP_FILES],
        kak="Изменение шаблона обязывает все карточки типа следовать новой "
            "структуре. Проверьте прогон конвейера карточек «Конвейер "
            "карточек — автоисправление и сводные списки» и правьте карточки зоны; подтверждение пересмотра "
            "карточки — её соизменение (дата файла не старее даты шаблона)",
        vazhnost="средняя",
        algoritmy=["00_единый_алгоритм.md"],
        analiz=analiz)


def pravilo_shablon(root: pathlib.Path, izmenennye: set) -> list:
    """Изменён шаблон → карточки зоны должны соответствовать (check_cards)
    и быть пересмотренными после изменения (свежесть по датам, R7).

    Диф-режим создаёт задачу только при фактическом нарушении (структурные
    ошибки ИЛИ карточки старее шаблона) — зеркально условию закрытия
    (инцидент 2026-12-08 «соизменения накапливаются»: соизменённая волна
    равных дат порождала задачи, которые закрывала ближайшая
    перепроверка)."""
    n = []
    for sh in sorted(rel for rel in izmenennye if rel in TEMPLATY_ZONY):
        osh = check_cards_oshibki(root)
        ochibok = sum(osh.get(z, 0) for z in TEMPLATY_ZONY[sh])
        if ochibok == 0 and not ustarevshie_s_protokolami(root, sh)[0]:
            continue
        n.append(shablon_narushenie(root, sh, diff=True))
    return n


def pravilo_shablon_sostoyanie(root: pathlib.Path) -> list:
    """R7 (состояние): шаблон новее части карточек зоны или есть ошибки —
    задача существует/переоткрывается, пока не подтверждены все карточки.

    Снимает маскировку: раньше задача закрывалась по нулям ошибок check_cards
    (скрипт знает только свои правила), хотя карточки со старой структурой
    никто не пересматривал (инцидент #3224/#3225: созданы с «0 ошибок» и
    закрыты через 2 минуты при 216 непересмотренных карточках)."""
    n = []
    for sh in sorted(TEMPLATY_ZONY):
        osh = check_cards_oshibki(root)
        ochibok = sum(osh.get(z, 0) for z in TEMPLATY_ZONY[sh])
        if ochibok == 0 and not ustarevshie_s_protokolami(root, sh)[0]:
            continue
        n.append(shablon_narushenie(root, sh, diff=False))
    return n


# ─────────────────── R8+R9: скрипты → воркфлоу/зависимости ───────────────────

def wf_skripty(root: pathlib.Path) -> dict[str, set[str]]:
    """Карта «скрипт → воркфлоу/экшен, где путь упомянут» (текущее дерево).

    Только рабочие строки YAML: строки-комментарии пропускаются — упоминание
    скрипта в комментарии (например, в close-all-issues.yml) запуском не
    является. .py и .sh (lib_labels.sh, sync_*.sh, commit_if_changed.sh).
    Сканируются .github/workflows/*.yml И .github/actions/*/action.yml —
    композитные экшены запускают скрипты наравне с воркфлоу (R8/R12).
    Результат кэшируется на уровне модуля:wf_skripty зовут по нескольку
    раз за прогон (R8, R12, Трекер 6 §4) — повторных чтений не нужно."""
    if root in _WF_KESH:
        return _WF_KESH[root]
    upominaniya: dict[str, set[str]] = {}
    wf_dir = root / ".github" / "workflows"
    fajly: list[pathlib.Path] = []
    if wf_dir.is_dir():
        fajly += sorted(wf_dir.glob("*.yml"))
    ac_dir = root / ".github" / "actions"
    if ac_dir.is_dir():
        fajly += sorted(ac_dir.glob("*/action.yml"))
    for wf in fajly:
        otn = wf.relative_to(root).as_posix()
        txt = wf.read_text(encoding="utf-8", errors="replace")
        for ln in txt.splitlines():
            if ln.lstrip().startswith("#"):
                continue
            for m in re.finditer(r"scripts/([A-Za-z0-9_.-]+\.(?:py|sh))",
                                 ln):
                upominaniya.setdefault(f"scripts/{m.group(1)}", set()).add(otn)
    _WF_KESH[root] = upominaniya
    return upominaniya


_WF_KESH: dict[pathlib.Path, dict[str, set[str]]] = {}


def skripty_importy(paths: list[pathlib.Path]) -> set[str]:
    """Сторонние импорты (не stdlib, не соседние модули scripts/)."""
    sosedi = {p.stem for p in (paths[0].parent.glob("*.py") if paths else [])}
    importy: set[str] = set()
    for p in paths:
        for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", ln)
            if m and m.group(1) not in sys.stdlib_module_names \
                    and m.group(1) not in sosedi:
                importy.add(m.group(1))
    return importy


def requirements(root: pathlib.Path) -> str:
    try:
        return (root / "scripts" / "requirements.txt").read_text(
            encoding="utf-8").lower()
    except OSError:
        return ""


def pravilo_skripty(root: pathlib.Path, izmenennye: set,
                    udalennye: set) -> list:
    """Удалён/переименован скрипт → воркфлоу с его путём; изменены импорты →
    requirements.txt."""
    n = []
    upominaniya = wf_skripty(root)
    # R8: удалённый скрипт всё ещё запускается каким-то воркфлоу
    for rel in sorted(udalennye):
        if not rel.startswith("scripts/") or not rel.endswith(".py"):
            continue
        gde = sorted(upominaniya.get(rel, set()) - izmenennye)
        if not gde:
            continue
        n.append(Narushenie(
            key=f"skript:{rel}",
            title=f"скрипт удалён — поправить {len(gde)} воркфлоу",
            kategoriya="Скрипт → воркфлоу",
            prichina=(f"Файл `{rel}` удалён/переименован, но воркфлоу по-"
                      f"прежнему его запускают (правило R8) — их шаги упадут."),
            trebuetsya=[f"заменить путь `{rel}` на актуальный (или вернуть "
                        f"скрипт)"],
            files=gde,
            kak="Обновить шаги воркфлоу: путь к скрипту, аргументы, "
                "path-фильтры.",
            vazhnost="высокая",
            algoritmy=["00_единый_алгоритм.md"]))
    # R9: импорты сторонних пакетов в изменённых скриптах
    izmen_skripty = [root / rel for rel in sorted(izmenennye)
                     if rel.startswith("scripts/") and rel.endswith(".py")
                     and (root / rel).exists()]
    if izmen_skripty and "scripts/requirements.txt" not in izmenennye:
        req = requirements(root)
        importy = skripty_importy(izmen_skripty)
        ne_pokryto = {i for i in importy
                      if i.lower() not in req and i.lower() != "yaml"}
        if "yaml" in importy and "pyyaml" not in req:
            ne_pokryto.add("pyyaml (импорт yaml)")
        if ne_pokryto:
            n.append(Narushenie(
                key="skripty:requirements",
                title="изменены импорты скриптов — обновить requirements.txt",
                kategoriya="Скрипт → зависимости",
                prichina=("Изменённые скрипты импортируют пакеты, которых нет "
                          "в scripts/requirements.txt (правило R9): "
                          + ", ".join(f"`{i}`" for i in sorted(ne_pokryto))
                          + "."),
                trebuetsya=["добавить пакеты в scripts/requirements.txt "
                            "(с версионными рамками)"],
                files=["scripts/requirements.txt"],
                kak="Дополнить requirements.txt; CI ставит зависимости именно "
                    "из него (кэш pip зависит от файла).",
                vazhnost="средняя",
                algoritmy=["00_единый_алгоритм.md"]))
    return n


# ─────────────────── R11: шаблон → скрипты-потребители ───────────────────

def shablon_skripty_narushenie(root: pathlib.Path, sh: str, starye: list[str],
                               daty: dict[str, str]) -> Narushenie:
    """Задача R11: шаблон изменён, а скрипты-потребители не пересмотрены."""
    starye_str = []
    for skr in starye:
        d = daty.get(skr, "нет коммитов")
        poc = SKRIPTY_SHABLONOV[skr][1]
        starye_str.append(f"`{skr}` ({d}) — {poc}")
    # факты «что изменилось» (Шаг 1 — анализ прежде соизменения)
    komity = chto_izmenilos(root, sh)
    analiz = [f"изменения шаблона `{sh}` — последние коммиты (что именно "
              f"менялось — дифф каждого):"]
    if komity:
        analiz += [f"- {k}" for k in komity]
    else:
        analiz.append("- коммитов нет (файл не запушен) — анализ по локальному диффу")
    analiz += ["что зашито в каждом скрипте-потребителе (карта "
               "SKRIPTY_SHABLONOV — сверить дифф шаблона с этими местами):"]
    analiz += [f"- `{skr}` — {SKRIPTY_SHABLONOV[skr][1]}" for skr in starye]
    return Narushenie(
        key=f"shablon-skripty:{sh}",
        title=f"шаблон {pathlib.Path(sh).name} изменён — пересмотреть "
              f"{len(starye)} скриптов-потребителей",
        kategoriya="Шаблон → скрипты",
        prichina=(f"Изменён `{sh}` (правило R11): в перечисленные скрипты "
                  f"зашита структура шаблона (enum'ы, структурные правила, "
                  f"формат заглушек, разделы трекеров, структура списков) — "
                  f"они обязаны быть пересмотрены после его изменения, "
                  f"соизменений нет. Подтверждение пересмотра — дата файла "
                  f"скрипта не старее даты шаблона (сравнение по датам "
                  f"файлов; сводно — Трекер 6 §3)."),
        trebuetsya=["пересмотреть каждый скрипт ниже против новой структуры "
                    "шаблона и при необходимости обновить:",
                    *starye_str,
                    "если изменений не требуется — подтвердить пересмотр "
                    "соизменением (коммит после изменения шаблона, пусть "
                    "даже с комментарием о пересмотре); задача закроется, "
                    "когда даты всех скриптов-потребителей станут не старее "
                    "даты шаблона",
                    f"также сверить алгоритм типа — "
                    f"`{TEMPLATY_ALGORITMY.get(sh, 'алгоритмы/README.md')}` "
                    f"(описание структуры карточек)"],
        files=starye,
        kak="Найти в скриптах места, где зашита структура шаблона "
            "(SKRIPTY_SHABLONOV в dependency_map.py — карта «что именно "
            "зашито»), обновить их под новую структуру; изменение скрипта "
            "потребует пересмотра запускающих его воркфлоу (правило R12).",
        vazhnost="высокая",
        algoritmy=["00_единый_алгоритм.md"],
        analiz=analiz)


def pravilo_shablon_skripty(root: pathlib.Path, izmenennye: set) -> list:
    """R11 (диф): изменён шаблон → скрипты-потребители не соизменены."""
    daty = daty_failov(root)
    n = []
    for sh in sorted(izmenennye):
        if sh not in SHABLON_SKRIPTY:
            continue
        starye = [skr for skr in SHABLON_SKRIPTY[sh]
                  if skr not in izmenennye
                  and not pokryto_protokolom(root, "R11", sh, skr)]
        if not starye:
            continue
        n.append(shablon_skripty_narushenie(root, sh, starye, daty))
    return n


# ─────────────────── R12: скрипт → запускающие воркфлоу ───────────────────

def vorkflou_narushenie(root: pathlib.Path, wf: str, skripty: list[str],
                        daty: dict[str, str]) -> Narushenie:
    """Задача R12: скрипты новее запускающего их воркфлоу."""
    spisok = [f"`{skr}` ({daty.get(skr, 'нет коммитов')})"
              for skr in skripty]
    imena = [pathlib.Path(s).name for s in skripty]
    if len(imena) > 3:
        imena = imena[:3] + [f"и ещё {len(skripty) - 3}"]
    # факты «что изменилось» (Шаг 1 — анализ прежде соизменения)
    analiz = ["изменения каждого скрипта (свежие коммиты — сверить шаги, "
              "аргументы и path-фильтры воркфлоу с диффами):"]
    for skr in skripty:
        for k in chto_izmenilos(root, skr, top=3):
            analiz.append(f"- `{pathlib.Path(skr).name}`: {k}")
    return Narushenie(
        key=f"vorkflou:{wf}",
        title=f"скрипты новее воркфлоу — пересмотреть запуск "
              f"({', '.join(imena)})",
        kategoriya="Скрипт → воркфлоу",
        prichina=(f"Изменены скрипты, которые запускает `{wf}` "
                  f"(правило R12): шаги, аргументы и path-фильтры воркфлоу "
                  f"обязаны быть пересмотрены после изменения запускаемых "
                  f"скриптов, соизменения нет. Подтверждение пересмотра — "
                  f"дата файла воркфлоу не старее дат скриптов (сравнение "
                  f"по датам файлов; сводно — Трекер 6 §4)."),
        trebuetsya=["пересмотреть в воркфлоу запуск каждого скрипта ниже "
                    "(шаги, аргументы, path-фильтры):",
                    *spisok,
                    "если изменений не требуется — подтвердить пересмотр "
                    "соизменением (коммит после изменения скрипта, пусть "
                    "даже с комментарием о пересмотре)"],
        files=[wf],
        kak="Сверить вызовы скриптов в воркфлоу с их текущими аргументами "
            "и режимами (dependency_map.py --help и заголовки скриптов); "
            "подтверждение пересмотра фиксируется датой файла воркфлоу.",
        vazhnost="средняя",
        algoritmy=["00_единый_алгоритм.md"])


def pravilo_skripty_vorkflou(root: pathlib.Path, izmenennye: set) -> list:
    """R12 (диф): изменён скрипт → запускающие воркфлоу не соизменены."""
    daty = daty_failov(root)
    upominaniya = wf_skripty(root)
    zatryonutye: dict[str, list[str]] = {}
    for skr in sorted(izmenennye):
        for wf in sorted(upominaniya.get(skr, set()) - izmenennye):
            # протоколы пересмотра (запись 19): пересмотр запуска без правок
            # подтверждён реестром — задача не создаётся
            if pokryto_protokolom(root, "R12", skr, wf):
                continue
            zatryonutye.setdefault(wf, []).append(skr)
    return [vorkflou_narushenie(root, wf, skrs, daty)
            for wf, skrs in sorted(zatryonutye.items())]


def pravilo_svezhest_sostoyanie(root: pathlib.Path) -> list:
    """R11/R12 (состояние): соизменения, не подтверждённые датами файлов.

    Шаблон новее скрипта-потребителя → пересмотр не подтверждён (R11);
    скрипт новее запускающего воркфлоу → пересмотр не подтверждён (R12).
    Возвращает задачи — они переоткрываются, пока даты не догонят."""
    daty = daty_failov(root)
    n = []
    # R11: шаблон → скрипты-потребители
    for sh in sorted(SHABLON_SKRIPTY):
        d_sh = daty.get(sh)
        if not d_sh:
            continue
        starye = [skr for skr in SHABLON_SKRIPTY[sh]
                  if daty.get(skr, "") and daty[skr] < d_sh
                  and not pokryto_protokolom(root, "R11", sh, skr)]
        if starye:
            n.append(shablon_skripty_narushenie(root, sh, starye, daty))
    # R12: скрипт → запускающие воркфлоу (обратная карта воркфлоу → скрипты)
    wf_na_skripty: dict[str, set[str]] = {}
    for skr, gde in wf_skripty(root).items():
        for wf in gde:
            wf_na_skripty.setdefault(wf, set()).add(skr)
    for wf, skripty in sorted(wf_na_skripty.items()):
        d_wf = daty.get(wf)
        if not d_wf:
            continue
        noveye = [skr for skr in sorted(skripty)
                  if daty.get(skr, "") and daty[skr] > d_wf
                  and not pokryto_protokolom(root, "R12", skr, wf)]
        if noveye:
            n.append(vorkflou_narushenie(root, wf, noveye, daty))
    return n


# ─────────────────────── state-режим: списки и BOM ───────────────────────

def pravilo_spiski(root: pathlib.Path) -> list:
    """generate_lists.py --check: устаревшие списки → задача R1."""
    try:
        r = subprocess.run(
            [sys.executable, str(root / "scripts" / "generate_lists.py"),
             "--check", str(root)],
            capture_output=True, text=True, timeout=600, cwd=str(root), check=False)  # PLW1510: код возврата обрабатывается вручную
        vyvod = (r.stdout or r.stderr or "").strip()
    except (OSError, subprocess.SubprocessError) as e:
        return [Narushenie(
            key="spiski:generate",
            title="generate_lists.py не запустился",
            kategoriya="Сводные списки",
            prichina=f"Конвейер сверки списков упал: {e}",
            trebuetsya=["восстановить работу scripts/generate_lists.py"],
            files=[],
            kak="Ошибка окружения — проверить конвейер карточек card-pipeline.yml.",
            vazhnost="высокая",
            algoritmy=["00_единый_алгоритм.md"])]
    n = []
    for ln in vyvod.splitlines():
        m = re.match(r"\s*[!✗]\s*(.+?)\s*[—:]", ln)
        if not m:
            continue
        spisok = m.group(1).strip()
        n.append(Narushenie(
            key=f"spiski:{spisok}",
            title="сводный список отстал от карточек",
            kategoriya="Сводные списки",
            prichina=(f"`{spisok}` не соответствует карточкам зоны "
                      f"(правило R1): карточки изменены, перегенерация "
                      f"списка не выполнена/упала."),
            trebuetsya=[f"перегенерировать `{spisok}`"],
            files=[spisok],
            kak="python3 scripts/generate_lists.py (локально) или повторить "
                "конвейер карточек card-pipeline.yml.",
            vazhnost="средняя",
            algoritmy=["00_единый_алгоритм.md"]))
    return n


def pravilo_bom_sostoyanie(after: Baza) -> list:
    """BOM базы (R2+R6, состояние): у каждой дочерней части есть карточка,
    родитель ссылается назад; встречные доли массы согласованы и их сумма
    = 1.0 ± 0.02.

    2026-12-08 — слепое пятно закрыто: R6-требования (встречные доли,
    сумма долей) больше не фильтруются. Раньше R6 проверялся только
    диф-режимом на ИЗМЕНЁННЫХ карточках: нарушение внутренних сумм
    карточки, не затронутой ни одним коммитом, оставалось невидимым для
    автоматики, пока её снова не тронут (факты: задачи #3183/#3373 —
    суммы 0.750/0.150 внутри частей существуют в базе, но
    --state отвечал «Нарушенных соизменений нет»). Ключи задач те же
    (bom:<путь>) — дедупликация между диф- и state-режимами сохранена.
    Масштаб проверен перед включением: 684 карточки с материалами_
    частей, вне допуска — 2 (только ключи уже открытых задач)."""
    n = []
    for c in after.zone(*ZONY_IZDELIYA):
        trebovaniya, _ = bom_problemy(after, c["rel"])
        if not trebovaniya:
            continue
        net_kartotek = [t for t in trebovaniya
                        if t.startswith("создать карточку части")
                        or t.startswith("создать/вернуть карточку родителя")]
        if net_kartotek and len(net_kartotek) == len(trebovaniya):
            prichina = (f"Карточка `{c['rel']}` ссылается на карточки, "
                        f"которых нет в базе (правило R2): иерархия "
                        f"дочерние_части/родитель разорвана.")
            kak = ("Создать недостающие карточки частей по "
                   "шаблоны/шаблон_изделия.md (уровень иерархии: "
                   "часть/сборка) или убрать лишние ссылки из "
                   "`дочерние_части`.")
        else:
            prichina = (f"Карточка `{c['rel']}`: согласованность BOM "
                        f"не восстановлена (правила R2/R6): иерархия "
                        f"дочерние_части/родитель и/или доли массы "
                        f"(`материалы_частей` ↔ `доля_массы_родителя`) "
                        f"противоречат друг другу.")
            kak = ("Согласовать доли массы (сумма долей = 1, допуск "
                   "0.02; встречные доли родитель ↔ часть равны) или "
                   "восстановить иерархию — шаблон изделия v11.1, "
                   "правило R6.")
        n.append(Narushenie(
            key=f"bom:{c['rel']}",
            title=f"BOM: {len(trebovaniya)} нарушений иерархии/долей",
            kategoriya="Согласованность BOM",
            prichina=prichina,
            trebuetsya=trebovaniya,
            files=[],
            kak=kak,
            vazhnost="высокая",
            algoritmy=["00_единый_алгоритм.md"]))
    return n


def pravilo_skripty_sostoyanie(root: pathlib.Path) -> list:
    """R8 (состояние): воркфлоу запускают несуществующие скрипты."""
    n = []
    for rel, gde in sorted(wf_skripty(root).items()):
        if not (root / rel).exists():
            n.append(Narushenie(
                key=f"skript:{rel}",
                title=f"воркфлоу запускают несуществующий скрипт",
                kategoriya="Скрипт → воркфлоу",
                prichina=(f"Путь `{rel}` упоминается в воркфлоу, но файла нет "
                          f"(правило R8): шаги упадут при ближайшем запуске."),
                trebuetsya=[f"вернуть `{rel}` или заменить путь в воркфлоу"],
                files=sorted(gde),
                kak="Восстановить файл или обновить шаги воркфлоу.",
                vazhnost="высокая",
                algoritmy=["00_единый_алгоритм.md"]))
    return n


# ─────────────────── перепроверка открытых задач (закрытие) ───────────────────

def pereproverit(root: pathlib.Path, after: Baza, otkrytye: list[str],
                 spiski_ok: bool | None,
                 protokoly: set[str] | None = None
                 ) -> tuple[list[str], list[str], list[str]]:
    """Ключи открытых задач: (решённые — закрыть, решённые-без-протокола —
    напоминание, всё ещё нарушенные).

    Перепроверка построена на текущем состоянии базы, а не на дифе:
    задача закрывается, когда её взаимосвязь физически восстановлена
    (нет битых ссылок/несоответствий) — независимо от того, каким
    коммитом это сделано. Свежесть R11/R12 подтверждается равными
    датами ИЛИ протоколом пересмотра из ручного реестра (раздел 11
    правил «требования к ии/правила_коммитов.md»: дата записи ≥
    git-даты якоря) — симметрично Трекеру 6 §3/§4.

    Протокол анализа прежде соизменения (директива 2026-12-08; инцидент
    «волна равных дат» c4382b571 — соизменение-заглушка с равными
    датами закрывало задачи без анализа): восстановленной взаимосвязи
    МАЛО — закрытие требует и опубликованного протокола анализа (маркер
    skynet-dep-анализ:КЛЮЧ в комментарии задачи, передаётся через
    --protokoly). Решённые без протокола остаются открытыми (второй
    список; sync_dependency_issues.sh публикует напоминание). Без
    протокола закрываются только задачи автоматического устранения
    (spiski: — перегенерация списков конвейером карточек card-pipeline.yml) и задачи
    снятых правил (else-ветка)."""
    protokoly = protokoly or set()
    resheny, zhdyt_protokola, otkrytye_vse = [], [], []
    # подграфы для перепроверки считаем лениво (только если есть ключи)
    mat_keys = tech_keys = None
    osh_kesh: dict[str, int] | None = None        # кэш прогона check_cards
    for key in otkrytye:
        if key.startswith("md:"):
            # цель вернулась на старый путь или ссылок больше нет — восстановлено
            vost = (key[3:] not in after.md_links
                    or (after.root / key[3:]).exists())
        elif key.startswith("id:"):
            k = key[3:]
            if mat_keys is None:
                mat_keys = after.material_stems()
                tech_keys = after.tech_stems()
            # ссылок на ключ нет ИЛИ ключ снова резолвится карточкой
            vost = (k not in after.id_refs or k in after.by_id
                    or k in mat_keys or k in tech_keys)
        elif key.startswith("bom:"):
            treb, _ = bom_problemy(after, key[4:])
            vost = not treb
        elif key.startswith("shablon:"):
            # R7: закрытие = нет ошибок check_cards И нет карточек старее
            # шаблона (протокол дат: соответствие каждой карточки
            # подтверждено её соизменением)
            sh = key[8:]
            zony = TEMPLATY_ZONY.get(sh, ())
            if not zony:
                vost = True
            else:
                if osh_kesh is None:
                    osh_kesh = check_cards_oshibki(root)
                ochibok = sum(osh_kesh.get(z, 0) for z in zony)
                vost = not ochibok and not ustarevshie_s_protokolami(root, sh)[0]
        elif key.startswith("shablon-skripty:"):
            # R11: закрытие = все скрипты-потребители шаблона не старее его;
            # несвежесть, покрытая протоколом пересмотра (раздел 11 правил:
            # дата записи ≥ git-даты якоря-шаблона), — подтверждённый
            # пересмотр, как в Трекере 6 §3 (расхождение смыкалось:
            # трекер считал пары покрытыми, задачи оставались открытыми)
            sh = key[len("shablon-skripty:"):]
            daty = daty_failov(root)
            d_sh = daty.get(sh, "")
            potreb = SHABLON_SKRIPTY.get(sh, [])
            starye = [skr for skr in potreb if daty.get(skr, "") < d_sh]
            starye = [skr for skr in starye
                      if not pokryto_protokolom(root, "R11", sh, skr)]
            vost = bool(d_sh) and not starye
        elif key.startswith("vorkflou:"):
            # R12: закрытие = все запускаемые скрипты не новее воркфлоу
            # (воркфлоу удалён из дерева — задач больше нет)
            wf_key = key[9:]
            wf_na_skripty: dict[str, set[str]] = {}
            for skr, gde in wf_skripty(root).items():
                for wf_rel in gde:
                    wf_na_skripty.setdefault(wf_rel, set()).add(skr)
            daty = daty_failov(root)
            d_wf = daty.get(wf_key, "")
            noveye = sorted(skr for skr in wf_na_skripty.get(wf_key, ())
                            if d_wf and daty.get(skr, "") > d_wf)
            # протокол пересмотра (раздел 11 правил) покрывает несвежесть
            # «скрипт новее воркфлоу»: запись реестра (якорь-скрипт, дата
            # ≥ git-даты скрипта) подтверждает пересмотр «правки не
            # требуются» — как в Трекере 6 §4 (расхождение смыкалось:
            # трекер считал 0 несвежих, задачи оставались открытыми)
            noveye = [skr for skr in noveye
                      if not pokryto_protokolom(root, "R12", skr, wf_key)]
            vost = not noveye
        elif key.startswith("skript:"):
            rel = key[7:]
            upom = wf_skripty(root)
            vost = rel not in upom or (root / rel).exists()
        elif key.startswith("spiski:"):
            vost = bool(spiski_ok)
        elif key == "skripty:requirements":
            vse = skripty_importy(list((root / "scripts").glob("*.py")))
            req = requirements(root)
            vost = not {i for i in vse
                        if i.lower() not in req and i.lower() != "yaml"}
        else:
            # неизвестное правило — правило удалено/переименовано: закрыть честно
            vost = True
        if not vost:
            otkrytye_vse.append(key)
        elif key in protokoly or key.startswith("spiski:") or not \
                key.startswith(("md:", "id:", "bom:", "shablon:",
                               "shablon-skripty:", "vorkflou:",
                               "skript:", "skripty:")):
            resheny.append(key)
        else:
            # восстановлено, но протокола анализа нет — задача ждёт
            # (заглушка-волна равных дат её больше не закрывает)
            zhdyt_protokola.append(key)
    return resheny, zhdyt_protokola, otkrytye_vse
