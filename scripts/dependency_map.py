# 2026-12-18 (ревизия автоматики — правило 8 «требования к ии/правила_коммитов.md», запись 3 «нерешенные проблемы.md»): шапка укомпакована — датированные протоколы пересмотров старше последних 3 удалены (полная история — git log этого файла и реестр проблемы/протоколы_пересмотров.md, правило 11); ниже — последние записи. Логика кода не менялась.
# 2026-12-17 (волна С0 — замыкание после партии 4 «вещества без CAS», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5 — извлечение CAS единым хелпером _cas_fm и очередь веществ без CAS — fond_bazy.py) — анализ: конвейеры и CLI этого скрипта от очереди веществ без CAS не зависят — правки не требуются.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — равные даты после fix CI, issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (конвенция ссылок «§»→«раздел N.N» — стиль, содержание не затронуто) — анализ: конвейеры и CLI этого скрипта от стиля ссылок не зависят — правки не требуются.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — карта взаимосвязей файлов и задачи на обязательные соизменения.

Взаимосвязь — правило «при изменении файла X требуется изменить файлы Y».
Карта взаимосвязей базы знаний (см. алгоритмы/12_алгоритм_взаимосвязей.md):

  R1  карточка зоны  →  14 сводных списков + зеркала «работа и и» + реестр
      (перегенерация; автоматизирует конвейер карточек card-pipeline.yml,
      состояние проверяет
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

Задачи ≠ постоянные трекеры (ediny-treker.yml, единый трекер — замена
трекеров 0–12): трекеры — сводные отчёты
о состоянии, задачи взаимосвязей — адресные требования «изменить Y, потому
что изменён X», закрываются автоматически при восстановлении связи.
Материалы-заглушки и висячие ссылки технологий/групп/моделей остаются
территорией трекеров 1/3 и задачами не дублируются.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile


# единый скан базы и константы (унификация: класс Baza, карты зон и enum'ы
# раньше были копиями в dependency_map.py и issue_trackers.py)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from baza import Baza                   # noqa: E402 — до унификации был локальным
from konstanty import TEMPLATY_ZONY     # noqa: E402,F401 — ре-экспорт (dm.* — issue_trackers/master_cycle)

# ── правила соизменений R1–R12 — вынесены в scripts/pravila_sozmenenij.py
# (запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
# модулей, партия 2026-12-31 (шаг 10), issue №3375): константы отчёта
# (NOW/TODAY/METKA_OTCHETA/METKA_LABEL/GITHUB_LIMIT/MAX_TASKS/TOP_FILES/
# REPO_URL), класс Narushenie, карты ALGORITMY/TEMPLATY_ALGORITMY/
# SPISKOVYE_SHABLONY/SKRIPTY_SHABLONOV/SHABLON_SKRIPTY/SHABLON_ALGORITM/
# ALGORITM_SKRIPTY, хелперы git/chto_izmenilos/algo_ssylka/algo_blok/
# check_cards_oshibki/wf_skripty/skripty_importy/requirements/kartochki_
# zony/ustarevshie_s_protokolami/ustarevshie_kartochki и правила
# pravilo_md_ssylki/pravilo_id/bom_problemy/pravilo_bom/pravilo_shablon*/
# pravilo_skripty*/pravilo_svezhest_sostoyanie/pravilo_spiski/
# pravilo_bom_sostoyanie + pereproverit — тела дословны (машинная
# построчная сверка кусков с git-оригиналом — 0 различий; две записи
# self-описаний SKRIPTY_SHABLONOV — соизменение шага 10). dependency_map
# сохраняет CLI (--push/--state/--graph/--out/--open-keys/--protokoly),
# PRAVILA, graph(), vgruzit и re-экспорты daty_istorii/
# protokoly_peresmotra; ре-экспорт имён pravila-модуля сохраняет
# потребителей (внутренние вызовы _main/vgruzit; внешние dm.* —
# issue_trackers.py, master_cycle.py, volna_s0.py, tests/test_smoke.py).
from pravila_sozmenenij import (  # noqa: E402,F401 — ре-экспорт имён (потребители ниже)
    ALGORITM_SKRIPTY,
    MAX_TASKS,
    METKA_LABEL,
    Narushenie,
    SHABLON_ALGORITM,
    SHABLON_SKRIPTY,
    SKRIPTY_SHABLONOV,
    chto_izmenilos,
    git,
    kartochki_zony,
    pereproverit,
    pravilo_bom,
    pravilo_bom_sostoyanie,
    pravilo_id,
    pravilo_md_ssylki,
    pravilo_shablon,
    pravilo_shablon_skripty,
    pravilo_shablon_sostoyanie,
    pravilo_skripty,
    pravilo_skripty_sostoyanie,
    pravilo_skripty_vorkflou,
    pravilo_spiski,
    pravilo_svezhest_sostoyanie,
    wf_skripty,
)

PRAVILA = [
    ("R1", "любая карточка (11 зон)",
     "перегенерация 14 сводных списков, зеркал «работа и и» и _сводный_реестр.md",
     "generate_lists.py --check (автоматизирует card-pipeline.yml; state-режим)"),
    ("R2", "карточка изделия/части (дочерние_части, родитель)",
     "карточка каждой части; поле родитель части ссылается назад",
     "диф- и state-режим dependency_map.py"),
    ("R3", "материалы_частей / материалы процессов / наследуемые_материалы",
     "карточка материала (пустой шаблон создаёт sync_materials.py)",
     "card-pipeline.yml (джоба lists) + трекер 1 (задачами не дублируется)"),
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




# ─────────────── R7/R11/R12: протокол дат (даты последних коммитов) ───────────────

# ── датный слой протокола R7/R11/R12 (git-даты файлов) и мелкий клон —
# вынесены в scripts/daty_istorii.py (запись 3.9 «проблемы/нерешенные
# проблемы.md» — разбиение гигантских модулей, партия 2026-12-31 (шаг 8),
# issue №3375): istoriya_nadezhna (причина ненадёжности истории),
# MelkiiKlon (громкий отказ протокола дат), obezredit_melkii_klon +
# melkii_klon_preduprezhdenie (обход --daty-nedostovereny, запись 2.1),
# daty_failov (протокол дат, кеш) — тела дословны (машинная построчная
# сверка кусков с git-оригиналом — 0 различий); зависимости нового модуля
# замкнуты (pathlib, subprocess, datetime) — без модуля-геттера
# (прецедент dolgi_maskirovka, шаг 4). Вынос БЕЗ смены поведения —
# потребители через ре-экспорт имён: внутренние вызовы dependency_map
# (pokryto_protokolom, ustarevshie_kartochki, pravilo_shablon_skripty,
# pravilo_skripty_vorkflou, pravilo_svezhest_sostoyanie, state-режим,
# main), внешние dm.* — issue_trackers.py, master_cycle.py,
# ediny_treker.py, proverka_gallyutsinatsiy.py. Прецеденты:
# dolgi_maskirovka/mono_poli_materialov/dubli_fonda_b2/diapazony_standarty
# (шаги 4–7 этой записи), razbor_kartochek/treker7_sootvetstvie/
# treker1_materialy (шаги 1–3), fond_bazy (2026-12-06).
from daty_istorii import (  # noqa: E402,F401 — ре-экспорт имён (потребители ниже)
    MelkiiKlon,
    daty_failov,
    istoriya_nadezhna,
    melkii_klon_preduprezhdenie,
    obezredit_melkii_klon,
)




# ── ядро блока «протоколы пересмотра» — вынесено в
# scripts/protokoly_peresmotra.py (запись 3.9 «проблемы/нерешенные
# проблемы.md» — разбиение гигантских модулей, партия 2026-12-31 (шаг 9),
# issue №3375): PUT_PROTOKOLOV, кеш _PROTOKOLY_KESH, классы покрытых
# _KLASSY_POKRYTYH, парсер chitat_protokoly, _naivno_utc, _pokryvaet,
# luchshiy_protokol, pokryto_protokolom (ось git-дат),
# pokryto_protokolom_po_date (ось данных потребителя — каскад) — тела
# дословны (машинная построчная сверка кусков с git-оригиналом —
# 0 различий); зависимости нового модуля замкнуты (pathlib, datetime,
# daty_istorii.daty_failov) — без модуля-геттера (прецедент daty_istorii,
# шаг 8). Связка ustarevshie_s_protokolami ОСТАЛАСЬ ниже — рядом с
# R7-слоем (ustarevshie_kartochki), вызывает ре-экспортированное имя.
# Вынос БЕЗ смены поведения — потребители через ре-экспорт имён:
# внутренние вызовы dependency_map (ustarevshie_s_protokolami,
# pravilo_shablon_skripty, pravilo_skripty_vorkflou, pravilo_bom_
# sostoyanie, state-режим), внешние dm.* — issue_trackers.py,
# master_cycle.py, cascade_invalidate.py. Прецеденты: daty_istorii
# (шаг 8), dolgi_maskirovka/mono_poli_materialov/dubli_fonda_b2/
# diapazony_standarty (шаги 4–7), razbor_kartochek/treker7_sootvetstvie/
# treker1_materialy (шаги 1–3), fond_bazy (2026-12-06).
from protokoly_peresmotra import (  # noqa: E402,F401 — ре-экспорт имён (потребители ниже)
    PUT_PROTOKOLOV,
    chitat_protokoly,
    luchshiy_protokol,
    pokryto_protokolom,
    pokryto_protokolom_po_date,
)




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
    """Точка входа: MelkiiKlon — человекочитаемая диагностика без
    трейсбека (запись 2.1 «нерешенные проблемы.md», 2026-12-29)."""
    try:
        return _main()
    except MelkiiKlon as e:
        print(f"! {e}")
        return 2


def _main() -> int:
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
    ap.add_argument("--protokoly", metavar="FILE",
                   help="маркеры протоколов анализа "
                        "(skynet-dep-анализ:КЛЮЧ, по одному в строке); "
                        "решённая задача без протокола НЕ закрывается — "
                        "остаётся открытой с напоминанием (директива "
                        "2026-12-08: анализ прежде соизменения)")
    ap.add_argument("--out", metavar="DIR", help="каталог выгрузки задач")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемый снимок планировщика JSON в stdout "
                         "(ключи snake_case — конвенция У2): нарушения, "
                         "решённые, ждущие протокола; --out работает как "
                         "прежде (запись 3.8 «нерешенные проблемы», "
                         "2026-12-31)")
    args = ap.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    after = Baza(root)
    otkrytye = read_open_keys(pathlib.Path(args.open_keys)
                               if args.open_keys else None)
    # протоколы анализа (маркеры skynet-dep-анализ:КЛЮЧ из комментариев
    # задач — извлекает file-dependencies.yml); без них решённые задачи
    # не закрываются (инцидент-заглушка «волна равных дат» c4382b571:
    # равные даты закрыли задачи без содержательного анализа)
    protokoly: set[str] = set()
    if args.protokoly and pathlib.Path(args.protokoly).is_file():
        protokoly = {ln.strip() for ln
                     in pathlib.Path(args.protokoly).read_text(
                         encoding="utf-8").splitlines() if ln.strip()}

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
                 str(wt), before_ref], capture_output=True, text=True, check=False)  # PLW1510: код возврата обрабатывается вручную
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
                               capture_output=True, check=False)  # PLW1510: код возврата обрабатывается вручную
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
    # перепроверка открытых задач: решённые — в отчёт на закрытие;
    # решённые-без-протокола — остаются открытыми с напоминанием
    # (директива 2026-12-08: соизменение без анализа — заглушка)
    resheny: list[str] = []
    zhdyt: list[str] = []
    if otkrytye:
        resheny, zhdyt, _ = pereproverit(root, after, otkrytye, spiski_ok,
                                         protokoly)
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
        # решённые-без-протокола: sync не закрывает и публикует напоминание
        # «опубликуйте протокол анализа» (zhdyt_protokola.json)
        (out / "zhdyt_protokola.json").write_text(
            json.dumps(zhdyt, ensure_ascii=False), encoding="utf-8")

    if args.json:
        # планировщик (state/push) — машиночитаемый снимок: весь stdout —
        # один JSON-документ; выгрузка --out работает как прежде
        dan = {
            "mode": "push" if args.push else "state",
            "violations_total": len(nar),
            "violations": [
                {"key": nv.key, "title": nv.title,
                 "category": nv.kategoriya, "importance": nv.vazhnost,
                 "files": nv.files}
                for nv in nar],
            "resolved": resheny,
            "await_protocol": zhdyt,
        }
        print(json.dumps(dan, ensure_ascii=False, indent=1))
    elif not args.out:
        for nv in nar:
            print(f"! [{nv.kategoriya}] {nv.title}  ({nv.key})")
        if not nar:
            print("==> Нарушенных соизменений нет.")
        if resheny:
            print("==> Решены (закрыть):", ", ".join(resheny))
        if zhdyt:
            print("==> Восстановлены, но ЖДУТ протокола анализа "
                  "(не закрываются):", ", ".join(zhdyt))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (R11, волна С0 — директива полного подбора, issue №3375): пересмотрен против шаблоны/шаблон_материала.md (правка — конвенция заполнения поля «альтернативы»: аналоги без карточек указываются стемами, заглушки §15a.2; стандарты не отсекают ИИ-альтернативы; поля и версия_схемы не менялись) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): пересмотрен против правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)) — анализ: правка алгоритма — раздел 4.0 (описание С0 без разделов тела) и konstanty.py STADIYA_SOIZMENENY: конвейеры карточек, структура шаблонов и обязательные поля не менялись (перераспределение очередей между стадиями — логика master_cycle.py, не шаблоны и не карточки) — правки не требуются.

# 2026-12-18 — фикс перепроверки задач (задачи #3378/#3382/#3383, issue №3375): ветки R11/R12 pereproverit сопоставлены с Трекером 6 §3/§4 — несвежесть «скрипт↔воркфлоу» / «шаблон→скрипт», покрытая протоколом пересмотра ручного реестра «проблемы/протоколы_пересмотров.md» (дата записи ≥ git-даты якоря), считается подтверждённым пересмотром и закрывает задачу (с маркером протокола анализа в комментарии). До фикса: трекер считал пары покрытыми (0 несвежих), а pereproverit требовал физических дат — задачи зависали открытыми навсегда. CLI, режимы и карта правил не менялись.

# 2026-12-31 (запись 3.8 «проблемы/нерешенные проблемы.md»; раунд 73, issue №3375): CLI --json — машиночитаемый снимок планировщика state/push (violations/resolved/await_protocol; snake_case — конвенция У2); --out работает как прежде, коды возврата не менялись.
