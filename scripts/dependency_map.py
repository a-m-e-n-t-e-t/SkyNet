#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — карта взаимосвязей файлов и задачи на обязательные соизменения.

Взаимосвязь — правило «при изменении файла X требуется изменить файлы Y».
Карта взаимосвязей базы знаний (см. алгоритмы/12_алгоритм_взаимосвязей.md):

  R1  карточка зоны  →  14 сводных списков + зеркала «работа и и» + реестр
      (перегенерация; автоматизирует update-lists.yml, состояние проверяет
      generate_lists.py --check);
  R2  изделие ↔ части (дочерние_части → карточки частей, родитель → назад);
  R3  изделие/часть → материалы (материалы_частей, материалы процессов,
      наследуемые; заглушки создаёт sync_materials.py);
  R4  изделие/часть → технологии (технологии_частей[].технология);
  R5  карточки → исследовательские группы, произведения → модели;
  R6  родитель ↔ ребёнок: доли массы (доля_массы ↔ доля_массы_родителя,
      сумма долей);
  R7  шаблон → карточки типа (соответствие проверяет check_cards.py);
  R8  скрипт → воркфлоу (пути scripts/… в .github/workflows/*.yml);
  R9  скрипт → scripts/requirements.txt (импорты сторонних пакетов);
  R10 переименование/удаление файла → все файлы с md-ссылками на старый путь
      и все карточки с id/stem-ссылками на старый id.

Режимы (взаимоисключающие):
  --push BEFORE AFTER   диф-режим: коммит-рэндж → изменённые файлы × правила →
                        обязательные соизменения → невыполненные = задачи;
  --state               режим состояния: свежесть списков, целостность BOM
                        (R2), перепроверка открытых задач (--open-keys);
  --graph               карта взаимосвязей (текст);
  --open-keys FILE      маркеры открытых задач для перепроверки/закрытия;
  --out DIR             выгрузка задач: task-*.md + manifest.json (для
                        scripts/sync_dependency_issues.sh).

Каждая задача ссылается на алгоритмы выполнения из алгоритмы/ (каким
алгоритмом её выполнять: 00 — универсальный конвейер, 01–10 — типы карточек,
11 — списки, 12 — взаимосвязи) — раздел «Алгоритмы выполнения» в теле задачи.

Задачи ≠ постоянные трекеры (issue-trackers.yml): трекеры — сводные отчёты
о состоянии, задачи взаимосвязей — адресные требования «изменить Y, потому
что изменён X», закрываются автоматически при восстановлении связи.
Материалы-заглушки и висячие ссылки технологий/групп/моделей остаются
территорией трекеров 1/3 и задачами не дублируются.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import yaml

# sync_materials — единственный источник ALIASES и правил формы id-ссылок
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_materials as sm  # noqa: E402

# дата-время последнего обновления задачи: в теле — полностью, в имени
# GitHub-метки — короткий вариант (серия «задача обновлена …»; метку ставит
# sync_dependency_issues.sh — см. updated.txt); UTC, как расписания воркфлоу
NOW = _dt.datetime.now(_dt.timezone.utc)
TODAY = NOW.date().isoformat()
METKA_OTCHETA = NOW.strftime("%Y-%m-%d %H:%M:%S UTC")
METKA_LABEL = NOW.strftime("задача обновлена %Y-%m-%d %H:%MZ")
GITHUB_LIMIT = 65000          # практический предел тела issue (запас от 65536)
MAX_TASKS = 25                # задачи за один прогон (антифлуд; остальное — в след.)
TOP_FILES = 15                # файлов в списке задачи


def _repo_url() -> str:
    """Web-база ссылок на файлы (remote origin): '' без сети/гита."""
    try:
        r = subprocess.run(
            ["git", "-c", "core.quotepath=false", "-C",
             str(pathlib.Path(__file__).resolve().parent.parent),
             "remote", "get-url", "origin"],
            capture_output=True, text=True, timeout=30)
        url = (r.stdout or "").strip()
    except (OSError, subprocess.SubprocessError):
        return ""
    m = re.match(r"(?:https://github\.com/|git@github\.com:)"
                 r"([^/]+/[^/]+?)(?:\.git)?$", url)
    return f"https://github.com/{m.group(1)}" if m else ""


REPO_URL = _repo_url()        # абсолютные ссылки на алгоритмы в телах задач

# ─────────────────────────── зоны базы знаний ───────────────────────────
# (подпуть, рекурсивно ли обходить) — как ZONY в issue_trackers.py
ZONY = [
    ("реальные данные/материалы", False),
    ("реальные данные/технологии", False),
    ("реальные данные/стандарты", False),
    ("реальные данные/исследовательские_группы", False),
    ("реальные данные/изделия", True),
    ("фантастические данные/материалы", False),
    ("фантастические данные/произведения", False),
    ("работа и и/материалы", False),
    ("работа и и/технологии", False),
    ("работа и и/изделия", True),
    ("результаты/модели", True),
]
ZONY_IZDELIYA = ("реальные данные/изделия", "работа и и/изделия")

# Карта взаимосвязей для --graph: (№, триггер изменения, требуемые соизменения,
#                                  где проверяется)
PRAVILA = [
    ("R1", "любая карточка (11 зон)",
     "перегенерация 14 сводных списков, зеркал «работа и и» и _сводный_реестр.md",
     "generate_lists.py --check (автоматизирует update-lists.yml; state-режим)"),
    ("R2", "карточка изделия/части (дочерние_части, родитель)",
     "карточка каждой части; поле родитель части ссылается назад",
     "диф- и state-режим dependency_map.py"),
    ("R3", "материалы_частей / материалы процессов / наследуемые_материалы",
     "карточка материала (пустой шаблон создаёт sync_materials.py)",
     "update-lists.yml + трекер 1 (задачами не дублируется)"),
    ("R4", "технологии_частей[].технология",
     "карточка технологии в реальные данные/технологии/",
     "трекер 3 §2 (задачами не дублируется)"),
    ("R5", "исследовательская_группа; модели_в_произведении",
     "карточка группы / модели",
     "трекер 3 §3–4 (задачами не дублируется)"),
    ("R6", "доля_массы (родитель) или доля_массы_родителя (часть)",
     "встречная доля и сумма долей = 1 (допуск 0.02)",
     "диф-режим dependency_map.py; сводно — трекер 2"),
    ("R7", "шаблоны/шаблон_*.md",
     "карточки типа соответствуют новому шаблону (check_cards.py)",
     "диф-режим: подсчёт ошибок зоны после изменения шаблона"),
    ("R8", "удаление/переименование scripts/*.py",
     "пути в .github/workflows/*.yml, запускающих скрипт",
     "диф-режим dependency_map.py"),
    ("R9", "изменение импортов scripts/*.py",
     "scripts/requirements.txt покрывает сторонние пакеты",
     "диф-режим dependency_map.py"),
    ("R10", "удаление/переименование любого файла",
     "файлы с md-ссылками на старый путь; карточки с id/stem-ссылками "
     "на старый id",
     "диф-режим dependency_map.py"),
]


# ═══════════════════════════ скан состояния базы ═══════════════════════════

def read_fm(path: pathlib.Path) -> dict | None:
    """YAML front matter карточки; None при отсутствии/повреждении."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            try:
                return yaml.safe_load("\n".join(lines[1:i])) or {}
            except yaml.YAMLError:
                return None
    return None


class Baza:
    """Скан одного состояния базы знаний + индексы обратных ссылок."""

    def __init__(self, root: pathlib.Path):
        self.root = root
        self.cards = []           # dict(path, rel, zone, fm, id, тип)
        for zone, rec in ZONY:
            zp = root / zone
            if not zp.is_dir():
                continue
            it = zp.rglob("*.md") if rec else zp.glob("*.md")
            for p in sorted(it):
                if p.name.startswith("_") and p.name != "_index.md":
                    continue                                  # сводные списки
                fm = read_fm(p)
                if fm is None:
                    continue
                self.cards.append({
                    "path": p,
                    "rel": p.relative_to(root).as_posix(),
                    "zone": zone,
                    "fm": fm,
                    "id": str(fm.get("id") or "").strip(),
                    "тип": str(fm.get("тип") or ""),
                })
        self.by_rel = {c["rel"]: c for c in self.cards}
        self.by_id = {c["id"]: c for c in self.cards if c["id"]}

        # индексы «на кого ссылаются»: ключ → {файл-источник: [поля]}
        self.id_refs: dict[str, dict[str, set]] = {}
        for c in self.cards:
            for key, fields in self.collect_refs(c).items():
                self.id_refs.setdefault(key, {}).setdefault(c["rel"], fields)

        # md-ссылки тел карточек: цель (repo-относительный путь) → источники
        self.md_links: dict[str, set[str]] = {}
        RE_MD = re.compile(r"\]\(([^)#\s]+?\.md)\)")
        for c in self.cards:
            try:
                txt = c["path"].read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for m in RE_MD.finditer(txt):
                t = m.group(1)
                if t.lower().startswith(("http://", "https://", "/")):
                    continue
                tgt = (c["path"].parent / t).resolve()
                try:
                    rel = tgt.relative_to(root.resolve()).as_posix()
                except ValueError:
                    continue                       # за пределами базы
                self.md_links.setdefault(rel, set()).add(c["rel"])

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
            sm.walk_struct_refs(fm, "", struct)
            for r in struct:
                stem = sm.ref_to_stem(str(r["ref"]))
                if stem:
                    add(sm.resolve_alias(stem), "материалы (BOM/процессы)")
            for tp in fm.get("технологии_частей") or []:
                t = str(tp.get("технология") or "")
                if t and sm.is_id_shaped(t):
                    add(sm.ref_to_stem(t).removeprefix("tekhnologia_"),
                        "технологии_частей")
            g = str(fm.get("исследовательская_группа") or "")
            if g not in ("", "None", "null", "требует_верификации") \
                    and sm.is_id_shaped(g):
                add(g, "исследовательская_группа")
        if c["zone"] == "фантастические данные/произведения":
            for m in fm.get("модели_в_произведении") or []:
                add(str(m), "модели_в_произведении")
        return out

    # ── известные цели по типам (для стем-резолвинга) ──
    def material_keys(self) -> set[str]:
        keys = set()
        for zone in ("реальные данные/материалы", "фантастические данные/материалы",
                     "работа и и/материалы"):
            for c in self.zone(zone):
                keys.add(c["path"].stem)
                if c["id"]:
                    keys.add(sm.ref_to_stem(c["id"]))
        return keys

    def tech_keys(self) -> set[str]:
        keys = set()
        for zone in ("реальные данные/технологии", "работа и и/технологии"):
            for c in self.zone(zone):
                keys.add(c["path"].stem)
                if c["id"]:
                    keys.add(sm.ref_to_stem(c["id"]))
        return keys

    def zone(self, *zones) -> list[dict]:
        return [c for c in self.cards if c["zone"] in zones]


# ═══════════════════════════ нарушения → задачи ═══════════════════════════

class Narushenie:
    """Одно нарушенное соизменение — будущая задача (issue)."""

    def __init__(self, key: str, title: str, kategoriya: str, prichina: str,
                 trebuetsya: list[str], files: list[str], kak: str,
                 vazhnost: str = "средняя",
                 algoritmy: list[str] | None = None):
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

    def body(self) -> str:
        lines = [
            f"<!-- skynet-dep:{self.key} -->",
            f"## {self.kategoriya} — {self.title}",
            "",
            f"**Важность:** {self.vazhnost} · **Категория:** {self.kategoriya} "
            f"· **последнее обновление:** {METKA_OTCHETA}",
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
                  "«Взаимосвязи файлов» (file-dependencies.yml) и закроется "
                  "самостоятельно, когда взаимосвязь будет восстановлена._"]
        return "\n".join(lines)[:GITHUB_LIMIT]


def git(root: pathlib.Path, *args: str) -> str:
    # core.quotepath=false — кириллические пути без восьмеричного экранирования
    r = subprocess.run(["git", "-c", "core.quotepath=false", "-C", str(root), *args],
                       capture_output=True, text=True, timeout=120)
    return r.stdout if r.returncode == 0 else ""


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
            algoritmy=["00_универсальный_алгоритм.md",
                       "12_алгоритм_взаимосвязей.md"]))
    return n


# ─────────────────────────── R10: id-ссылки ───────────────────────────

def pravilo_id(before: Baza, after: Baza, changed: set, udalennye: set,
               mod_id: list[tuple[str, str]]) -> list:
    """Исчез/изменился id (или стем) карточки → ссылающиеся файлы — обновить.

    Ключ задачи — семантический якорь (id или стем), на который ссылались:
    по нему же выполняется перепроверка при закрытии задачи."""
    n = []
    mat_keys = after.material_keys()
    tech_keys = after.tech_keys()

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
                algoritmy=["00_универсальный_алгоритм.md",
                           "12_алгоритм_взаимосвязей.md"]))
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
                algoritmy=["00_универсальный_алгоритм.md",
                           "12_алгоритм_взаимосвязей.md"]))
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
    for ch in fm.get("дочерние_части") or []:
        if str(ch) not in after.by_id:
            trebovaniya.append(f"создать карточку части `{ch}` (нет в базе)")
            fajly.append(f"реальные данные/изделия/<подсистема>/"
                          f"<изделие>/{ch}/_index.md")
    # R2: родитель ссылается назад
    par = str(fm.get("родитель") or "")
    if par not in ("", "None", "null"):
        p = after.by_id.get(par)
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
        ch = after.by_id.get(ch_id)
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
        p = after.by_id.get(par)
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
            algoritmy=["00_универсальный_алгоритм.md",
                       "02_алгоритм_изделия.md"]))
    return n


# ─────────────────────── R7: шаблон → карточки типа ───────────────────────

# шаблон → зоны, карточки которых обязаны ему соответствовать (check_cards.py)
# и шаблон → алгоритм выполнения (алгоритмы/README.md, состав 00–12)
TEMPLATY_ZONY = {
    "шаблоны/шаблон_материала.md": ("реальные данные/материалы",),
    "шаблоны/шаблон_технологии.md": ("реальные данные/технологии",),
    "шаблоны/шаблон_стандарта.md": ("реальные данные/стандарты",),
    "шаблоны/шаблон_исследовательской_группы.md":
        ("реальные данные/исследовательские_группы",),
    "шаблоны/шаблон_изделия.md": ("реальные данные/изделия",),
    "шаблоны/шаблон_модели.md": ("фантастические данные/модели",),
    "шаблоны/шаблон_произведения.md": ("фантастические данные/произведения",),
    "шаблоны/шаблон_фантастического_материала.md":
        ("фантастические данные/материалы",),
    "шаблоны/шаблон_ии_улучшения.md":
        ("работа и и/материалы", "работа и и/технологии", "работа и и/изделия"),
    "шаблоны/шаблон_реализации_модели.md": ("результаты/модели",),
}

# ── алгоритмы выполнения задач (алгоритмы/) ─────────────────────────────────
# ключ — имя файла алгоритма; описание печатается в теле задачи.
# Каждая задача ОБЯЗАНА ссылаться на алгоритмы, которыми её выполнять
# (00 — универсальный конвейер; 01–10 — типы карточек; 11 — списки;
#  12 — карта взаимосвязей; назначение — алгоритмы/README.md).
ALGORITMY = {
    "00_универсальный_алгоритм.md":
        "универсальный конвейер: источники, порядок действий, самопроверка",
    "01_алгоритм_материала.md": "создание/правка карточки материала",
    "02_алгоритм_изделия.md":
        "изделия и части: иерархия дочерние_части/родитель, BOM, доли массы",
    "03_алгоритм_технологии.md": "создание/правка карточки технологии",
    "04_алгоритм_модели.md": "создание/правка карточки модели",
    "05_алгоритм_реализации_модели.md": "реализации моделей",
    "06_алгоритм_стандарта.md": "создание/правка карточки стандарта",
    "07_алгоритм_исследовательской_группы.md":
        "создание/правка карточки исследовательской группы",
    "08_алгоритм_произведения.md": "создание/правка карточки произведения",
    "09_алгоритм_фантастического_материала.md":
        "фантастические материалы",
    "10_алгоритм_ии_улучшения.md": "ии-обёртки карточек (работа и и/)",
    "11_алгоритм_списков.md": "сводные списки и реестр (generate_lists.py)",
    "12_алгоритм_взаимосвязей.md":
        "карта взаимосвязей R1–R10: правила соизменений и задачи",
}

# шаблон → алгоритм, по которому приводятся карточки типа в соответствие
TEMPLATY_ALGORITMY = {
    "шаблоны/шаблон_материала.md": "01_алгоритм_материала.md",
    "шаблоны/шаблон_технологии.md": "03_алгоритм_технологии.md",
    "шаблоны/шаблон_стандарта.md": "06_алгоритм_стандарта.md",
    "шаблоны/шаблон_исследовательской_группы.md":
        "07_алгоритм_исследовательской_группы.md",
    "шаблоны/шаблон_изделия.md": "02_алгоритм_изделия.md",
    "шаблоны/шаблон_модели.md": "04_алгоритм_модели.md",
    "шаблоны/шаблон_произведения.md": "08_алгоритм_произведения.md",
    "шаблоны/шаблон_фантастического_материала.md":
        "09_алгоритм_фантастического_материала.md",
    "шаблоны/шаблон_ии_улучшения.md": "10_алгоритм_ии_улучшения.md",
    "шаблоны/шаблон_реализации_модели.md":
        "05_алгоритм_реализации_модели.md",
}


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
    """Прогон check_cards.py (без --fix): зона → число строк с ошибками."""
    try:
        r = subprocess.run(
            [sys.executable, str(root / "scripts" / "check_cards.py")],
            capture_output=True, text=True, timeout=600, cwd=str(root))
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
    return zony


def pravilo_shablon(root: pathlib.Path, izmenennye: set) -> list:
    """Изменён шаблон → карточки зоны должны соответствовать (check_cards)."""
    shablony = sorted(
        rel for rel in izmenennye
        if rel in TEMPLATY_ZONY)
    if not shablony:
        return []
    # сколько ошибок сейчас в карточках (автоисправимые уйдут lint-cards)
    osh = check_cards_oshibki(root)
    n = []
    for sh in shablony:
        zony = TEMPLATY_ZONY[sh]
        ochibok = sum(osh.get(z, 0) for z in zony)
        n.append(Narushenie(
            key=f"shablon:{sh}",
            title="шаблон изменён — привести карточки типа в соответствие",
            kategoriya="Шаблон → карточки",
            prichina=(f"Изменён `{sh}` (правило R7): карточки зон "
                      f"{', '.join(f'`{z}`' for z in zony)} обязаны "
                      f"соответствовать шаблону; форматные дефекты чинит "
                      f"автоматически lint-cards.yml, структурные — вручную."),
            trebuetsya=["прогнать `python3 scripts/check_cards.py` и убрать "
                        "структурные ошибки (обязательные поля, enum, разделы)",
                        f"ошибок в карточках зон сейчас: {ochibok} "
                        f"(после автоисправлений см. CI)"],
            files=[],
            kak="Изменение шаблона обязывает все карточки типа следовать "
                "новой структуре. Проверьте прогон CI «Карточки — "
                "соответствие шаблонам» и правьте карточки зоны.",
            vazhnost="средняя",
            algoritmy=["00_универсальный_алгоритм.md",
                       TEMPLATY_ALGORITMY[sh]]))
    return n


# ─────────────────── R8+R9: скрипты → воркфлоу/зависимости ───────────────────

def wf_skripty(root: pathlib.Path) -> dict[str, set[str]]:
    """Карта «скрипт → воркфлоу, где путь упомянут» (текущее дерево)."""
    upominaniya: dict[str, set[str]] = {}
    wf_dir = root / ".github" / "workflows"
    if not wf_dir.is_dir():
        return upominaniya
    for wf in sorted(wf_dir.glob("*.yml")):
        txt = wf.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"scripts/([A-Za-z0-9_.-]+\.py)", txt):
            upominaniya.setdefault(f"scripts/{m.group(1)}", set()).add(
                f".github/workflows/{wf.name}")
    return upominaniya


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
        gde = sorted(upominaniya.get(rel, []) - izmenennye)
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
            algoritmy=["12_алгоритм_взаимосвязей.md"]))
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
                algoritmy=["12_алгоритм_взаимосвязей.md"]))
    return n


# ─────────────────────── state-режим: списки и BOM ───────────────────────

def pravilo_spiski(root: pathlib.Path) -> list:
    """generate_lists.py --check: устаревшие списки → задача R1."""
    try:
        r = subprocess.run(
            [sys.executable, str(root / "scripts" / "generate_lists.py"),
             "--check", str(root)],
            capture_output=True, text=True, timeout=600, cwd=str(root))
        vyvod = (r.stdout or r.stderr or "").strip()
    except (OSError, subprocess.SubprocessError) as e:
        return [Narushenie(
            key="spiski:generate",
            title="generate_lists.py не запустился",
            kategoriya="Сводные списки",
            prichina=f"Конвейер сверки списков упал: {e}",
            trebuetsya=["восстановить работу scripts/generate_lists.py"],
            files=[],
            kak="Ошибка окружения — проверить воркфлоу update-lists.yml.",
            vazhnost="высокая",
            algoritmy=["11_алгоритм_списков.md",
                       "12_алгоритм_взаимосвязей.md"])]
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
                "воркфлоу «Сводные списки — автогенерация».",
            vazhnost="средняя",
            algoritmy=["11_алгоритм_списков.md",
                       "12_алгоритм_взаимосвязей.md"]))
    return n


def pravilo_bom_sostoyanie(after: Baza) -> list:
    """BOM базы: у каждой дочерней части есть карточка, родитель ссылается
    назад (R2, состояние)."""
    n = []
    for c in after.zone(*ZONY_IZDELIYA):
        trebovaniya, _ = bom_problemy(after, c["rel"])
        trebovaniya = [t for t in trebovaniya
                       if t.startswith("создать карточку части")
                       or t.startswith("создать/вернуть карточку родителя")]
        if not trebovaniya:
            continue
        n.append(Narushenie(
            key=f"bom:{c['rel']}",
            title=f"BOM: {len(trebovaniya)} отсутствующих карточек",
            kategoriya="Согласованность BOM",
            prichina=(f"Карточка `{c['rel']}` ссылается на карточки, которых "
                      f"нет в базе (правило R2): иерархия "
                      f"дочерние_части/родитель разорвана."),
            trebuetsya=trebovaniya,
            files=[],
            kak="Создать недостающие карточки частей по "
                "шаблоны/шаблон_изделия.md (уровень иерархии: часть/сборка) "
                "или убрать лишние ссылки из `дочерние_части`.",
            vazhnost="высокая",
            algoritmy=["00_универсальный_алгоритм.md",
                       "02_алгоритм_изделия.md"]))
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
                algoritmy=["12_алгоритм_взаимосвязей.md"]))
    return n


# ─────────────────── перепроверка открытых задач (закрытие) ───────────────────

def pereproverit(root: pathlib.Path, after: Baza, otkrytye: list[str],
                 spiski_ok: bool | None) -> tuple[list[str], list[str]]:
    """Ключи открытых задач: (решённые — закрыть, всё ещё нарушенные).

    Перепроверка построена на текущем состоянии базы, а не на дифе:
    задача закрывается, когда её взаимосвязь физически восстановлена
    (нет битых ссылок/несоответствий) — независимо от того, каким
    коммитом это сделано."""
    resheny, otkrytye_vse = [], []
    # подграфы для перепроверки считаем лениво (только если есть ключи)
    mat_keys = tech_keys = None
    osh_kesh: dict[str, int] | None = None        # кэш прогона check_cards
    for key in otkrytye:
        if key.startswith("md:"):
            # цель вернулась на старый путь или ссылок больше нет — восстановлено
            if key[3:] not in after.md_links \
                    or (after.root / key[3:]).exists():
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("id:"):
            k = key[3:]
            if mat_keys is None:
                mat_keys = after.material_keys()
                tech_keys = after.tech_keys()
            # ссылок на ключ нет ИЛИ ключ снова резолвится карточкой
            if k not in after.id_refs or k in after.by_id \
                    or k in mat_keys or k in tech_keys:
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("bom:"):
            treb, _ = bom_problemy(after, key[4:])
            if not treb:
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("shablon:"):
            sh = key[8:]
            zony = TEMPLATY_ZONY.get(sh, ())
            if osh_kesh is None:
                osh_kesh = check_cards_oshibki(root)
            if not zony or sum(osh_kesh.get(z, 0) for z in zony) == 0:
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("skript:"):
            rel = key[7:]
            upom = wf_skripty(root)
            if rel not in upom or (root / rel).exists():
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("spiski:"):
            if spiski_ok:
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key == "skripty:requirements":
            vse = skripty_importy(list((root / "scripts").glob("*.py")))
            req = requirements(root)
            if not {i for i in vse
                    if i.lower() not in req and i.lower() != "yaml"}:
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        else:
            # неизвестное правило — правило удалено/переименовано: закрыть честно
            resheny.append(key)
    return resheny, otkrytye_vse


# ═══════════════════════════ выгрузка задач ═══════════════════════════

def vgruzit(nar: list[Narushenie], out: pathlib.Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for i, nv in enumerate(nar[:MAX_TASKS], 1):
        f = out / f"task-{i:02d}.md"
        f.write_text(nv.body() + "\n", encoding="utf-8")
        manifest[nv.key] = {"title": f"[взаимосвязь] {nv.kategoriya}: "
                                     f"{nv.title}",
                           "file": f.name}
    (out / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    # метка даты-времени последнего обновления для sync_dependency_issues.sh
    # (серия «задача обновлена …» — то же время, что в телах задач)
    (out / "updated.txt").write_text(METKA_LABEL + "\n", encoding="utf-8")
    obrez = len(nar) - min(len(nar), MAX_TASKS)
    print(f"==> Задач сформировано: {len(nar)}"
          + (f" (выгружено {MAX_TASKS}, отложено {obrez} — в следующие прогоны)"
             if obrez > 0 else ""))


def read_open_keys(path: pathlib.Path | None) -> list[str]:
    """keys.txt (маркер в строке) или keys.json (список)."""
    if not path:
        return []
    try:
        txt = path.read_text(encoding="utf-8").strip()
        if not txt:
            return []
        if txt.startswith("["):
            return [str(k) for k in json.loads(txt)]
        return [ln.strip() for ln in txt.splitlines()
                if ln.strip() and not ln.startswith("#")]
    except OSError:
        return []


# ═══════════════════════════ карта взаимосвязей (--graph) ═══════════════════════════

def graph(b: Baza) -> str:
    L = ["# Карта взаимосвязей файлов базы знаний SkyNet", "",
         "Правила «изменение X требует изменения Y» (полное описание — "
         "алгоритмы/12_алгоритм_взаимосвязей.md):", "",
         "| № | Изменение (триггер) | Требуемые соизменения | Где проверяется |",
         "|---|---|---|---|"]
    for nom, trig, treb, gde in PRAVILA:
        L.append(f"| {nom} | {trig} | {treb} | {gde} |")
    L += ["", "## Фактическая связность базы (текущее сканирование)", "",
          f"- карточек: **{len(b.cards)}**",
          f"- уникальных id: **{len(b.by_id)}**",
          f"- md-ссылок между файлами: **{sum(len(v) for v in b.md_links.values())}** "
          f"(целей: {len(b.md_links)})",
          f"- ключей id/stem-ссылок: **{len(b.id_refs)}**", ""]
    return "\n".join(L)


# ═══════════════════════════ main ═══════════════════════════

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--push", nargs=2, metavar=("BEFORE", "AFTER"),
                   help="диф-режим: коммит/рэндж git")
    g.add_argument("--state", action="store_true",
                   help="режим состояния (списки, BOM, перепроверка)")
    g.add_argument("--graph", action="store_true",
                   help="карта взаимосвязей в stdout")
    ap.add_argument("--open-keys", metavar="FILE",
                   help="маркеры открытых задач (keys.txt/json)")
    ap.add_argument("--out", metavar="DIR", help="каталог выгрузки задач")
    args = ap.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    after = Baza(root)
    otkrytye = read_open_keys(pathlib.Path(args.open_keys)
                               if args.open_keys else None)

    if args.graph:
        print(graph(after))
        return 0

    out = pathlib.Path(args.out) if args.out else root / "dependency_tasks"
    nar: list[Narushenie] = []

    if args.push:
        before_ref, after_ref = args.push
        # рэндж: что изменено между BEFORE и AFTER (после checkout — AFTER)
        diff = git(root, "diff", "--name-status", "-M", "--no-renames",
                   f"{before_ref}..{after_ref}") or \
            git(root, "diff", "--name-status", "-M", "--no-renames",
                f"{before_ref}", f"{after_ref}")
        izmenennye, udalennye = set(), set()
        for ln in diff.splitlines():
            if not ln.strip():
                continue
            parts = ln.split("\t")
            st, rel = parts[0], parts[-1]
            if st.startswith("D"):
                udalennye.add(rel)
            else:
                izmenennye.add(rel)
        # id, изменившиеся в существующих карточках
        tmp = None
        mod_id: list[tuple[str, str]] = []
        try:
            tmp = tempfile.mkdtemp(prefix="skynet-before-")
            wt = pathlib.Path(tmp) / "before"
            r = subprocess.run(
                ["git", "-C", str(root), "worktree", "add", "--detach",
                 str(wt), before_ref], capture_output=True, text=True)
            if r.returncode == 0:
                before = Baza(wt)
                for rel in izmenennye:
                    c0, c1 = before.by_rel.get(rel), after.by_rel.get(rel)
                    if c0 and c1 and c0["id"] and c1["id"] \
                            and c0["id"] != c1["id"]:
                        mod_id.append((rel, c0["id"]))
                nar += pravilo_md_ssylki(before, root, izmenennye, udalennye)
                nar += pravilo_id(before, after, izmenennye, udalennye, mod_id)
                nar += pravilo_skripty(root, izmenennye, udalennye)
            else:
                print(f"::warning::BEFORE {before_ref} недоступен — "
                      f"правила R10 (переименования) пропущены: "
                      f"{(r.stderr or '')[:200]}")
        finally:
            if tmp:
                subprocess.run(["git", "-C", str(root), "worktree", "remove",
                                "--force", str(pathlib.Path(tmp) / "before")],
                               capture_output=True)
                shutil.rmtree(tmp, ignore_errors=True)
        nar += pravilo_bom(after, izmenennye | udalennye)
        nar += pravilo_shablon(root, izmenennye)
        spiski_ok: bool | None = None          # в диф-режиме списки не сверяем
    else:  # --state
        spiski = pravilo_spiski(root)
        nar += spiski
        spiski_ok = not spiski
        nar += pravilo_bom_sostoyanie(after)
        nar += pravilo_skripty_sostoyanie(root)

    # дедуп по ключу (диф- и state-находки могут пересекаться)
    dedup: dict[str, Narushenie] = {}
    for nv in nar:
        dedup.setdefault(nv.key, nv)
    nar = sorted(dedup.values(), key=lambda x: x.key)

    # перепроверка открытых задач: решённые — в отчёт на закрытие
    resheny: list[str] = []
    if otkrytye:
        resheny, _ = pereproverit(root, after, otkrytye, spiski_ok)
        # задачи, которые всё ещё нарушены, но не пойманы текущим режимом
        # (например, id-задача в state-режиме), остаются открытыми — sync
        # не закрывает то, что не подтверждено перепроверкой

    if args.out:
        vgruzit(nar, out)
        (out / "resolved.txt").write_text(
            "\n".join(resheny) + ("\n" if resheny else ""), encoding="utf-8")
        # перепроверенные-но-не-решённые ключи: sync должен их сохранить,
        # даже если текущий прогон их не породил (иначе закроет ошибочно)
        (out / "keep_keys.json").write_text(
            json.dumps([k for k in otkrytye if k not in resheny],
                       ensure_ascii=False), encoding="utf-8")
    else:
        for nv in nar:
            print(f"! [{nv.kategoriya}] {nv.title}  ({nv.key})")
        if not nar:
            print("==> Нарушенных соизменений нет.")
        if resheny:
            print("==> Решены (закрыть):", ", ".join(resheny))
    return 0


if __name__ == "__main__":
    sys.exit(main())
