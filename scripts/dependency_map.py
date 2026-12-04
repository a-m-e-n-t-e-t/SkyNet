#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-04 (алгоритм 14 + realizations.py, запрос пользователя): «проанализируй
#   работу другого ии по создании реализации можно ли ее алгоритмизировать
#   и создать скрипты, воркфлоу, задачи. если да то создай (…возможно нужно
#   указать процент выполнения для каждой модели)» — соизменение ВНЕСЕНО:
#   ALGORITM_SKRIPTY — звено 2 «алгоритмы ↔ скрипты»: 14_алгоритм ↔
#   realizations.py + issue_trackers.py (Трекер 10 — проценты выполнения
#   моделей); SKRIPTY_SHABLONOV — добавлен scripts/realizations.py (сбор
#   прогресса: expected_subsystems моделей × подсистемы_покрыты карточек
#   реализаций — шаблоны модели и реализации); ALGORITMY — добавлены
#   описания 13 (пропущен при его создании) и 14; описание issue_trackers.py
#   дополнено Трекером 10 (разделы 1–10); создан тем же коммитом вместе с
#   воркфлоу realizations.yml. Правила R1–R12 не изменились.
# 2026-12-04 (v11.1, неделимые части, R11): пересмотрен против
# шаблон_изделия.md v11.1 (правило неделимости: материалы_частей — записи
# только о неделимых частях; опц. поля значимые_параметры /
# отбрасывание_при_интеграции / полнота_состава) — ВНЕСЕНО соизменение:
# SKRIPTY_SHABLONOV — ai_improvements.py дополнен шаблоном изделия
# (значимые_параметры неделимых частей → ПРОГНОЗ кандидата), описание
# issue_trackers.py — разделы трекеров 1–9 (v11.1: неделимость/
# отбрасывание/полнота — Трекер 2, параметры/прогноз — Трекер 9).
# 2026-12-04 (поле альтернативы + алгоритм 13, запрос пользователя): пересмотрен
#   против шаблон_материала.md (добавлено опц. YAML-поле «альтернативы» —
#   машиночитаемый перечень аналогов: KAS-номер или стем файла) и вместе с
#   алгоритмы/13_алгоритм_ии_улучшений_изделий.md (создан тем же коммитом) —
#   соизменение ВНЕСЕНО: SKRIPTY_SHABLONOV — описание потребителя
#   sync_materials.py дополнено сбором значений поля (зона 2в) + добавлен
#   scripts/ai_improvements.py (сбор кандидатов: поле «альтернативы» × BOM,
#   форматы шаблонов материала и обёртки §12.7); ALGORITM_SKRIPTY — звено 2
#   «алгоритмы ↔ скрипты»: 13_алгоритм ↔ ai_improvements.py + issue_trackers.py
#   (Трекер 9); правила R1–R12 не изменились.
# 2026-12-04 (R11, альтернативы): пересмотрен против шаблон_материала.md
# (раздел «Аналоги и заменители» дополнен конвенцией машиночитаемых ссылок —
# аналог-сущность базы: id в бэктиках; карточки нет → пустой шаблон) —
# соизменение ВНЕСЕНО: описание потребителя sync_materials.py
# (SKRIPTY_SHABLONOV) дополнено сбором машиночитаемых ссылок альтернатив
# (зона 2в: `id`, `id.md`, `путь/id.md`) и публичными именами карточек
# (id-подобные заголовки «# batio3» — заголовок ≠ стем файла; дубль не
# создаётся); правила R1–R12 не изменились.
# 2026-12-04 (R11, синхронизация): пересмотрен против шаблон_материала.md
# (правка ссылки: несуществующая схемы/материал.schema.json → валидация
# check_cards.py + konstanty.py) и шаблон_ии_улучшения.md (правка ссылок:
# удалённый генератор generate_wrapper_izdeliya.py) — соизменений не
# требуется: карты правил R1–R12, TEMPLATY_ALGORITMY и SKRIPTY_SHABLONOV
# правки ссылок не затрагивают (структура зон не изменилась); правило R12
# для правок самих скриптов (baza.py, generate_lists.py, sync_materials.py,
# check_cards.py, issue_trackers.py — C-парсер libyaml, §4→§6, счётчики
# трекеров) закрыто соизменением воркфлоу тем же коммитом.
# 2026-12-03 (звено 2): соизменён с алгоритмы/12_алгоритм_взаимосвязей.md —
# заметка пересмотра добавлена в шапку алгоритма (равные даты одного коммита).
# 2026-12-03 (правило null, R11): пересмотрен против шаблоны/шаблон_материала.md после добавления примечания директивы «нет данных ≠ ответ» к правилу null — соизменений не требуется: карты взаимосвязей не зависят от примечания к правилу null шаблона.
# 2026-12-03: пересмотрен против шаблон_материала.md v10.3 (правило R11,
# директива 2026-12-02 — химическая_стойкость: числа 0–5) — соизменение
# ВНЕСЕНО: описание потребителя sync_materials.py дополнено числовой шкалой
# v10.3 (заглушки создаются с версия_схемы 10.3 и чек-листом с памяткой о
# числах 0–5). Остальные потребители (baza/check_cards/validate_templates/
# lint_backlog/issue_trackers) изменений не требовали или соизменены в тех
# же файлах — см. комментарии в их шапках.
# 2026-12-02 (вечер): пересмотрен против шаблон_модели.md и
# шаблон_реализации_модели.md v11.0 (правило R11) — соизменений не
# требуется: SKRIPTY_SHABLONOV для обоих шаблонов (список
# скриптов-потребителей) полон; карта зон синхронизирована через konstanty.py.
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
  R7  шаблон → карточки типа: соответствие (check_cards.py) И подтверждение
      после изменения шаблона — свежесть по датам файлов: карточка старее
      шаблона = не пересматривалась (задача не закрывается, пока есть такие
      карточки; задача не дублируется трекером 6 — он сводный);
  R8  скрипт → воркфлоу (пути scripts/… в .github/workflows/*.yml);
  R9  скрипт → scripts/requirements.txt (импорты сторонних пакетов);
  R10 переименование/удаление файла → все файлы с md-ссылками на старый путь
      и все карточки с id/stem-ссылками на старый id;
  R11 шаблон → скрипты-потребители: скрипты, в которые зашита структура
      шаблона (enum'ы, структурные правила check_cards.py, правила
      validate_templates.py, формат заглушек sync_materials.py, разделы
      трекеров issue_trackers.py, категории lint_backlog.py, карта
      dependency_map.py, структура списков generate_lists.py), обязаны быть
      пересмотрены после изменения шаблона; подтверждение пересмотра —
      соизменение: дата файла скрипта не старее даты шаблона;
  R12 скрипт → воркфлоу, запускающие скрипт: шаги, аргументы и path-фильтры
      воркфлоу обязаны быть пересмотрены после изменения запускаемых
      скриптов; подтверждение пересмотра — дата файла воркфлоу не старее
      дат запускаемых скриптов.

Протокол дат (R7/R11/R12): дата файла = дата последнего коммита, изменившего
путь (один проход git log, UTC). Соизменение подтверждается датой файла:
«X изменён → Y обязан быть не старее X», иначе — задача. Даты и сводные
счётчики свежести — Трекер 6 (issue_trackers.py).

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
# единый скан базы и константы (унификация: класс Baza, карты зон и enum'ы
# раньше были копиями в dependency_map.py и issue_trackers.py)
import baza as bz                       # noqa: E402 — Baza: единый скан базы
import konstanty                          # noqa: E402 — GITHUB_LIMIT и др.
from baza import Baza                   # noqa: E402 — до унификации был локальным
from konstanty import (  # noqa: E402 — каноническая карта зон
    GITHUB_LIMIT,
    TEMPLATY_ZONY,
    ZONY,
    ZONY_IZDELIYA,
)

# дата-время последнего обновления задачи: в теле — полностью, в имени
# GitHub-метки — короткий вариант (серия «задача обновлена …»; метку ставит
# sync_dependency_issues.sh — см. updated.txt); UTC, как расписания воркфлоу
NOW = _dt.datetime.now(_dt.timezone.utc)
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
            capture_output=True, text=True, timeout=30)
        url = (r.stdout or "").strip()
    except (OSError, subprocess.SubprocessError):
        return ""
    m = re.match(r"(?:https://github\.com/|git@github\.com:)"
                 r"([^/]+/[^/]+?)(?:\.git)?$", url)
    return f"https://github.com/{m.group(1)}" if m else ""


REPO_URL = _repo_url()        # абсолютные ссылки на алгоритмы в телах задач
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
     "карточки типа соответствуют шаблону И подтверждены после его "
     "изменения (свежесть по датам файлов)",
     "диф- и state-режим: check_cards.py + даты; сводка — трекер 6 §5"),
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
    ("R11", "шаблоны/** (карточные и списковые)",
     "скрипты-потребители пересмотрены после изменения шаблона "
     "(даты файлов; enum'ы, структурные правила, формат заглушек, "
     "разделы трекеров, структура списков)",
     "диф- и state-режим dependency_map.py; сводка — трекер 6 §3"),
    ("R12", "scripts/*.py и scripts/*.sh",
     "воркфлоу, запускающие скрипт, пересмотрены после его изменения "
     "(шаги, аргументы, path-фильтры; даты файлов)",
     "диф- и state-режим dependency_map.py; сводка — трекер 6 §4"),
]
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
            algoritmy=["00_универсальный_алгоритм.md",
                       "02_алгоритм_изделия.md"]))
    return n


# ─────────────────────── R7: шаблон → карточки типа ───────────────────────

# шаблон → зоны, карточки которых обязаны ему соответствовать (check_cards.py)
# и шаблон → алгоритм выполнения (алгоритмы/README.md, состав 00–12)
# TEMPLATY_ZONY (шаблон → зоны) — из konstanty.py (KARTA_ZON)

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
        "карта взаимосвязей R1–R12: правила соизменений, протокол дат и задачи",
    "13_алгоритм_ии_улучшений_изделий.md":
        "очередь кандидатов ИИ-улучшений изделий: поле «альтернативы» × BOM "
        "(сбор — ai_improvements.py; реестр — результаты/_ии_улучшения_изделий.md)",
    "14_алгоритм_создания_реализации_модели.md":
        "конвейер создания реализации модели: канон → требования → кандидаты → "
        "карточки → сборка → итерации (прогресс — realizations.py, Трекер 10)",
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
        "файла) × BOM изделий → реестр-очередь результаты/_ии_улучшения_"
        "изделий.md; v11.1 (запрос пользователя 2026-12-04, тот же день): "
        "+ значимые_параметры собственных записей неделимых частей (шаблон "
        "изделия v11.1: параметр → направление улучшения, канон "
        "PARAMETRY_MATERIALA — konstanty.py) → ПРОГНОЗ кандидата по числовым "
        "свойствам основных вариантов; обёртки НЕ создаёт (обоснование — "
        "алгоритм 10); тот же сбор — Трекер 9 (issue_trackers.py)"),
    "scripts/realizations.py": (
        ("шаблоны/шаблон_модели.md", "шаблоны/шаблон_реализации_модели.md"),
        "сбор прогресса реализаций моделей (запрос 2026-12-04): "
        "expected_subsystems карточек моделей (шаблон модели) × "
        "подсистемы_покрыты/покрытие_функций_pct карточек реализаций (шаблон "
        "реализации) → ПРОЦЕНТ ВЫПОЛНЕНИЯ КАЖДОЙ МОДЕЛИ — реестр результаты/"
        "_реализации_моделей.md; конвейер создания — алгоритм 14 (создан тем же "
        "коммитом); тот же сбор — Трекер 10 (issue_trackers.py)"),
    "scripts/issue_trackers.py": (
        tuple(TEMPLATY_ZONY),
        "разделы трекеров 1–10 по полям карточных шаблонов (скан базы — "
        "scripts/baza.py; константы — scripts/konstanty.py; v11.1: неделимость, "
        "отбрасывание_при_интеграции, полнота_состава — Трекер 2, "
        "значимые_параметры/прогноз — Трекер 9; Трекер 10 — проценты выполнения "
        "моделей, сбор — realizations.py)"),
    "scripts/lint_backlog.py": (
        tuple(TEMPLATY_ZONY),
        "категории линт-долга по разделам карточных шаблонов (проверки — "
        "check_cards.py, константы — scripts/konstanty.py)"),
    "scripts/dependency_map.py": (
        tuple(TEMPLATY_ZONY),
        "правила R1–R12 и алгоритмы (TEMPLATY_ALGORITMY); карта шаблон → "
        "зоны и скан базы — scripts/konstanty.py / scripts/baza.py"),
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
    SHABLON_ALGORITM.setdefault(_sp, "11_алгоритм_списков.md")

# Звено 2 «алгоритмы ↔ скрипты»: алгоритм ↔ скрипт-реализатор (процесс —
# реализация; документация следует за кодом, код — за процессом). Начальная
# карта — пары с однозначной реализацией; 00 — универсальный конвейер
# (не один файл), 01–10 реализуются конвейером в целом (check_cards.py +
# генерация/синхронизация) — пары добавляются по мере фиксации реализаций.
ALGORITM_SKRIPTY: dict[str, tuple[str, ...]] = {
    "11_алгоритм_списков.md": ("scripts/generate_lists.py",),
    "12_алгоритм_взаимосвязей.md": ("scripts/dependency_map.py",),
    "13_алгоритм_ии_улучшений_изделий.md": ("scripts/ai_improvements.py",
                                             "scripts/issue_trackers.py"),
    "14_алгоритм_создания_реализации_модели.md": ("scripts/realizations.py",
                                                   "scripts/issue_trackers.py"),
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
    """Прогон check_cards.py (без --fix): зона → число строк с ошибками.

    Результат кэшируется на уровне модуля: диф- и state-режимы и перепроверка
    зовут прогон по нескольку раз — второго запуска не нужно."""
    if root in _OSH_KESH:
        return _OSH_KESH[root]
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
    _OSH_KESH[root] = zony
    return zony


_OSH_KESH: dict[pathlib.Path, dict[str, int]] = {}


# ─────────────── R7/R11/R12: протокол дат (даты последних коммитов) ───────────────

def daty_failov(root: pathlib.Path) -> dict[str, str]:
    """Пути → дата последнего коммита, изменившего путь (UTC, ISO 8601).

    Протокол свежести R7/R11/R12: дата файла = дата последнего коммита,
    касавшегося пути (один проход git log по всей истории; коммиты идут от
    свежих к старым — первое вхождение пути и есть его дата). Времена зон
    коммиттеров нормализуются в UTC. Нет коммитов — пути нет в карте: такие
    файлы в сравнениях свежести не участвуют.

    Мелкий клон — отказ (инцидент 2026-12-02, Трекер 6): actions/checkout
    без fetch-depth: 0 оставляет один HEAD-коммит, а мерж-коммиту в таких
    условиях git log --name-only приписывает ВСЁ дерево одной датой — карта
    вырождается в «все файлы свежие», и нарушения R7/R11/R12 маскируются
    (Трекер 6 показывал 0 непересмотренных карточек). Лучше упасть громко,
    чем тихо соврать: все запускающие воркфлоу обязаны иметь fetch-depth: 0.
    """
    if root in _DATY_KESH:
        return _DATY_KESH[root]
    try:
        melko = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--is-shallow-repository"],
            capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        melko = None
    if melko is not None and melko.returncode == 0 \
            and melko.stdout.strip() == "true":
        raise RuntimeError(
            f"мелкий клон {root}: протоколу дат R7/R11/R12 нужна полная "
            "git-история (checkout с fetch-depth: 0). В мелком клоне "
            "HEAD-мержу приписывается всё дерево одной датой — все "
            "нарушения свежести маскируются; отказ вместо неверных дат.")
    try:
        r = subprocess.run(
            ["git", "-c", "core.quotepath=false", "-C", str(root), "log",
             "--format=%x01%cI", "--name-only", "--no-renames"],
            capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            return {}
    except (OSError, subprocess.SubprocessError):
        return {}
    daty: dict[str, str] = {}
    tek = ""
    for ln in (r.stdout or "").splitlines():
        if not ln:
            continue
        if ln.startswith("\x01"):
            try:
                tek = _dt.datetime.fromisoformat(
                    ln[1:].strip().replace("Z", "+00:00")
                ).astimezone(_dt.timezone.utc).isoformat()
            except ValueError:
                tek = ""
            continue
        if tek and ln not in daty:
            daty[ln] = tek
    _DATY_KESH[root] = daty
    return daty


_DATY_KESH: dict[pathlib.Path, dict[str, str]] = {}


def kartochki_zony(root: pathlib.Path, zona: str) -> list[str]:
    """Карточки зоны (repo-относительные пути).

    Как Baza: сводные списки _*.md — не карточки, но _index.md — карточка
    (изделия и реализации моделей хранятся в _index.md)."""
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
    ustarevshie = ustarevshie_kartochki(root, sh)
    if diff:
        prichina = (f"Изменён `{sh}` (правило R7): карточки зон "
                    f"{', '.join(f'`{z}`' for z in zony)} обязаны "
                    f"соответствовать шаблону И быть пересмотренными после "
                    f"его изменения; форматные дефекты чинит автоматически "
                    f"lint-cards.yml, структурные — вручную.")
    else:
        prichina = (f"Шаблон `{sh}` (правило R7): {len(ustarevshie)} карточек "
                    f"зон {', '.join(f'`{z}`' for z in zony)} не обновлялись "
                    f"после его изменения (сравнение по датам файлов) — их "
                    f"соответствие структуре шаблона не подтверждено"
                    + ("; есть и ошибки check_cards.py"
                       if ochibok else "") + ".")
    return Narushenie(
        key=f"shablon:{sh}",
        title="шаблон изменён — привести карточки типа в соответствие",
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
            "структуре. Проверьте прогон CI «Карточки — соответствие "
            "шаблонам» и правьте карточки зоны; подтверждение пересмотра "
            "карточки — её соизменение (дата файла не старее даты шаблона).",
        vazhnost="средняя",
        algoritmy=["00_универсальный_алгоритм.md",
                   TEMPLATY_ALGORITMY[sh]])


def pravilo_shablon(root: pathlib.Path, izmenennye: set) -> list:
    """Изменён шаблон → карточки зоны должны соответствовать (check_cards)
    и быть пересмотренными после изменения (свежесть по датам, R7)."""
    shablony = sorted(
        rel for rel in izmenennye
        if rel in TEMPLATY_ZONY)
    return [shablon_narushenie(root, sh, diff=True) for sh in shablony]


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
        if ochibok == 0 and not ustarevshie_kartochki(root, sh):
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


# ─────────────────── R11: шаблон → скрипты-потребители ───────────────────

def shablon_skripty_narushenie(sh: str, starye: list[str],
                               daty: dict[str, str]) -> Narushenie:
    """Задача R11: шаблон изменён, а скрипты-потребители не пересмотрены."""
    starye_str = []
    for skr in starye:
        d = daty.get(skr, "нет коммитов")
        poc = SKRIPTY_SHABLONOV[skr][1]
        starye_str.append(f"`{skr}` ({d}) — {poc}")
    return Narushenie(
        key=f"shablon-skripty:{sh}",
        title=f"шаблон изменён — пересмотреть {len(starye)} "
              f"скриптов-потребителей",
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
        algoritmy=["12_алгоритм_взаимосвязей.md",
                   "00_универсальный_алгоритм.md"])


def pravilo_shablon_skripty(root: pathlib.Path, izmenennye: set) -> list:
    """R11 (диф): изменён шаблон → скрипты-потребители не соизменены."""
    daty = daty_failov(root)
    n = []
    for sh in sorted(izmenennye):
        if sh not in SHABLON_SKRIPTY:
            continue
        starye = [skr for skr in SHABLON_SKRIPTY[sh]
                  if skr not in izmenennye]
        if not starye:
            continue
        n.append(shablon_skripty_narushenie(sh, starye, daty))
    return n


# ─────────────────── R12: скрипт → запускающие воркфлоу ───────────────────

def vorkflou_narushenie(wf: str, skripty: list[str],
                        daty: dict[str, str]) -> Narushenie:
    """Задача R12: скрипты новее запускающего их воркфлоу."""
    spisok = [f"`{skr}` ({daty.get(skr, 'нет коммитов')})"
              for skr in skripty]
    return Narushenie(
        key=f"vorkflou:{wf}",
        title=f"скрипты новее воркфлоу — пересмотреть запуск "
              f"({len(skripty)} скриптов)",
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
        algoritmy=["12_алгоритм_взаимосвязей.md"])


def pravilo_skripty_vorkflou(root: pathlib.Path, izmenennye: set) -> list:
    """R12 (диф): изменён скрипт → запускающие воркфлоу не соизменены."""
    daty = daty_failov(root)
    upominaniya = wf_skripty(root)
    zatryonutye: dict[str, list[str]] = {}
    for skr in sorted(izmenennye):
        for wf in sorted(upominaniya.get(skr, set()) - izmenennye):
            zatryonutye.setdefault(wf, []).append(skr)
    return [vorkflou_narushenie(wf, skrs, daty)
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
                  if daty.get(skr, "") and daty[skr] < d_sh]
        if starye:
            n.append(shablon_skripty_narushenie(sh, starye, daty))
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
                  if daty.get(skr, "") and daty[skr] > d_wf]
        if noveye:
            n.append(vorkflou_narushenie(wf, noveye, daty))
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
                mat_keys = after.material_stems()
                tech_keys = after.tech_stems()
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
            # R7: закрытие = нет ошибок check_cards И нет карточек старее
            # шаблона (протокол дат: соответствие каждой карточки
            # подтверждено её соизменением)
            sh = key[8:]
            zony = TEMPLATY_ZONY.get(sh, ())
            if not zony:
                resheny.append(key)
                continue
            if osh_kesh is None:
                osh_kesh = check_cards_oshibki(root)
            ochibok = sum(osh_kesh.get(z, 0) for z in zony)
            if not ochibok and not ustarevshie_kartochki(root, sh):
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
        elif key.startswith("shablon-skripty:"):
            # R11: закрытие = все скрипты-потребители шаблона не старее его
            sh = key[len("shablon-skripty:"):]
            daty = daty_failov(root)
            d_sh = daty.get(sh, "")
            potreb = SHABLON_SKRIPTY.get(sh, [])
            if d_sh and all(daty.get(skr, "") >= d_sh for skr in potreb):
                resheny.append(key)
            else:
                otkrytye_vse.append(key)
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
            if not noveye:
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
        nar += pravilo_shablon_skripty(root, izmenennye)      # R11
        nar += pravilo_skripty_vorkflou(root, izmenennye)     # R12
        spiski_ok: bool | None = None          # в диф-режиме списки не сверяем
    else:  # --state
        spiski = pravilo_spiski(root)
        nar += spiski
        spiski_ok = not spiski
        nar += pravilo_bom_sostoyanie(after)
        nar += pravilo_skripty_sostoyanie(root)
        nar += pravilo_shablon_sostoyanie(root)              # R7 (даты)
        nar += pravilo_svezhest_sostoyanie(root)             # R11/R12 (даты)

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
