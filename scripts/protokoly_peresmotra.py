#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — реестр протоколов пересмотра: парсер и механика покрытия
(вынос из dependency_map.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 9), issue №3375: ядро блока «протоколы
пересмотра» (запись 19 «нерешенных проблем», 2026-12-17 — §11 правил
коммитов) вынесено из dependency_map.py БЕЗ смены поведения — тела
функций дословны (машинная построчная сверка кусков с git-оригиналом —
0 различий), летопись-комментарии перенесены вместе с кодом. Состав:
PUT_PROTOKOLOV (путь реестра), кеш _PROTOKOLY_KESH, классы покрытых
_KLASSY_POKRYTYH, парсер chitat_protokoly (таблица реестра, 5 колонок),
_naivno_utc (сравнения без TypeError на смешанных naive/aware),
_pokryvaet (точный путь / «все <класс>» / «зона X»), luchshiy_protokol
(общая механика обеих осей), pokryto_protokolom (ось git-дат через
daty_istorii.daty_failov) и pokryto_protokolom_po_date (ось ДАННЫХ
потребителя — каскад, запись 2.6, вариант (а) 2026-12-30).

Зависимости замкнуты (pathlib, datetime, daty_istorii.daty_failov) —
обратной зависимости от dependency_map нет, вынос обошёлся без
модуля-геттера (прецеденты daty_istorii/dolgi_maskirovka/
mono_poli_materialov/dubli_fonda_b2/diapazony_standarty — шаги 4–8
этой записи). Связка ustarevshie_s_protokolami (R7: ustarevshie_
kartochki × pokryto_protokolom) ОСТАЛАСЬ в dependency_map рядом с
R7-слоем — вызывает ре-экспортированное имя. Потребители — ре-экспорт
имён в dependency_map.py: внутренние вызовы (ustarevshie_s_protokolami,
pravilo_shablon_skripty, pravilo_skripty_vorkflou, pravilo_bom_
sostoyanie, state-режим), внешние dm.* — issue_trackers.py
(PUT_PROTOKOLOV, pokryto_protokolom), master_cycle.py
(pokryto_protokolom), cascade_invalidate.py (pokryto_protokolom_po_
date — звено «каскад»). Без CLI. Идемпотентен: повторный вызов
chitat_protokoly — тот же список (кеш _PROTOKOLY_KESH).
"""
from __future__ import annotations

import pathlib

import datetime as _dt

from daty_istorii import daty_failov

# ═══════════ протоколы пересмотра (запись 19, 2026-12-17) ═══════════
# «проблемы/нерешенные проблемы.md»: «нужно изменить алгоритм отслеживания
# необходимости соизменений (отслеживание по дате комитов и волновое
# изменение всех файлов не оптимально)». Решение — РЕЕСТР протоколов
# пересмотра «проблемы/протоколы_пересмотров.md» (ручной, как
# «нерешенные проблемы.md»): свежесть пары подтверждается РАВНЫМИ датами
# (соизменение тем же коммитом — как прежде) ИЛИ записью протокола с
# датой ≥ даты изменившейся стороны (якоря): пересмотр без правок
# («правки не требуются, потому что …») фиксируется ОДНОЙ строкой
# реестра вместо волны прикосновений к сотням файлов (волна 2026-12-17
# меняла ~3000 файлов ради подтверждения анализа). Протокол обязан
# нести вывод анализа (директива 2026-12-08 — пересмотр без анализа —
# заглушка). Волна (scripts/volna_s0.py) остаётся для соизменений с
# РЕАЛЬНЫМИ правками потребителей — правка файла датит его сама.
# Формат реестра — таблица (5 колонок):
# | дата (UTC ISO) | звено (звено1/звено2/R11/R12/R7) | якорь (путь
#   изменившейся стороны) | покрытый (путь пересмотренной стороны, зона
#   «реальные данные/материалы», «все шаблоны»…) | вывод анализа |.

PUT_PROTOKOLOV = "проблемы/протоколы_пересмотров.md"
_PROTOKOLY_KESH: dict[pathlib.Path, list[dict]] = {}

# «все …» — классы покрытых (префиксы путей); «зона X» — карточки зоны X
_KLASSY_POKRYTYH = {"шаблоны": "шаблоны/", "алгоритмы": "алгоритмы/",
                    "скрипты": "scripts/",
                    "воркфлоу": ".github/workflows/"}


def chitat_protokoly(root: pathlib.Path) -> list[dict]:
    """Записи реестра протоколов пересмотра (таблица реестра, 5 колонок);
    нет файла/строки-заголовки — []. Дата парсится в datetime (UTC)."""
    if root in _PROTOKOLY_KESH:
        return _PROTOKOLY_KESH[root]
    zapisi: list[dict] = []
    put = root / PUT_PROTOKOLOV
    if put.is_file():
        for ln in put.read_text(encoding="utf-8",
                                errors="replace").splitlines():
            ln = ln.strip()
            if not ln.startswith("|"):
                continue
            kletki = [k.strip().strip("`") for k in ln.strip("|").split("|")]
            if len(kletki) != 5 or kletki[0].startswith("дата") \
                    or set(kletki[0]) <= {"-", " ", ":"}:
                continue
            try:
                data = _dt.datetime.fromisoformat(
                    kletki[0].replace("Z", "+00:00"))
            except ValueError:
                continue
            zapisi.append({"дата": data, "звено": kletki[1],
                           "якорь": kletki[2], "покрытый": kletki[3],
                           "вывод": kletki[4]})
    _PROTOKOLY_KESH[root] = zapisi
    return zapisi


def _naivno_utc(dt: _dt.datetime) -> _dt.datetime:
    """datetime → наивный UTC: aware — конвертируется и теряет tz,
    naive — как есть. Сравнения дат протоколов с датами-осями якорей
    без TypeError на смешанных naive/aware (реестр — UTC ISO с +00:00,
    оси потребителей — naive «YYYY-MM-DD» или aware git-даты)."""
    if dt.tzinfo is None:
        return dt
    return dt.astimezone(_dt.timezone.utc).replace(tzinfo=None)


def _pokryvaet(zn: str, pokrytyy: str) -> bool:
    """Покрывает ли значение колонки «покрытый» путь `pokrytyy`:
    точный путь; «все <класс>» (шаблоны/алгоритмы/скрипты/воркфлоу/
    карточки); «зона X» (карточки зоны X — R7)."""
    if zn == pokrytyy:
        return True
    if zn.startswith("все "):
        klass = zn[4:].strip()
        if klass == "карточки":
            return True
        pref = _KLASSY_POKRYTYH.get(klass)
        return bool(pref) and pokrytyy.startswith(pref)
    if zn.startswith("зона "):
        return pokrytyy.startswith(zn[5:].strip() + "/")
    return False


def luchshiy_protokol(root: pathlib.Path, zveno: str, yakor: str,
                      pokrytyy: str, dt_yak: _dt.datetime) -> str:
    """Дата (ISO) самого свежего протокола, покрывающего пересмотр
    `pokrytyy` против якоря `yakor` с датой протокола ≥ dt_yak (дата-ось
    якоря) — либо '' (не покрыто). Общая механика pokryto_protokolom
    (ось git-дат) и pokryto_protokolom_po_date (ось данных потребителя —
    каскад). Возврат — isoformat исходной записи (формат реестра не
    меняется); сравнения — наивные UTC."""
    luchshaya: tuple[_dt.datetime, _dt.datetime] | None = None
    for z in chitat_protokoly(root):
        if z["звено"] != zveno or z["якорь"] != yakor:
            continue
        if not _pokryvaet(z["покрытый"], pokrytyy):
            continue
        dt_z = _naivno_utc(z["дата"])
        if dt_z >= dt_yak and (luchshaya is None or dt_z > luchshaya[0]):
            luchshaya = (dt_z, z["дата"])
    return luchshaya[1].isoformat() if luchshaya else ""


def pokryto_protokolom(root: pathlib.Path, zveno: str, yakor: str,
                        pokrytyy: str) -> str:
    """Дата (ISO) самого свежего протокола, покрывающего пересмотр
    `pokrytyy` против изменившегося якоря `yakor` — либо '' (не покрыто).
    Покрытие: точный путь; «все <класс>» (шаблоны/алгоритмы/скрипты/
    воркфлоу/карточки); «зона X» (карточки зоны X — R7). Дата протокола
    обязана быть ≥ git-даты якоря (иначе якорь менялся ПОСЛЕ протокола).
    R7/R11/R12 — ось git-дат: «изменение стороны» — коммит файла."""
    daty = daty_failov(root)
    d_yak = daty.get(yakor)
    if not d_yak:
        return ""
    try:
        dt_yak = _dt.datetime.fromisoformat(
            d_yak.replace("Z", "+00:00"))
    except ValueError:
        return ""
    return luchshiy_protokol(root, zveno, yakor, pokrytyy,
                             _naivno_utc(dt_yak))


def pokryto_protokolom_po_date(root: pathlib.Path, zveno: str, yakor: str,
                               pokrytyy: str, data_yakorya: str) -> str:
    """То же, что pokryto_protokolom, но дата якоря передана НАПРЯМУЮ —
    дата-ось ДАННЫХ потребителя, без daty_failov (полный git log ~50 с
    на прогон — 3.3/3.13 «нерешенных проблем»). Потребитель — каскадная
    перепроверка (cascade_invalidate.py, запись 2.6 «нерешенные
    проблемы.md», решение владельца 2026-12-30 — вариант (а):
    расширение записи 19 на каскад, звено «каскад»): ось каскада —
    метаданные.обновлено якоря (данные карточки), не git-дата файла —
    касание файла без правки данных не должно снимать покрытие пары.
    '' / битая дата якоря — '' (не покрыто)."""
    if not data_yakorya:
        return ""
    try:
        dt_yak = _dt.datetime.fromisoformat(
            data_yakorya.replace("Z", "+00:00"))
    except ValueError:
        return ""
    return luchshiy_protokol(root, zveno, yakor, pokrytyy,
                             _naivno_utc(dt_yak))
