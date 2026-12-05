#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-05 (алгоритм 16 + master_cycle.py, запрос пользователя): «Общий
#   алгоритм работы такой (1 найти все произведения … 8 на основе улучшенных
#   изделий повторить шаг 6) — конкретизировать, улучшить, создать скрипты
#   воркфлоу и задачи, интегрировать существующие» — ВНЕСЕНО соизменение:
#   добавлен Трекер 12 — полный цикл базы (стадии С1–С8: произведения →
#   модели → функции/ограничения → пул реальных изделий → декомпозиция →
#   реализации → ии-улучшения → итерация; сбор — scripts/master_cycle.py,
#   создан тем же коммитом вместе с алгоритмы/16_алгоритм_полного_цикла.md,
#   константами STADII_POLNOGO_TSIKLA в konstanty.py и воркфлоу
#   master-cycle.yml); скрипт — только ПРОГРЕСС (снимок факта по
#   машиночитаемым полям карточек), работа стадий — ИИ-сессия; docstring
#   сведён с реестром TRACKERY («двенадцать» → «тринадцать», описан 12).
# 2026-12-04 (плоские изделия, запрос пользователя): пересмотрен по
# «файлы изделий и их частей нужно переместить в 1 папку и автоматически
# переименовать файлы (формат имени файла части <имя_изделия>_часть_<имя
# части>)» — ВНЕСЕНЫ соизменения: комментарий Трекера 7 (обход — единый
# плоский, ZONY_IZDELI в check_cards упразднён); порядок работ Трекера 10
# (кандидаты — плоская реальные данные/изделия/); скан базы — baza.Baza
# (плоские зоны из konstanty.KARTA_ZON), пути карточек в текстах трекеров
# берутся из фактических rel — меняются автоматически.
# 2026-12-04 (R11, альтернативы): пересмотрен против шаблон_материала.md
# (раздел «Аналоги и заменители» дополнен конвенцией машиночитаемых ссылок —
# аналог-сущность базы: id в бэктиках; комментарий-только, без структурных
# изменений полей/разделов) — соизменений не требуется: разделы трекеров 1–7
# считаются по полям front matter и статусам карточек, текст раздела
# аналогов трекерами не сканируется.
# 2026-12-04 (R11, синхронизация): пересмотрен против шаблон_материала.md
# (правка ссылки: несуществующая схемы/материал.schema.json → валидация
# check_cards.py + konstanty.py) и шаблон_ии_улучшения.md (правка ссылок:
# удалённый генератор generate_wrapper_izdeliya.py) — правки комментарий-только,
# разделы трекеров не изменились; соизменение ВНЕСЕНО: docstring сведён
# с реестром TRACKERY (девять трекеров: описан трекер 8, разделы
# заполненности полей и «нет данных» — в описании трекера 1), ссылка
# enum-соответствий §4 → §6, «шести трекеров» → «девяти» (build_4).
# 2026-12-03 (правило null, R11): пересмотрен против шаблоны/шаблон_материала.md после добавления примечания директивы «нет данных ≠ ответ» к правилу null — соизменений не требуется: разделы трекеров читают поля, не правило null; директива отслеживается разделом Трекера 1.
"""SkyNet — генератор отчётов для постоянных трекер-issues базы знаний.

Тринадцать трекеров (метка «трекер», создаются и обновляются воркфлоу
.github/workflows/issue-trackers.yml, см. scripts/sync_issue_trackers.sh):

  0  Конфликты между файлами      — дубликаты id, id↔имя файла, родитель↔дочерние,
                                    циклы иерархии, повреждённый front matter
  1  Материалы                    — пустые шаблоны и заглушки, приоритет заполнения
                                    по числу обратных ссылок, статусы, классы,
                                    пара моно↔поли (алгоритм 01, Этап 2),
                                    заполненность значений полей (null — долг,
                                    значения-причины, причина-«нет данных» —
                                    долг поиска в других источниках)
  2  Полный состав изделий        — декомпозиция, материалы частей, суммы долей
                                    массы, наследуемые материалы, технологии частей
  3  Висячие ссылки               — материалы, технологии, группы, модели,
                                    битые Markdown-ссылки
  4  Сводные списки               — generate_lists.py --check, счётчики списков,
                                    конвейер синхронизации
  5  Линт-долг                    — категории ошибок check_cards.py (структура,
                                    формат v10/v11, физика v6, обязательные поля,
                                    ИИ-производные §12.7, enum, плейсхолдеры),
                                    объёмы и порядок устранения (lint_backlog.py)
  6  Свежесть                      — линия следования: шаблоны → алгоритмы →
                                    скрипты → воркфлоу → карточки (R7/R11/R12);
                                    звенья-синхронизации — в обоих направлениях
  7  Соответствие шаблонам        — сверка карточек с шаблоном зоны: ключи
                                    front matter (обязательные/условные), поля
                                    вне схемы (v9-наследие), разделы тела,
                                    версия схемы
  8  Моно↔поли                    — согласованность пар вариант↔вариант:
                                    инварианты (Tпл/теплоёмкость/Моос/Пуассон/
                                    плотность; химстойкость 8 сред зеркально)
                                    и направления (теплопроводность/окисление/
                                    цена: моно ≥ поли; текучесть пластичных
                                    металлов: поли ≥ моно — Холл–Петч)
  9  ИИ-улучшения изделий         — подбор альтернатив (запрос 2026-12-04):
                                    поле «альтернативы» карточек материалов ×
                                    BOM изделий → очередь кандидатов (сбор —
                                    ai_improvements.py, реестр — результаты/
                                    _ии_улучшения_изделий.md, алгоритм 13);
                                    очередь заполнения поля (приоритет —
                                    использований в BOM); некорректные
                                    значения; обёртки §12.7 (работа и и/изделия)
  10 Реализации моделей         — проценты выполнения каждой модели (запрос
                                    2026-12-04): expected_subsystems моделей ×
                                    подсистемы_покрыты карточек реализаций →
                                    реестр результаты/_реализации_моделей.md
                                    (сбор — realizations.py; конвейер создания
                                    — алгоритм 14); очереди: непокрытые
                                    подсистемы (веб-поиск), модели без
                                    expected_subsystems, ⊆-нарушения, карточки
                                    без подсистемы_покрыты, заглушки
  11 Требования к реализациям   — соответствие Т01–Т12 (запрос 2026-12-04):
                                    пара требований из анализа работы Алисы ИИ
                                    (функциональность + соответствие реальных
                                    и фантастических подсистем) дополнена до
                                    системы «критерий + метод + допуск +
                                    категория» (порядок устранения:
                                    критический → высокий → средний → низкий);
                                    реестр результаты/_требования_реализаций.md
                                    (сбор — check_requirements.py, требования —
                                    konstanty.py TREBOVANIYA_REALIZACII,
                                    конвейер — алгоритм 15); очереди
                                    нарушителей по категориям + агрегат Т07
                                    (Σ масс против канона × 1.5)
  12 Полный цикл базы            — стадии С1–С8 (запрос 2026-12-05):
                                    произведения → модели → функции и
                                    ограничения → пул реальных изделий →
                                    декомпозиция → реализации (ворота
                                    Т01–Т12) → ии-улучшения → повтор С6 на
                                    улучшенных изделиях до сходимости;
                                    интегрирует конвейеры 02/04/05/08/13/14/15
                                    (сбор — master_cycle.py, реестр —
                                    результаты/_полный_цикл.md, стадии —
                                    konstanty.py STADII_POLNOGO_TSIKLA,
                                    конвейер — алгоритм 16)

Использование:
  python3 scripts/issue_trackers.py --list              # перечень трекеров
  python3 scripts/issue_trackers.py --out КАТАЛОГ       # файлы трекеров + manifest.json
  python3 scripts/issue_trackers.py --report 2          # тело одного трекера в stdout
  python3 scripts/issue_trackers.py --problems проблемы # пересоздать полные списки

Каждое тело начинается HTML-комментарием <!-- skynet-tracker:N --> — это ключ,
по которому скрипт синхронизации находит свой issue (название можно менять).

Полные списки проблемных файлов (запрос 2026-12-02) хранятся В САМИХ телах
трекер-issues — без усечения; усечение — только предохранитель sobrat_telo()
при выходе тела за GITHUB_LIMIT (65536 знаков GitHub): уровень понижается
300 → 150 → 60 → 25, хвосты «… ещё K» ссылаются на файл полного списка.
Папка «проблемы/» репозитория (по файлу на трекер «трекер-N-<slug>.md» +
README-индекс) — дубликат-выжимка БЕЗ ПРОЗЫ (bez_prozy: только заголовки
разделов, списки, таблицы, короткие статусы), а не копия текста трекера:
для grep и списков свыше лимита; пересоздаётся тем же прогоном (--problems,
REZHIM_FAYLA) и коммитится в main воркфлоу «Трекеры базы — постоянные issues».
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import pathlib
import re
import subprocess
import sys
from collections import Counter, defaultdict

import yaml

# sync_materials.py — единственный источник псевдонимов материалов (ALIASES)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_materials as sm  # noqa: E402
import lint_backlog  # noqa: E402 — категории линт-долга (Трекер 5)
import ai_improvements as aim  # noqa: E402 — сбор кандидатов ИИ-улучшений
                                  # изделий: поле «альтернативы» × BOM (Трекер 9;
                                  # тот же сбор — у реестра
                                  # результаты/_ии_улучшения_изделий.md)
import realizations as rlz  # noqa: E402 — сбор прогресса реализаций моделей:
                                  # expected_subsystems × подсистемы_покрыты →
                                  # процент выполнения каждой модели (Трекер 10;
                                  # тот же сбор — у реестра
                                  # результаты/_реализации_моделей.md)
import check_requirements as treq  # noqa: E402 — сбор соответствия реализаций
                                  # требованиям Т01–Т12 (Трекер 11; тот же сбор —
                                  # у реестра результаты/_требования_реализаций.md)
import master_cycle as mcyc  # noqa: E402 — сбор прогресса полного цикла базы
                                  # (С1–С8; Трекер 12; тот же сбор — у реестра
                                  # результаты/_полный_цикл.md; стадии —
                                  # konstanty.py STADII_POLNOGO_TSIKLA)
import check_cards as cc  # noqa: E402 — enum-константы для Трекера 6 §6
                            # (getattr(cc, …); ре-экспорт из konstanty.py)
import dependency_map as dm  # noqa: E402 — карта взаимосвязей R1–R12 и даты
                                  # файлов (протокол свежести, Трекер 6)
from baza import Baza, read_fm  # noqa: E402 — единый скан базы (было: локальный
                                  # класс Baza + read_fm — дубль dependency_map.py)
from konstanty import (  # noqa: E402 — каноническая карта зон и лимиты
    GITHUB_LIMIT,
    KATEGORII_TREBOVANII,
    PRICHINA_NEZAPOLNENIYA,
    SHABLONY_SOOTVETSTVIYA,
    STUB_STATUSES,
    TOP,
    ZONY,
)

# дата-время последнего обновления трекера: в теле issue — полностью,
# в имени GitHub-метки — короткий вариант (серия «трекер обновлён …»);
# UTC — как и все расписания воркфлоу, разница с локальным временем не важна
NOW = _dt.datetime.now(_dt.timezone.utc)
TODAY = NOW.date().isoformat()
METKA_OTCHETA = NOW.strftime("%Y-%m-%d %H:%M:%S UTC")
METKA_LABEL = NOW.strftime("трекер обновлён %Y-%m-%d %H:%MZ")
# GITHUB_LIMIT и TOP — импортированы из konstanty.py (единый источник)

# Уровень усечения списков тела issue. None — списки ПОЛНЫЕ (запрос
# 2026-12-02: в трекер-issues должны храниться полные списки файлов с
# проблемами, а не верх списков). Предохранитель sobrat_telo(): тело вышло
# за GITHUB_LIMIT → прогрессивное усечение 300 → 150 → 60 → 25, хвост
# «… ещё K» clip() ссылается на файл полного списка в проблемы/.
UROVEN_USECHENIYA: int | None = None

# папка полных списков проблемных карточек в корне репозитория: тела issues
# несут полные списки в себе, файлы в этой папке — их дубликат-выжимка без
# прозы (только заголовки разделов, списки, таблицы, короткие статусы);
# пересоздаются прогоном --problems, коммитятся в main воркфлоу
PAPKA_PROBLEM = "проблемы"
# репозиторий для ссылок из тел issues на файлы списков (в Actions задаётся
# окружением; локально — фактический адрес базы) и ветка этих файлов
REPO_GH = os.environ.get("GITHUB_REPOSITORY") or "a-m-e-n-t-e-t/SkyNet"
VETKA_SS = "main"

# Режим генерации: False — тело issue, True — файл полного списка
# (bez_prozu: без пояснений — списки файлов, не копии текста трекеров).
# Управляется из polnye_spiski() по --problems.
REZHIM_FAYLA = False
# Markdown-ссылка на файл полного списка текущего трекера — попадает в шапку
# тела и в хвост «… ещё K» clip(); фиксируется shapka() по номеру трекера.
# None — режим файла (файл и есть полный список, ссылки не нужны).
SSYLKA_SPISKA = None

# зоны базы знаний (ZONY) и карта «зона → шаблон» (SHABLONY_SOOTVETSTVIYA)
# — konstanty.py (унификация: раньше были копиями в двух скриптах)

TIPY_UZLOV = {"изделие", "часть", "сборка"}   # узлы иерархии BOM
# STUB_STATUSES — konstanty.py (единый источник; было: локальная копия здесь)
# ─────────────────────────── форматирование ───────────────────────────
def status_of(fm: dict) -> str:
    """Статус карточки: метаданные.статус (v10.1) или верхний статус (старый формат)."""
    md = fm.get("метаданные")
    if isinstance(md, dict) and md.get("статус"):
        return str(md["статус"])
    return str(fm.get("статус") or "")


def poly_bez_mono(fm: dict) -> bool:
    """Пара моно↔поли (алгоритм 01, Этап 2): поликристаллический вариант
    (существует: да) есть, а монокристаллического ответа (существует: да/нет) нет."""
    sv = [v for v in (fm.get("структурные_варианты") or []) if isinstance(v, dict)]
    poly = any(str(v.get("вариант")) == "поликристаллический"
               and str(v.get("существует")) == "да" for v in sv)
    mono = any(str(v.get("вариант")) == "монокристаллический"
               and str(v.get("существует")) in ("да", "нет") for v in sv)
    return poly and not mono


def mono_bez_poly(fm: dict) -> bool:
    """Пара моно↔поли (алгоритм 01, Этап 2), обратное направление:
    монокристаллический вариант (существует: да) есть, а поликристаллического
    ответа (существует: да/нет) нет."""
    sv = [v for v in (fm.get("структурные_варианты") or []) if isinstance(v, dict)]
    mono = any(str(v.get("вариант")) == "монокристаллический"
               and str(v.get("существует")) == "да" for v in sv)
    poly = any(str(v.get("вариант")) == "поликристаллический"
               and str(v.get("существует")) in ("да", "нет") for v in sv)
    return mono and not poly


# ── «замаскированные» проблемы данных вариантов (зонд 2026-12-01) ──
# служебные ключи варианта — не данные (метка варианта, а не свойства)
VARIANT_NAMED_KEYS = {"id", "вариант", "основной", "существует", "описание",
                      "комментарий", "обоснование", "название",
                      "сравнение_структур"}


def variant_bez_dannyh(v: dict) -> bool:
    """Вариант «существует: да» без блоков данных: авто-вариант из
    кристаллическая_структура (batch F5) с описанием «поля варианта —
    заполнить при верификации»; данные остались на уровне карточки,
    миграция в вариант не выполнена."""
    if str(v.get("существует")) != "да":
        return False
    return not any(k for k in v if k not in VARIANT_NAMED_KEYS)


def variant_bez_ceny(v: dict) -> bool:
    """Экономика существующего варианта без цены и без обоснования null.

    Справочные варианты «существует: нет» ценой не обязаны — форма не
    производится (справочный ответ пары моно↔поли), требовать цену
    бессмысленно. null у существующего варианта допустим только с
    обоснованием в `условия_цены` — правило раздела «Экономика»
    (прецедент alumina); безусловный null — долг."""
    if v.get("существует") == "нет":
        return False
    eco = v.get("экономика")
    if isinstance(eco, dict):
        if str(eco.get("цена_usd_kg")) not in ("None", "null", ""):
            return False
        usl = str(eco.get("условия_цены") or "").strip()
        if usl and usl not in ("None", "null"):
            return False
    return True


def schisla(v) -> int:
    """Число числовых значений в структуре (рекурсивно; bool не в счёт)."""
    n = 0
    if isinstance(v, dict):
        for x in v.values():
            n += schisla(x)
    elif isinstance(v, list):
        for x in v:
            n += schisla(x)
    elif isinstance(v, (int, float)) and not isinstance(v, bool):
        n += 1
    return n


def material_bez_chisel(fm: dict) -> bool:
    """В карточке и всех вариантах нет ни одного числа — только качественные
    данные («числа к следующему циклу», прецедент EPO-TEK 301-2)."""
    if schisla(fm.get("основные") or {}):
        return False
    for v in fm.get("структурные_варианты") or []:
        if not isinstance(v, dict):
            continue
        if schisla(v):
            return False
    return True


# ── заполненность значений полей (директива пользователя 2026-12-02):
#    null — незаполнено; не заполняемое поле несёт причину СВОИМ ЗНАЧЕНИЕМ —
#    строку «не заполняется по причине: <причина>» (осознанное
#    незаполнение, не долг) ──
def ne_zapolneno(val) -> bool:
    """Значение поля — незаполнено: явный null либо пустая строка /
    строковые «null»/«None»/«~» (YAML-пустоты; директива 2026-12-02:
    null — незаполнено)."""
    if val is None:
        return True
    return isinstance(val, str) and val.strip() in ("", "null", "None", "~")


def osoznanno_nezapolneno(val) -> bool:
    """Значение поля — осознанное незаполнение: строка-причина
    «не заполняется по причине: <причина>» (директива пользователя
    2026-12-02: не заполняемое поле несёт причину своим значением).
    check_cards.py принимает такие значения наравне с null."""
    return (isinstance(val, str)
            and val.strip().startswith(PRICHINA_NEZAPOLNENIYA))


# «нет данных»-причины (директива пользователя 2026-12-03): незаполнение
# объяснено отсутствием данных в источниках — это НЕ финальное
# обоснование, а долг поиска в других источниках (базы из алгоритма 01,
# Шаг 3: matweb, NIMS, Materials Project, OQMD, AFLOW, COD, ICSD +
# datasheet'ы производителей + веб-поиск).
NET_DANNYH_RE = re.compile(
    r"(в\s+источник\w*\s+карточки\s+чис|чис\w*\s+нет\b|нет\s+данных"
    r"|нет\s+в\s+источник|не\s+найдено|нет\s+в\s+свободном\s+доступе"
    r"|не\s+публику\w*|отсутств\w*\s+данн\w*)",
    re.IGNORECASE)


def prichina_net_dannyh(val) -> bool:
    """Значение-причина вида «нет данных в источниках» — долг поиска
    в других источниках (директива 2026-12-03), а не закрытие долга."""
    return osoznanno_nezapolneno(val) and bool(NET_DANNYH_RE.search(val))


# блоки свойств варианта, отслеживаемые разделом «Заполненность значений
# полей» Трекера 1: (блок, сокращение в строках списка). Справочные
# варианты (существует: нет) свойствами не обязаны — не считаются; цена —
# своя секция «Экономика вариантов»; вложенный среды_детально — вне
# отслеживания (его обязательная оценка — всегда число)
BLOKI_SVOISTV = (("механические", "мех"),
                 ("термические", "терм"),
                 ("электрические_магнитные", "эл-маг"),
                 ("прочее", "прочее"),
                 ("кристаллография", "крист"),
                 ("химическая_стойкость", "хим"))


def clip(rows: list, n: int = TOP, what: str = "позиций") -> list[str]:
    """Строки списка; по умолчанию — ПОЛНЫЙ список (без усечения).

    Тело issue хранит полные списки файлов с проблемами — усечение только
    предохранитель: sobrat_telo() понижает UROVEN_USECHENIYA, когда тело
    не влезает в GITHUB_LIMIT, и тогда хвост «… ещё K» ссылается на файл
    полного списка (проблемы/). В режиме файла (REZHIM_FAYLA) усечения
    нет тем более — файл и есть полный список.
    """
    if REZHIM_FAYLA or UROVEN_USECHENIYA is None:
        return list(rows)
    n = UROVEN_USECHENIYA
    out = rows[:n]
    if len(rows) > n:
        khvost = f"- … ещё {len(rows) - n} {what}"
        if SSYLKA_SPISKA:
            khvost += f" — полный список: {SSYLKA_SPISKA}"
        else:
            khvost += " (см. полный список в базе)"
        out.append(khvost)
    return out


def table(headers: list[str], rows: list[list]) -> str:
    if not rows:
        return "— (пусто)"
    head = "| " + " | ".join(headers) + " |"
    sep = "|" + "|".join("---" for _ in headers) + "|"
    body = "\n".join("| " + " | ".join(str(x) for x in r) + " |" for r in rows)
    return "\n".join([head, sep, body])


def shapka(nomer: int, slug: str, opisanie: str, pravila: list[str]) -> str:
    """Шапка тела issue: маркер, назначение, метка обновления, правила ведения.

    В режиме файла (--problems) вместо issue-шапки — заголовок файла полного
    списка. Побочный эффект (обоих режимов): фиксирует SSYLKA_SPISKA для
    хвостов «… ещё K» clip() этого трекера — shapka() начинает каждый build.
    """
    global SSYLKA_SPISKA
    imya_fayla = f"{PAPKA_PROBLEM}/трекер-{nomer}-{slug}.md"
    if REZHIM_FAYLA:
        SSYLKA_SPISKA = None      # файл и есть полный список — ссылки не нужны
        return "\n".join([
            f"<!-- skynet-tracker:{nomer} — полный список проблемных файлов -->",
            "",
            f"# {opisanie}",
            "",
            "> **Полный список файлов с проблемами: без усечения и без прозы —**",
            "> **только списки, таблицы и короткие статусы.**",
            "> Пояснения и порядок работ — в теле issue-трекера; этот файл —",
            "> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).",
            "> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу",
            "> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом",
            "> issue-трекера; вручную не редактировать — правки затираются.",
            f"> **Метка генерации:** {METKA_OTCHETA}",
            "",
        ])
    SSYLKA_SPISKA = (f"[`{imya_fayla}`]"
                     f"(https://github.com/{REPO_GH}/blob/{VETKA_SS}/"
                     f"{PAPKA_PROBLEM}/трекер-{nomer}-{slug}.md)")
    lines = [
        f"<!-- skynet-tracker:{nomer} -->",
        "",
        f"> **{opisanie}**",
        "> Постоянный трекер базы знаний: обновляется автоматически, вручную не закрывается.",
        f"> **Последнее обновление:** {METKA_OTCHETA}",
        "> **Полные списки проблемных файлов — ниже, в этом теле (без усечения).**",
        f"> Дубликат без пояснений — файл {SSYLKA_SPISKA},",
        "> пересоздаваемый вместе с этим телом.",
        "",
        "**Правила ведения** (чтобы воркфлоу находил этот issue):",
        *["- " + p for p in pravila],
        "",
        f"_Отчёт сформирован `scripts/issue_trackers.py` {METKA_OTCHETA}; "
        f"обновляется воркфлоу «Трекеры базы — постоянные issues» "
        f"(пуш карточек в main, ежедневно 23:00 по Омску — UTC+6, "
        f"ручной запуск)._",
        "",
    ]
    return "\n".join(lines)


PRAVILA = [
    "не закрывать и не переименовывать issue — воркфлоу пересоздаст его заново;",
    "не снимать метку «трекер» (защита от close-all-issues);",
    "метка «трекер обновлён …» — дата-время последнего обновления, ставится автоматикой при каждом прогоне (сняли — вернётся при следующем);",
    "обсуждение — в комментариях; тело перезаписывается автоматически;",
    "полные списки проблемных файлов — в самом теле трекера (без усечения) и дубликатом-выжимкой в папке «проблемы/» репозитория (по файлу на трекер, только списки без пояснений);",
    "починили карточку — изменения попадут в отчёт при следующем запуске воркфлоу;",
    "правила для ИИ (коммиты и диагностика CI): требования к ии/правила_коммитов.md — маркеры пропуска CI ([skip ci] и варианты) в ручных коммитах и заголовках PR запрещены; `branches: ain]` в фильтрах воркфлоу — ложная проблема, пуш-триггеры работают (не чинить); выводы о триггерах — только по Actions API.",
    "правила для ИИ (полнота состава изделий — очередь Трекера 2): требования к ии/правила_полноты_состава.md — сверка перечня материалов изделия с внешним источником (веб-поиск teardown/BOM); статус «проверено» — только после фактической сверки, с источником и датой; упущенный материал = упущенная неделимая часть.",
]


# ═════════════════════════ ТРЕКЕР 0 — конфликты ═════════════════════════
def build_0(b: Baza) -> str:
    zagolovok = ("Трекер 0 — конфликты между файлами базы знаний: "
                 "дубликаты id, рассинхрон иерархии, повреждённые карточки")
    parts = [shapka(0, "konflikty", zagolovok, PRAVILA)]

    # ── 0.1 повреждённый front matter ──
    rows = [f"- `{p}` — {err}" for p, err in b.broken]
    parts.append("## 1. Повреждённый front matter (YAML)\n")
    parts.append("\n".join(clip(rows, 15, "файлов")) if rows else "Повреждений нет.")
    parts.append("")

    # ── 0.2 дубликаты id ──
    kopii_realizacii = []       # легитимные копии реализаций
    konflikty = []              # настоящие повторы
    for mid, cs in sorted(b.by_id.items()):
        if len(cs) < 2:
            continue
        orig = [c for c in cs if not b.in_rezultaty(c)]
        kopi = [c for c in cs if b.in_rezultaty(c)]
        if kopi and len(orig) <= 1:
            kopii_realizacii.append((mid, orig, kopi))
        else:
            konflikty.append((mid, cs))
    total_kopii = sum(len(k) for _, _, k in kopii_realizacii)
    rows_k = [f"- `{mid}` — {len(kopi)} копий (оригинал: "
              f"`{orig[0]['rel'] if orig else '—'}`)"
              for mid, orig, kopi in sorted(kopii_realizacii, key=lambda x: -len(x[2]))]
    parts.append("## 2. Дубликаты id\n")
    parts.append(f"**Копии реализаций моделей (штатный механизм, не ошибка): "
                 f"{len(kopii_realizacii)} id × {total_kopii} копий.** "
                 "Карточка изделия копируется в `результаты/модели/<модель>/"
                 "реальная реализация/` с сохранением id — это заявленный дизайн "
                 "ведомости реализаций.\n")
    parts.append("\n".join(clip(rows_k, 10, "id")) if rows_k else "Копий реализаций нет.")
    parts.append("")
    rows_c = []
    for mid, cs in konflikty:
        rows_c.append(f"- `{mid}`:")
        rows_c.extend(f"  - `{c['rel']}" + ("`" if c["id"] else " (нет id)`")
                      for c in cs)
    parts.append("**Настоящие конфликты id (один id — несколько карточек вне "
                 "механизма реализаций):**\n")
    parts.append("\n".join(clip(rows_c, 30, "строк")) if rows_c else "Конфликтов нет.")
    parts.append("")

    # ── 0.3 id ↔ имя файла/папки и тип ↔ префикс id ──
    ras = []
    for c in b.zone("реальные данные/материалы"):
        if c["id"] and c["id"] != f"material_{c['path'].stem}":
            ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ `material_{c['path'].stem}`")
    for c in b.zone("реальные данные/изделия"):
        if not c["id"] or c["тип"] not in TIPY_UZLOV:
            continue
        dirn = c["path"].parent.name
        want = c["id"].removeprefix("izdelie_") if c["id"].startswith("izdelie_") else c["id"]
        if c["id"] and dirn != want:
            ras.append(f"- `{c['rel']}`: id `{c['id']}`, папка `{dirn}`")
        # тип должен соответствовать префиксу id (изделие↔izdelie_, часть↔часть_)
        if c["тип"] == "изделие" and c["id"].startswith("часть_"):
            ras.append(f"- `{c['rel']}`: тип `изделие`, а id `{c['id']}` — часть без декомпозиции")
        if c["тип"] == "часть" and c["id"].startswith("izdelie_"):
            ras.append(f"- `{c['rel']}`: тип `часть`, а id `{c['id']}` — изделие")
    parts.append("## 3. Рассинхрон: id ↔ имя файла/папки, тип ↔ префикс id\n")
    parts.append("\n".join(clip(ras, 20, "карточек")) if ras else "Рассинхрона нет.")
    parts.append("")

    # ── 0.4 родитель ↔ дочерние_части ──
    uzly = [c for c in b.zone("реальные данные/изделия", "работа и и/изделия")
            if c["тип"] in TIPY_UZLOV]
    id_uzla = {c["id"]: c for c in uzly if c["id"]}
    visiachie, ne_chislit = [], []
    for c in uzly:
        for d in c["fm"].get("дочерние_части") or []:
            d = str(d)
            child = id_uzla.get(d)
            if child is None:
                visiachie.append(f"- `{c['id']}` числит `{d}`, но такой карточки нет")
            elif str(child["fm"].get("родитель")) != c["id"]:
                ne_chislit.append(
                    f"- `{d}`: родитель `{child['fm'].get('родитель')}`, "
                    f"а `{c['id']}` числит его в дочерних")
    for c in uzly:
        rod = str(c["fm"].get("родитель") or "")
        if rod in ("", "None", "null"):
            continue
        parent = id_uzla.get(rod)
        if parent is None:
            visiachie.append(f"- `{c['id']}` ссылается на несуществующего родителя `{rod}`")
        elif c["id"] not in [str(x) for x in parent["fm"].get("дочерние_части") or []]:
            ne_chislit.append(f"- `{c['id']}`: родитель `{rod}` не числит его в дочерних")
    parts.append("## 4. Иерархия BOM: родитель ↔ дочерние_части\n")
    parts.append(f"Узлов иерархии (изделие/часть/сборка): **{len(uzly)}**.\n")
    parts.append("**Висячие связи (карточки нет):**\n" +
                 ("\n".join(clip(visiachie, 15, "связей"))
                  if visiachie else "Висячих связей нет."))
    parts.append("")
    parts.append("**Двусторонние рассинхроны:**\n" +
                 ("\n".join(clip(ne_chislit, 15, "рассинхронов"))
                  if ne_chislit else "Рассинхронов нет."))
    parts.append("")

    # ── 0.5 циклы и уровни ──
    cyc = set()
    for start in uzly:
        seen, cur = set(), start
        while True:
            rod = str(cur["fm"].get("родитель") or "")
            if rod in ("", "None", "null"):
                break
            if rod in seen:
                cyc.add((start["id"], rod))
                break
            seen.add(rod)
            nxt = id_uzla.get(rod)
            if nxt is None:
                break
            cur = nxt
    rows_cy = [f"- цикл достигается из `{s}` через `{r}`" for s, r in sorted(cyc)]
    parts.append("## 5. Циклы в иерархии\n")
    parts.append("\n".join(clip(rows_cy, 10, "циклов")) if rows_cy else "Циклов нет.")
    parts.append("")

    urovni = []
    for c in uzly:
        rod = str(c["fm"].get("родитель") or "")
        if rod in ("", "None", "null"):
            continue
        parent = id_uzla.get(rod)
        if not parent:
            continue
        try:
            u_cur = int(c["fm"].get("уровень_номер"))
            u_rod = int(parent["fm"].get("уровень_номер"))
        except (TypeError, ValueError):
            continue
        if u_cur != u_rod + 1:
            urovni.append(f"- `{c['id']}`: уровень {u_cur}, у родителя `{rod}` — {u_rod}")
    parts.append("## 6. Номера уровней (уровень_номер ≠ родительский + 1)\n")
    parts.append("\n".join(clip(urovni, 15, "узлов")) if urovni else "Уровни согласованы.")

    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 1 — материалы ═════════════════════════
def build_1(b: Baza) -> str:
    zagolovok = ("Трекер 1 — материалы: поиск и заполнение карточек "
                 "(пустые шаблоны, приоритеты, классы, моно↔поли, "
                 "заполненность полей)")
    parts = [shapka(1, "materialy", zagolovok, PRAVILA)]

    real = b.zone("реальные данные/материалы")
    fant = b.zone("фантастические данные/материалы")
    obor = b.zone("работа и и/материалы")

    st = Counter(status_of(c["fm"]) or "— не задан —" for c in real)
    nezapoln = [c for c in real if status_of(c["fm"]) in STUB_STATUSES]
    kl = Counter(str(c["fm"].get("класс") or "—") for c in real)
    bez_mono = [c for c in real if poly_bez_mono(c["fm"])]
    bez_poly = [c for c in real if mono_bez_poly(c["fm"])]
    avto_var = sum(1 for c in real
                   for v in c["fm"].get("структурные_варианты") or []
                   if isinstance(v, dict) and variant_bez_dannyh(v))
    kachestv = sum(1 for c in real
                   if status_of(c["fm"]) not in STUB_STATUSES
                   and status_of(c["fm"]) != "" and material_bez_chisel(c["fm"]))
    bez_tseny = sum(1 for c in real
                    for v in c["fm"].get("структурные_варианты") or []
                    if isinstance(v, dict) and variant_bez_ceny(v))
    vse_var = sum(1 for c in real
                  for v in c["fm"].get("структурные_варианты") or []
                  if isinstance(v, dict) and v.get("существует") != "нет")
    trev_gruppy = sum(1 for c in real
                      if str(c["fm"].get("исследовательская_группа") or "")
                      == "требует_верификации")

    # ── заполненность значений полей (директива пользователя 2026-12-02):
    #    null — незаполнено; не заполняемое поле несёт причину СВОИМ
    #    ЗНАЧЕНИЕМ — «не заполняется по причине: <причина>». Считаются
    #    заполненные карточки (не заглушки) и существующие варианты ──
    zap_b: Counter = Counter()    # блок → заполнено
    null_b: Counter = Counter()   # блок → null без причины (долг)
    prich_b: Counter = Counter()  # блок → осознанно не заполнено (причина)
    zap_p: Counter = Counter()
    null_p: Counter = Counter()
    prich_p: Counter = Counter()
    netd_b: Counter = Counter()   # блок → причина-«нет данных» (директива 2026-12-03)
    netd_p: Counter = Counter()   # поле → причина-«нет данных»
    netd_karty: dict[str, dict[str, set[str]]] = {}  # стем → блок → поля
    blok_polya: dict[str, str] = {}          # поле → блок
    karty_null: list[tuple[str, dict[str, set[str]]]] = []  # стем → блок → поля
    for c in real:
        if status_of(c["fm"]) in STUB_STATUSES or not status_of(c["fm"]):
            continue      # пустые шаблоны — секция «Приоритет заполнения»
        po_karte: dict[str, set[str]] = {}
        for v in c["fm"].get("структурные_варианты") or []:
            if not isinstance(v, dict) or str(v.get("существует")) != "да":
                continue  # справочные варианты свойствами не обязаны
            for blok, _abbr in BLOKI_SVOISTV:
                d = v.get(blok)
                if not isinstance(d, dict):
                    continue
                for k, val in d.items():
                    if blok == "химическая_стойкость" and k == "среды_детально":
                        continue
                    blok_polya.setdefault(k, blok)
                    if osoznanno_nezapolneno(val):
                        prich_b[blok] += 1
                        prich_p[k] += 1
                        if prichina_net_dannyh(val):
                            netd_b[blok] += 1
                            netd_p[k] += 1
                            netd_karty.setdefault(
                                c["path"].stem, {}).setdefault(
                                    blok, set()).add(k)
                    elif ne_zapolneno(val):
                        null_b[blok] += 1
                        null_p[k] += 1
                        po_karte.setdefault(blok, set()).add(k)
                    else:
                        zap_b[blok] += 1
                        zap_p[k] += 1
        if po_karte:
            karty_null.append((c["path"].stem, po_karte))
    zap_vsego = sum(zap_b.values())
    null_vsego = sum(null_b.values())
    netd_vsego = sum(netd_b.values())
    prich_vsego = sum(prich_b.values())
    otsl_vsego = zap_vsego + null_vsego + prich_vsego
    karty_null.sort(key=lambda x: (
        -len({p for s in x[1].values() for p in s}), x[0]))

    parts.append("## Сводка\n")
    parts.append(table(
        ["Показатель", "Значение"],
        [["Карточки материалов (реальные данные)", len(real)],
         ["Фантастические материалы", len(fant)],
         ["ИИ-обёртки (работа и и)", len(obor)],
         ["Незаполненные (пустой_шаблон + заглушка)", len(nezapoln)],
         ["Пара моно↔поли без ответа (алгоритм 01)",
          f"поли без моно — {len(bez_mono)}; моно без поли — {len(bez_poly)}"],
         ["Варианты без блоков данных (авто-варианты F5)", avto_var],
         ["Только качественные данные (без чисел)", kachestv],
         ["Незаполненные поля (null без причины — директива 2026-12-02)",
          f"{null_vsego} null / {prich_vsego} с причиной / "
          f"заполненность {100 * zap_vsego // max(otsl_vsego, 1)} % "
          f"({len(karty_null)} карточек)"],
         ["Причины «нет данных» — искать другие источники (директива 2026-12-03)",
          f"{netd_vsego} полей в {len(netd_karty)} карточках"],
         ["Варианты без цены без обоснования (существует: да)",
          f"{bez_tseny} из {vse_var}"],
         ["исследовательская_группа: требует_верификации", trev_gruppy],
         ["Извлечено / верифицировано / оптимизировано",
          f"{st.get('извлечено', 0)} / {st.get('верифицировано', 0)} / "
          f"{st.get('оптимизировано', 0)}"]]))
    parts.append("")
    parts.append("Распределение статусов: " +
                 ", ".join(f"`{k}` — {v}" for k, v in st.most_common()) + ".\n")
    parts.append("Классы: " +
                 ", ".join(f"`{k}` — {v}" for k, v in kl.most_common()) + ".\n")

    # ── приоритет заполнения по обратным ссылкам ──
    refs = b.collect_material_refs()
    rows = []
    for c in sorted(nezapoln, key=lambda c: -len(refs.get(c["path"].stem, ()))):
        n = len(refs.get(c["path"].stem, ()))
        primer = sorted(refs.get(c["path"].stem, ()))[:1]
        primer = f" — например, `{primer[0]}`" if primer else ""
        rows.append(f"- `{c['path'].stem}` ({status_of(c['fm'])}) — "
                    f"**{n} ссылок**{primer}")
    parts.append("## Приоритет заполнения (по числу обратных ссылок)\n")
    parts.append("Пустой шаблон создаёт `sync_materials.py`, когда на материал "
                 "ссылаются изделия/технологии, а карточки нет. Чем больше ссылок — "
                 "тем раньше стоит заполнить карточку "
                 "(`шаблоны/шаблон_материала.md`, затем `метаданные.статус` → "
                 "`извлечено`).\n")
    parts.append("\n".join(clip(rows, 30, "материалов")) if rows
                 else "Незаполненных материалов нет.")
    parts.append("")

    # ── висячие ссылки (что sync создаст при следующем прогоне) ──
    known = b.material_stems()
    visyachie = {st: src for st, src in refs.items() if st not in known}
    if visyachie:
        rows2 = [f"- `{stem}` — {len(src)} ссылок" for stem, src in
                 sorted(visyachie.items(), key=lambda kv: -len(kv[1]))]
        parts.append("## Упомянуты в базе, карточки нет вовсе\n")
        parts.append("Эти материалы встречаются в ссылках, но карточки нет даже "
                     "в виде пустого шаблона — их создаст ближайший прогон "
                     "`update-lists.yml` (sync_materials.py).\n")
        parts.append("\n".join(clip(rows2, 15, "материалов")))
        parts.append("")

    # ── заполненные с классом «прочее» ──
    proch = [c for c in real
             if status_of(c["fm"]) not in STUB_STATUSES
             and status_of(c["fm"]) != ""
             and str(c["fm"].get("класс")) == "прочее"]
    rows3 = [f"- `{c['path'].stem}`" for c in proch]
    parts.append("## Заполненные, но с классом «прочее» — уточнить класс\n")
    parts.append("\n".join(clip(rows3, 20, "материалов")) if rows3
                 else "Все заполненные материалы классифицированы.")
    parts.append("")

    # ── заполненные без химического состава ──
    bez_sost = [c for c in real
                if status_of(c["fm"]) not in STUB_STATUSES
                and (c["fm"].get("химический_состав") in (None, "", "null"))]
    rows4 = [f"- `{c['path'].stem}`" for c in bez_sost]
    parts.append("## Заполненные без химического состава\n")
    parts.append("\n".join(clip(rows4, 15, "материалов")) if rows4
                 else "Состав указан у всех заполненных карточек.")
    parts.append("")

    # ── верификация статусов (извлечено → верифицировано) ──
    izvlecheny = [c for c in real if status_of(c["fm"]) == "извлечено"]
    parts.append("## Верификация: извлечено → верифицировано\n")
    parts.append(
        "Заполненные материалы со статусом `извлечено` — данные собраны из "
        "первого источника, но не сверены со вторым независимым (источник ≠ "
        "производитель/справочник). Верификация (`метаданные.статус` → "
        "`верифицировано`) — смена статуса только после сверки; заодно "
        "заполняются числа качественных карточек и цены вариантов (разделы "
        "ниже). Выполнять по `алгоритмы/00_универсальный_алгоритм.md` (этапы "
        "верификации) и `алгоритмы/01_алгоритм_материала.md`.\n")
    parts.append(f"Ожидают верификации: **{len(izvlecheny)} из {len(real)}**.\n")
    parts.append("\n".join(clip([f"- `{c['path'].stem}`" for c in izvlecheny],
                                15, "материалов")))
    parts.append("")

    # ── варианты без блоков данных (авто-варианты) ──
    avto = []
    for c in real:
        for v in c["fm"].get("структурные_варианты") or []:
            if isinstance(v, dict) and variant_bez_dannyh(v):
                avto.append((c["path"].stem, str(v.get("id") or v.get("вариант"))))
                break
    parts.append("## Варианты без блоков данных (авто-варианты — заполнить при верификации)\n")
    parts.append(
        "Вариант с `существует: да`, но без блоков свойств (описание вида "
        "«поля варианта — заполнить при верификации»): авто-варианты, созданные "
        "при закрытии F5 из `кристаллическая_структура`; данные остались на "
        "уровне карточки (`основные` и др.), миграция в вариант не выполнена. "
        "Заполнить блоки варианта по данным карточки и источникам — "
        "`алгоритмы/01_алгоритм_материала.md` (структурные_варианты — Этап 2).\n")
    parts.append(f"Материалов с такими вариантами: **{len(avto)}**.\n")
    parts.append("\n".join(clip([f"- `{s}` → `{v}`" for s, v in avto],
                                15, "материалов")))
    parts.append("")

    # ── только качественные данные (числа — к следующему циклу) ──
    kach = [c for c in real
            if status_of(c["fm"]) not in STUB_STATUSES
            and status_of(c["fm"]) != ""
            and material_bez_chisel(c["fm"])]
    parts.append("## Только качественные данные — числа к следующему циклу\n")
    parts.append(
        "Заполненные карточки без единого числового значения (ни в `основных`, "
        "ни в вариантах): качественные описания есть, числа (свойства, цены) "
        "отложены — прецедент EPO-TEK 301-2. Заполнить числа по datasheet'ам "
        "производителей — `алгоритмы/01_алгоритм_материала.md` (источники и "
        "свойства; null только с обоснованием «нет в источнике»).\n")
    parts.append(f"Карточек без чисел: **{len(kach)}**.\n")
    parts.append("\n".join(clip([f"- `{c['path'].stem}`" for c in kach],
                                15, "материалов")))
    parts.append("")

    # ── заполненность значений полей (директива пользователя 2026-12-02:
    #    null — незаполнено; не заполняемое поле несёт причину своим
    #    значением) ──
    parts.append("## Заполненность значений полей (null — незаполнено)\n")
    parts.append(
        "Директива (2026-12-02): значение поля — либо данные из источников, "
        "либо, если поле не заполняется, **причина своим значением**: "
        f"`{PRICHINA_NEZAPOLNENIYA} <причина>` (осознанное незаполнение). "
        "Явный `null` — незаполнено без причины: долг — заполнить значением "
        "или заменить на значение-причину (`check_cards.py` принимает "
        "значения-причины наравне с null). Отслеживаются блоки свойств "
        "существующих вариантов (`существует: да`) заполненных карточек: "
        "механические (мех), термические (терм), электрические_магнитные "
        "(эл-маг), прочее, кристаллография (крист), химическая_стойкость "
        "(хим) — без вложенного `среды_детально`. Цена варианта — секция "
        "«Экономика вариантов» ниже; химический_состав карточки — секция "
        "выше; отсутствующие поля (не указаны вовсе) — выбор схемы, "
        "незаполнением не считаются.\n")
    rows_zb = []
    for blok, _abbr in BLOKI_SVOISTV:
        z, n, p = zap_b[blok], null_b[blok], prich_b[blok]
        vse = z + n + p
        rows_zb.append([blok, z, n, p,
                        f"{100 * z // vse} %" if vse else "—"])
    parts.append("### По блокам свойств\n")
    parts.append(table(["Блок", "Заполнено", "null (долг)",
                        "С причиной", "Заполненность"], rows_zb))
    parts.append("")
    parts.append(
        f"**Итого: заполнено {zap_vsego} из {otsl_vsego} отслеживаемых "
        f"полей ({100 * zap_vsego // max(otsl_vsego, 1)} %); "
        f"null без причины — {null_vsego}; осознанно не заполнено "
        f"(причина) — {prich_vsego}.**\n")
    rows_zp = []
    for k in sorted(null_p, key=lambda k: (-null_p[k], -zap_p[k], k)):
        z, n, p = zap_p[k], null_p[k], prich_p[k]
        vse = z + n + p
        rows_zp.append([f"`{k}`", blok_polya.get(k, "—"), z, n, p,
                        f"{100 * z // vse} %" if vse else "—"])
    parts.append("### По полям — системные пробелы (null без причины)\n")
    parts.append(table(["Поле", "Блок", "Заполнено", "null",
                        "С причиной", "%"], rows_zp))
    parts.append("")
    parts.append(f"### Карточки с null-полями (без причины) — "
                 f"{len(karty_null)} из {len(real)}\n")
    if REZHIM_FAYLA:
        stroki_z = []
        for stem, po_karte in karty_null:
            detali = "; ".join(
                f"{blok}: {', '.join(sorted(f))}"
                for blok, f in sorted(po_karte.items()) if f)
            stroki_z.append(f"- `{stem}` — {detali}")
        parts.append("\n".join(stroki_z) if stroki_z
                     else "Карточек с null-полями нет.")
    else:
        abbrs = dict(BLOKI_SVOISTV)
        stroki_z = []
        for stem, po_karte in karty_null:
            n_ = len({p for s in po_karte.values() for p in s})
            po_blokam = ", ".join(f"{abbrs[b]} {len(f)}"
                                  for b, f in sorted(po_karte.items()) if f)
            stroki_z.append(f"- `{stem}` — {n_} null: {po_blokam}")
        parts.append("\n".join(clip(stroki_z, 40, "карточек")) if stroki_z
                     else "Карточек с null-полями нет.")
        parts.append("")
        parts.append(
            "Какие именно поля null у каждой карточки — в файле полного "
            f"списка {SSYLKA_SPISKA} (раздел «Заполненность значений "
            "полей»: те же карточки с именами полей по блокам).\n")
    parts.append("")

    # ── причины «нет данных» — долг поиска в других источниках
    #    (директива пользователя 2026-12-03) ──
    parts.append("## Причины «нет данных» — долг поиска в других "
                 "источниках\n")
    parts.append(
        "Директива (2026-12-03): причина вида «нет данных в источниках» — "
        "НЕ финальное обоснование, а сигнал искать другие источники: базы "
        "из `алгоритмы/01_алгоритм_материала.md` (Шаг 3: matweb, NIMS, "
        "Materials Project, OQMD, AFLOW, COD, ICSD), datasheet'ы "
        "производителей, веб-поиск (статьи, ГОСТ/ASTM). Порядок: сначала "
        "искать — потом писать причину; в причине-«нет данных» указывать "
        "проверенные источники; найденное значение — заполнять в поле. "
        "Ниже — карточки, где поля несут причины-«нет данных» (закрытие: "
        "заполнить значением из нового источника либо переформулировать "
        "причину в физическую — анизотропия/неприменимость/исследовательские "
        "образцы, без «в источниках нет»).\n")
    if netd_karty:
        rows_nd = sorted(
            ((stem, {p for s in po_blokam.values() for p in s})
             for stem, po_blokam in netd_karty.items()),
            key=lambda x: (-len(x[1]), x[0]))
        stroki_nd = []
        for stem, polya in rows_nd:
            stroki_nd.append(
                f"- `{stem}` — {len(polya)} полей: "
                + ", ".join(f"`{p}`" for p in sorted(polya)))
        parts.append("\n".join(stroki_nd))
        parts.append("")
        tops = ", ".join(f"`{k}` ({netd_p[k]})"
                         for k in sorted(netd_p, key=lambda k: -netd_p[k])[:10])
        parts.append(
            f"**Итого: {netd_vsego} полей с причиной-«нет данных» в "
            f"{len(netd_karty)} карточках. Топ полей: {tops}.**\n")
    else:
        parts.append("Причин-«нет данных» нет — все значения-причины "
                     "сформулированы физически (анизотропия, "
                     "неприменимость, исследовательские образцы).\n")
    parts.append("")

    # ── экономика: варианты без цены (правило раздела: без цены И без
    #    обоснования; справочные «существует: нет» не считаются) ──
    bez_ceny, eco_str = [], []
    vsego_var = 0
    vsego_sush = 0
    for c in real:
        for v in c["fm"].get("структурные_варианты") or []:
            if not isinstance(v, dict):
                continue
            vsego_var += 1
            if v.get("существует") != "нет":
                vsego_sush += 1
            if variant_bez_ceny(v):
                bez_ceny.append((c["path"].stem, str(v.get("id") or "")))
            eco = v.get("экономика")
            if eco is not None and not isinstance(eco, dict):
                eco_str.append((c["path"].stem, str(eco)[:50]))
    parts.append("## Экономика вариантов: без цены (цена_usd_kg = null)\n")
    parts.append(
        "Цена (`экономика.цена_usd_kg`) указывается для каждого структурного "
        "варианта отдельно — моно и поли формы, волокно/плёнка/порошок стоят "
        "по-разному (правило карточки материала). null допустим только с "
        "обоснованием в `условия_цены` (розница/опт различаются на порядки — "
        "прецедент alumina). Заполнять по прайсам производителей — "
        "`алгоритмы/01_алгоритм_материала.md` (экономика варианта).\n")
    parts.append(
        "Считаются существующие варианты (`существует: да`) с null без "
        "обоснования: справочные «существует: нет» ценой не обязаны (форма "
        "не производится), обоснованный null — допустим.\n")
    parts.append(f"Вариантов без цены: **{len(bez_ceny)} из {vsego_sush} существующих**"
                 + (f"; экономика не блоком (строка вместо полей): "
                    f"**{len(eco_str)}** — ошибка check_cards (категория D)"
                    if eco_str else "") + ".\n")
    parts.append("\n".join(clip([f"- `{s}` → `{v}`" for s, v in bez_ceny],
                                15, "вариантов")))
    parts.append("")

    # ── исследовательская_группа: требует_верификации ──
    gruppy_trev = [c for c in real
                   if str(c["fm"].get("исследовательская_группа") or "")
                   == "требует_верификации"]
    parts.append("## исследовательская_группа: требует_верификации\n")
    parts.append(
        "Материалы с группой-заглушкой `требует_верификации`: производитель "
        "не установлен. Определить по источникам карточки (веб-поиск марки/"
        "datasheet) и сослаться на существующую группу "
        "(`реальные данные/исследовательские_группы/`), создать карточку группы "
        "по `алгоритмы/07_алгоритм_исследовательской_группы.md` или заменить "
        "на `null`, если источник — энциклопедический (Wikipedia и т.п.).\n")
    parts.append(f"Карточек с заглушкой: **{len(gruppy_trev)}**.\n")
    parts.append("\n".join(clip([f"- `{c['path'].stem}`" for c in gruppy_trev],
                                15, "материалов")))
    parts.append("")

    # ── пара моно↔поли: вариант без ответа о втором (алгоритм 01, Этап 2) ──
    rows5 = [f"- `{c['path'].stem}` ({c['fm'].get('класс') or '—'})" for c in bez_mono]
    rows6 = [f"- `{c['path'].stem}` ({c['fm'].get('класс') or '—'})" for c in bez_poly]
    parts.append("## Пара моно↔поли — вариант без ответа о втором\n")
    parts.append(
        "Правило (алгоритм 01, Этап 2, ВЗАИМНОЕ): если у материала есть моно- или "
        "поликристаллический вариант (`существует: да`) — обязан быть и второй: "
        "`существует: да` (реально получают — свойства по источнику) или справочный "
        "`существует: нет` (физически невозможен). Ответ «не рассматривали» "
        "запрещён. Проверяет `check_cards.py` (ошибка), списки — здесь.\n")
    parts.append("### Поликристалл без монокристаллического варианта\n")
    parts.append("Монокристаллы чистых металлов и простых соединений обычно "
                 "коммерчески доступны (Cu, AlN, BaTiO3 — подложки, "
                 "исследовательские образцы); у композитов и многофазных изделий "
                 "(LTCC, MLCC) монокристалл невозможен — справочное «нет». "
                 "Полимеры с кристалличностью — вариант `полукристаллический`, "
                 "не `поликристаллический`.\n")
    parts.append("\n".join(clip(rows5, 25, "материалов")) if rows5
                 else "У всех поликристаллических материалов есть ответ о монокристалле.")
    parts.append("")
    parts.append("### Монокристалл без поликристаллического варианта\n")
    parts.append("Поликристаллическая форма существует почти у всего — порошок, "
                 "спечённая керамика, осаждённая плёнка: поли-GaN (Kyma, патент "
                 "EP1444165), поли-InP на фольге (CSS), поли-InGaAs (плёнки), "
                 "поли-InGaAsSb (термоэлектрики), поли-GaSb (PVD), поли-KTP "
                 "(плёнки 600 °C), керамика MgO/YVO4/KGW (SPS), поли-GST "
                 "(кристаллизация PCM), спечённый SiC, поли-Ge/Si. Если форма "
                 "ни разу не описана — справочное «нет» с обоснованием в комментарии.\n")
    parts.append("\n".join(clip(rows6, 25, "материалов")) if rows6
                 else "У всех монокристаллических материалов есть ответ о поликристалле.")
    parts.append("")

    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 2 — изделия ═════════════════════════
def build_2(b: Baza) -> str:
    zagolovok = ("Трекер 2 — полный состав изделий: декомпозиция на части, "
                 "материалы частей, доли массы, наследуемые материалы")
    parts = [shapka(2, "izdeliya", zagolovok, PRAVILA)]

    izd = b.tip("изделие", zones={"реальные данные/изделия"})
    sborki = b.tip("сборка", zones={"реальные данные/изделия"})
    chasti = b.tip("часть", zones={"реальные данные/изделия"})

    s_dek = [c for c in izd if c["fm"].get("дочерние_части")]
    bez_dek = [c for c in izd if not c["fm"].get("дочерние_части")]
    komponenty = [c for c in bez_dek if c["fm"].get("подсистема") == "компоненты"]
    nast = [c for c in bez_dek if c["fm"].get("подсистема") != "компоненты"]

    po_podsis = defaultdict(lambda: [0, 0])
    for c in izd:
        k = po_podsis[str(c["fm"].get("подсистема") or "—")]
        k[0] += 1
        k[1] += 1 if c["fm"].get("дочерние_части") else 0

    parts.append("## Сводка\n")
    parts.append(table(
        ["Показатель", "Значение"],
        [["Изделий (реальные данные/изделия)", len(izd)],
         ["С декомпозицией (есть дочерние_части)", len(s_dek)],
         ["Без декомпозиции — настоящие (не компоненты)", len(nast)],
         ["Без декомпозиции — компоненты (штатно)", len(komponenty)],
         ["Сборки (промежуточные узлы)", len(sborki)],
         ["Части", len(chasti)]]))
    parts.append("")
    parts.append("## Декомпозиция по подсистемам\n")
    parts.append(table(["Подсистема", "Изделий", "С декомпозицией"],
                       [[k, v[0], v[1]] for k, v in sorted(po_podsis.items())]))
    parts.append("")

    rows = [f"- `{c['id']}` [{c['fm'].get('подсистема')}] — `{c['rel']}`"
            for c in nast]
    parts.append("## Изделия без декомпозиции (требуют разбора на части)\n")
    parts.append("\n".join(clip(rows, 20, "изделий")) if rows
                 else "Все настоящие изделия разобраны на части.")
    parts.append("")

    # части без массы
    bez_massy = [c for c in chasti
                 if not ((c["fm"].get("основные") or {}).get("масса_kg")
                         not in (None, "", "null"))]
    rows2 = [f"- `{c['id']}` — `{c['rel']}`" for c in bez_massy]
    parts.append("## Части без массы (основные.масса_kg)\n")
    parts.append("\n".join(clip(rows2, 15, "частей")) if rows2
                 else "Масса указана у всех частей.")
    parts.append("")

    # суммы долей массы
    nedo, pere = [], []
    for c in izd + sborki:
        mf = c["fm"].get("материалы_частей") or []
        if not mf:
            continue
        try:
            s = sum(float(x.get("доля_массы") or 0) for x in mf)
        except (TypeError, ValueError):
            continue
        if s < 0.95:
            nedo.append((c["id"], s, len(mf)))
        elif s > 1.05:
            pere.append((c["id"], s, len(mf)))
    nedo.sort(key=lambda x: x[1])
    pere.sort(key=lambda x: -x[1])
    parts.append("## Сумма долей массы материалов (норма ≈ 1.0)\n")
    parts.append(f"Недоучёт массы (< 0.95): **{len(nedo)}**; "
                 f"переучёт (> 1.05): **{len(pere)}** "
                 "(шаблон изделия: «сумма долей частей ≈ 1.0»).\n")
    if nedo:
        parts.append("**Наибольший недоучёт:**\n" + "\n".join(clip(
            [f"- `{i}` — сумма {s:.2f} по {n} записям" for i, s, n in nedo], 15,
            "изделий")))
        parts.append("")
    if pere:
        parts.append("**Наибольший переучёт:**\n" + "\n".join(clip(
            [f"- `{i}` — сумма {s:.2f} по {n} записям" for i, s, n in pere], 15,
            "изделий")))
        parts.append("")

    # оптимальная_структура (F62)
    bez_f62, f62_vsego = [], 0
    nechisl_doli = []
    for c in izd + sborki:
        mf = c["fm"].get("материалы_частей") or []
        if not mf:
            continue
        n_bad = sum(1 for x in mf
                    if not (isinstance(x.get("оптимальная_структура"), dict)
                            and x["оптимальная_структура"].get("вариант_id")))
        f62_vsego += len(mf)
        if n_bad:
            bez_f62.append((c["id"], n_bad, len(mf)))
        # доля_массы должна парситься числом — иначе сумма её молча
        # пропускает и изделие выпадает из проверки «норма ≈ 1.0»
        for x in mf:
            d = x.get("доля_массы")
            if d in (None, "", "null"):
                continue
            try:
                float(d)
            except (TypeError, ValueError):
                nechisl_doli.append((c["id"], d))
    bez_f62.sort(key=lambda x: -x[1])
    n_bad_vsego = sum(x[1] for x in bez_f62)
    parts.append("## Связь «часть → структурный вариант материала» (F62)\n")
    parts.append(f"Записей `материалы_частей` без "
                 f"`оптимальная_структура.вариант_id`: **{n_bad_vsego} из "
                 f"{f62_vsego}** в {len(bez_f62)} изделиях — без неё связь "
                 "«применение → структура материала» (P062, порог 0.90) "
                 "невозможна.\n")
    parts.append("\n".join(clip(
        [f"- `{i}` — {nb} из {n} записей" for i, nb, n in bez_f62], 15,
        "изделий")) if bez_f62 else "Все записи ссылаются на вариант структуры.")
    parts.append("")

    # вариант_id резолвится в варианты материала (раньше не проверялось —
    # переименование варианта гнило молча)
    vary_po_stemu: dict[str, set[str]] = {}
    for c in b.zone("реальные данные/материалы"):
        ids_var = {str(v.get("id")) for v in c["fm"].get("структурные_варианты")
                   or [] if isinstance(v, dict) and v.get("id")}
        if ids_var:
            vary_po_stemu[c["path"].stem] = ids_var
    visyachie_f62 = []
    for c in izd + sborki:
        for x in c["fm"].get("материалы_частей") or []:
            if not isinstance(x, dict):
                continue
            opt = x.get("оптимальная_структура")
            mat = str(x.get("материал") or "")
            vid = str((opt or {}).get("вариант_id") or "")
            if not vid or not mat:
                continue
            stem = sm.ref_to_stem(mat)
            vary = vary_po_stemu.get(sm.resolve_alias(stem))
            if vary is not None and vid not in vary:
                visyachie_f62.append((c["id"], mat, vid))
    parts.append("## вариант_id резолвится в варианты материала (F62, висячие)\n")
    parts.append(
        "`оптимальная_структура.вариант_id` должна указывать на существующий "
        "вариант из `структурные_варианты` карточки материала — иначе ссылка "
        "гниёт молча (при переименовании варианта в карточке материала). "
        "Проверяет `check_cards.py` (ошибка, категория D линт-долга); здесь — "
        "список для контроля. Чинить по `алгоритмы/02_алгоритм_изделия.md` "
        "(материалы_частей → оптимальная_структура).\n")
    parts.append(f"Висячих вариант_id: **{len(visyachie_f62)}**.\n")
    parts.append("\n".join(clip(
        [f"- `{i}`: `{m}` → `{v}`" for i, m, v in visyachie_f62], 15, "ссылок"))
        if visyachie_f62 else "Все вариант_id указывают на существующие варианты.")
    parts.append("")

    # доля_массы — числом (иначе молча выпадает из суммы)
    parts.append("## доля_массы — числом (не молча выпадает из суммы)\n")
    parts.append(
        "Нечисловая `доля_массы` (строка с текстом/единицами) молча "
        "пропускается суммой долей — изделие выпадает из проверки "
        "«норма ≈ 1.0», недоучёт не виден. Значение — число (0.0–1.0), "
        "пояснения — в соседние поля записи (`алгоритмы/02_алгоритм_изделия.md`, "
        "BOM).\n")
    parts.append(f"Нечисловых долей: **{len(nechisl_doli)}**.\n")
    parts.append("\n".join(clip(
        [f"- `{i}`: {d!r}" for i, d in nechisl_doli], 15, "записей"))
        if nechisl_doli else "Все доли массы — числа.")
    parts.append("")

    # наследуемые материалы
    bez_nasl = [c for c in izd
                if c["fm"].get("материалы_частей")
                and not c["fm"].get("наследуемые_материалы")]
    rows5 = [f"- `{c['id']}`" for c in bez_nasl]
    parts.append("## Изделия с материалами частей, но без наследуемых\n")
    parts.append("\n".join(clip(rows5, 15, "изделий")) if rows5
                 else "Агрегаты наследуемых_материалов заполнены везде.")
    parts.append("")

    # технологии частей
    bez_teh = [c for c in izd
               if c["fm"].get("дочерние_части")
               and not c["fm"].get("технологии_частей")]
    rows6 = [f"- `{c['id']}`" for c in bez_teh]
    parts.append("## Изделия с частями, но без технологий обработки\n")
    parts.append("\n".join(clip(rows6, 15, "изделий")) if rows6
                 else "Технологии частей указаны везде.")
    parts.append("")

    # уровни
    ur = Counter()
    for c in chasti + sborki:
        try:
            ur[int(c["fm"].get("уровень_номер"))] += 1
        except (TypeError, ValueError):
            ur["—"] += 1
    parts.append("## Глубина декомпозиции (уровень_номер узлов)\n")
    parts.append(", ".join(f"уровень {k} — {v}" for k, v in sorted(
        ur.items(), key=lambda kv: str(kv[0]))) + ".\n")

    # ── v11.1: неделимость — материалы только у неделимых частей ──
    list_prom = [c for c in chasti + sborki
                 if not c["fm"].get("дочерние_части")
                 and c["fm"].get("уровень_иерархии") == "промежуточный"]
    by_id_izd = {c["id"]: c for c in izd + sborki + chasti}
    bom_na_sborki: list[tuple[str, str]] = []
    for c in izd + sborki + chasti:
        for z in c["fm"].get("материалы_частей") or []:
            if not isinstance(z, dict):
                continue
            t = by_id_izd.get(str(z.get("часть") or ""))
            if t is not None and t["fm"].get("дочерние_части"):
                bom_na_sborki.append((c["id"], str(z.get("часть"))))
    parts.append("## Неделимость (v11.1): материалы — только у неделимых частей\n")
    parts.append(
        "Правило v11.1 (запрос пользователя 2026-12-04): лист дерева — "
        "«неделимый»; записи `материалы_частей` — только о неделимых частях "
        "(на верхнем уровне — полный сплющенный перечень: доля листа под "
        "узлом = доля узла × доля внутри узла), состав промежуточных узлов "
        "(сборок) наследуется от их неделимых потомков "
        "(`наследуемые_материалы`, F29). Ошибки той же категории ловит "
        "check_cards.py (категория D линт-долга); миграция v11.0→v11.1 "
        "выполнена волной 2026-12-04 — оба списка должны оставаться пустыми.\n")
    parts.append(f"Листьев-частей с меткой «промежуточный»: **{len(list_prom)}** "
                 "(лист без дочерних_частей помечается «неделимый»).\n")
    parts.append("\n".join(clip(
        [f"- `{c['id']}` — `{c['rel']}`" for c in list_prom], 15, "частей"))
        if list_prom else "Все листья помечены «неделимый».")
    parts.append("")
    parts.append(f"Записей `материалы_частей` о промежуточных узлах: "
                 f"**{len(bom_na_sborki)}** (запись «узел → один материал» — "
                 "упрощение, противоречащее BOM самого узла).\n")
    parts.append("\n".join(clip(
        [f"- `{i}` → `{ch}` (состав сборки — в её неделимых потомках)"
         for i, ch in bom_na_sborki], 15, "записей"))
        if bom_na_sborki else "Все записи BOM указывают на неделимые части.")
    parts.append("")

    # ── v11.1: отбрасывание_при_интеграции — очередь заполнения ──
    bez_otbras = [c for c in chasti
                  if not c["fm"].get("дочерние_части")
                  and "отбрасывание_при_интеграции" not in c["fm"]]

    def _ves_korpusa(c: dict) -> int:
        n = str(c["id"]).lower()
        return 0 if ("korpus" in n or "case" in n or "package" in n
                     or "enclosure" in n) else 1
    bez_otbras.sort(key=lambda c: (_ves_korpusa(c), str(c["id"])))
    parts.append("## Отбрасывание при интеграции (v11.1) — очередь заполнения\n")
    parts.append(
        "`отбрасывание_при_интеграции` (опц., неделимые части): можно ли "
        "отбросить часть при интеграции изделий в одно изделие — типовой "
        "случай корпус: при монтаже узла в общую несущую раму внешний корпус "
        "избыточен; несущие/защитные части — «нет» с причиной (алгоритм 02, "
        "этап 3a). Сверху — корпуса (korpus/case/package/enclosure в id).\n")
    parts.append(f"Неделимых частей без поля: **{len(bez_otbras)}**.\n")
    parts.append("\n".join(clip(
        [f"- `{c['id']}` — `{c['rel']}`" for c in bez_otbras], 15, "частей"))
        if bez_otbras else "Поле заполнено у всех неделимых частей.")
    parts.append("")

    # ── v11.1: полнота_состава — очередь сверки с внешним источником ──
    bez_polnoty = [c for c in izd
                   if c["fm"].get("дочерние_части")
                   and "полнота_состава" not in c["fm"]]
    bez_polnoty.sort(key=lambda c: str(c["id"]))
    parts.append("## Полнота состава (v11.1) — очередь сверки с источником\n")
    parts.append(
        "`полнота_состава` (опц., верхний уровень): сверка полного перечня "
        "материалов изделия с внешним источником (веб-поиск teardown/BOM) — "
        "упущенный материал = упущенная неделимая часть. Правила — "
        "требования к ии/правила_полноты_состава.md (статус «проверено» — "
        "только после фактической сверки, с источником и датой).\n")
    parts.append(f"Изделий с декомпозицией без поля: **{len(bez_polnoty)}** "
                 "(приоритет — изделия с публичными teardown/спецификациями).\n")
    parts.append("\n".join(clip(
        [f"- `{c['id']}` — `{c['rel']}`" for c in bez_polnoty], 20,
        "изделий"))
        if bez_polnoty else "Сверка зафиксирована у всех изделий с "
        "декомпозицией.")
    parts.append("")

    # реализации
    rea = [c for c in b.tip("изделие") if b.in_rezultaty(c)
           and "реальная реализация" in c["rel"]]
    ii = [c for c in b.cards if b.in_rezultaty(c)
          and "доработанная ии реализация" in c["rel"]]
    parts.append("## Зеркала в реализациях моделей (информативно)\n")
    parts.append(f"- копий изделий в «реальная реализация»: {len(rea)}; "
                 f"карточек в «доработанная ии реализация»: {len(ii)} — "
                 "составы моделей наследуют BOM реальных изделий "
                 "(повторы id — штатный механизм, см. Трекер 0).")

    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 3 — висячие ссылки ═════════════════════════
def build_3(b: Baza) -> str:
    zagolovok = ("Трекер 3 — висячие ссылки: материалы, технологии, группы, "
                 "модели и битые Markdown-ссылки")
    parts = [shapka(3, "ssylki", zagolovok, PRAVILA)]

    # ── материалы ──
    refs = b.collect_material_refs()
    known_mat = b.material_stems()
    visyachie = {st: src for st, src in refs.items() if st not in known_mat}
    rows = [f"- `{stem}` — {len(src)} ссылок (например, `{sorted(src)[0]}`)"
            for stem, src in sorted(visyachie.items(), key=lambda kv: -len(kv[1]))]
    parts.append("## 1. Ссылки на несуществующие материалы\n")
    parts.append("Ссылки вида `material_<имя>` из BOM и технологий, для которых "
                 "нет карточки даже в виде пустого шаблона (ближайший прогон "
                 "`update-lists.yml` создаст шаблоны автоматически — см. Трекер 1).\n")
    parts.append("\n".join(clip(rows, 15, "материалов")) if rows
                 else "Все ссылки на материалы резолвятся.")
    parts.append("")

    # ── технологии ──
    teh_known = b.tech_stems()
    teh_refs = Counter()
    teh_primer = defaultdict(list)
    for zone in ("реальные данные/изделия", "работа и и/изделия"):
        for c in b.zone(zone):
            for tp in c["fm"].get("технологии_частей") or []:
                t = str(tp.get("технология") or "")
                if not t:
                    continue
                st_ = sm.ref_to_stem(t).removeprefix("tekhnologia_")
                if st_ not in teh_known:
                    teh_refs[t] += 1
                    if len(teh_primer[t]) < 2:
                        teh_primer[t].append(c["rel"])
    rows2 = [f"- `{t}` — {n} ссылок (например, `{teh_primer[t][0]}`)"
             for t, n in teh_refs.most_common()]
    parts.append("## 2. Ссылки на несуществующие технологии\n")
    parts.append("`технологии_частей[].технология` из карточек изделий, для "
                 "которых нет карточки в `реальные данные/технологии/` "
                 "(создать карточку по `шаблоны/шаблон_технологии.md`).\n")
    parts.append("\n".join(clip(rows2, 20, "ссылок")) if rows2
                 else "Все ссылки на технологии резолвятся.")
    parts.append("")

    # ── группы ──
    grp_known = b.group_stems()
    grp_refs = Counter()
    grp_primer = defaultdict(list)
    for zone in ("реальные данные/изделия", "реальные данные/материалы",
                 "реальные данные/технологии", "работа и и/изделия"):
        for c in b.zone(zone):
            g = str(c["fm"].get("исследовательская_группа") or "")
            if g in ("", "None", "null", "требует_верификации"):
                continue
            if g not in grp_known:
                grp_refs[g] += 1
                if len(grp_primer[g]) < 2:
                    grp_primer[g].append(c["rel"])
    rows3 = [f"- `{g}` — {n} карточек (например, `{grp_primer[g][0]}`)"
             for g, n in grp_refs.most_common()]
    parts.append("## 3. Ссылки на несуществующие исследовательские группы\n")
    parts.append("Поле `исследовательская_группа` ссылается на группу без "
                 "карточки в `реальные данные/исследовательские_группы/` "
                 "(создать карточку или заменить на `null`).\n")
    parts.append("\n".join(clip(rows3, 20, "значений")) if rows3
                 else "Все ссылки на группы резолвятся.")
    parts.append("")

    # ── модели в произведениях ──
    modeli = b.model_ids()
    mod_bad = Counter()
    for c in b.zone("фантастические данные/произведения"):
        for m in c["fm"].get("модели_в_произведении") or []:
            if str(m) not in modeli:
                mod_bad[str(m)] += 1
    rows4 = [f"- `{m}` — {n} упоминаний" for m, n in mod_bad.most_common()]
    parts.append("## 4. Модели без карточки в «модели_в_произведении»\n")
    parts.append("\n".join(clip(rows4, 15, "моделей")) if rows4
                 else "Все модели произведений имеют карточки.")
    parts.append("")

    # ── битые Markdown-ссылки ──
    RE_MD = re.compile(r"\]\(([^)#\s]+?\.md)\)")
    md_tot = md_bad = 0
    vne_realizacii = Counter()
    for c in b.cards:
        txt = c["path"].read_text(encoding="utf-8", errors="replace")
        for m in RE_MD.finditer(txt):
            if m.group(1).lower().startswith(("http://", "https://", "/")):
                continue                   # абсолютные URL и пути от корня сайта
            md_tot += 1
            tgt = (c["path"].parent / m.group(1)).resolve()
            try:
                tgt.relative_to(b.root)
            except ValueError:
                continue                       # ссылки за пределы базы
            if not tgt.exists():
                md_bad += 1
                if not b.in_rezultaty(c):
                    vne_realizacii[f"{m.group(1)} ← {c['rel']}"] += 1
    parts.append("## 5. Битые Markdown-ссылки на файлы .md\n")
    parts.append(f"Проверено ссылок: **{md_tot}**, битых: **{md_bad}**.\n\n"
                 "Основная причина — копии в `результаты/модели/<модель>/…`: "
                 "карточки перенесены глубже по дереву, а относительные пути "
                 "вида `../../../материалы/…` остались от исходного "
                 "расположения и ведут мимо цели. Чинится перегенерацией "
                 "реализаций с пересчётом глубины путей.\n")
    rows5 = [f"- `{k}`" for k in vne_realizacii]
    n_vne = len(vne_realizacii)
    parts.append(f"**Вне зоны реализаций (настоящие ошибки): {n_vne}.**\n" +
                 ("\n".join(clip(rows5, 20, "ссылок"))
                  if rows5 else "Вне реализаций битых ссылок нет."))

    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 4 — списки ═════════════════════════
# кэш выхода generate_lists.py --check (build_4) на время пересборок тела
_GENCHK_KESH: dict[str, tuple[str, int]] = {}


def build_4(b: Baza, root: pathlib.Path) -> str:
    zagolovok = ("Трекер 4 — сводные списки и конвейер синхронизации: "
                 "generate_lists.py --check, счётчики, даты обновления")
    parts = [shapka(4, "spiski", zagolovok, PRAVILA)]

    # generate_lists.py --check (кэш: sobrat_telo() пересобирает тело при
    # выходе за GITHUB_LIMIT — повторный запуск тяжёлой сверки не нужен)
    kl = str(root)
    if kl not in _GENCHK_KESH:
        try:
            r = subprocess.run(
                [sys.executable, str(root / "scripts" / "generate_lists.py"),
                 "--check", str(root)],
                capture_output=True, text=True, timeout=300, cwd=str(root))
            _GENCHK_KESH[kl] = ((r.stdout or r.stderr).strip(), r.returncode)
        except (OSError, subprocess.SubprocessError) as e:
            _GENCHK_KESH[kl] = (f"generate_lists.py не запустился: {e}", -1)
    vyvod, code = _GENCHK_KESH[kl]
    lines = [ln for ln in vyvod.splitlines() if ln.strip()]
    ok_l = [ln for ln in lines if "АКТУАЛЕН" in ln]
    bad_l = [ln for ln in lines if ("РАСХОЖДЕНИЕ" in ln or "УСТАРЕЛ" in ln
                                    or ln.startswith("!"))]
    diag = [ln for ln in lines if ln.startswith("  ?")]
    parts.append("## 1. Сверка сводных списков (generate_lists.py --check)\n")
    parts.append(f"Выходной код: {code} "
                 f"({'0 — расхождений нет' if code == 0 else 'не 0 — есть расхождения'}). "
                 f"Списков актуально: **{len(ok_l)}**"
                 + (f", с расхождениями: **{len(bad_l)}**" if bad_l else "") + ".\n")
    if bad_l:
        parts.append("\n".join(clip(bad_l, 15, "списков")))
        parts.append("")
    if diag:
        parts.append("**Диагностика скрипта** (ссылки на стандарты без карточек "
                     "и т.п.):\n" + "\n".join(clip(diag, 12, "строк")))
        parts.append("")

    # счётчики шапок списков vs живые числа; подсчёт как у generate_lists.py:
    # по типу карточки И префиксу id (часть_* с типом «изделие» — часть)
    def zhivoye(tip, zones, prefiks=None, zapret=None):
        return sum(1 for c in b.tip(tip, zones=zones)
                   if (prefiks is None or c["id"].startswith(prefiks))
                   and (zapret is None or not c["id"].startswith(zapret)))

    spiski = [
        ("реальные данные/материалы/_список_материалов.md", "материал",
         {"реальные данные/материалы"}, None, None),
        ("реальные данные/изделия/_список_изделий.md", "изделие",
         {"реальные данные/изделия"}, "izdelie_", "часть_"),
        ("реальные данные/технологии/_список_технологий.md", "технология",
         {"реальные данные/технологии"}, None, None),
        ("фантастические данные/произведения/_список_произведений.md",
         "произведение", {"фантастические данные/произведения"}, None, None),
    ]
    rows = []
    for put, tip, zones, prefiks, zapret in spiski:
        p = root / put
        if not p.exists():
            rows.append([put.split("/")[0], put.split("/")[-1], "файла нет", "—", "—"])
            continue
        fm, _ = read_fm(p)
        if fm is None:
            rows.append([put.split("/")[0], put.split("/")[-1],
                         "front matter не читается", "—", "—"])
            continue
        schet = ((fm.get("метаданные") or {}).get("счётчики") or {}).get("всего")
        zhivo = zhivoye(tip, zones, prefiks, zapret)
        rows.append([put.split("/")[0], put.split("/")[-1],
                     schet if schet is not None else "—", zhivo,
                     "OK" if schet == zhivo else "РАСХОЖДЕНИЕ"])
    parts.append("## 2. Счётчики шапок списков vs фактические карточки\n")
    parts.append(table(["Зона", "Список", "В списке", "Фактически", "Статус"], rows))
    parts.append("")

    # даты обновления списков
    daty = []
    for put, *_ in spiski:
        p = root / put
        fm, _ = read_fm(p) if p.exists() else (None, None)
        d = ((fm or {}).get("метаданные") or {}).get("обновлено") or "—"
        daty.append([put.split("/")[-1], d])
    parts.append("## 3. Даты обновления списков (метаданные.обновлено)\n")
    parts.append(table(["Список", "Обновлено"], daty))
    parts.append("")
    parts.append("## 4. Конвейер\n")
    parts.append("- `update-lists.yml` (пуш карточек в main): sync_materials.py "
                 "создаёт пустые шаблоны материалов → generate_lists.py "
                 "перегенерирует 14 списков → коммит `[skip ci]`;\n"
                 "- `lint-backlog.yml`: `результаты/_линт_долг.md` — полный реестр "
                 "линт-долга по категориям (основа Трекера 5);\n"
                 "- `issue-trackers.yml` (этот трекер): после конвейера, "
                 "по расписанию и вручную обновляет тела тринадцати трекеров;\n"
                 "- `close-all-issues.yml`: закрывает все issues, кроме "
                 "помеченных меткой «трекер».")

    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 5 — линт-долг ═════════════════════════
def build_5(b: Baza, root: pathlib.Path) -> str:
    """Тело Трекера 5: категории линт-долга (данные — lint_backlog.collect)."""
    zagolovok = ("Трекер 5 — линт-долг: категории ошибок check_cards.py "
                 "(формат и данные карточек), объёмы и порядок устранения")
    parts = [shapka(5, "lint-dolg", zagolovok, PRAVILA)]

    data = lint_backlog.collect(root)
    parts.append(lint_backlog.svodka_md(data))
    # полные списки файлов по категориям (запрос 2026-12-02: в трекер-issues —
    # полные списки, а не топ-N; полный реестр с маркерами динамики —
    # результаты/_линт_долг.md от lint-backlog.yml)
    parts.append(lint_backlog.kategorii_md(data, top=None))

    parts.append("## Порядок работ (луковый принцип)\n")
    parts.append("- **A → B → C/D**: сначала структура («---», YAML) — без неё "
                 "линтер не видит остальных ошибок файла; затем миграция формата "
                 "v10/v11, затем физика v6 и обязательные поля;\n"
                 "- **P1**: A, G, H — ломают проверку или доверие к данным, "
                 "чинятся первыми;\n"
                 "- копии реализаций (результаты/модели/**): сначала оригиналы "
                 "(реальные данные/изделия/**), затем перегенерация копий;\n"
                 "- моно↔поли (" + str(data["моно_поли"]) + ") — вне этого трекера, "
                 "ведётся в Трекере 1.")
    parts.append("")

    parts.append("## Конвейер\n")
    parts.append("- `check_cards.py` — источник правил и единственный линтер "
                 "(этот трекер и отчёт только категоризуют его вывод);\n"
                 "- `lint-cards.yml` — автоисправление формата (--fix, коммит в "
                 "main) и сигнал «остались ручные ошибки» (job падает);\n"
                 "- `lint-backlog.yml` — полный реестр "
                 "`результаты/_линт_долг.md` (все файлы по категориям, маркер "
                 "счётчиков, динамика, коммит `[skip ci]`);\n"
                 "- `issue-trackers.yml` — это тело (обновляется при пуше карточек, "
                 "ежедневно и вручную).")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 6 — свежесть ═════════════════════════

# enum-соответствия «шаблон/поле → переменная check_cards.py» (§6):
# прямая сверка enum'ов шаблона и линтера — снятие маскировки (если шаблон
# расширен, а скрипт — нет, check_cards молча пропускает/отклоняет значения)
ENUM_SOOTVETSTVIYA = [
    ("шаблоны/шаблон_материала.md", "класс", "KLASSY_MATERIALOV"),
    ("шаблоны/шаблон_материала.md", "вариант", "VARIANTY_STRUKTUR"),
    ("шаблоны/шаблон_материала.md", "сингония", "SINGONII"),
    ("шаблоны/шаблон_технологии.md", "категория", "KATEGORII_TEHNOLOGII"),
    ("шаблоны/шаблон_изделия.md", "категория", "KATEGORII_IZDELI"),
    ("шаблоны/шаблон_модели.md", "тип_модели", "TIPY_MODELEI"),
    ("шаблоны/шаблон_модели.md", "категория", "KATEGORII_MODELEI"),
    ("шаблоны/шаблон_стандарта.md", "категория", "KATEGORII_STANDARTOV"),
    ("шаблоны/шаблон_произведения.md", "категория", "KATEGORII_PROIZVEDENII"),
]


def enum_iz_shablona(root: pathlib.Path, sh: str,
                     pole: str) -> list[str] | None:
    """Enum поля шаблона: <a|b|c> в значении либо «# a | b» в комментарии."""
    try:
        txt = (root / sh).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    for ln in txt.splitlines():
        if not re.match(rf"^\s*{re.escape(pole)}\s*:", ln):
            continue
        ugol = re.search(r"<([^<>]*)>", ln)
        if ugol:
            vals = [v.strip().strip("'\"") for v in ugol.group(1).split("|")]
            return [v for v in vals if v and v != "…"]
        komment = re.search(r"#\s*(.+)$", ln)
        if komment:
            vals = [v.strip().strip("'\"") for v in komment.group(1).split("|")]
            return [v for v in vals if v and not v.startswith("→")]
    return None


def build_6(b: Baza, root: pathlib.Path) -> str:
    """Тело Трекера 6: свежесть по датам файлов — линия следования
    шаблоны → алгоритмы → скрипты → воркфлоу → карточки (R7/R11/R12).

    Линия следования (запрос 2026-12-03): изменение ранней зоны линии
    обязывает пересмотреть поздние. Звенья-синхронизации — §1 «шаблоны ↔
    алгоритмы» и §2 «алгоритмы ↔ скрипты» (обе стороны ссылаются на
    содержание друг друга) — проверяются в ОБОИХ НАПРАВЛЕНИЯХ: старее
    любая сторона — она и не пересматривалась. Звенья-потребления —
    по направлению обязательства: §3 R11 (шаблоны → скрипты),
    §4 R12 (скрипты → воркфлоу), §5 R7 (шаблоны → карточки);
    §6 — enum-синхронизация (снятие маскировки, оба направления).
    """
    zagolovok = ("Трекер 6 — свежесть взаимосвязей по датам файлов: "
                 "шаблоны → алгоритмы → скрипты → воркфлоу → карточки")
    parts = [shapka(6, "svezhost", zagolovok, PRAVILA)]
    daty = dm.daty_failov(root)

    def d(rel: str) -> str:
        return daty.get(rel, "")[:10] or "—"

    def d16(rel: str) -> str:
        # день + время (до минут): звенья-синхронизации §1/§2 сравниваются
        # до секунд — пары расходятся и внутри одного дня
        return daty.get(rel, "")[:16].replace("T", " ") or "—"

    def raznica(novee: str, staree: str) -> str:
        # на сколько нарушитель отстаёт (сравнение дат — до секунд)
        try:
            td = (_dt.datetime.fromisoformat(novee)
                  - _dt.datetime.fromisoformat(staree))
        except ValueError:
            return ""
        return f", старее на {td.days} дн." if td.days >= 1 \
            else ", старее менее суток"

    # ── линия следования (запрос 2026-12-03) ──
    parts.append("## Линия следования (запрос 2026-12-03)\n")
    parts.append("**шаблоны → алгоритмы → скрипты → воркфлоу → карточки.** "
                 "Изменение ранней зоны линии обязывает пересмотреть поздние "
                 "(подтверждение — соизменение: дата файла не старее; даты "
                 "одного коммита равны — соизменение подтверждено). "
                 "Звенья-синхронизации проверяются в обоих направлениях: "
                 "обе стороны ссылаются на содержание друг друга — старее "
                 "любая сторона, она и не пересматривалась. Звенья потребления "
                 "проверяются по направлению обязательства: настройка "
                 "воркфлоу не меняет запускаемые скрипты, а правка данных "
                 "карточки не обязывает шаблон (карточки — данные, меняются "
                 "ежедневно) — обратных обязательств у них нет.\n")
    parts.append(table([
        "звено линии", "направление проверки"], [
            ["§1 шаблоны ↔ алгоритмы", "оба (синхронизация)"],
            ["§2 алгоритмы ↔ скрипты", "оба (синхронизация)"],
            ["§3 шаблоны → скрипты-потребители (R11)", "обязательство"],
            ["§4 скрипты → воркфлоу (R12)", "обязательство"],
            ["§5 шаблоны → карточки зоны (R7)", "обязательство"],
            ["§6 enum-синхронизация шаблоны ↔ check_cards.py",
             "оба (снятие маскировки)"],
        ]))
    parts.append("")

    # ── 6.1 шаблоны ↔ алгоритмы (звено 1, оба направления) ──
    rows = []
    narusheniy = 0
    for sh, alg in sorted(dm.SHABLON_ALGORITM.items()):
        pa = f"алгоритмы/{alg}"
        dsh, dal = daty.get(sh, ""), daty.get(pa, "")
        if not dsh or not dal:
            status = "нет git-даты (не запушен)"
        elif dal < dsh:
            narusheniy += 1
            status = ("**алгоритм не пересматривался** после изменения "
                      "шаблона" + raznica(dsh, dal))
        elif dsh < dal:
            narusheniy += 1
            status = ("**шаблон не пересматривался** после изменения "
                      "алгоритма" + raznica(dal, dsh))
        else:
            status = "соизменены (равные даты)"
        rows.append([f"`{sh.split('/')[-1]}`", d16(sh), f"`{alg}`", d16(pa),
                     status])
    parts.append("## 1. Шаблоны ↔ алгоритмы (линия следования, звено 1 — "
                 "оба направления)\n")
    parts.append("Пары «шаблон типа ↔ алгоритм типа» (SHABLON_ALGORITM в "
                 "dependency_map.py: TEMPLATY_ALGORITMY + списковые шаблоны "
                 "и реестр ↔ `11_алгоритм_списков.md`): алгоритм описывает "
                 "заполнение шаблона, шаблон определяет структуру, которую "
                 "заполняют по алгоритму. Звено синхронизации — изменение "
                 "ЛЮБОЙ стороны обязывает пересмотреть вторую (подтверждение "
                 "— соизменение; пересмотр без правок подтверждается "
                 "соизменением-коммитом с комментарием о пересмотре). "
                 "Сравнение — до секунд, поэтому даты показаны до минут.\n")
    parts.append(table(["шаблон", "изменён", "алгоритм", "изменён",
                        "статус звена"], rows))
    parts.append("\nНарушений звена: "
                 + ("**нет** — все пары синхронизированы"
                    if narusheniy == 0
                    else f"**{narusheniy}** из {len(rows)} — пересмотреть "
                         f"отстающую сторону каждой пары (соизменить или "
                         f"подтвердить пересмотр коммитом)"))
    parts.append("")

    # ── 6.2 алгоритмы ↔ скрипты (звено 2, оба направления) ──
    rows = []
    narusheniy = 0
    for alg, skripty in sorted(dm.ALGORITM_SKRIPTY.items()):
        pa = f"алгоритмы/{alg}"
        for skr in sorted(skripty):
            dal, dsk = daty.get(pa, ""), daty.get(skr, "")
            if not dal or not dsk:
                status = "нет git-даты (не запушен)"
            elif dsk < dal:
                narusheniy += 1
                status = ("**скрипт не пересматривался** после изменения "
                          "алгоритма" + raznica(dal, dsk))
            elif dal < dsk:
                narusheniy += 1
                status = ("**алгоритм не пересматривался** после изменения "
                          "скрипта" + raznica(dsk, dal))
            else:
                status = "соизменены (равные даты)"
            rows.append([f"`{alg}`", d16(pa), f"`{skr.split('/')[-1]}`",
                         d16(skr), status])
    parts.append("## 2. Алгоритмы ↔ скрипты (линия следования, звено 2 — "
                 "оба направления)\n")
    parts.append("Пары «алгоритм ↔ скрипт-реализатор» (ALGORITM_SKRIPTY в "
                 "dependency_map.py): скрипт реализует процесс алгоритма, "
                 "алгоритм документирует процесс скрипта — реализация не "
                 "убегает от документации, документация не расходится с "
                 "реализацией. Изменение ЛЮБОЙ стороны обязывает пересмотреть "
                 "вторую. Начальная карта — пары с однозначной реализацией: "
                 "списки → `generate_lists.py`, взаимосвязи → "
                 "`dependency_map.py`; 00 — универсальный конвейер (не один "
                 "файл), 01–10 реализуются конвейером в целом — пары "
                 "добавляются в карту по мере фиксации реализаций.\n")
    parts.append(table(["алгоритм", "изменён", "скрипт", "изменён",
                        "статус звена"], rows))
    parts.append("\nНарушений звена: "
                 + ("**нет** — все пары синхронизированы"
                    if narusheniy == 0
                    else f"**{narusheniy}** из {len(rows)} — пересмотреть "
                         f"отстающую сторону каждой пары (соизменить или "
                         f"подтвердить пересмотр коммитом)"))
    parts.append("")

    # ── 6.3 шаблоны → скрипты-потребители (R11, сквозное звено линии) ──
    rows = []
    for sh in sorted(dm.SHABLON_SKRIPTY):
        potreb = dm.SHABLON_SKRIPTY[sh]
        starye = [skr for skr in potreb
                  if daty.get(sh, "") and daty.get(skr, "")
                  and daty[skr] < daty[sh]]
        rows.append([f"`{sh}`", d(sh), str(len(potreb)), str(len(starye)),
                     ", ".join(f"`{s.split('/')[-1]}`" for s in starye) or "—"])
    parts.append("## 3. Шаблоны → скрипты-потребители (правило R11 — "
                 "сквозное звено линии)\n")
    parts.append("Дата файла = дата последнего коммита, изменившего путь. "
                 "Скрипт-потребитель старее шаблона = не пересматривался после "
                 "его изменения — создаётся задача «шаблон изменён — "
                 "пересмотреть скрипты-потребители» (file-dependencies.yml). "
                 "Сквозное звено: структура шаблона зашита в скрипты напрямую, "
                 "минуя алгоритмы, — поэтому проверяется помимо звена 1. "
                 "Карта «что именно зашито в скрипт» — SKRIPTY_SHABLONOV в "
                 "dependency_map.py.\n")
    parts.append(table(["шаблон", "изменён", "потребителей",
                       "старее шаблона", "какие"], rows))
    parts.append("")

    # ── 6.4 скрипты → воркфлоу (R12, звено линии; направление обязательства) ──
    wf_na_skripty: dict[str, set[str]] = {}
    for skr, gde in dm.wf_skripty(root).items():
        for wf in gde:
            wf_na_skripty.setdefault(wf, set()).add(skr)
    rows = []
    for wf in sorted(wf_na_skripty):
        skripty = sorted(wf_na_skripty[wf])
        noveye = [s for s in skripty
                  if daty.get(wf, "") and daty.get(s, "")
                  and daty[s] > daty[wf]]
        rows.append([f"`{wf}`", d(wf), str(len(skripty)), str(len(noveye)),
                     ", ".join(f"`{s.split('/')[-1]}`" for s in noveye) or "—"])
    parts.append("## 4. Скрипты → воркфлоу (правило R12: воркфлоу не старее "
                 "запускаемых скриптов)\n")
    parts.append("Воркфлоу старее запускаемого скрипта = запуск не пересмотрен "
                 "после изменения скрипта — создаётся задача «скрипты новее "
                 "воркфлоу». Направление обязательства: настройка воркфлоу "
                 "не меняет запускаемые скрипты, обратного обязательства нет. "
                 "Упоминания скриптов в комментариях воркфлоу запусками "
                 "не считаются.\n")
    parts.append(table(["воркфлоу", "изменён", "запускает скриптов",
                       "новее воркфлоу", "какие"], rows))
    parts.append("")

    # ── 6.5 шаблоны → карточки зоны (R7, финальное звено линии) ──
    rows = []
    spisok_ust: list[tuple[str, str]] = []
    for sh, zony in sorted(dm.TEMPLATY_ZONY.items()):
        kart = sorted({r for z in zony for r in dm.kartochki_zony(root, z)})
        d_sh = daty.get(sh, "")
        stalevshie = sorted(r for r in kart
                           if d_sh and daty.get(r, "") and daty[r] < d_sh)
        podtverzhdeno = len(kart) - len(stalevshie) \
            - sum(1 for r in kart if not daty.get(r, ""))
        spisok_ust.extend((sh, r) for r in stalevshie)
        rows.append([f"`{sh.split('/')[-1]}`", d(sh), str(len(kart)),
                     str(podtverzhdeno), str(len(stalevshie))])
    parts.append("## 5. Шаблоны → карточки зоны (правило R7 — финальное звено "
                 "линии: шаблоны → … → карточки)\n")
    parts.append("Карточка старее шаблона = не пересматривалась после его "
                 "изменения — соответствие новой структуре не подтверждено "
                 "(check_cards.py ловит только то, что знает сам скрипт; "
                 "протокол дат закрывает эту маскировку — инцидент #3224: "
                 "задача создана с «0 ошибок» и закрыта через 2 минуты при "
                 "216 непересмотренных карточках). Задачи R7 не закрываются, "
                 "пока есть непересмотренные карточки. Свежесть карточек к "
                 "алгоритмам зоны отдельно не проверяется: алгоритм "
                 "синхронизирован с шаблоном (§1), а карточка — с шаблоном "
                 "здесь; двойной учёт одних карточек по двум якорям дробил бы "
                 "приоритизацию. Карточки без git-даты (не запушены) в "
                 "подсчёте не участвуют.\n")
    parts.append(table(["шаблон", "изменён", "карточек", "подтверждено",
                       "не пересматривалось"], rows))
    if spisok_ust:
        spisok_ust.sort(key=lambda x: daty.get(x[1], ""))
        stroki = [f"- `{r}` ({d(r)}) — шаблон `{sh.split('/')[-1]}` ({d(sh)})"
                  for sh, r in spisok_ust]
        parts.append("\nСамые старые непересмотренные карточки "
                     f"(всего {len(spisok_ust)}):\n")
        parts.append("\n".join(clip(stroki, TOP, "карточек")))
    parts.append("")

    # ── 6.6 enum-синхронизация шаблоны ↔ check_cards.py (маскировка) ──
    rows = []
    rassinhronov = 0
    for sh, pole, perem in ENUM_SOOTVETSTVIYA:
        t = enum_iz_shablona(root, sh, pole)
        s = set(getattr(cc, perem, []))
        if t is None:
            rassinhronov += 1
            rows.append([f"`{sh.split('/')[-1]}` · {pole}", "—",
                         str(len(s)), "поле не найдено в шаблоне"])
            continue
        ts = set(t)
        if ts == s:
            status = "синхронизировано"
        else:
            rassinhronov += 1
            status = (f"РАССИНХРОН: только в шаблоне — "
                      f"{', '.join(sorted(ts - s)) or '—'}; только в скрипте — "
                      f"{', '.join(sorted(s - ts)) or '—'}")
        rows.append([f"`{sh.split('/')[-1]}` · {pole}", str(len(ts)),
                     str(len(s)), status])
    parts.append("## 6. Enum-синхронизация: шаблоны ↔ check_cards.py "
                 "(снятие маскировки)\n")
    parts.append("Прямая сверка enum'ов (множествами, порядок не важен): если "
                 "шаблон расширен, а линтер — нет, валидные значения "
                 "отклоняются или старые принимаются молча — ни одна задача "
                 "R7 этого не видит. Инцидент-пример: заглушки sync_materials.py "
                 "создавались со старым enum классов после расширения 8→14.\n")
    parts.append(table(["шаблон · поле", "значений в шаблоне",
                       "значений в скрипте", "статус"], rows))
    parts.append("\nРассинхронов: "
                 + ("**нет** — enum'ы шаблонов и линтера совпадают"
                    if rassinhronov == 0
                    else f"**{rassinhronov}** — расширить check_cards.py "
                         f"(или шаблон) и подтвердить по правилу R11"))
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 7 — соответствие шаблонам ═════════════════════════
# Зона → шаблон для сверки (синхронизировано с check_cards.ZONY_PLANO; зоны
# изделий с 2026-12-04 плоские — их карточки идут в общем же плоском обходе;
# части/сборки/компоненты — плоский формат v9, отдельного шаблона нет).
# SHABLONY_SOOTVETSTVIYA (зона → шаблон) — konstanty.py (KARTA_ZON)
RE_OBYAZATELNO_USLOVNO = re.compile(
    r"обязательно[^\n]{0,40}?(?:при|если)", re.IGNORECASE)


def razbor_shablona(put: pathlib.Path) -> dict:
    """Шаблон → ключи front matter, обязательность, разделы тела, версия схемы.

    Обязательные поля помечены в шаблоне комментарием «# →»; условные —
    «# → … обязательно при/если …» (обязательность зависит от данных карточки).
    """
    lines = put.read_text(encoding="utf-8").splitlines()
    try:
        close = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {"ключи": set(), "обязательные": set(), "условные": set(),
                "разделы": [], "версия_схемы": None}
    fm_lines = lines[1:close]
    klavishi, objazatelnye, uslovnye = set(), set(), set()
    for ln in fm_lines:
        m = re.match(r"^([^\s#][^:]*):", ln)
        if not m:
            continue
        k = m.group(1).strip()
        klavishi.add(k)
        if "# →" in ln:
            if RE_OBYAZATELNO_USLOVNO.search(ln):
                uslovnye.add(k)
            else:
                objazatelnye.add(k)
    try:
        fm = yaml.safe_load("\n".join(fm_lines)) or {}
    except yaml.YAMLError:
        fm = {}
    meta = fm.get("метаданные")
    versiya = meta.get("версия_схемы") if isinstance(meta, dict) else None
    razdely = []
    for ln in lines[close + 1:]:
        m = re.match(r"^##\s+(.+?)\s*$", ln)
        if m:
            n = m.group(1)
            razdely.append("Чек-лист" if n.lower().startswith("чек-лист") else n)
    return {"ключи": klavishi, "обязательные": objazatelnye, "условные": uslovnye,
            "разделы": razdely, "версия_схемы": versiya}


def _razdely_tela(text: str) -> list[str]:
    """Заголовки «## …» Markdown-тела карточки («Чек-лист …» → «Чек-лист»)."""
    lines = text.splitlines()
    try:
        close = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except (StopIteration, IndexError):
        return []
    out = []
    for ln in lines[close + 1:]:
        m = re.match(r"^##\s+(.+?)\s*$", ln)
        if m:
            n = m.group(1)
            out.append("Чек-лист" if n.lower().startswith("чек-лист") else n)
    return out


def _ssylki_bom(b: Baza) -> dict[str, set[str]]:
    """Стем материала → множество вариант_id из оптимальная_структура BOM.

    Основа условия P062: применения_структур обязательна, когда материал
    используется в изделиях с ≥2 разными оптимальными вариантами.
    """
    karta: dict[str, set[str]] = defaultdict(set)

    def obhod(node):
        if isinstance(node, dict):
            opt = node.get("оптимальная_структура")
            mat = node.get("материал")
            if isinstance(opt, dict) and mat and opt.get("вариант_id"):
                stem = sm.resolve_alias(sm.ref_to_stem(mat))
                karta[stem].add(str(opt["вариант_id"]))
            for v in node.values():
                obhod(v)
        elif isinstance(node, list):
            for it in node:
                obhod(it)

    for c in b.cards:
        if c["тип"] in TIPY_UZLOV:
            obhod(c["fm"])
    return karta


def build_7(b: Baza, root: pathlib.Path) -> str:
    """Тело Трекера 7: соответствие карточек шаблонам v10/v11."""
    zagolovok = ("Трекер 7 — соответствие карточек шаблонам: ключи front matter, "
                 "поля вне схемы, разделы тела, версия схемы")
    parts = [shapka(7, "shablony", zagolovok, PRAVILA)]

    shablony = {}
    for zona, imja in SHABLONY_SOOTVETSTVIYA.items():
        put = root / "шаблоны" / imja
        if put.exists():
            shablony[zona] = razbor_shablona(put)
    bom_ssilki = _ssylki_bom(b)

    # ── проход по карточкам ──
    # zona → статистика
    st = defaultdict(lambda: {"карт": 0, "вне_сверки": 0, "нет_обяз": 0, "нет_усл": 0,
                              "вне_шаблона": 0, "нет_версии": 0, "верс_дрейф": 0,
                              "покрытие": [], "нет_разделов": Counter(),
                              "поля_вне": Counter(), "детали": [],
                              "sp_ob": [], "sp_ucl": [], "sp_lish": [], "sp_razd": []})
    for c in b.cards:
        zona = c["zone"]
        if zona not in shablony:
            continue
        sh = shablony[zona]
        # вложенные части/сборки изделий — плоский формат v9, без шаблона
        if zona == "реальные данные/изделия" and c["тип"] in ("часть", "сборка"):
            st[zona]["вне_сверки"] += 1
            continue
        s = st[zona]
        s["карт"] += 1
        try:
            text = c["path"].read_text(encoding="utf-8")
        except OSError:
            continue
        fm = c["fm"]
        karty_kl = set(map(str, fm.keys()))

        # обёртки §12.7 (работа и и/) = поля обёртки + полная карточка предка:
        # ожидаемые ключи — объединение с шаблоном типа предка
        sh_tip_predka = None
        if zona.startswith("работа и и/"):
            tip_predka = str(fm.get("тип") or "")
            # часть/сборка обёртки живут по шаблону изделия (плоский v9-формат
            # уровней 2–4 — те же ключи, отдельного шаблона части нет)
            imja_tipa = {"материал": "шаблон_материала.md",
                         "изделие": "шаблон_изделия.md",
                         "технология": "шаблон_технологии.md",
                         "часть": "шаблон_изделия.md",
                         "сборка": "шаблон_изделия.md"}.get(tip_predka)
            if imja_tipa:
                put_tipa = root / "шаблоны" / imja_tipa
                if put_tipa.exists():
                    sh_tip_predka = razbor_shablona(put_tipa)
        ozhidaemye = set(sh["ключи"])
        if sh_tip_predka:
            ozhidaemye |= sh_tip_predka["ключи"]

        net_ob = sh["обязательные"] - karty_kl
        # условные: обязательность по данным карточки
        net_ucl: set[str] = set()
        if zona == "реальные данные/материалы":
            sv = fm.get("структурные_варианты") or []
            sush = [v for v in sv if isinstance(v, dict) and str(v.get("существует")) == "да"]
            if "сравнение_структур" in sh["условные"] and "сравнение_структур" not in karty_kl \
                    and len(sush) >= 2:
                net_ucl.add("сравнение_структур")
            if "применения_структур" in sh["условные"] and "применения_структур" not in karty_kl:
                stem = sm.resolve_alias(sm.ref_to_stem(fm.get("id") or c["path"].stem))
                if len(bom_ssilki.get(stem, set())) >= 2:
                    net_ucl.add("применения_структур")

        lish = karty_kl - ozhidaemye
        razdely = _razdely_tela(text)

        # условные разделы тела (аннотации шаблона «Только для …»):
        # обязательность зависит от данных карточки — как для полей front matter
        uslovnye_razd: set[str] = set()
        if zona == "реальные данные/изделия":
            meta_v = fm.get("метаданные")
            vers_tela = str(meta_v.get("версия")) if isinstance(meta_v, dict) else ""
            verh = str(fm.get("уровень_иерархии")) == "верхний"
            if "Сравнение с реальным аналогом" in sh["разделы"] \
                    and "ии-улучшенная" not in vers_tela:
                uslovnye_razd.add("Сравнение с реальным аналогом")
            if "Варианты реализации" in sh["разделы"] and not verh:
                uslovnye_razd.add("Варианты реализации")
            if "Декомпозиция" in sh["разделы"] and not (fm.get("дочерние_части") or []):
                uslovnye_razd.add("Декомпозиция")
            if "Используемые технологии" in sh["разделы"] \
                    and not (fm.get("технологии_частей") or []):
                uslovnye_razd.add("Используемые технологии")
            if "Используемые материалы" in sh["разделы"] \
                    and not ((fm.get("материалы_частей") or [])
                             + (fm.get("наследуемые_материалы") or [])):
                uslovnye_razd.add("Используемые материалы")

        net_razd = [r for r in sh["разделы"]
                    if r not in razdely and r not in uslovnye_razd]
        primenimo = len(sh["разделы"]) - len(uslovnye_razd)
        s["покрытие"].append((primenimo - len(net_razd)) / max(1, primenimo))
        for r in net_razd:
            s["нет_разделов"][r] += 1
        if net_razd:
            s["sp_razd"].append((c["rel"], net_razd))
        for k in sorted(lish):   # sorted: детерминизм вывода (hash-порядок
            s["поля_вне"][k] += 1   # множества менялся от запуска к запуску)
        if lish:
            s["sp_lish"].append((c["rel"], sorted(lish)))

        meta = fm.get("метаданные")
        vers = meta.get("версия_схемы") if isinstance(meta, dict) else None
        vers_probl = None
        if vers in (None, "", "None"):
            vers_probl = "нет"
            s["нет_версии"] += 1
        elif sh["версия_схемы"] not in (None, "", "None") \
                and str(vers) != str(sh["версия_схемы"]):
            vers_probl = str(vers)
            s["верс_дрейф"] += 1

        # базовые (всегда) и факультативные (только v9-наследие) поля
        sledy = []
        if net_ob:
            sledy.append("нет обязательных: " + ", ".join(sorted(net_ob)))
            s["нет_обяз"] += 1
            s["sp_ob"].append((c["rel"], sorted(net_ob)))
        if net_ucl:
            sledy.append("нет условных (условие выполнено): " + ", ".join(sorted(net_ucl)))
            s["нет_усл"] += 1
            s["sp_ucl"].append((c["rel"], sorted(net_ucl)))
        if lish:
            s["вне_шаблона"] += 1
        if vers_probl:
            sledy.append(f"версия_схемы: {vers_probl}")
        if sledy:
            s["детали"].append((c["rel"], "; ".join(sledy)))

    # ── сводка ──
    parts.append("## Сводка\n")
    rows = []
    for zona in sorted(st):
        s = st[zona]
        if s["карт"] == 0 and s["вне_сверки"] == 0:
            continue
        pokr = (sum(s["покрытие"]) / len(s["покрытие"])) if s["покрытие"] else 0.0
        rows.append([
            zona.replace("реальные данные/", "рд/").replace("фантастические данные/", "фд/")
                .replace("результаты/", "рез/").replace("работа и и/", "ии/"),
            s["карт"] + s["вне_сверки"],
            s["карт"] or "—",
            s["нет_обяз"] or "—",
            s["нет_усл"] or "—",
            s["вне_шаблона"] or "—",
            f"{pokr:.0%}",
            (s["нет_версии"] + s["верс_дрейф"]) or "—",
        ])
    parts.append(table(
        ["Зона", "Карточек", "Сверено", "Нет обяз. полей", "Нет усл. полей",
         "Поля вне шаблона", "Покрытие разделами", "Версия схемы"], rows))
    parts.append("")
    chasti = st.get("реальные данные/изделия", {}).get("вне_сверки", 0)
    if chasti:
        parts.append(f"Вне сверки: **{chasti}** вложенных карточек частей/сборок "
                     "(плоский формат v9 — отдельного шаблона части нет, сверка "
                     "ключей неприменима).\n")

    # ── 1. обязательные поля ──
    parts.append("## 1. Обязательные поля шаблона (отсутствуют)\n")
    vsgo_ob = sum(s["нет_обяз"] for s in st.values())
    det = [f"- `{rel}` — нет обязательных: {', '.join(p)}"
           for zona in sorted(st) for rel, p in st[zona]["sp_ob"]]
    parts.append(f"Карточек без обязательных полей: **{vsgo_ob}**.\n")
    if det:
        parts.append("\n".join(clip(det, TOP, "карточек")))
    else:
        parts.append("Все свёрнутые карточки содержат обязательные поля шаблона.")
    parts.append("")

    # ── 2. условные поля ──
    parts.append("## 2. Условные поля (обязательность зависит от данных)\n")
    vsgo_ucl = sum(s["нет_усл"] for s in st.values())
    det = [f"- `{rel}` — нет условных (условие выполнено): {', '.join(p)}"
           for zona in sorted(st) for rel, p in st[zona]["sp_ucl"]]
    parts.append(f"Карточек с выполненным условием, но без поля: **{vsgo_ucl}**. "
                 "Условия: `сравнение_структур` — ≥2 промышленно доступных варианта "
                 "(существует: да); `применения_структур` — ≥2 разных оптимальных "
                 "варианта материала в BOM изделий (P062).\n")
    if det:
        parts.append("\n".join(clip(det, TOP, "карточек")))
    else:
        parts.append("Условные поля на месте у всех свёрнутых карточек.")
    parts.append("")

    # ── 3. поля вне шаблона ──
    parts.append("## 3. Поля вне шаблона (дрейф схемы, наследие v9)\n")
    det = []
    for zona in sorted(st):
        s = st[zona]
        if s["поля_вне"]:
            spisok = ", ".join(f"`{k}` ({n})" for k, n in s["поля_вне"].most_common(12))
            det.append(f"- **{zona}** ({s['вне_шаблона']} карточек): {spisok}")
    parts.append("Шаблон декларирует «опциональные поля не указываются вовсе» — "
                 "поля, которых нет в шаблоне зоны, это дрейф схемы (преимущественно "
                 "v9-наследие до миграции на v10.1/v11). Для обёрток §12.7 "
                 "(работа и и/) ожидаемое множество — объединение шаблона обёртки и "
                 "шаблона типа предка.\n")
    if det:
        parts.extend(det)
    else:
        parts.append("Лишних полей нет.")
    # полный список файлов с лишними полями (запрос 2026-12-02: списки —
    # в теле трекера, не только агрегаты по зонам; в файл проблемы/ — тоже)
    det_f = [f"- `{rel}` — лишние поля: {', '.join(p)}"
             for zona in sorted(st) for rel, p in st[zona]["sp_lish"]]
    if det_f:
        parts.append("")
        parts.append("\n".join(clip(det_f, TOP, "карточек")))
    parts.append("")

    # ── 4. разделы тела ──
    parts.append("## 4. Разделы тела карточки (покрытие шаблоном)\n")
    det = []
    for zona in sorted(st):
        s = st[zona]
        if not s["покрытие"]:
            continue
        pokr = sum(s["покрытие"]) / len(s["покрытие"])
        chast = ""
        if s["нет_разделов"]:
            chast = "; чаще всего нет: " + ", ".join(
                f"«{r}» ({n})" for r, n in s["нет_разделов"].most_common(6))
        det.append(f"- **{zona}**: покрытие {pokr:.0%}{chast}")
    parts.extend(det)
    parts.append("")
    # полный список карточек с непокрытыми разделами (запрос 2026-12-02)
    det_f = [f"- `{rel}` — нет разделов: {', '.join(razd)}"
             for zona in sorted(st) for rel, razd in st[zona]["sp_razd"]]
    if det_f:
        parts.append("\n".join(clip(det_f, TOP, "карточек")))
        parts.append("")
    parts.append("Разделы — каркас повествования по шаблону; фактические данные "
                 "всё равно лежат в front matter (F26), поэтому отсутствие раздела "
                 "не ошибка данных, а долг текстовой части карточки.")
    parts.append("")

    # ── 5. версия схемы ──
    parts.append("## 5. Версия схемы (метаданные.версия_схемы)\n")
    vsgo_v = sum(s["нет_версии"] + s["верс_дрейф"] for s in st.values())
    det = []
    for zona in sorted(st):
        for rel, sl in st[zona]["детали"]:
            if "версия_схемы" in sl:
                det.append(f"- `{rel}` — {sl}")
    versii = {z: sh["версия_схемы"] for z, sh in shablony.items()}
    parts.append("Ожидается: " + "; ".join(
        f"{z.replace('реальные данные/', 'рд/').replace('результаты/', 'рез/')} — "
        f"{v}" for z, v in versii.items() if v is not None) + ".\n")
    parts.append(f"Карточек с расхождением версии: **{vsgo_v}**.\n")
    if det:
        parts.append("\n".join(clip(det, TOP, "карточек")))
    else:
        parts.append("Версии схем соответствуют шаблонам.")
    parts.append("")

    # ── конвейер ──
    parts.append("## Конвейер\n")
    parts.append("- `шаблоны/` — единственный источник структуры карточек "
                 "(validate_templates.py проверяет сами шаблоны);\n"
                 "- этот трекер сверяет **карточки** с шаблоном своей зоны: ключи "
                 "front matter, условная обязательность, разделы тела, версия "
                 "схемы;\n"
                 "- `check_cards.py` (Трекер 5) — формат и семантика значений; "
                 "структурное соответствие шаблону — здесь;\n"
                 "- миграция v9 → v10.1: поля-наследие (`основные`, "
                 "`кристаллическая_структура`, `оптимальная_структура`, …) "
                 "переносятся в `структурные_варианты` по "
                 "`алгоритмы/01_алгоритм_материала.md` (Этап 2);\n"
                 "- копии реализаций (результаты/модели/**) приводятся к шаблону "
                 "перегенерацией, оригиналы — редактированием;\n"
                 "- `issue-trackers.yml` — обновляет это тело (пуш карточек в "
                 "main, ежедневно 23:00 по Омску — UTC+6, ручной запуск).")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ реестр и CLI ═════════════════════════
TRACKERY = {
    0: {"slug": "konflikty",
        "title": "Трекер 0 — Конфликты между файлами базы знаний",
        "build": lambda b, r: build_0(b)},
    1: {"slug": "materialy",
        "title": "Трекер 1 — Материалы: поиск и заполнение карточек",
        "build": lambda b, r: build_1(b)},
    2: {"slug": "izdeliya",
        "title": "Трекер 2 — Полный состав изделий: декомпозиция и материалы",
        "build": lambda b, r: build_2(b)},
    3: {"slug": "ssylki",
        "title": "Трекер 3 — Висячие ссылки: технологии, группы, файлы",
        "build": lambda b, r: build_3(b)},
    4: {"slug": "spiski",
        "title": "Трекер 4 — Сводные списки и конвейер синхронизации",
        "build": build_4},
    5: {"slug": "lint-dolg",
        "title": "Трекер 5 — Линт-долг: формат и данные карточек",
        "build": build_5},
    6: {"slug": "svezhost",
        "title": "Трекер 6 — Свежесть: шаблоны → алгоритмы → скрипты → воркфлоу → карточки",
        "build": build_6},
    7: {"slug": "shablony",
        "title": "Трекер 7 — Соответствие карточек шаблонам",
        "build": build_7},
    8: {"slug": "mono-poli",
        "title": "Трекер 8 — Моно↔поли: инварианты и направления свойств",
        "build": lambda b, r: build_8(b)},
    9: {"slug": "ii-uluchsheniya",
        "title": "Трекер 9 — ИИ-улучшения изделий: подбор альтернатив",
        "build": lambda b, r: build_9(b)},
    10: {"slug": "realizacii",
         "title": "Трекер 10 — Реализации моделей: проценты выполнения",
         "build": lambda b, r: build_10(b)},
    11: {"slug": "trebovaniya-realizacii",
         "title": "Трекер 11 — Требования к реализациям моделей: соответствие Т01–Т12",
         "build": lambda b, r: build_11(b)},
    12: {"slug": "polnyi-cikl",
         "title": "Трекер 12 — Полный цикл базы: стадии С1–С8",
         "build": lambda b, r: build_12(b)},
}


# ═════════════════════════ ТРЕКЕР 8 — моно↔поли согласованность ═════════════════════════
# Правила согласования пар моно↔поли (веб-поиск 2026-12-03): физика границ
# зёрен (ГЗ) задаёт, какие параметры пары инвариантны, а какие — направлены.
#   Инварианты (химия и термодинамика фазы не зависят от зеренной структуры):
#     Tпл (±5 K — примеси/Гиббс-Томсон), теплоёмкость (±2 %), твёрдость
#     Мооса (±0.5), Пуассон (±5 %), плотность (±0.5 % беспористые; поли-
#     спечённая ниже на пористость — поле `пористость_pct`), 8 сред
#     химической_стойкости (зеркально: химия инвариантна).
#   Моно ≥ поли: теплопроводность (рассеяние фононов/электронов на ГЗ:
#     Si 148/133, 4H-SiC 490/120, AlN 290/170, PbTe ×5 — Bagieva 2012),
#     высокотемпературное_окисление (ГЗ-диффузия кислорода, максимум +1),
#     электропроводность полупроводников (ГЗ-барьеры: поли-Si на порядки),
#     ползучесть/длительная прочность при T ≥ 0.5·Tпл (моно-лопатки ГТД),
#     цена (моно дороже).
#   Поли ≥ моно: предел текучести при 20 °C пластичных металлов
#     (Холл–Петч: σ_поли = σ_моно + k·d^−1/2; Cu: CRSS 0.5 МПа → моно —
#     единицы МПа против ~70 МПа отожжённого поли), вязкость ВЦТ-металлов
#     (W: поли жёстче при T < T рекристаллизации).
#   Класс-зависимые: прочность хрупких (Si, керамика, A3B5) — моно ≥ поли
#     (ГЗ = слабые пути: поли-Si слабее моно — Borrero-López 2015); модуль
#     Юнга/КТР моно анизотропны (Si 130…188 по осям), поли — изотропное
#     среднее внутри диапазона (Cu 66…191 → поли 117).
#   Допустимое расхождение: радиация ±1 (ГЗ-стоки дефектов против
#     ГЗ-охрупчивания — оба эффекта реальны); теплопроводность — допуск
#     ±10 % на неопределённость источников (8YSZ 1.8/2.0 — перекрытие
#     источников, не ошибка).

MP_ZERKALO = ("вода_и_влажность", "кислоты", "щёлочи", "солевой_туман",
              "растворители_и_топливо", "биоповреждения", "уф_излучение")
MP_INVARIANT = (("термические", "температура_плавления_C", 0.0, 5.0),
                ("термические", "теплоёмкость_Дж_кг_К", 0.02, 0.0),
                ("механические", "твердость_мооса", 0.0, 0.5),
                ("механические", "коэффициент_пуассона", 0.05, 0.0),
                ("механические", "коэффициент_демпфирования", 0.25, 0.0))
MP_MONO_GE = (("термические", "теплопроводность_вт_м_к", 0.10),
              ("химическая_стойкость", "высокотемпературное_окисление", 0.0),
              ("экономика", "цена_usd_kg", 0.0))


def mp_chislo(v: dict, blok: str, pole: str):
    """Число из блока варианта (строки-причины/null/булевы → None)."""
    d = v.get(blok)
    if not isinstance(d, dict):
        return None
    x = d.get(pole)
    if isinstance(x, bool) or not isinstance(x, (int, float)):
        return None
    return float(x)


def mp_para(fm: dict):
    """Реальная пара моно↔поли (оба `существует: да`) → (моно, поли) / None."""
    sv = [v for v in (fm.get("структурные_варианты") or []) if isinstance(v, dict)]
    mono = next((v for v in sv if str(v.get("вариант")) == "монокристаллический"
                 and str(v.get("существует")) == "да"), None)
    poly = next((v for v in sv if str(v.get("вариант")) == "поликристаллический"
                 and str(v.get("существует")) == "да"), None)
    return (mono, poly) if mono and poly else None


def mp_osnovnoy(fm: dict) -> str:
    """Какой из пары моно/поли основной (для приоритета при зеркалировании)."""
    sv = [v for v in (fm.get("структурные_варианты") or []) if isinstance(v, dict)]
    for v in sv:
        if str(v.get("вариант")) in ("монокристаллический", "поликристаллический") \
                and str(v.get("основной")) == "да":
            return str(v.get("вариант"))
    return "поликристаллический"


def mp_obyasneno(c: dict) -> bool:
    """Маркер «источники сверены» в комментарии поля карточки (сверка §2а
    выполнена — источники обоих вариантов названы в комментарии)."""
    try:
        txt = c["path"].read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return any("источники сверены" in ln for ln in txt.splitlines())


def build_8(b: Baza) -> str:
    zagolovok = ("Трекер 8 — моно↔поли: инварианты и направления свойств "
                 "(согласование пар вариант↔вариант внутри карточек)")
    parts = [shapka(8, "mono-poli", zagolovok, PRAVILA)]
    real = b.zone("реальные данные/материалы")
    fant = b.zone("фантастические данные/материалы")

    pary = []
    for c in real + fant:
        pr = mp_para(c["fm"])
        if pr:
            pary.append((c, pr[0], pr[1]))

    r_zerkalo = []      # §1 химия не зеркальна
    r_napravl = []      # §2 моно < поли (теплопроводность/окисление/цена)
    r_pogran = []       # §2а моно < поли в пределах 10 % (погранично)
    r_pogran_ok = []    # §2а источники сверены (маркер в комментарии поля)
    r_invar = []        # §3 инварианты (Tпл/Cp/Моос/Пуассон)
    r_plotn = []        # §4 плотность вне допуска
    r_plotn_ok = []     # §4 объяснено пористостью/сортаментом
    r_radiaciya = []    # §5 радиация ≥ 2
    r_prochn = []       # §6 прочность против направления класса
    for c, mono, poly in pary:
        stem = c["path"].stem
        kl = str(c["fm"].get("класс") or "—")
        # §1 зеркальность химии
        for sreda in MP_ZERKALO:
            a = mp_chislo(mono, "химическая_стойкость", sreda)
            p = mp_chislo(poly, "химическая_стойкость", sreda)
            if a is not None and p is not None and a != p:
                r_zerkalo.append(f"- `{stem}`: {sreda} — моно {a:.0f} / поли "
                                 f"{p:.0f} (основной — {mp_osnovnoy(c['fm'])[:4]}; "
                                 "химия инвариантна — зеркалировать на основной)")
        # §2 направления моно ≥ поли
        for blok, pole, dop in MP_MONO_GE:
            a = mp_chislo(mono, blok, pole)
            p = mp_chislo(poly, blok, pole)
            if a is None or p is None or a >= p:
                continue
            if dop and (p - a) <= dop * max(abs(a), abs(p)):
                if mp_obyasneno(c):
                    r_pogran_ok.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                                       "(источники обоих вариантов сверены: "
                                       "расхождение в пределах неопределённости "
                                       "источников — маркер «источники сверены» "
                                       "в комментарии поля)")
                else:
                    r_pogran.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                                    "(перекрытие источников ±10 % — проверить "
                                    "источники обоих вариантов; сверка — "
                                    "маркер «источники сверены» в комментарии "
                                    "поля)")
            else:
                r_napravl.append(f"- `{stem}`: {pole} — моно {a:g} < поли {p:g} "
                                 "(ГЗ-рассеяние/ГЗ-диффузия: моно не может быть ниже)")
        # §3 инварианты
        for blok, pole, rtol, atol in MP_INVARIANT:
            a = mp_chislo(mono, blok, pole)
            p = mp_chislo(poly, blok, pole)
            if a is None or p is None:
                continue
            if abs(a - p) > max(atol, rtol * max(abs(a), abs(p))):
                r_invar.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                               "(инвариант фазы — должно совпадать)")
        # §4 плотность
        a = mp_chislo(mono, "механические", "плотность_кг_м3")
        p = mp_chislo(poly, "механические", "плотность_кг_м3")
        if a is not None and p is not None:
            dev = abs(a - p) / max(abs(a), abs(p))
            por = mp_chislo(poly, "прочее", "пористость_pct")
            por_strokoy = isinstance((poly.get("прочее") or {}).get("пористость_pct"), str)
            klass_por = kl in ("керамика", "стеклокерамика", "углерод", "графит") or stem == "7782-42-5"
            dop = 0.005
            if por is not None and por >= 0.5:
                dop = max(0.07, (por + 3) / 100)
            elif por_strokoy:
                dop = 0.07            # причина-сортамент (96–99.5 % плотности)
            if klass_por:
                dop = max(dop, 0.25)  # графит/углерод: структурная пористость
            if dev > dop:
                r_plotn.append(f"- `{stem}`: моно {a:g} / поли {p:g} — {dev * 100:.1f} % "
                               "(допуск {d:.1f} %; беспористая фаза — одинаково)".format(d=dop * 100))
            elif dev > 0.005:
                r_plotn_ok.append(f"- `{stem}`: {dev * 100:.1f} % — объяснено "
                                  f"{'пористостью ' + str(por) + ' %' if por is not None else 'сортаментом/пористостью'}")
        # §5 радиация ≥ 2
        a = mp_chislo(mono, "химическая_стойкость", "радиация")
        p = mp_chislo(poly, "химическая_стойкость", "радиация")
        if a is not None and p is not None and abs(a - p) > 1:
            r_radiaciya.append(f"- `{stem}`: моно {a:.0f} / поли {p:.0f} "
                               "(±1 — физика ГЗ-стоков/охрупчивания; больше — проверить)")
        # §6 прочность (числовые пары редки: у хрупких часто строка-причина)
        for pole in ("предел_прочности_МПа", "предел_текучести_МПа"):
            a = mp_chislo(mono, "механические", pole)
            p = mp_chislo(poly, "механические", pole)
            if a is None or p is None:
                continue
            if kl == "металл" and p < a:
                r_prochn.append(f"- `{stem}` ({kl}): {pole} — поли {p:g} < моно {a:g} "
                                "(Холл–Петч: пластичный поли не слабее моно при 20 °C)")
            elif kl != "металл" and a < p:
                r_prochn.append(f"- `{stem}` ({kl}): {pole} — моно {a:g} < поли {p:g} "
                                "(хрупкие: ГЗ — слабые пути, моно не слабее поли)")

    ch = (f"Проверено пар: **{len(pary)}** (реальных — "
          f"{sum(1 for c, _, _ in pary if 'реальные' in c['zone'])}; "
          f"фантастических — {sum(1 for c, _, _ in pary if 'фантастические' in c['zone'])}).\n")
    ch += (f"Согласовано полностью: **{len(pary) - len({x.split(chr(96))[1] for x in (r_zerkalo + r_napravl + r_invar + r_plotn + r_radiaciya + r_prochn)})}** пар.\n")
    parts.append(ch)

    def razdel(nomer_zag, spisok, objyasnenie):
        parts.append(f"## {nomer_zag}\n")
        parts.append(objyasnenie + "\n")
        parts.append("\n".join(clip(spisok, 60, "нарушений")) if spisok
                     else "Нарушений нет.")
        parts.append("")

    razdel("§1 Химическая стойкость не зеркальна (8 сред)",
           r_zerkalo,
           "Химия фазы не зависит от зеренной структуры: 8 сред "
           "(вода/кислоты/щёлочи/солевой туман/растворители/УФ/био) — "
           "зеркально. Не-основной вариант наследует оценку основного "
           "(прецедент Si: «химия инвариантна — зеркально второму варианту»).")
    razdel("§2 Направление нарушено: моно < поли", r_napravl,
           "Теплопроводность (фононы/электроны рассеиваются на ГЗ), "
           "высокотемпературное окисление (ГЗ-диффузия O2; допустимо "
           "моно = поли + 1), цена (моно дороже): моно не может быть ниже "
           "поли, кроме документированных исключений (SnSe — аномалия, "
           "источник обязателен).")
    razdel("§2а Пограничные случаи теплопроводности (±10 %)", r_pogran,
           "Разница меньше неопределённости источников — не ошибка, "
           "но источники обоих вариантов стоит сверить (прецедент 8YSZ: "
           "моно 1.8 / поли 2.0). Сверка выполнена и задокументирована — "
           "маркер «источники сверены» в комментарии поля (пример: 8ysz, "
           "2026-12-03); объяснённые случаи: "
           + ("; ".join(r_pogran_ok) if r_pogran_ok else "нет") + ".")
    razdel("§3 Инварианты вне допуска", r_invar,
           "Tпл ±5 K, теплоёмкость ±2 %, твёрдость Мооса ±0.5, Пуассон ±5 %, "
           "демпфирование ±25 %: термодинамика фазы одинакова в обоих "
           "вариантах.")
    razdel("§4 Плотность вне допуска", r_plotn,
           "Беспористые: ±0.5 %. Поли-спечённая ниже на пористость — "
           "обязательно числовое поле `пористость_pct` (или строка-причина "
           "сортамента); графит/углерод — до 25 % со структурной пористостью. "
           "Объяснённые расхождения: " + ("; ".join(r_plotn_ok) if r_plotn_ok else "нет") + ".")
    razdel("§5 Радиация: расхождение ≥ 2", r_radiaciya,
           "±1 допустимо в обе стороны: ГЗ — стоки радиационных дефектов "
           "(поли лучше) и одновременно места охрупчивания (поли хуже).")
    razdel("§6 Прочность против направления класса", r_prochn,
           "Пластичные металлы при 20 °C: поли ≥ моно (Холл–Петч: "
           "σ_поли = σ_моно + k·d^−1/2; Cu: моно — единицы МПа, отожжённый "
           "поли ~70). Хрупкие (Si, керамика, A3B5): моно ≥ поли (ГЗ — "
           "слабые пути трещин, поли-Si слабее моно). Числовых пар с "
           "прочностью в базе почти нет — у хрупких корректна строка-причина "
           "«хрупкое разрушение»; правило действует при появлении чисел.")

    parts.append("## Порядок работ\n")
    parts.append("1. §1 — зеркалировать оценку на основной вариант "
                 "(77 правок сделаны 2026-12-03, прецедент — коммит "
                 "«моно↔поли согласованность»).")
    parts.append("2. §2 — проверить источник значения поли; ошибочное "
                 "значение (например, жидкая фаза вместо твёрдой — Na) "
                 "заменить на sourced-значение твёрдой фазы.")
    parts.append("3. §3–§4 — выровнять инвариант на значение с источником; "
                 "спечённой керамике добавить `пористость_pct`.")
    parts.append("4. После правок карточек — прогон "
                 "`python3 scripts/issue_trackers.py --report 8` для сверки.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 9 — ИИ-улучшения изделий ═════════════════════════
def build_9(b: Baza) -> str:
    """ИИ-улучшения изделий (запрос пользователя 2026-12-04): подбор
    альтернатив алгоритмизируется — очередь кандидатов = BOM изделий ×
    поле «альтернативы» материалов. Сбор — ai_improvements.sobrat_dannye
    (тот же, что у реестра результаты/_ии_улучшения_изделий.md)."""
    zagolovok = ("Трекер 9 — ИИ-улучшения изделий: подбор альтернатив "
                 "(поле «альтернативы» материалов → очередь кандидатов "
                 "с прогнозом по значимым параметрам частей, v11.1)")
    parts = [shapka(9, "ii-uluchsheniya", zagolovok, PRAVILA)]
    d = aim.sobrat_dannye(b)
    kandidaty = d["кандидаты"]
    izdeliya_s_kand = {k["изделие"] for k in kandidaty}
    prognoz_uluch = sum(1 for k in kandidaty
                        if k["прогноз"].startswith("улучшение"))
    prognoz_huzhe = sum(1 for k in kandidaty
                        if k["прогноз"].startswith("хуже"))

    parts.append(
        f"Изделий (тип: изделие): **{len(d['изделия'])}**; с кандидатами: "
        f"**{len(izdeliya_s_kand)}**; материалов с полем «альтернативы»: "
        f"**{len(d['с_полем'])}** из {d['материалов_всего']}; кандидатов: "
        f"**{len(kandidaty)}** (прогноз «улучшение»: **{prognoz_uluch}**, "
        f"«хуже по значимым»: **{prognoz_huzhe}** — v11.1, значимые_параметры "
        "частей); записей BOM без значимые_параметры: "
        f"**{len(d['без_параметров'])}** (очередь — раздел 5); обёрток §12.7 "
        f"изделий: **{len(d['обёртки'])}**.\n")

    # ── 1. поле «альтернативы»: заполнено / очередь / некорректные ──
    parts.append("## 1. Поле «альтернативы» в карточках материалов\n")
    parts.append("Машиночитаемый перечень аналогов/заменителей (значения — "
                 "KAS-номер или стем файла; добавлено в шаблон v10.3, запрос "
                 "2026-12-04). Заполнено:\n")
    if d["с_полем"]:
        for rel in sorted(d["с_полем"]):
            alts = d["с_полем"][rel]
            parts.append(f"- `{rel}` — {len(alts)}: "
                         + ", ".join(f"`{a}`" for a in alts))
    else:
        parts.append("- поле не заполнено ни у одной карточки.")
    parts.append("")
    parts.append(f"Очередь заполнения — материалов без поля: "
                 f"**{len(d['без_поля'])}** (приоритет — использований в BOM "
                 f"изделий: чем больше изделий применяют материал, тем раньше "
                 f"заполнение даёт кандидатов):\n")
    po_pr = sorted(d["без_поля"],
                   key=lambda t: -len(d["использований"].get(t[1], ())))
    och = [f"- `{stem}` (`{rel}`) — использований в BOM: "
           f"{len(d['использований'].get(stem, ()))}"
           for rel, stem in po_pr]
    parts.append("\n".join(clip(och, 60, "материалов")))
    parts.append("")
    if d["некорректные"]:
        parts.append("Некорректные значения (канонический формат — KAS-номер "
                     "или стем файла):\n")
        parts.append("\n".join(
            f"- `{rel}` — `{raw}` ({pon})"
            for rel, raw, pon in clip(d["некорректные"], 60, "значений")))
    else:
        parts.append("Некорректных значений нет.")
    parts.append("")

    # ── 2. очередь кандидатов по изделиям ──
    parts.append("## 2. Очередь кандидатов по изделиям (прогноз — v11.1)\n")
    parts.append("Кандидат = (изделие, часть, материал BOM, альтернатива из "
                 "поля «альтернативы» карточки материала). Прогноз — сравнение "
                 "значимые_параметры части (параметры материала, значимые в "
                 "этой части + направление улучшения; канон PARAMETRY_MATERIALA "
                 "— konstanty.py) у материала и альтернативы: «улучшение "
                 "(N из M)» — старт отбора; «хуже по значимым» — отклонить без "
                 "разбора; «смешанный»/«равны» — по физике; «без поля» — раздел 5; "
                 "«нет данных» — заполнить свойства карточек. **Кандидат ≠ "
                 "готовое улучшение**: отбор и физическое обоснование — "
                 "алгоритм 13 (этап 3) + алгоритм 10; полный реестр — "
                 "`результаты/_ии_улучшения_изделий.md` "
                 "(`scripts/ai_improvements.py`).\n")
    if kandidaty:
        parts.append("| Изделие | Часть | Материал | Альтернатива | Прогноз |")
        parts.append("|---|---|---|---|---|")
        kand_rows = [f"| `{k['изделие']}` | {k['часть']} | `{k['материал']}` | "
                     f"`{k['альтернатива']}` | {k['прогноз']} |"
                     for k in kandidaty]
        parts.append("\n".join(clip(kand_rows, 300, "кандидатов")))
    else:
        parts.append("Кандидатов нет — у материалов BOM изделий поле "
                     "«альтернативы» не заполнено (очередь — раздел 1).")
    parts.append("")

    # ── 3. изделия без кандидатов ──
    parts.append("## 3. Изделия без кандидатов\n")
    if d["без_кандидатов"]:
        parts.append("| Изделие | Путь | Материалы BOM без поля «альтернативы» |")
        parts.append("|---|---|---|")
        bez_rows = []
        for z in sorted(d["без_кандидатов"], key=lambda x: x["изделие"]):
            mat = ", ".join(f"`{s}`" for _, s in z["материалы"]) or "—"
            bez_rows.append(f"| `{z['изделие']}` | `{z['изделие_путь']}` | "
                            f"{mat} |")
        parts.append("\n".join(clip(bez_rows, 150, "изделий")))
    else:
        parts.append("У всех изделий есть кандидаты.")
    parts.append("")

    # ── 4. обёртки §12.7 и покрытие ──
    parts.append("## 4. Обёртки §12.7 и покрытие кандидатами\n")
    if d["обёртки"]:
        for predok in sorted(d["обёртки"]):
            parts.append(f"- `{predok}` → `{d['обёртки'][predok]}` "
                         "(созданная обёртка ИИ-улучшения изделия)")
    else:
        parts.append("Обёрток нет.")
    parts.append("")
    bez_ii_i_kand = [z["изделие"] for z in d["без_кандидатов"]
                     if z["изделие"] not in d["обёртки"]]
    s_ii_bez_kand = sorted(set(d["обёртки"]) - izdeliya_s_kand)
    parts.append(f"Изделий без обёртки и без кандидатов: **{len(bez_ii_i_kand)}** "
                 f"(сначала поле «альтернативы» — раздел 1, затем кандидаты); "
                 f"изделий с обёрткой, но без новых кандидатов: "
                 f"**{len(s_ii_bez_kand)}** (обёртка создана; дальнейший "
                 f"подбор — по мере заполнения поля).")
    parts.append("")

    # ── 5. значимые_параметры неделимых частей (v11.1): заполнено / очередь ──
    parts.append("## 5. Поле «значимые_параметры» неделимых частей (v11.1)\n")
    parts.append("Что улучшять в материале для этой части: параметр (канон "
                 "PARAMETRY_MATERIALA — числовые поля структурных_вариантов "
                 "карточек материалов + цена_usd_kg) → направление улучшения "
                 "(увеличение|уменьшение); ТОЛЬКО в собственной записи "
                 "материала неделимой части (`материалы_частей`, `часть` = "
                 "собственный id). Поле даёт конвейеру прогноз кандидата "
                 "(раздел 2). Заполнено:\n")
    if d["с_полем"]:
        s_altami = {s for spisok in d["с_полем"].values() for s in spisok}
        znachimye = {(k["часть"], k["материал"]) for k in kandidaty
                     if not k["прогноз"].startswith("без поля")}
        if znachimye:
            for chast, stem in sorted(znachimye):
                parts.append(f"- `{chast}` — материал `{stem}`")
        else:
            parts.append("- заполнено у частей вне кандидатов реестра "
                         "(прогноз виден после заполнения поля "
                         "«альтернативы»).")
    else:
        parts.append("- поле не заполнено ни у одной части BOM изделий.")
    parts.append("")
    s_altami9 = {s for spisok in d["с_полем"].values() for s in spisok}
    po_par = sorted(d["без_параметров"],
                    key=lambda t: (t[1] not in s_altami9, t[0], t[2]))
    parts.append(f"Очередь заполнения — записей BOM без значимые_параметры "
                 f"части: **{len(d['без_параметров'])}** (приоритет — "
                 "материалы с заполненным полем «альтернативы»: параметры "
                 "сразу разблокируют прогноз кандидата):\n")
    och_par = [f"- `{chast}` — материал `{stem}` (изделие `{izd}`)"
               f"{' — есть альтернативы' if stem in s_altami9 else ''}"
               for chast, stem, izd in po_par]
    parts.append("\n".join(clip(och_par, 60, "записей")))
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Заполнить поле «альтернативы» у материалов из очереди "
                 "раздела 1 — по разделу «Аналоги и заменители» карточки "
                 "(сущности базы в бэктиках; карточки нет — заглушку создаст "
                 "`sync_materials.py`, §15a.2).")
    parts.append("2. Заполнить значимые_параметры неделимых частей из очереди "
                 "раздела 5 (параметры материала, значимые в этой части, + "
                 "направление улучшения) — прогноз раздела 2 стартует с "
                 "«улучшение».")
    parts.append("3. Отобрать кандидата и обосновать физически — "
                 "`алгоритмы/13_алгоритм_ии_улучшений_изделий.md` (этап 3) и "
                 "`алгоритмы/10_алгоритм_ии_улучшения.md`.")
    parts.append("4. Создать обёртку §12.7 в `работа и и/изделия/…` по "
                 "алгоритму 10; зеркало списка — тем же коммитом.")
    parts.append("5. Сверка: `python3 scripts/ai_improvements.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 9`.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 10 — реализации моделей ═════════════════════════
def build_10(b: Baza) -> str:
    """Тело Трекера 10: проценты выполнения реализаций моделей (realizations)."""
    zagolovok = ("Трекер 10 — реализации моделей: процент выполнения каждой "
                 "модели (expected_subsystems × подсистемы_покрыты; конвейер "
                 "создания — алгоритм 14, запрос 2026-12-04)")
    parts = [shapka(10, "realizacii", zagolovok, PRAVILA)]
    d = rlz.sobrat_dannye(b)
    s = d["сводка"]
    modeli = d["модели"]

    parts.append(
        f"Моделей: **{s['_моделей']}** (с expected_subsystems: "
        f"**{s['_с_ожидаемыми']}**, без — **{s['_без_ожидаемых']}** — очередь "
        "канона, раздел 3); средний процент выполнения: "
        f"**{s['_средний_процент']}%**; моделей со 100% подсистем "
        f"(«реализация сошлась»): **{s['_моделей_100']}**; карточек реализаций "
        f"(тип: реализация_модели): **{s['_карточек']}** (ии-улучшенных: "
        f"**{s['_карточек_ии']}**; без подсистемы_покрыты: "
        f"**{s['_карточек_без_подсистем']}** — раздел 5); заглушек материалов "
        f"в реализациях: **{s['_заглушек']}**; числовых покрытие_функций_pct: "
        f"**{s['_покрытий_функций']}**.\n")

    # ── 1. процент выполнения по моделям ──
    parts.append("## 1. Процент выполнения по моделям\n")
    parts.append("Процент = |подсистемы_покрыты ∩ expected_subsystems| / "
                 "|expected_subsystems| × 100 — только по машиночитаемым полям "
                 "карточек (вычисляется `scripts/realizations.py`; вручную не "
                 "заполняется — F26). Очередь работ (алгоритм 14, этап 1): "
                 "модели без expected первыми (процент неопределим — сначала "
                 "канон), затем минимальный процент. Полный реестр с очередями "
                 "— `результаты/_реализации_моделей.md` "
                 "(`scripts/realizations.py`).\n")
    parts.append("| Модель | Ожидаемых подсистем | Покрыто | Процент | Карточек | Заглушек |")
    parts.append("|---|---:|---:|---:|---:|---:|")
    rows = []
    for m in modeli:
        pr = f"{m['процент']}%" if m["процент"] is not None else "—"
        rows.append(f"| `{m['id']}` | {len(m['ожидаемые'])} | "
                    f"{len(m['покрыто'])} | {pr} | {m['карточек']} | "
                    f"{len(m['заглушки'])} |")
    parts.append("\n".join(clip(rows, 60, "моделей")))
    parts.append("")

    # ── 2. очередь: непокрытые подсистемы по моделям (веб-поиск) ──
    parts.append("## 2. Очередь: непокрытые подсистемы по моделям — веб-поиск\n")
    parts.append("Что искать (алгоритм 14, этапы 2–5): полный канон модели "
                 "и реальные кандидаты на каждую непокрытую подсистему; "
                 "покрытие фиксируется `подсистемы_покрыты` карточки реализации "
                 "(алгоритм 05), обратная ссылка — в карточке модели тем же "
                 "коммитом.\n")
    s_nepokrytymi = [m for m in modeli if m["непокрыто"]]
    if s_nepokrytymi:
        parts.append("| Модель | Непокрытые подсистемы |")
        parts.append("|---|---|")
        rows = [f"| `{m['id']}` | " + ", ".join(f"`{p}`" for p in m["непокрыто"])
                + " |" for m in s_nepokrytymi]
        parts.append("\n".join(clip(rows, 60, "моделей")))
    else:
        parts.append("Все ожидаемые подсистемы покрыты у всех моделей.")
    parts.append("")

    # ── 3. очередь: модели без expected_subsystems ──
    parts.append("## 3. Очередь: модели без expected_subsystems\n")
    parts.append("Без перечня ожидаемых подсистем процент неопределим — "
                 "заполнить канон по алгоритму 04 (веб-поиск всех подсистем "
                 "модели по произведениям; алгоритм 14, этап 2).\n")
    bez_ozh = [m for m in modeli if not m["ожидаемые"]]
    if bez_ozh:
        for m in bez_ozh:
            parts.append(f"- `{m['id']}` (`{m['путь']}`) — карточек реализаций: "
                         f"{m['карточек']}")
    else:
        parts.append("expected_subsystems заполнены у всех моделей.")
    parts.append("")

    # ── 4. подсистемы вне expected (⊆-нарушения) ──
    parts.append("## 4. Подсистемы вне expected_subsystems (ошибка ⊆)\n")
    parts.append("`подсистемы_покрыты` обязаны быть подмножеством "
                 "expected_subsystems (алгоритм 05): значение вне перечня — "
                 "опечатка или несверенный канон, процент по нему не растёт. "
                 "Сначала expected (алгоритм 04), потом покрытие.\n")
    s_vne = [m for m in modeli if m["вне_expected"]]
    if s_vne:
        parts.append("| Модель | подсистемы_покрыты вне expected |")
        parts.append("|---|---|")
        rows = [f"| `{m['id']}` | " + ", ".join(f"`{p}`" for p in m["вне_expected"])
                + " |" for m in s_vne]
        parts.append("\n".join(clip(rows, 60, "моделей")))
    else:
        parts.append("Подсистем вне expected нет.")
    parts.append("")

    # ── 5. очередь: карточки реализаций без подсистемы_покрыты ──
    parts.append("## 5. Очередь: карточки реализаций без подсистемы_покрыты\n")
    parts.append("Карточка без поля не участвует в проценте модели "
                 "(алгоритм 05: подсистемы_покрыты — поле фиксации покрытия).\n")
    vse_bez = [(m["id"], rel) for m in modeli
               for rel in m["карточки_без_подсистем"]]
    if vse_bez:
        parts.append("\n".join(clip(
            [f"- `{mid}`: `{rel}`" for mid, rel in vse_bez], 60, "карточек")))
    else:
        parts.append("подсистемы_покрыты заполнены во всех карточках.")
    parts.append("")

    # ── 6. очередь: заглушки материалов в реализациях ──
    parts.append("## 6. Очередь: заглушки материалов в реализациях\n")
    parts.append("Реализация ссылается на материал без данных (статус "
                 "«пустой_шаблон»/«заглушка») — состав не подтверждён "
                 "карточкой. Заполнение — Трекер 1 (алгоритм 01); приоритет — "
                 "использований в реализациях.\n")
    s_zagl = [m for m in modeli if m["заглушки"]]
    if s_zagl:
        parts.append("| Модель | Материал-заглушка | Использований |")
        parts.append("|---|---|---:|")
        rows = [f"| `{m['id']}` | `{stem}` | {len(otkuda)} |"
                for m in s_zagl for stem, otkuda in m["заглушки"]]
        parts.append("\n".join(clip(rows, 60, "заглушек")))
    else:
        parts.append("Заглушек материалов в реализациях нет.")
    parts.append("")

    # ── 7. поле покрытие_функций_pct ──
    parts.append("## 7. Поле покрытие_функций_pct карточек реализаций\n")
    parts.append(f"Доля покрытых функций модели (0–100, обоснование — в теле "
                 f"карточки, алгоритм 05): оценка — ИИ-решение, автоматически "
                 f"не выводится. Указана в {s['_покрытий_функций']} карточке(ах) "
                 f"из {s['_карточек']}.\n")
    s_funkciyami = [m for m in modeli if m["покрытий_функций"]]
    if s_funkciyami:
        for m in s_funkciyami:
            znach = ", ".join(f"{p:g}%" for p in m["покрытий_функций"])
            parts.append(f"- `{m['id']}` — {znach}")
    else:
        parts.append("Числовое покрытие_функций_pct не указано ни у одной "
                     "модели.")
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Заполнить expected_subsystems моделей из очереди раздела "
                 "3 — канон по веб-поиску (алгоритмы 04 и 14, этап 2); без "
                 "перечня процент неопределим.")
    parts.append("2. Взять модель с минимальным процентом (раздел 1); для "
                 "непокрытых подсистем (раздел 2) — кандидаты: сначала база "
                 "(`реальные данные/изделия/` — плоская зона), затем веб-поиск "
                 "(алгоритм 14, этап 4).")
    parts.append("3. Покрытие фиксировать `подсистемы_покрыты` карточки "
                 "реализации по алгоритму 05; обратная ссылка в карточке "
                 "модели — тем же коммитом.")
    parts.append("4. ⊆-нарушения раздела 4 — сначала expected (алгоритм 04), "
                 "потом покрытие; опечатки — правкой карточки.")
    parts.append("5. Итерации улучшения созданной реализации — алгоритмы 13 "
                 "и 10 (реестр `результаты/_ии_улучшения_изделий.md`).")
    parts.append("6. Сверка: `python3 scripts/realizations.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 10`.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 11 — требования к реализациям ═════════════════════════
def build_11(b: Baza) -> str:
    """Тело Трекера 11: соответствие реализаций моделей требованиям Т01–Т12."""
    zagolovok = ("Трекер 11 — требования к реализациям моделей: соответствие "
                 "Т01–Т12 (критерий + метод + допуск + категория; конвейер — "
                 "алгоритм 15, запрос 2026-12-04)")
    parts = [shapka(11, "trebovaniya-realizacii", zagolovok, PRAVILA)]
    d = treq.sobrat_dannye(b)
    s = d["сводка"]

    parts.append(
        f"Карточек реализаций (тип: реализация_модели): **{s['_карточек']}**; "
        f"требований Т01–Т12: **{s['_требований']}**; применений: "
        f"**{s['_применимо']}**; нарушений — **{s['_нарушений']}**: "
        f"критических **{s['_критический']}** (Т02/Т03/Т12), высоких "
        f"**{s['_высокий']}** (Т01/Т04/Т05), средних **{s['_средний']}** "
        f"(Т06/Т07/Т08), низких **{s['_низкий']}** (Т09–Т11). Моделей с "
        f"канонной массой (агрегат Т07): **{s['_моделей_канон']}**.\n")
    parts.append(
        "Система требований выросла из анализа работы Алисы ИИ (диалог "
        "«Эндоскелет Т-800: модернизация», v1→v28): пара требований — "
        "функциональность (Т01) и соответствие реальных и фантастических "
        "подсистем (Т02) — дополнена до Т01–Т12; формат контрольной точки "
        "аудита (критерий + метод + допуск + ссылка, категории критичности) "
        "перенесён на машиночитаемые поля карточек. Реестр требований — "
        "`konstanty.py: TREBOVANIYA_REALIZACII` (единый источник); реестр "
        "соответствия — `результаты/_требования_реализаций.md` "
        "(`scripts/check_requirements.py`, обновляет воркфлоу «Требования "
        "к реализациям — реестр соответствия`); порядок устранения — по "
        "категориям (алгоритм 15, этап 4).\n")

    # ── 1. соответствие по требованиям ──
    parts.append("## 1. Соответствие по требованиям\n")
    parts.append("Порядок устранения — по категориям (критический → высокий "
                 "→ средний → низкий), внутри категории — по числу "
                 "нарушителей. Полные очереди — разделы 2–5 и реестр.\n")
    parts.append("| Требование | Категория | Допуск | Применимо | Нарушений |")
    parts.append("|---|---|---|---:|---:|")
    poryadok = sorted(d["требования"],
                       key=lambda t: (KATEGORII_TREBOVANII.index(t["категория"]),
                                      -t["нарушителей"], t["id"]))
    for t in poryadok:
        parts.append(f"| {t['id']} {t['название']} | {t['категория']} | "
                     f"{t['допуск']} | {t['применимо']} | {t['нарушителей']} |")
    parts.append("")

    # ── 2–5. очереди по категориям ──
    for kat in KATEGORII_TREBOVANII:
        nomer = KATEGORII_TREBOVANII.index(kat) + 2
        spisok = sorted((t for t in d["требования"] if t["категория"] == kat),
                        key=lambda t: (-t["нарушителей"], t["id"]))
        parts.append(f"## {nomer}. Очередь: {kat} "
                     f"({', '.join(t['id'] for t in spisok)})\n")
        for t in spisok:
            parts.append(f"### {t['id']} — {t['название']} "
                         f"({t['нарушителей']} нарушителей)\n")
            parts.append(f"{t['критерий']}. Метод: {t['метод']}; допуск: "
                         f"{t['допуск']}.\n")
            if not t["очередь"]:
                parts.append("Нарушителей нет — требование выполнено.\n")
                continue
            rows = [f"- `{rel}` — {detal}" for rel, detal in t["очередь"]]
            parts.append("\n".join(clip(rows, 25, "нарушителей")))
            parts.append("")

    # ── 6. агрегат Т07 ──
    parts.append("## 6. Агрегат Т07: масса реализаций против канона\n")
    parts.append(f"Σ масса_kg карточек реализации модели ≤ "
                 f"физика_канон.масса_kg × 1.5; без канонной массы допуск "
                 f"неопределим — очередь канона, Трекер 10 раздел 3 "
                 f"(моделей с каноном: {s['_моделей_канон']}).\n")
    if d["модели"]:
        parts.append("| Модель | Канон, кг | Σ реализаций, кг | Предел, кг | Статус |")
        parts.append("|---|---:|---:|---:|---|")
        rows = [f"| `{m['модель']}` | {m['канон_kg']:g} | {m['сумма_kg']:g} | "
                f"{m['предел_kg']:g} | {'ok' if m['ok'] else 'ПРЕВЫШЕН'} |"
                for m in d["модели"]]
        parts.append("\n".join(clip(rows, 25, "моделей")))
    else:
        parts.append("Моделей с канонной массой нет — сначала канон "
                     "(алгоритм 04, Трекер 10 раздел 3).")
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Критические (раздел 2): Т03 — имена-призраки в "
                 "`используемые_*` (`si`, `copper`, `aluminum`, `peek`, "
                 "`poliimid`, …) чинить дополнением `ALIASES` в "
                 "`scripts/sync_materials.py` или правкой ссылок на "
                 "канонические карточки (не карточками-заглушками); Т12 — "
                 "обратные ссылки в карточках моделей; Т02 — ⊆-нарушения "
                 "(сначала expected, алгоритм 04).")
    parts.append("2. Высокие (раздел 3): Т01 — оценка доли функций модели "
                 "с обоснованием (ИИ-решение по полю `функции` модели); "
                 "Т04 — метаданные.вариант + блок §12.7 у ии-улучшенных; "
                 "Т05 — массы с источником.")
    parts.append("3. Средние (раздел 4): Т06 — энергия/тепло; Т08 — ресурс "
                 "(computed_from или число ≥ 60); Т07 — превышения Σ масс "
                 "(легче кандидаты или пересверка канона).")
    parts.append("4. Низкие (раздел 5): Т09–Т11 — вместе с верификацией "
                 "карточки (алгоритм 00: извлечено → верифицировано).")
    parts.append("5. Сверка: `python3 scripts/check_requirements.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 11`; "
                 "после коммитов воркфлоу пересоздаст реестр и этот трекер.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 12 — полный цикл базы ═════════════════════════
def build_12(b: Baza) -> str:
    """Тело Трекера 12: полный цикл базы — стадии С1–С8, метрики и очереди."""
    zagolovok = ("Трекер 12 — полный цикл базы: стадии С1–С8 — произведения → "
                 "модели → функции/ограничения → пул реальных изделий → "
                 "декомпозиция → реализации (ворота Т01–Т12) → ии-улучшения → "
                 "итерация до сходимости (конвейер — алгоритм 16, запрос "
                 "2026-12-05)")
    parts = [shapka(12, "polnyi-cikl", zagolovok, PRAVILA)]
    d = mcyc.sobrat_dannye(b)
    s = d["сводка"]

    parts.append(
        f"Стадий: **8** (С1–С8, `konstanty.py: STADII_POLNOGO_TSIKLA`); "
        f"моделей: **{s['_моделей']}** (средний процент "
        f"{s['_средний_процент']}%, полный цикл прошли "
        f"**{s['_моделей_полный_цикл']}**); **следующий шаг: "
        f"{s['_следующий_шаг']}**. Снимок цикла: произведений "
        f"{s['_произведений']} (висячих ссылок {s['_висячих_ссылок']}), "
        f"моделей без expected_subsystems {s['_моделей_без_expected']}, "
        f"без канонной массы {s['_моделей_без_канона_массы']}, изделий "
        f"{s['_изделий']} (без декомпозиции {s['_изделий_без_декомпозиции']}, "
        f"частей {s['_частей']}), кандидатов улучшений "
        f"{s['_кандидатов']} (без обёрток {s['_кандидатов_без_обёрток']}), "
        f"нарушений Т01–Т12 **{s['_нарушений']}** (критических — "
        f"{s['_нарушений_критических']}).\n")
    parts.append(
        "Полный цикл (алгоритм 16, запрос 2026-12-05) интегрирует "
        "СУЩЕСТВУЮЩИЕ конвейеры в стадии: С1 — 08 (произведения); С2/С3 — 04 "
        "(+15: функции и ограничения → допуски Т01/Т07/Т08); С4 — 14 этап 4 "
        "+ 02 (пул реальных изделий); С5 — 02 (декомпозиция, полнота "
        "состава); С6 — 14 + 05 + 15 (реализация, ворота Т01–Т12 сразу; "
        "прогресс — realizations.py / Трекер 10, соответствие — "
        "check_requirements.py / Трекер 11); С7 — 13 + 10 (ии-улучшения; "
        "ai_improvements.py / Трекер 9); С8 — повторная сборка С6 на "
        "улучшенных изделиях (вариант «ии-улучшенный»; цикл С6→С7→С8 до "
        "сходимости: 100% подсистем + ии-вариант + ноль критических "
        "нарушений). Реестр прогресса — `результаты/_полный_цикл.md` "
        "(`scripts/master_cycle.py`, обновляет воркфлоу «Полный цикл — "
        "реестр стадий С1–С8»). Скрипт НЕ выполняет цикл: метрики и очереди "
        "— снимок факта по машиночитаемым полям карточек; работа стадий "
        "(веб-поиск канона, подбор кандидатов, физическое обоснование) — "
        "ИИ-сессия (граница автоматизации — алгоритм 14).\n")

    # ── 1. сводка по стадиям ──
    parts.append("## 1. Сводка по стадиям\n")
    parts.append("| Стадия | Что делает | Метрики | В очереди |")
    parts.append("|---|---|---|---:|")
    for st in d["стадии"]:
        metriki = "; ".join(f"{k}: {v}" for k, v in st["значения"])
        v_ocheredi = sum(len(o) for _, o in st["очереди"])
        parts.append(f"| **{st['id']}** {st['стадия']} | {st['шаг']} | "
                     f"{metriki} | {v_ocheredi} |")
    parts.append("")

    # ── 2+. очереди по стадиям (только непустые) ──
    nomer = 1
    for st in d["стадии"]:
        if not any(o for _, o in st["очереди"]):
            continue
        nomer += 1
        parts.append(f"## {nomer}. Очередь {st['id']} — {st['стадия']}\n")
        parts.append(f"Шаг: «{st['шаг']}». Алгоритмы стадии: "
                     + ", ".join(f"`{a}`" for a in st["алгоритмы"]) + ".\n")
        for zagolovok_ocheredi, ochered in st["очереди"]:
            if not ochered:
                continue
            parts.append(f"### {zagolovok_ocheredi} ({len(ochered)})\n")
            parts.append("\n".join(clip([f"- {x}" for x in ochered],
                                        25, "позиций")))
            parts.append("")

    # ── финальная. полный цикл по моделям ──
    parts.append(f"## {nomer + 1}. Полный цикл по моделям\n")
    parts.append("Статус: «канон» — без expected_subsystems (сначала С2); "
                 "«в работе» — С6 (процент < 100); «повтор С6» — 100% без "
                 "ии-варианта (итерация С8); «полный цикл» — 100% + "
                 "ии-вариант (С6+С7+С8).\n")
    parts.append("| Модель | Процент | Карточек ии | Статус цикла |")
    parts.append("|---|---:|---:|---|")
    rows = []
    for m in d["модели"]:
        pr = f"{m['процент']}%" if m["процент"] is not None else "—"
        rows.append(f"| `{m['id']}` | {pr} | {m['карточек_ии']} | "
                    f"{m['статус_цикла']} |")
    parts.append("\n".join(clip(rows, 45, "моделей")))
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Прочитать «Следующий шаг» реестра "
                 "`результаты/_полный_цикл.md` — первая стадия (в порядке "
                 "С1→С8) с непустой очередью; зависимости не обходить "
                 "(С2 раньше С4, С5 раньше С6 — карта в алгоритме 16).")
    parts.append("2. Выполнить стадию по её алгоритмам (столбец "
                 "«алгоритмы»); новые карточки — с источниками (веб-поиск "
                 "канона С1–С3 и кандидатов С4; каждый кандидат — с "
                 "численными параметрами).")
    parts.append("3. Ворота С6/С8 — требования Т01–Т12 (алгоритм 15): "
                 "сразу при создании карточки, не «потом»; порядок "
                 "устранения нарушителей — критический → высокий → "
                 "средний → низкий (Трекер 11).")
    parts.append("4. Сходимость цикла — 100% подсистем модели + "
                 "ии-вариант + ноль критических нарушений; непокрываемое "
                 "по физике — честные «Ограничения» карточки, не "
                 "фантастические кандидаты.")
    parts.append("5. Сверка: `python3 scripts/master_cycle.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 12`; "
                 "после коммитов воркфлоу пересоздаст реестр и этот трекер.")
    parts.append("")
    return sobrat(parts)


def bez_prozy(text: str) -> str:
    """Выжимка тела трекера для файла полного списка: без прозы.

    Проблема «копии текста трекеров» (запрос 2026-12-02): файл в проблемы/
    хранил копию текста трекера — сводки-пояснения, порядок работ,
    конвейер. Теперь файл — только списки файлов с проблемами:
      • остаются: заголовки разделов (#), строки списков (- …), таблицы
        (| …), шапка (> …), короткие строки-статусы («Повреждений нет.»,
        счётчики с **жирным** — не длиннее 100 знаков);
      • выпадают: абзацы-пояснения (длинные строки без маркеров);
      • целиком выпадают разделы «## Конвейер» и «## Порядок работ» —
        методология живёт в теле issue-трекера.
    """
    propuskaem = ("## Конвейер", "## Порядок работ")
    out: list[str] = []
    v_prose = False
    for ln in text.splitlines():
        if ln.startswith("## "):
            v_prose = any(ln.startswith(p) for p in propuskaem)
            if not v_prose:
                out.append(ln)
            continue
        if v_prose:
            continue
        s = ln.lstrip()
        if (not ln) or ln.startswith(("#", "|", ">")) or s.startswith("- "):
            out.append(ln)
            continue
        if len(ln) <= 100 or "**" in ln:
            out.append(ln)
            continue
        # иначе — абзац-пояснение: в файл не попадает
    # схлопнуть тройные пустые строки после выпавших абзацев
    ochisheno: list[str] = []
    for ln in out:
        if not ln and ochisheno and not ochisheno[-1]:
            continue
        ochisheno.append(ln)
    return "\n".join(ochisheno).rstrip() + "\n"


def sobrat(parts: list[str]) -> str:
    """Финальная сборка тела трекера из частей.

    Файл полного списка (REZHIM_FAYLA, --problems) — ЦЕЛИКОМ без лимита:
    лимит 65536 знаков — ограничение ТЕЛА issue GitHub, а не файла (до
    2026-12-02 срез [:GITHUB_LIMIT] уродовал и файлы: 110 КБ байтов ≈ 65К
    символов кириллицы — списки обрывались на середине). Тело issue —
    с предохранительной отсечкой GITHUB_LIMIT (последний рубеж; обычно
    усечение делает sobrat_telo() ступенями до приемлемого размера).
    """
    telo = "\n".join(parts)
    return telo if REZHIM_FAYLA else telo[:GITHUB_LIMIT]


def sobrat_telo(nomer: int, b: "Baza", root: pathlib.Path) -> str:
    """Тело трекера для issue: ПОЛНЫЕ списки; предохранитель — усечение.

    Запрос 2026-12-02: в трекер-issues должны храниться полные списки
    файлов с проблемами, а не верх списков. Списки собираются полностью
    (UROVEN_USECHENIYA=None); если тело всё же не влезает в GITHUB_LIMIT
    (GitHub ограничивает тело 65536 знаками), уровень понижается
    300 → 150 → 60 → 25 — хвосты «… ещё K» ссылаются на файл полного
    списка в проблемы/. Финальная отсечка GITHUB_LIMIT (sobrat) —
    последний рубеж (на практике почти недостижим).
    """
    global UROVEN_USECHENIYA
    telo = ""
    try:
        for uroven in (None, 300, 150, 60, 25):
            UROVEN_USECHENIYA = uroven
            telo = TRACKERY[nomer]["build"](b, root)
            # строго МЕНЬШЕ лимита: каждый build сам срезает тело
            # [:GITHUB_LIMIT] — равенство означает срез (не влезло),
            # и без строгого сравнения предохранитель не замечал переполнение
            if len(telo) < GITHUB_LIMIT:
                return telo
        return telo
    finally:
        UROVEN_USECHENIYA = None


def polnye_spiski(b: "Baza", root: pathlib.Path, kat: pathlib.Path) -> None:
    """Пересоздать папку полных списков: по файлу на трекер + README-индекс.

    Тела трекер-issues несут полные списки в себе; файлы этой папки — их
    дубликат-выжимка без прозы (bez_prozu, REZHIM_FAYLA): списки файлов с
    проблемами, а не копии текста трекеров. Пересоздаются целиком:
    устаревшие строки исчезают вместе с починенными карточками. Вручную
    не редактировать — правки затираются генерацией.
    """
    global REZHIM_FAYLA
    kat.mkdir(parents=True, exist_ok=True)
    tablitsa = []
    REZHIM_FAYLA = True
    try:
        for n, t in sorted(TRACKERY.items()):
            imya = f"трекер-{n}-{t['slug']}.md"
            text = bez_prozy(t["build"](b, root))
            (kat / imya).write_text(text, encoding="utf-8")
            tablitsa.append(
                f"| {n} | [{imya}]({imya}) — "
                f"{len(text.encode('utf-8'))} байт | "
                f"{t['title'].removeprefix(f'Трекер {n} — ')} |")
            print(f"проблемы: трекер {n} ({t['slug']}): {imya} — "
                  f"{len(text.encode('utf-8'))} байт", file=sys.stderr)
    finally:
        REZHIM_FAYLA = False

    readme = "\n".join([
        f"# {PAPKA_PROBLEM}/ — полные списки проблемных файлов базы",
        "",
        "Папку пересоздаёт автоматика: каждый прогон воркфлоу «Трекеры базы —",
        "постоянные issues» (пуш карточек в main, ежедневно 23:00 по Омску",
        "— UTC+6, ручной запуск) выполняет `scripts/issue_trackers.py",
        f"--problems {PAPKA_PROBLEM}` и коммитит обновлённые файлы в main",
        "(push от GITHUB_TOKEN не перезапускает воркфлоу — циклов нет).",
        "",
        "- один файл = один трекер = полный (без усечения) список проблемных",
        "  файлов по его теме — только списки, таблицы и статусы, без прозы",
        "  (пояснения — в теле issue-трекера; тела issues тоже несут полные",
        "  списки, файл — дубликат для grep и списков свыше лимита GitHub);",
        "- вручную не редактировать: следующая генерация затрёт правки;",
        "- починили карточку — она исчезает из списка при следующем прогоне;",
        "- маркер в начале каждого файла (`skynet-tracker:N`) связывает его",
        "  с трекером N (issue ищется по тому же маркеру в теле);",
        "- правила для ИИ по коммитам и диагностике CI —",
        "  [`требования к ии/правила_коммитов.md`](../требования к ии/правила_коммитов.md)",
        "  (маркеры пропуска CI — только в авто-коммитах commit_if_changed.sh;",
        "  `branches: ain]` — ложная проблема);",
        "- правила для ИИ по полноте состава изделий (сверка с внешним",
        "  источником через веб-поиск, очередь — Трекер 2) —",
        "  [`требования к ии/правила_полноты_состава.md`](../требования к ии/правила_полноты_состава.md)",
        "  (статус «проверено» — только после фактической сверки).",
        "",
        "| Трекер | Полный список | Тема |",
        "|---|---|---|",
        *tablitsa,
        "",
        f"_Индекс пересоздаётся вместе со списками: `scripts/issue_trackers.py`, {METKA_OTCHETA}._",
        "",
    ])
    (kat / "README.md").write_text(readme, encoding="utf-8")
    print(f"проблемы: README.md — индекс папки", file=sys.stderr)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", action="store_true", help="перечень трекеров")
    ap.add_argument("--report", type=int, metavar="N", help="тело трекера N в stdout")
    ap.add_argument("--out", metavar="КАТ", help="записать тела в каталог + manifest.json")
    ap.add_argument("--problems", metavar="КАТ",
                    help="пересоздать полные списки проблемных файлов: "
                         "по файлу на трекер + README в каталоге КАТ "
                         "(например, «проблемы» в корне базы)")
    ap.add_argument("koren", nargs="?", help="корень базы (по умолчанию — родитель scripts/)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve() if args.koren else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    if args.list:
        for n, t in TRACKERY.items():
            print(f"{n}  {t['slug']:<12} {t['title']}")
        return 0

    b = Baza(root)
    print(f"База: {root}", file=sys.stderr)
    print(f"Карточек: {len(b.cards)}; повреждено: {len(b.broken)}", file=sys.stderr)

    if args.report is not None:
        if args.report not in TRACKERY:
            print(f"! Нет трекера {args.report}; см. --list")
            return 2
        print(sobrat_telo(args.report, b, root), end="")
        return 0

    if args.problems:
        polnye_spiski(b, root, pathlib.Path(args.problems))
        if not args.out:
            return 0

    if args.out:
        outdir = pathlib.Path(args.out)
        outdir.mkdir(parents=True, exist_ok=True)
        manifest = {}
        for n, t in TRACKERY.items():
            body = sobrat_telo(n, b, root)
            (outdir / f"tracker-{n}.md").write_text(body, encoding="utf-8")
            manifest[str(n)] = {"id": n, "slug": t["slug"], "title": t["title"],
                                "marker": f"skynet-tracker:{n}",
                                "обновлено_метка": METKA_LABEL,
                                "bytes": len(body.encode("utf-8"))}
            print(f"трекер {n} ({t['slug']}): {len(body)} символов", file=sys.stderr)
        (outdir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
        return 0

    # по умолчанию — все тела в stdout
    for n, t in TRACKERY.items():
        print(f"{'=' * 20} ТРЕКЕР {n} — {t['title']} {'=' * 20}")
        print(sobrat_telo(n, b, root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
