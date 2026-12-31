#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — датный слой протокола R7/R11/R12: git-даты файлов и
надёжность git-истории (вынос из dependency_map.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 8), issue №3375: блок «мелкий клон:
диагностика и обход» (запись 2.1, 2026-12-29) + «daty_failov» (протокол
дат R7/R11/R12) вынесен из dependency_map.py БЕЗ смены поведения — тела
функций дословны (машинная построчная сверка кусков с git-оригиналом —
0 различий), летопись-комментарии перенесены вместе с кодом. Состав:
istoriya_nadezhna (причина ненадёжности истории — мелкий клон /
один коммит), MelkiiKlon (громкий отказ протокола дат — инцидент
2026-12-02, Трекер 6), obezredit_melkii_klon + melkii_klon_preduprezhdenie
(обход --daty-nedostovereny ediny_treker.py: пустая карта дат +
обязательная пометка «даты недостоверны» в шапках выходных файлов),
daty_failov (пути → ISO-дата последнего коммита пути; один проход git
log, UTC; кеш _DATY_KESH) и флаг обхода _MELKII_OBEZREZHENO.

Зависимости замкнуты (pathlib, subprocess, datetime) — обратной
зависимости от dependency_map нет, вынос обошёлся без модуля-геттера
(прецеденты dolgi_maskirovka/mono_poli_materialov/dubli_fonda_b2/
diapazony_standarty — шаги 4–7 этой записи). Потребители — ре-экспорт
имён в dependency_map.py: внутренние вызовы dependency_map
(pokryto_protokolom, ustarevshie_kartochki, pravilo_shablon_skripty,
pravilo_skripty_vorkflou, pravilo_svezhest_sostoyanie, state-режим,
main), внешние dm.* — issue_trackers.py, master_cycle.py,
ediny_treker.py, proverka_gallyutsinatsiy.py, cascade_invalidate.py.
Без CLI. Идемпотентен: повторный вызов daty_failov — та же карта
(кеш _DATY_KESH).
"""
from __future__ import annotations

import pathlib
import subprocess

import datetime as _dt

# ── мелкий клон: диагностика и обход (запись 2.1 «нерешенные проблемы.md»,
# 2026-12-29: жёсткий RuntimeError без подсказки восстановления) ──

def istoriya_nadezhna(root: pathlib.Path) -> str:
    """Надёжность git-истории для протоколов дат: '' — надёжна; иначе
    причина (мелкий клон — rev-parse; один коммит — rev-list).

    Ревизия автоматики 2026-12-29 (§8 правил коммитов, 5 коммитов
    сессии): прежде мелкий клон проверялся в daty_failov и (партия 3) в
    proverka_gallyutsinatsiy._podozrenie_istorii ДВУМЯ копиями — вынесено
    в один источник; эвристики очереди галлюцинаций (одна дата > 90 %,
    очередь = вся база) остаются у её коллектора — они не про git, а про
    вырожденность выборки."""
    def git(*argv: str) -> str:
        try:
            r = subprocess.run(["git", "-C", str(root), *argv],
                               capture_output=True, text=True, timeout=60,
                               check=False)  # PLW1510: код возврата обрабатывается вручную
        except (OSError, subprocess.SubprocessError):
            return ""
        return r.stdout.strip() if r.returncode == 0 else ""
    if git("rev-parse", "--is-shallow-repository") == "true":
        return ("мелкий клон — дата изменения всего дерева = дате HEAD; "
                "git fetch --unshallow / fetch-depth: 0")
    if git("rev-list", "--count", "HEAD") == "1":
        return "история схлопнута в один коммит (rev-list --count HEAD = 1)"
    return ""

class MelkiiKlon(RuntimeError):
    """Мелкий клон: протоколу дат R7/R11/R12 нужна полная git-история.

    Поднимается daty_failov; точки входа (main dependency_map /
    ediny_treker / issue_trackers / master_cycle) печатают текст без
    трейсбека; обход локальной диагностики — obezredit_melkii_klon."""


_MELKII_OBEZREZHENO: set[pathlib.Path] = set()


def obezredit_melkii_klon(root: pathlib.Path) -> None:
    """Включить обход мелкого клона (флаг --daty-nedostovereny): карта
    дат git пустая, выходные файлы генераторов ОБЯЗАНЫ нести пометку
    «даты недостоверны» (melkii_klon_preduprezhdenie)."""
    _MELKII_OBEZREZHENO.add(root.resolve())


def melkii_klon_preduprezhdenie(root: pathlib.Path) -> str:
    """Пометка «даты недостоверны» для шапок выходных файлов (пустая —
    обычный прогон с полной историей)."""
    if root.resolve() not in _MELKII_OBEZREZHENO:
        return ""
    return ("**⚠ ДАТЫ НЕДОСТОВЕРНЫ — прогон в мелком клоне с обходом "
            "`--daty-nedostovereny`: карта дат git пуста, звенья свежести "
            "линии следования (Трекер 6, R7/R11/R12) НЕ проверялись. "
            "Достоверные даты: `git fetch --unshallow` (локальный клон) "
            "или `fetch-depth: 0` в checkout (воркфлоу).**")


def daty_failov(root: pathlib.Path) -> dict[str, str]:
    """Пути → дата последнего коммита, изменившего путь (UTC, ISO 8601).

    Протокол свежести R7/R11/R12: дата файла = дата последнего коммита,
    касавшегося пути (один проход git log по всей истории; коммиты идут от
    свежих к старым — первое вхождение пути и есть его дата). Времена зон
    коммиттеров нормализуются в UTC. Нет коммитов — пути нет в карте: такие
    файлы в сравнениях свежести не участвуют.

    Мелкий клон — отказ MelkiiKlon (инцидент 2026-12-02, Трекер 6; запись
    2.1 «нерешенные проблемы.md», 2026-12-29): actions/checkout без
    fetch-depth: 0 оставляет один HEAD-коммит, а мерж-коммиту в таких
    условиях git log --name-only приписывает ВСЁ дерево одной датой — карта
    вырождается в «все файлы свежие», и нарушения R7/R11/R12 маскируются
    (Трекер 6 показывал 0 непересмотренных карточек). Лучше упасть громко,
    чем тихо соврать: все запускающие воркфлоу обязаны иметь fetch-depth: 0.
    Обход для локальной диагностики — obezredit_melkii_klon (флаг
    --daty-nedostovereny ediny_treker.py): пустая карта + обязательная
    пометка «даты недостоверны» в выходных файлах.
    """
    if root in _DATY_KESH:
        return _DATY_KESH[root]
    prichina_istorii = istoriya_nadezhna(root)
    if prichina_istorii:
        if root.resolve() in _MELKII_OBEZREZHENO:
            # обход --daty-nedostovereny: пустая карта дат; генераторы
            # обязаны пометить выход (melkii_klon_preduprezhdenie)
            _DATY_KESH[root] = {}
            return {}
        raise MelkiiKlon(
            f"{prichina_istorii} (корень {root}). Протоколу дат "
            "R7/R11/R12 нужна полная git-история: в вырожденной истории "
            "HEAD-мержу приписывается всё дерево одной датой — все "
            "нарушения свежести маскируются; отказ вместо неверных дат. "
            "Восстановление: локальный клон — git fetch --unshallow; "
            "воркфлоу — checkout с fetch-depth: 0; диагностический прогон "
            "без дат — флаг --daty-nedostovereny (scripts/ediny_treker.py).")
    try:
        r = subprocess.run(
            ["git", "-c", "core.quotepath=false", "-C", str(root), "log",
             "--format=%x01%cI", "--name-only", "--no-renames"],
            capture_output=True, text=True, timeout=300, check=False)  # PLW1510: код возврата обрабатывается вручную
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
