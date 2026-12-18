# 2026-12-18 (ревизия автоматики — правило 8 «требования к ии/правила_коммитов.md», запись 3 «нерешенные проблемы.md»): шапка укомпакована — датированные протоколы пересмотров старше последних 3 удалены (полная история — git log этого файла и реестр проблемы/протоколы_пересмотров.md, правило 11); ниже — последние записи. Логика кода не менялась.
# 2026-12-17 (запрос владельца из «проблемы/нерешенные проблемы.md»: «кажется кас код ищется 2 раза и нигде не проверяется в едином трекере (некоторые вещества обязаны иметь кас)» — партия 4, issue №3375): ВНЕСЕНО — рендеринг очереди веществ без CAS в Трекере 1: строка сводки «Вещества без CAS — классы чистых веществ» + раздел «Вещества без CAS — проверка обязанности» после «Дубли-заглушки веществ»; сбор — fond_bazy.py sobrat_veschestva_bez_cas (извлечение CAS — единый хелпер _cas_fm, одно место логики). Соизменения тем же коммитом: fond_bazy.py (хелпер + очередь), алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5), scripts/README.md, R12-комментарии ediny-treker.yml и nightly-registries.yml, волна равных дат.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-17 (остаточный долг записи 3 «проблемы/нерешенные проблемы.md» — партия 26, issue №3375): ВНЕСЕНО — рендеринг повторяющегося аудита дублей-заглушек веществ в Трекере 1: сводка (строка «Дубли-заглушки веществ — аудит») + раздел «Дубли-заглушки веществ — повторяющийся аудит» после «Дубли по CAS»; сбор — fond_bazy.py sobrat_dubli_zaglushek (тот же сбор — у master_cycle.py, стадия Б2). Попутно исправлены устаревшие ссылки «ALIASES в scripts/sync_materials.py» → «scripts/baza.py, импорт — sync_materials.py» (2 места). Соизменения тем же коммитом: fond_bazy.py (аудит — одно место логики), алгоритмы/00_единый_алгоритм.md (разделы 1.5 и 2.2 п. 3), scripts/README.md, R12-комментарии ediny-treker.yml и nightly-registries.yml.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — библиотека build-функций разделов 0–12 ЕДИНОГО ТРЕКЕРА
(проблемы/единый_трекер.md — ЗАМЕНА трекеров 0–12, директива
2026-12-08: «единый трекер должен был стать заменой существующим
трекерам, а не агрегатором»).

Единый трекер собирает scripts/ediny_treker.py (воркфлоу
ediny-treker.yml): дайджест + ПОЛНЫЕ тела всех разделов 0–12 в одном
файле (режим файла: bez_prozy, без лимитов тел issues); issue —
маркер skynet-tracker:13. Разделы названы по трекерам — ссылки
«Трекер N» в карточках базы (1490) остаются валидными.

Разделы единого трекера (бывшие трекеры 0–12):

  0  Конфликты между файлами      — дубликаты id, id↔имя файла, родитель↔дочерние,
                                    циклы иерархии, повреждённый front matter
  1  Материалы                    — пустые шаблоны и заглушки, приоритет заполнения
                                    по числу обратных ссылок, статусы, классы,
                                    пара моно↔поли (единый алгоритм, раздел 3.1, этап 2),
                                    заполненность значений полей (null — долг,
                                    значения-причины, причина-«нет данных» —
                                    долг поиска в других источниках; причина,
                                    ссылающаяся на изделие или габариты
                                    части, — переписать на вещество/вариант)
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
                                    _ии_улучшения_изделий.md, раздел 4.10);
                                    очередь заполнения поля (приоритет —
                                    использований в BOM); некорректные
                                    значения; обёртки §12.7 (работа и и/изделия)
  10 Реализации моделей         — проценты выполнения каждой модели (запрос
                                    2026-12-04): expected_subsystems моделей ×
                                    подсистемы_покрыты карточек реализаций →
                                    реестр результаты/_реализации_моделей.md
                                    (сбор — realizations.py; конвейер создания
                                    — раздел 4.9); очереди: непокрытые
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
                                    конвейер — раздел 4.11); очереди
                                    нарушителей по категориям + агрегат Т07
                                    (Σ масс каждого варианта против канона
                                    × 1.5; корень ии-ветки — обёртка, вне Σ)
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
                                    конвейер — единый алгоритм, разделы 1 и 4)

Использование (диагностика; полная генерация — ediny_treker.py):
  python3 scripts/issue_trackers.py --list              # перечень разделов
  python3 scripts/issue_trackers.py --report 2          # тело раздела 2 в stdout (issue-режим)

Полные тела разделов в режиме файла собирает ediny_treker.py
(tela_trekerov: bez_prozy + REZHIM_FAYLA — без лимита GitHub). Каждое
тело начинается HTML-комментарием <!-- skynet-tracker:N --> — маркер
раздела N (бывший трекер N). Папка «проблемы/» (единый_трекер.md +
README-индекс) пересоздаётся прогонами воркфлоу ediny-treker.yml;
усечение sobrat_telo() — предохранитель диагностики (--report),
полные данные разделов — без усечения.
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
import master_cycle as mcyc  # noqa: E402 — сбор прогресса единого цикла базы
                                  # (С1–С8 цикл + фундамент Б1–Б3 между С5 и С6; Трекер 12;
                                  # тот же сбор — у реестра
                                  # результаты/_полный_цикл.md; стадии —
                                  # konstanty.py EDINYI_TSIKL)
import fond_bazy as fb  # noqa: E402 — сбор фундамента Б1–Б3 (единый алгоритм):
                                  # null-долг и дубли CAS Трекера 1 (перенос БЕЗ
                                  # изменения алгоритма — одно место логики, F26),
                                  # справочники/материалы/технологии; тот же сбор —
                                  # у master_cycle.py (стадии Б1–Б3)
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
# Управляется из ediny_treker.py (tela_trekerov — полные тела разделов
# единого трекера); диагностический --report остаётся в issue-режиме.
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
# ── хелперы карточек материалов + null-долг + дубли CAS — перенесены в
#    scripts/fond_bazy.py (2026-12-06, единый алгоритм 17): одно место
#    логики (F26), потребители импортируют; подсчёт — fb.sobrat_null_dolg
#    и fb.sobrat_dubli_cas (Трекер 1), тот же сбор — у master_cycle.py
#    (стадии Б1–Б3 реестра единого цикла) ──
from fond_bazy import (  # noqa: E402,F401 — ре-экспорт имён (потребители ниже)
    BLOKI_SVOISTV,
    GABARITY_V_PRICHINE_RE,
    IZDELIYA_V_PRICHINE_RE,
    NET_DANNYH_RE,
    VARIANT_NAMED_KEYS,
    material_bez_chisel,
    mono_bez_poly,
    ne_zapolneno,
    osoznanno_nezapolneno,
    poly_bez_mono,
    prichina_gabaritov,
    prichina_izdeliya,
    prichina_net_dannyh,
    schisla,
    status_of,
    variant_bez_ceny,
    variant_bez_dannyh,
)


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
    """Шапка тела раздела: маркер, назначение, метка обновления, правила.

    В режиме файла (раздел единого трекера) вместо issue-шапки —
    заголовок файла полного списка. Побочный эффект (обоих режимов):
    фиксирует SSYLKA_SPISKA для хвостов «… ещё K» clip() этого трекера —
    shapka() начинает каждый build.
    """
    global SSYLKA_SPISKA
    imya_fayla = f"{PAPKA_PROBLEM}/единый_трекер.md"
    if REZHIM_FAYLA:
        SSYLKA_SPISKA = None      # файл и есть полный список — ссылки не нужны
        return "\n".join([
            f"<!-- skynet-tracker:{nomer} — раздел единого трекера: "
            f"полный список проблемных файлов (бывший трекер {nomer}) -->",
            "",
            f"# {opisanie}",
            "",
            "> **Полный список файлов с проблемами: без усечения и без прозы —**",
            "> **только списки, таблицы и короткие статусы.**",
            "> Раздел единого трекера (замена файла трекер-N, директива",
            "> 2026-12-08); пояснения и порядок работ — в дайджесте единого",
            "> трекера. Пересоздаётся `scripts/ediny_treker.py` (воркфлоу",
            "> «Единый трекер базы» коммитит файл в main); вручную не",
            "> редактировать — правки затираются.",
            f"> **Метка генерации:** {METKA_OTCHETA}",
            "",
        ])
    SSYLKA_SPISKA = (f"[`{imya_fayla}`]"
                     f"(https://github.com/{REPO_GH}/blob/{VETKA_SS}/"
                     f"{PAPKA_PROBLEM}/единый_трекер.md)")
    lines = [
        f"<!-- skynet-tracker:{nomer} -->",
        "",
        f"> **{opisanie}**",
        "> Раздел единого трекера (бывший трекер; дайджест — issue",
        "> «Единый трекер базы», маркер skynet-tracker:13).",
        f"> **Последнее обновление:** {METKA_OTCHETA}",
        f"> **Полные данные — файл {SSYLKA_SPISKA}**",
        "> (разделы «Трекер 0–12», без усечения и без прозы).",
        "",
        "**Правила ведения** (диагностический вывод --report; рабочий",
        "**трекер — единый):**",
        *["- " + p for p in pravila],
        "",
        f"_Отчёт сформирован `scripts/issue_trackers.py` (библиотека разделов) "
        f"{METKA_OTCHETA}; генерация единого трекера — воркфлоу "
        f"«Единый трекер базы» (ediny-treker.yml)._",
        "",
    ]
    return "\n".join(lines)


PRAVILA = [
    "не закрывать и не переименовывать issue — воркфлоу пересоздаст его заново;",
    "не снимать метку «трекер» (защита от close-all-issues);",
    "метка «трекер обновлён …» — дата-время последнего обновления, ставится автоматикой при каждом прогоне (сняли — вернётся при следующем);",
    "обсуждение — в комментариях; тело перезаписывается автоматически;",
    "полные данные всех разделов — единый трекер проблемы/единый_трекер.md (разделы «Трекер 0–12»: списки, таблицы, статусы — без прозы и без лимитов тел issues);",
    "починили карточку — изменения попадут в отчёт при следующем запуске воркфлоу;",
    "правила для ИИ (коммиты и диагностика CI): требования к ии/правила_коммитов.md — маркеры пропуска CI ([skip ci] и варианты) в ручных коммитах и заголовках PR запрещены; фильтр branches: списком работает, строковая форма ain] (без скобки) была мёртвым push-триггером четырёх сборщиков — исправлена 2026-12-06, различать парсером, а не rg; выводы о триггерах — только по Actions API.",
    "правила для ИИ (полнота состава изделий — очередь Трекера 2): требования к ии/правила_полноты_состава.md — сверка перечня материалов И технологий изделия с внешним источником (веб-поиск teardown/BOM), ОТ ПОЛНОГО ПЕРЕЧНЯ ИСТОЧНИКА (подтверждение существующего BOM без перечня источника — не сверка); статус «проверено» — только после фактической сверки, с источником, датой и охватом «материалы_и_технологии»; упущенный материал = упущенная неделимая часть, упущенная технология = упущенная запись технологии_частей; упущенное без карточки → карточка (разделы 3.1/3.3) + часть/запись.",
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

    # ── 0.3 id ↔ имя файла (плоская зона) и тип ↔ префикс id ──
    # Анализ трекеров 2026-12-06 (П1): проверка «id ↔ папка» осталась от
    # вложенной структуры (подсистема/изделие/часть/_index.md, до
    # уплощения 2026-12-04) — в плоской зоне папка у всех карточек одна
    # («изделия»), и проверка срабатывала на все 749 карточек (749 ложных
    # задач). Заменена конвенцией плоской зоны «id ↔ имя файла»:
    #   изделие → id `izdelie_<стем>`;
    #   часть и сборка → id `часть_<изделие>_<имя>` из файла
    #   `<изделие>_часть_<имя>.md` (первое «_часть_» — граница
    #   «изделие|имя»; сборки следуют конвенции частей — сверено на 100 %
    #   карточек: 190 + 554 + 5).
    ras = []
    for c in b.zone("реальные данные/материалы"):
        if c["id"] and c["id"] != f"material_{c['path'].stem}":
            ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ `material_{c['path'].stem}`")
    for c in b.zone("реальные данные/изделия"):
        if not c["id"] or c["тип"] not in TIPY_UZLOV:
            continue
        stem = c["path"].stem
        # id ↔ имя файла по конвенции плоской зоны (v11.1)
        if c["тип"] == "изделие":
            if c["id"] != f"izdelie_{stem}":
                ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ `izdelie_{stem}`")
        elif c["id"] != "часть_" + stem.replace("_часть_", "_", 1):
            ras.append(f"- `{c['rel']}`: id `{c['id']}` ≠ `часть_` из `{stem}` "
                       "(конвенция `<изделие>_часть_<имя>.md`)")
        # тип должен соответствовать префиксу id (изделие↔izdelie_, часть↔часть_)
        if c["тип"] == "изделие" and c["id"].startswith("часть_"):
            ras.append(f"- `{c['rel']}`: тип `изделие`, а id `{c['id']}` — часть без декомпозиции")
        if c["тип"] == "часть" and c["id"].startswith("izdelie_"):
            ras.append(f"- `{c['rel']}`: тип `часть`, а id `{c['id']}` — изделие")
    parts.append("## 3. Рассинхрон: id ↔ имя файла (плоская зона), тип ↔ префикс id\n")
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

    # ── дубли по CAS (запрос пользователя 2026-12-06): одна субстанция —
    #    одна карточка. Подсчёт — scripts/fond_bazy.py sobrat_dubli_cas
    #    (перенос 2026-12-06 без изменения алгоритма; тот же сбор — у
    #    master_cycle.py, стадия Б2); здесь — только рендеринг ──
    dc = fb.sobrat_dubli_cas(real)
    dubli_cas, lishnih = dc["dubli_cas"], dc["lishnih"]

    # ── дубли-заглушки веществ (остаточный долг записи 3 «проблемы/
    #    нерешенные проблемы.md», партия 26 2026-12-17): аудит встроен
    #    повторяющимся механизмом фонда Б2 — fond_bazy.py
    #    sobrat_dubli_zaglushek (тот же сбор — у master_cycle.py, стадия
    #    Б2); здесь — только рендеринг ──
    dz = fb.sobrat_dubli_zaglushek(real)
    dubli_zaglushki = dz["dubli"]

    # ── вещества без CAS — обязанность чистых классов (запрос владельца
    #    2026-12-17 из «проблемы/нерешенные проблемы.md»: «нигде не
    #    проверяется в едином трекере (некоторые вещества обязаны иметь
    #    кас)»): сбор — scripts/fond_bazy.py sobrat_veschestva_bez_cas
    #    (тот же сбор — у master_cycle.py, стадия Б2; извлечение CAS —
    #    хелпер _cas_fm, одно место логики — «каскод ищется 2 раза»);
    #    здесь — только рендеринг ──
    bvc = fb.sobrat_veschestva_bez_cas(real)
    veshestva_bez_casa = bvc["ochered"]

    # ── заполненность значений полей (директива пользователя 2026-12-02):
    #    null — незаполнено; не заполняемое поле несёт причину СВОИМ
    #    ЗНАЧЕНИЕМ — «не заполняется по причине: <причина>». Подсчёт —
    #    scripts/fond_bazy.py sobrat_null_dolg (перенос 2026-12-06 без
    #    изменения алгоритма — одно место логики, F26; тот же сбор — у
    #    master_cycle.py, стадия Б2); здесь — только рендеринг ──
    nd = fb.sobrat_null_dolg(real)
    zap_b, null_b, prich_b = nd["zap_b"], nd["null_b"], nd["prich_b"]
    zap_p, null_p, prich_p = nd["zap_p"], nd["null_p"], nd["prich_p"]
    netd_b, netd_p, netd_karty = nd["netd_b"], nd["netd_p"], nd["netd_karty"]
    izd_b, izd_p, izd_karty = nd["izd_b"], nd["izd_p"], nd["izd_karty"]
    gab_b, gab_p, gab_karty = nd["gab_b"], nd["gab_p"], nd["gab_karty"]
    blok_polya, karty_null = nd["blok_polya"], nd["karty_null"]
    zap_vsego, null_vsego = nd["zap_vsego"], nd["null_vsego"]
    netd_vsego, izd_vsego = nd["netd_vsego"], nd["izd_vsego"]
    gab_vsego, prich_vsego = nd["gab_vsego"], nd["prich_vsego"]
    otsl_vsego = nd["otsl_vsego"]

    parts.append("## Сводка\n")
    parts.append(table(
        ["Показатель", "Значение"],
        [["Карточки материалов (реальные данные)", len(real)],
         ["Фантастические материалы", len(fant)],
         ["ИИ-обёртки (работа и и)", len(obor)],
         ["Незаполненные (пустой_шаблон + заглушка)", len(nezapoln)],
         ["Пара моно↔поли без ответа (раздел 3.1)",
          f"поли без моно — {len(bez_mono)}; моно без поли — {len(bez_poly)}"],
         ["Варианты без блоков данных (авто-варианты F5)", avto_var],
         ["Только качественные данные (без чисел)", kachestv],
         ["Незаполненные поля (null без причины — директива 2026-12-02)",
          f"{null_vsego} null / {prich_vsego} с причиной / "
          f"заполненность {100 * zap_vsego // max(otsl_vsego, 1)} % "
          f"({len(karty_null)} карточек)"],
         ["Причины «нет данных» — искать другие источники (директива 2026-12-03)",
          f"{netd_vsego} полей в {len(netd_karty)} карточках"],
         ["Причины «изделие/габариты части» — переписать на вещество/вариант "
          "(директива 2026-12-06)",
          f"изделие — {izd_vsego} полей ({len(izd_karty)} карточек); "
          f"форма/габариты — {gab_vsego} полей ({len(gab_karty)} карточек)"],
         ["Дубли по CAS — слить в одну карточку (запрос 2026-12-06)",
          f"{len(dubli_cas)} групп ({lishnih} лишних карточек; имена → "
          f"названия, формы → структурные_варианты)"],
         ["Дубли-заглушки веществ — аудит (запись 3 «нерешенные "
          "проблемы.md», остаточный долг закрыт 2026-12-17)",
          f"{len(dubli_zaglushki)} из {dz['provereno_zaglushek']} "
          f"заглушек ({dz['provereno_kartochek']} заполненных "
          "карточек проверено)"],
         ["Вещества без CAS — классы чистых веществ (запрос владельца "
          "2026-12-17)",
          f"{len(veshestva_bez_casa)} карточек без номера; "
          f"{bvc['smesey_vne_proverki']} смесей (сплав/композит) — вне "
          "проверки"],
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
                     "в виде пустого шаблона. Ссылки из BOM изделий и "
                     "технологий закроет ближайший прогон конвейера карточек "
                     "`card-pipeline.yml` (sync_materials.py, джоба `lists`); "
                     "ссылки из `используемые_материалы` "
                     "реализаций (изменение 2026-12-09 — зона добавлена в сбор "
                     "обратных ссылок) автоматически НЕ создаются: часть — "
                     "вещества под другим именем (алиас — ALIASES), часть — "
                     "устройства, ошибочно попавшие в поле материалов "
                     "(курирование: карточка по разделу 3.1, алиас или правка "
                     "поля/используемые_изделия; Т03 — критический).\n")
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
        "ниже). Выполнять по `алгоритмы/00_единый_алгоритм.md` "
        "(раздел 2 — этапы верификации; раздел 3.1 — материал).\n")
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
        "`алгоритмы/00_единый_алгоритм.md (раздел 3.1)` (структурные_варианты — Этап 2).\n")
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
        "производителей — `алгоритмы/00_единый_алгоритм.md (раздел 3.1)` (источники и "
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
        "из `алгоритмы/00_единый_алгоритм.md (раздел 3.1)` (Шаг 3: matweb, NIMS, "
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

    # ── причины, ссылающиеся на изделие или габариты части (директива
    #    пользователя 2026-12-06) ──
    parts.append("## Причины, ссылающиеся на изделие или габариты "
                 "части — переписать на вещество/вариант\n")
    parts.append(
        "Директива (2026-12-06): причина незаполнения поля материала "
        "объясняет ВЕЩЕСТВО (анизотропия монокристалла, хрупкая керамика — "
        "K_Ic, жидкость/газ) либо ВАРИАНТ формы (структурные_варианты, "
        "форма_поставки: плёнка/лист/порошок), но НЕ материал-в-изделии: "
        "«компонент герметизирован корпусом», «в приборе», «на уровне "
        "устройства», «посадкой держателя», «в ячейке/батарее» — материал "
        "в другом изделии без этого корпуса, свойство материала от "
        "изделия не зависит; «тонкая пластина 0.355 мм», «лист 25 мкм», "
        "«слой 10–100 нм» — габариты есть свойство ЧАСТИ изделия, не "
        "материала (у того же материала в другом изделии — другие "
        "габариты). Канонические замены: свойство конструкции → «свойство "
        "конструкции узла, не материала» (без деталей конкретного "
        "изделия); физика формы → от ВАРИАНТА (HV: толщина образца "
        "≥ 1.5× диагонали отпечатка — ISO 6507, плёнки — наноиндентирование; "
        "Charpy: образец 10×10×55 мм, субразмеры от 2.5×10 мм — ASTM E23/"
        "ISO 148; растяжение плёнок <1 мм — ASTM D882); физика вещества — "
        "как есть (без слов о форме выпуска и части). CAS-номер "
        "идентифицирует вещество независимо от формы выпуска — форма не "
        "аргумент для cas: null. Ниже — карточки с причинами-«изделие» и "
        "причинами-«габариты части»: переписать причину на вещество/"
        "вариант либо заполнить поле значением с источником (партиями, "
        "как причины-«нет данных»; не ошибка линтера).\n")
    if izd_karty or gab_karty:
        if izd_karty:
            rows_izd = sorted(
                ((stem, {p for s in po_blokam.values() for p in s})
                 for stem, po_blokam in izd_karty.items()),
                key=lambda x: (-len(x[1]), x[0]))
            stroki_izd = [
                f"- `{stem}` — {len(polya)} полей: "
                + ", ".join(f"`{p}`" for p in sorted(polya))
                for stem, polya in rows_izd]
            parts.append("**Использование в изделии "
                         "(компонент/корпус/прибор/ячейка):**")
            parts.append("\n".join(stroki_izd))
            parts.append("")
        if gab_karty:
            rows_gab = sorted(
                ((stem, {p for s in po_blokam.values() for p in s})
                 for stem, po_blokam in gab_karty.items()),
                key=lambda x: (-len(x[1]), x[0]))
            stroki_gab = [
                f"- `{stem}` — {len(polya)} полей: "
                + ", ".join(f"`{p}`" for p in sorted(polya))
                for stem, polya in rows_gab]
            parts.append("**Форма выпуска/габариты части (тонкая "
                         "пластина/лист/слой N мкм):**")
            parts.append("\n".join(stroki_gab))
            parts.append("")
        itogi = []
        if izd_vsego:
            tops_i = ", ".join(
                f"`{k}` ({izd_p[k]})"
                for k in sorted(izd_p, key=lambda k: -izd_p[k])[:10])
            itogi.append(f"изделие — {izd_vsego} полей в "
                         f"{len(izd_karty)} карточках (топ полей: {tops_i})")
        if gab_vsego:
            tops_g = ", ".join(
                f"`{k}` ({gab_p[k]})"
                for k in sorted(gab_p, key=lambda k: -gab_p[k])[:10])
            itogi.append(f"форма/габариты — {gab_vsego} полей в "
                         f"{len(gab_karty)} карточках (топ полей: {tops_g})")
        parts.append("**Итого: " + "; ".join(itogi) + ".**\n")
    else:
        parts.append("Причин-«изделие/часть» нет — все значения-причины "
                     "сформулированы от вещества или варианта формы.\n")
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
        "`алгоритмы/00_единый_алгоритм.md (раздел 3.1)` (экономика варианта).\n")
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
        "по `алгоритмы/00_единый_алгоритм.md (раздел 3.7)` или заменить "
        "на `null`, если источник — энциклопедический (Wikipedia и т.п.).\n")
    parts.append(f"Карточек с заглушкой: **{len(gruppy_trev)}**.\n")
    parts.append("\n".join(clip([f"- `{c['path'].stem}`" for c in gruppy_trev],
                                15, "материалов")))
    parts.append("")

    # ── пара моно↔поли: вариант без ответа о втором (раздел 3.1, этап 2) ──
    rows5 = [f"- `{c['path'].stem}` ({c['fm'].get('класс') or '—'})" for c in bez_mono]
    rows6 = [f"- `{c['path'].stem}` ({c['fm'].get('класс') or '—'})" for c in bez_poly]
    parts.append("## Пара моно↔поли — вариант без ответа о втором\n")
    parts.append(
        "Правило (раздел 3.1, этап 2 — ВЗАИМНОЕ): если у материала есть моно- или "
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

    # ── дубли по CAS (запрос пользователя 2026-12-06): одна субстанция —
    #    одна карточка; синонимы — пополняемое поле «названия» ──
    parts.append("## Дубли по CAS — одна субстанция в нескольких карточках (слить)\n")
    parts.append(
        "Запрос (2026-12-06): материал имеет один CAS-номер, но разные названия "
        "приводят к разным карточкам (оксид алюминия — глинозём — корунд — "
        "сапфир: CAS 1344-28-1). Директива: одна субстанция — ОДНА карточка; "
        "имена-синонимы — пополняемое поле `названия` (рус/англ пары, "
        "минеральные имена, торговые марки, марки/сорта, формулы); структурные "
        "формы — `структурные_варианты` той же карточки (сапфир — монокристалл "
        "α-Al₂O₃ там же, где поликристалл), продуктовые формы — `форма_поставки` "
        "варианта. Слияние партиями: каноническая карточка получает варианты, "
        "названия и источники дубля, BOM-ссылки перенаправляются (алиас — "
        "`ALIASES` в `scripts/baza.py`, импорт — `sync_materials.py`), карточка-дубль удаляется "
        "(прецедент партии 1: cp-ti → 7440-32-6, 2026-12-06). Новые дубли "
        "не создаёт `check_cards.py`: одно имя (стем файла или элемент "
        "«названия») в 2+ карточках с РАЗНЫМ cas — ошибка линтера; один и тот "
        "же cas — долг этого раздела, НЕ ошибка линтера (партиями, как "
        "причины-«нет данных»). Проверено веб-поиском (2026-12-06): "
        "сапфир/корунд/глинозём — один CAS 1344-28-1 (CAS Common Chemistry: "
        "Alumina); Epon 828 — DGEBA, CAS 25068-38-6 (Westlake Epoxy); CP-Ti — "
        "титан, CAS 7440-32-6 (American Elements); Sylgard 184 — PDMS "
        "(Darwin Microfluidics); UHMWPE — полиэтилен, CAS 9002-88-4 "
        "(Goodfellow); сплав 1100 — ≥99 % Al, CAS 7429-90-5 (Metal Mart); "
        "VMQ — силиконовая резина, CAS 63394-02-5 (Chemnet); одно- и "
        "многостенные УНТ — один CAS 308068-56-6 (TCI/Amer. Elements).\n")
    if dubli_cas:
        rows_d = [
            f"- CAS `{cas}` — {len(stems)} карточки: "
            + ", ".join(f"`{s}`" for s in stems)
            for cas, stems in sorted(dubli_cas.items(),
                                     key=lambda kv: (-len(kv[1]), kv[0]))]
        parts.append("\n".join(rows_d))
        parts.append("")
        parts.append(f"**Итого: {len(dubli_cas)} групп дублей — "
                     f"{sum(len(v) for v in dubli_cas.values())} карточек "
                     f"(лишних: {lishnih}).**\n")
    else:
        parts.append("Дублей по CAS нет — одна субстанция, одна карточка.\n")
    parts.append("")

    # ── дубли-заглушки веществ — повторяющийся аудит (остаточный долг
    #    записи 3 «проблемы/нерешенные проблемы.md», партия 26
    #    2026-12-17): закрыт встроением в фонд Б2 (fond_bazy.py
    #    sobrat_dubli_zaglushek — прогон с каждым пересозданием трекера;
    #    тот же сбор — у master_cycle.py, стадия Б2); здесь — рендеринг ──
    parts.append("## Дубли-заглушки веществ — повторяющийся аудит (заглушка совпадает с заполненной карточкой)\n")
    parts.append(
        "Аудит дублей-заглушек (запись 3 «проблемы/нерешенные "
        "проблемы.md», партия 25 — инцидент «sic», партия 26 — полный "
        "аудит; остаточный долг «аудит не встроен повторяющимся "
        "механизмом» закрыт 2026-12-17): заглушка сверяется с "
        "заполненными карточками по правилам партии 26 — CAS, H1-стем, "
        "формула (включая гидраты «·»), нормализованное имя/транслит, "
        "токен составного H1-стема. Сбор — `scripts/fond_bazy.py "
        "sobrat_dubli_zaglushek` (раз в цикл трекера — каждый прогон "
        "воркфлоу «Единый трекер базы» и ночная цепочка реестров; "
        "инцидент партии 25: короткий стем «sic» не резолвился в "
        "карточку `409-21-2` — sync_materials создал дубль-заглушку; "
        "партия 26 — «mgb2» → `12007-25-9`). Найденный дубль — "
        "КАНДИДАТ: закрытие — алиас `ALIASES` в `scripts/baza.py` + "
        "удаление заглушки + регенерация списков/реестров тем же коммитом "
        "(граница автоматизации 1.4: скрипт собирает факт, сессия "
        "проверяет сущность и решает).\n")
    if dubli_zaglushki:
        rows_dz = [
            f"- `{st}` — " + "; ".join(f"{pravilo} → `{ct}`"
                                           for pravilo, ct in hits)
            for st, hits in dubli_zaglushki]
        parts.append("\n".join(rows_dz))
        parts.append("")
        parts.append(f"**Итого: {len(dubli_zaglushki)} дублей-заглушек "
                     f"({dz['provereno_zaglushek']} заглушек × "
                     f"{dz['provereno_kartochek']} заполненных проверено).**\n")
    else:
        parts.append(
            "Дублей-заглушек нет — все заглушки истинные пробелы "
            f"({dz['provereno_zaglushek']} заглушек × "
            f"{dz['provereno_kartochek']} заполненных карточек проверено "
            "правилами партии 26).\n")
    parts.append("")

    # ── вещества без CAS — обязанность чистых классов (запрос владельца
    #    2026-12-17): рендеринг очереди проверки обязанности ──
    parts.append("## Вещества без CAS — проверка обязанности (классы чистых веществ)\n")
    parts.append(
        "Запрос владельца (2026-12-17, «проблемы/нерешенные "
        "проблемы.md»: «нигде не проверяется в едином трекере "
        "(некоторые вещества обязаны иметь кас)»: карточки материалов "
        "классов ЧИСТЫХ веществ обязаны нести номер CAS либо "
        "причину-обоснование в комментарии поля — смеси «сплав»/"
        "«композит» вне проверки (директива CAS 2026-12-06: "
        "обоснование смесей/сплавов без номера живёт в комментарии "
        "поля; CAS идентифицирует вещество независимо от формы "
        "выпуска). Сбор — `scripts/fond_bazy.py "
        "sobrat_veschestva_bez_cas` (извлечение CAS — единый хелпер "
        "`_cas_fm`, одно место логики: запрос «каскод ищется 2 раза» "
        "закрыт тем же коммитом; тот же сбор — у master_cycle.py, "
        "стадия Б2). Закрытие очереди — номер CAS веб-поиском либо "
        "причина-обоснование в комментарии поля (растворы "
        "электролитов, товарные смеси, марки без номера — честная "
        "пометка, не выдумывать номер).\n")
    if veshestva_bez_casa:
        rows_bc = [f"- `{st}` — класс «{kl}»" for st, kl in veshestva_bez_casa]
        parts.append("\n".join(rows_bc))
        parts.append("")
        parts.append(f"**Итого: {len(veshestva_bez_casa)} карточек без CAS "
                     f"классов чистых веществ; {bvc['smesey_vne_proverki']} "
                     "смесей (сплав/композит) — вне проверки.**\n")
    else:
        parts.append(
            "Веществ без CAS нет — все карточки чистых классов несут "
            "номер либо причину.\n")
    parts.append("")

    # ── порядок работ (анализ трекеров 2026-12-06, П2): явная
    #    последовательность очередей — по образцу трекеров 5/8/9/10/11/12;
    #    в проблемы/-выжимки не попадает (bez_prozy) — методология
    #    живёт в теле issue ──
    parts.append("## Порядок работ\n")
    parts.append(
        "1. **Дубли по CAS — первыми** (запрос 2026-12-06): слияние меняет "
        "состав карточек и гасит чужие очереди — Т03 Трекера 11 "
        "(имена-призраки в `используемые_*` — стемы слитых карточек; плюс "
        "`ALIASES` в `scripts/baza.py`, импорт — `sync_materials.py`) и «альтернативы» Трекера 9 "
        "(заполнять после слияния, не до). Партии по прецеденту cp-ti → "
        "`7440-32-6`.\n"
        "2. **Причины-«изделие/габариты»** (директива 2026-12-06) — "
        "переписать на вещество/вариант: 160 полей «изделие» (61 карточка) "
        "+ 97 полей «форма/габариты» (53 карточки).\n"
        "3. **null-долг** — блокирующая очередь Б2 единого цикла "
        "(директива 2026-12-07, уточнение 2026-12-10: прогноз по материалу "
        "с null-свойствами невозможен — гейт КАНДИДАТА С7; кандидаты "
        "с заполненными парами обрабатываются, не дожидаясь глобального "
        "нуля; до нуля null-долга Б2 не считается закрытой); закрывать "
        "по блокам свойств (механические — крупнейший), внутри блока — "
        "карточки с наибольшим числом null первыми (сверху списка "
        "раздела); числа из источников, незаполняемое — значением-причиной "
        "(директива 2026-12-02), без причин-«нет данных» (директива "
        "2026-12-03).\n"
        "4. Сверка: `python3 scripts/issue_trackers.py --report 1`; после "
        "коммитов воркфлоу пересоздаст этот трекер.\n")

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
        "список для контроля. Чинить по `алгоритмы/00_единый_алгоритм.md (раздел 3.2)` "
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
        "пояснения — в соседние поля записи (`алгоритмы/00_единый_алгоритм.md (раздел 3.2)`, "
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
        "избыточен; несущие/защитные части — «нет» с причиной (раздел 3.2, "
        "этап 3a). Сверху — корпуса (korpus/case/package/enclosure в id).\n")
    parts.append(f"Неделимых частей без поля: **{len(bez_otbras)}**.\n")
    parts.append("\n".join(clip(
        [f"- `{c['id']}` — `{c['rel']}`" for c in bez_otbras], 15, "частей"))
        if bez_otbras else "Поле заполнено у всех неделимых частей.")
    parts.append("")

    # ── v11.1: полнота_состава — очередь сверки с внешним источником ──
    # (доп. 2026-12-06: материалы И технологии, от перечня источника;
    # охват — редакция правил: «материалы»/без поля — пересверка) ──
    bez_polnoty = [c for c in izd
                   if c["fm"].get("дочерние_части")
                   and "полнота_состава" not in c["fm"]]
    bez_polnoty.sort(key=lambda c: str(c["id"]))
    tolko_materialy = [c for c in izd
                       if isinstance(c["fm"].get("полнота_состава"), dict)
                       and str(c["fm"]["полнота_состава"].get("статус")) == "проверено"
                       and str(c["fm"]["полнота_состава"].get("охват") or "материалы")
                       != "материалы_и_технологии"]
    tolko_materialy.sort(key=lambda c: str(c["id"]))
    parts.append("## Полнота состава (v11.1, доп. 2026-12-06) — очередь сверки с источником\n")
    parts.append(
        "`полнота_состава` (опц., верхний уровень): сверка полного перечня "
        "МАТЕРИАЛОВ И ТЕХНОЛОГИЙ изделия с внешним источником (веб-поиск "
        "teardown/BOM) — ОТ ПОЛНОГО ПЕРЕЧНЯ ИСТОЧНИКА (анти-циркулярность: "
        "подтверждение существующего BOM без перечня источника — не сверка) "
        "— упущенный материал = упущенная неделимая часть, упущенная "
        "технология = упущенная запись технологии_частей; упущенное без "
        "карточки в базе → карточка (разделы 3.1/3.3) + часть/запись "
        "(декомпозиция не ограничена существующими карточками). Правила — "
        "требования к ии/правила_полноты_состава.md (статус «проверено» — "
        "только после фактической сверки, с источником, датой и охватом "
        "«материалы_и_технологии»).\n")
    parts.append(f"Изделий с декомпозицией без поля: **{len(bez_polnoty)}** "
                 "(приоритет — изделия с публичными teardown/спецификациями); "
                 f"сверены только по материалам (охват «материалы» или без "
                 f"поля — редакция до 2026-12-06): **{len(tolko_materialy)}** — "
                 "пересверка по текущей редакции (материалы и технологии, от "
                 "перечня источника).\n")
    parts.append("\n".join(clip(
        [f"- `{c['id']}` — `{c['rel']}`" for c in bez_polnoty], 20,
        "изделий"))
        if bez_polnoty else "Сверка зафиксирована у всех изделий с "
        "декомпозицией.")
    if tolko_materialy:
        parts.append("")
        parts.append("Пересверка (охват «материалы» / без поля):\n")
        parts.append("\n".join(clip(
            [f"- `{c['id']}` — `{c['rel']}`" for c in tolko_materialy], 20,
            "изделий")))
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

    # ── порядок работ (анализ трекеров 2026-12-06, П2): явная
    #    последовательность — по образцу трекеров 5/8/9/10/11/12; в
    #    проблемы/-выжимки не попадает (bez_prozy) ──
    parts.append("")
    parts.append("## Порядок работ\n")
    parts.append(
        "1. **Отбрасывание при интеграции** (очередь раздела; корпуса — "
        "сверху списка) — несущие/защитные части — «нет» с причиной "
        "(раздел 3.2, этап 3a).\n"
        "2. **Полнота состава** (очередь раздела) — сверка с внешним "
        "источником (веб-поиск teardown/BOM) — материалы И технологии, от "
        "полного перечня источника; первыми — изделия с публичными "
        "teardown/спецификациями; статус «проверено» — только после "
        "фактической сверки, с охватом «материалы_и_технологии» (правила "
        "полноты состава; охват «материалы»/без поля — пересверка).\n"
        "3. Обе очереди — стадия С5 полного цикла (Трекер 12): порядок "
        "стадий — «Следующий шаг» реестра `результаты/_полный_цикл.md`; "
        "зависимости не обходить (С5 раньше С6).\n"
        "4. Сверка: `python3 scripts/issue_trackers.py --report 2`; после "
        "коммитов воркфлоу пересоздаст этот трекер.\n")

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
                 "нет карточки даже в виде пустого шаблона (ближайший прогон конвейера "
                 "карточек `card-pipeline.yml`, джоба `lists`, создаст шаблоны "
                 "автоматически — см. Трекер 1). "
                 "Ссылки из `используемые_материалы` реализаций (изменение "
                 "2026-12-09 — зона добавлена в сбор обратных ссылок) "
                 "автоматически не создаются: курировать — карточка по разделу "
                 "3.1, алиас (ALIASES) или правка поля/используемые_изделия "
                 "(Т03 — критический).\n")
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

    # ── обозначения стандартов в карточках без карточки-справочника
    #    (запись 9 «проблемы/нерешенные проблемы.md», закрыта 2026-12-17):
    #    очередь кандидатов жила только в комментариях issue №3375 и
    #    терялась при вытеснении комментариев; теперь — повторяющийся
    #    аудит (как аудит дублей-заглушек записи 5): сбор —
    #    scripts/fond_bazy.py _upomyanutye_standarty (тот же сбор — у
    #    master_cycle.py, стадия Б1); здесь — только рендеринг. Сверка —
    #    по стему и «семейству» обозначения (год/издание отброшены,
    #    части сохранены); кандидаты — упомянуты вне зоны стандартов
    #    (заглушки по п. 5.1 правил коммитов, заполнение — конвейер
    #    3.6); эквиваленты — упомянуты в телах карточек стандартов
    #    (ISO 15156≈NACE MR0175 — сверять, не дубли) ──
    up_st = fb.sobrat_dannye(b)["детально"]["упомянутые_стандарты"]
    kand = up_st["kandidaty"]
    ekv = up_st["ekvivalenty"]
    parts.append("")
    parts.append("## 6. Обозначения стандартов в карточках без карточки (кандидаты Б1 + эквиваленты)\n")
    parts.append(
        "Обозначения (ГОСТ/ISO/IEC/ASTM/DIN/EN/SAE/AMS/MIL/MS/IEEE/IS/GB), "
        "упомянутые в тексте карточек (поля + тела), для которых нет "
        "карточки в `реальные данные/стандарты/` — сверка по семейству "
        "обозначения (год/издание не считаются различием: «ГОСТ 5520-79» ≈ "
        "«ГОСТ 5520»; части считаются: «ISO 9141-2» ≠ «ISO 9141»). "
        "Кандидаты — создать заглушку по п. 5.1 правил коммитов (минимум "
        "обозначение + «долг поиска» в теле), полное заполнение — конвейер "
        "раздела 3.6; эквиваленты в телах карточек стандартов — сверить "
        "при заполнении, не дубли (префикс DIN EN ≡ EN). Очередь "
        "пересоздаётся с каждым прогоном трекера — больше не живёт в "
        "комментариях issue (запись 9 «нерешенные проблемы.md» закрыта "
        "2026-12-17).\n")
    parts.append(f"**Кандидатов: {len(kand)}. Эквивалентов: {len(ekv)}.**\n")
    rows6 = []
    for s, v in sorted(kand.items(), key=lambda kv: -sum(kv[1].values())):
        ist = sorted(v, key=lambda k: -v[k])
        rows6.append(f"- `{s}` — {sum(v.values())} упоминаний в {len(v)} карточках: "
                     + ", ".join(f"`{k}`" for k in ist[:4])
                     + ("…" if len(ist) > 4 else ""))
    parts.append("\n".join(rows6) if rows6
                 else "Упоминаний без карточек нет — все обозначения "
                      "резолвятся в карточки стандартов.")
    if ekv:
        parts.append("")
        rows6e = []
        for s, v in sorted(ekv.items(), key=lambda kv: -sum(kv[1].values())):
            rows6e.append(f"- `{s}` — {sum(v.values())} упоминаний в телах "
                          f"{len(v)} карточек стандартов: "
                          + ", ".join(f"`{k}`" for k in sorted(v)[:4]))
        parts.append("Эквиваленты в телах карточек стандартов (сверять, "
                     "не дубли):\n")
        parts.append("\n".join(rows6e))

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
    parts.append("- `card-pipeline.yml` (конвейер карточек; пуш карточек в "
                 "main): джоба `fix-cards` — check_cards.py --fix, джоба "
                 "`lists` — sync_materials.py создаёт пустые шаблоны материалов "
                 "→ generate_lists.py перегенерирует 14 списков → коммит "
                 "`[skip ci]`;\n"
                 "- `nightly-registries.yml` (ночная цепочка реестров, 23:00 "
                 "Омска): `результаты/_линт_долг.md` — полный реестр "
                 "линт-долга по категориям (основа раздела «Трекер 5»);\n"
                 "- `ediny-treker.yml` (этот трекер): после конвейера, "
                 "по расписанию (00:30 Омска) и вручную пересоздаёт единый "
                 "трекер (дайджест + полные данные разделов 0–12);\n"
                 "- `close-all-issues.yml`: закрывает все issues, кроме "
                 "помеченных метками «трекер» (единый трекер) и «взаимосвязь» "
                 "(задачи соизменений R1–R12) — их ведут свои воркфлоу.")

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
    # результаты/_линт_долг.md от ночной цепочки реестров)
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
                 "(этот раздел и отчёт только категоризуют его вывод);\n"
                 "- `card-pipeline.yml` (конвейер карточек, джоба "
                 "`fix-cards`) — автоисправление формата (--fix, коммит в "
                 "main) и сигнал «остались ручные ошибки» (job падает);\n"
                 "- `nightly-registries.yml` (ночная цепочка реестров, джоба "
                 "`lint-dolg`) — полный реестр "
                 "`результаты/_линт_долг.md` (все файлы по категориям, маркер "
                 "счётчиков, динамика, коммит `[skip ci]`);\n"
                 "- `ediny-treker.yml` — этот раздел единого трекера "
                 "(обновляется при пуше карточек — workflow_run после "
                 "конвейера, ежедневно 00:30 и вручную).")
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
    # протоколы пересмотра (запись 19): пара с датами ≠ может быть
    # подтверждена реестром «проблемы/протоколы_пересмотров.md» —
    # статус «покрыто протоколом», не нарушение
    rows = []
    narusheniy = 0
    pokrytyh_z1 = 0
    for sh, alg in sorted(dm.SHABLON_ALGORITM.items()):
        pa = f"алгоритмы/{alg}"
        dsh, dal = daty.get(sh, ""), daty.get(pa, "")
        if not dsh or not dal:
            status = "нет git-даты (не запушен)"
        elif dal < dsh:
            prot = dm.pokryto_protokolom(root, "звено1", sh, pa)
            if prot:
                pokrytyh_z1 += 1
                status = f"покрыто протоколом пересмотра ({prot[:10]}) — правки не требуются"
            else:
                narusheniy += 1
                # анализ прежде соизменения (директива 2026-12-08): в статусе —
                # ЧТО изменилось в новейшей стороне (коммиты после даты старой)
                komity = "; ".join(dm.chto_izmenilos(root, sh, top=2))
                status = ("**алгоритм не пересматривался** после изменения "
                          "шаблона" + raznica(dsh, dal)
                          + (f"; что изменилось: {komity}" if komity else ""))
        elif dsh < dal:
            prot = dm.pokryto_protokolom(root, "звено1", pa, sh)
            if prot:
                pokrytyh_z1 += 1
                status = f"покрыто протоколом пересмотра ({prot[:10]}) — правки не требуются"
            else:
                narusheniy += 1
                komity = "; ".join(dm.chto_izmenilos(root, pa, top=2))
                status = ("**шаблон не пересматривался** после изменения "
                          "алгоритма" + raznica(dal, dsh)
                          + (f"; что изменилось: {komity}" if komity else ""))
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
                 "ЛЮБОЙ стороны обязывает пересмотреть вторую. **Анализ "
                 "прежде соизменения (директива 2026-12-08):** сначала "
                 "проанализируйте, ЧТО изменилось (коммиты — в статусе "
                 "каждой пары) и какие взаимосвязи это затрагивает, и только "
                 "потом соизменяйте; пересмотр без правок подтверждается "
                 "конкретным выводом анализа (что именно проверено и почему "
                 "правки не требуются) в комментарии соизменения — волна "
                 "равных дат без анализа (инцидент c4382b571) — заглушка. "
                 "Сравнение — до секунд, поэтому даты показаны до минут.\n")
    parts.append(table(["шаблон", "изменён", "алгоритм", "изменён",
                        "статус звена"], rows))
    parts.append("\nНарушений звена: "
                 + ("**нет** — все пары синхронизированы"
                    if narusheniy == 0
                    else f"**{narusheniy}** из {len(rows)} — по каждой паре: "
                         f"СНАЧАЛА анализ (что изменилось — коммиты в статусе; "
                         f"какие взаимосвязи затронуты), потом соизменение "
                         f"или конкретный вывод «правки не требуются, "
                         f"потому что …» (директива 2026-12-08 — анализ "
                         f"прежде соизменения; волна равных дат без "
                         f"анализа — заглушка)")
                 + (f" Покрыто протоколами пересмотра: {pokrytyh_z1} "
                    f"(реестр `{dm.PUT_PROTOKOLOV}` — запись 19: пересмотр "
                    f"без правок без волны)." if pokrytyh_z1 else ""))
    parts.append("")
    # ── 6.2 алгоритмы ↔ скрипты (звено 2, оба направления) ──
    rows = []
    narusheniy = 0
    pokrytyh_z2 = 0
    for alg, skripty in sorted(dm.ALGORITM_SKRIPTY.items()):
        pa = f"алгоритмы/{alg}"
        for skr in sorted(skripty):
            dal, dsk = daty.get(pa, ""), daty.get(skr, "")
            if not dal or not dsk:
                status = "нет git-даты (не запушен)"
            elif dsk < dal:
                prot = dm.pokryto_protokolom(root, "звено2", pa, skr)
                if prot:
                    pokrytyh_z2 += 1
                    status = f"покрыто протоколом пересмотра ({prot[:10]}) — правки не требуются"
                else:
                    narusheniy += 1
                    komity = "; ".join(dm.chto_izmenilos(root, pa, top=2))
                    status = ("**скрипт не пересматривался** после изменения "
                              "алгоритма" + raznica(dal, dsk)
                              + (f"; что изменилось: {komity}" if komity else ""))
            elif dal < dsk:
                prot = dm.pokryto_protokolom(root, "звено2", skr, pa)
                if prot:
                    pokrytyh_z2 += 1
                    status = f"покрыто протоколом пересмотра ({prot[:10]}) — правки не требуются"
                else:
                    narusheniy += 1
                    komity = "; ".join(dm.chto_izmenilos(root, skr, top=2))
                    status = ("**алгоритм не пересматривался** после изменения "
                              "скрипта" + raznica(dsk, dal)
                              + (f"; что изменилось: {komity}" if komity else ""))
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
                 "вторую — **сначала анализ, что изменилось (коммиты — в "
                 "статусе пары), потом соизменение** (директива 2026-12-08; "
                 "пересмотр без правок — конкретный вывод «правки не "
                 "требуются, потому что …»). Начальная карта — пары с "
                 "однозначной реализацией: "
                 "списки → `generate_lists.py`, взаимосвязи → "
                 "`dependency_map.py`; 00 — универсальный конвейер (не один "
                 "файл), 01–10 реализуются конвейером в целом — пары "
                 "добавляются в карту по мере фиксации реализаций.\n")
    parts.append(table(["алгоритм", "изменён", "скрипт", "изменён",
                        "статус звена"], rows))
    parts.append("\nНарушений звена: "
                 + ("**нет** — все пары синхронизированы"
                    if narusheniy == 0
                    else f"**{narusheniy}** из {len(rows)} — по каждой паре: "
                         f"СНАЧАЛА анализ (что изменилось — коммиты в статусе; "
                         f"какие взаимосвязи затронуты), потом соизменение "
                         f"или конкретный вывод «правки не требуются, "
                         f"потому что …» (директива 2026-12-08 — анализ "
                         f"прежде соизменения; волна равных дат без "
                         f"анализа — заглушка)")
                 + (f" Покрыто протоколами пересмотра: {pokrytyh_z2} "
                    f"(реестр `{dm.PUT_PROTOKOLOV}` — запись 19: пересмотр "
                    f"без правок без волны)." if pokrytyh_z2 else ""))
    parts.append("")

    # ── 6.3 шаблоны → скрипты-потребители (R11, сквозное звено линии) ──
    rows = []
    pokrytyh_r11 = 0
    for sh in sorted(dm.SHABLON_SKRIPTY):
        potreb = dm.SHABLON_SKRIPTY[sh]
        starye = [skr for skr in potreb
                  if daty.get(sh, "") and daty.get(skr, "")
                  and daty[skr] < daty[sh]]
        pokrytye = [skr for skr in starye
                    if dm.pokryto_protokolom(root, "R11", sh, skr)]
        pokrytyh_r11 += len(pokrytye)
        starye = [skr for skr in starye if skr not in pokrytye]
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
    pokrytyh_r12 = 0
    for wf in sorted(wf_na_skripty):
        skripty = sorted(wf_na_skripty[wf])
        noveye = [s for s in skripty
                  if daty.get(wf, "") and daty.get(s, "")
                  and daty[s] > daty[wf]]
        pokrytye = [s for s in noveye
                    if dm.pokryto_protokolom(root, "R12", s, wf)]
        pokrytyh_r12 += len(pokrytye)
        noveye = [s for s in noveye if s not in pokrytye]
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
    pokryto_r7_vsego = 0
    for sh, zony in sorted(dm.TEMPLATY_ZONY.items()):
        kart = sorted({r for z in zony for r in dm.kartochki_zony(root, z)})
        d_sh = daty.get(sh, "")
        stalevshie_vse = sorted(r for r in kart
                               if d_sh and daty.get(r, "") and daty[r] < d_sh)
        pokrytye = [r for r in stalevshie_vse
                    if dm.pokryto_protokolom(root, "R7", sh, r)]
        pokryto_r7_vsego += len(pokrytye)
        stalevshie = [r for r in stalevshie_vse if r not in pokrytye]
        podtverzhdeno = len(kart) - len(stalevshie) - len(pokrytye) \
            - sum(1 for r in kart if not daty.get(r, ""))
        spisok_ust.extend((sh, r) for r in stalevshie)
        rows.append([f"`{sh.split('/')[-1]}`", d(sh), str(len(kart)),
                     str(podtverzhdeno), str(len(pokrytye)),
                     str(len(stalevshie))])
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
                       "покрыто протоколом", "не пересматривалось"], rows))
    if pokryto_r7_vsego:
        parts.append(f"\nПокрыто протоколами пересмотра (запись 19): "
                     f"{pokryto_r7_vsego} карточек — подтверждены реестром "
                     f"`{dm.PUT_PROTOKOLOV}` (свежесть пары без волны).")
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


def razdely_tela(text: str) -> list[str]:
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


def net_razdely_kartochki(zona: str, sh: dict, fm: dict,
                          text: str) -> tuple[list[str], set[str]]:
    """Трекер 7 §4: отсутствующие разделы тела карточки против шаблона
    зоны + множество условно исключённых разделов (аннотации шаблона
    «Только для …» — обязательность зависит от данных карточки).
    ЕДИНОЕ место логики для build_7 (рендер Трекера 7 §4) и
    master_cycle.py (маршрутизация текстового долга §4 по зонам в
    стадии конвейера — директива владельца 2026-12-17: «трекер 7 пункт 4
    нужно не просто перенести в б2 а разделить по нескольким шагам в
    зависимости в каком каталоги нашли незаполненность», запись 24
    «проблемы/нерешенные проблемы.md»). Возвращает (net_razd, uslovnye)."""
    razdely = razdely_tela(text)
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
    return net_razd, uslovnye_razd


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
        # ожидаемые ключи — объединение с шаблоном типа предка.
        # 2026-12-17 (аудит реальности, запись владельца, issue №3375):
        # в зоне «работа и и/изделия» второй класс — ПОЛНЫЕ ИИ-сборки
        # «по собственному замыслу» без предка (SkyNet-LegActuator,
        # SkyNet-PowerBackpack, halve, tsa — перемещены из «реальные
        # данные/изделия») — сверяются по шаблону типа, как карточки
        # реальных данных: части/сборки — вне сверки (плоский v9), изделия —
        # шаблон_изделия (обязательные поля, версия, разделы тела).
        # Различие классов — по наличию поля «предок».
        sh_tip_predka = None
        ii_sbornka = False
        if zona.startswith("работа и и/"):
            ii_sbornka = zona == "работа и и/изделия" and "предок" not in fm
            tip_predka = str(fm.get("тип") or "")
            if ii_sbornka:
                # ИИ-сборка: части/сборки — плоский v9-формат — вне сверки;
                # изделие — полная карточка по шаблону изделия
                if tip_predka in ("часть", "сборка"):
                    st[zona]["вне_сверки"] += 1
                    continue
                imja_tipa = "шаблон_изделия.md"
                put_tipa = root / "шаблоны" / imja_tipa
                if put_tipa.exists():
                    sh_tip_predka = razbor_shablona(put_tipa)
                    sh = sh_tip_predka   # полная замена шаблона зоны
            else:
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
        # разделы тела (с условными исключениями) — ЕДИНОЕ место логики
        # net_razdely_kartochki (используется и master_cycle.py —
        # маршрутизация текстового долга §4 по зонам, директива
        # владельца 2026-12-17, запись 24 «нерешенные проблемы.md»)
        net_razd, uslovnye_razd = net_razdely_kartochki(zona, sh, fm, text)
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
                and str(vers) != str(sh["версия_схемы"]) \
                and not (sh_tip_predka
                         and sh_tip_predka["версия_схемы"] not in (None, "", "None")
                         and str(vers) == str(sh_tip_predka["версия_схемы"])):
            # 2026-12-14 (волна С0): обёртки §12.7 живут по ДВУМ шаблонам —
            # зоны (ии-улучшения v11.0) и типа предка (изделие v11.1 для
            # копий частей/обёрток-изделий); поля уже сверяются по
            # объединению ключей обоих шаблонов — версия карточки законна,
            # если совпадает с ЛЮБЫМ из них (дельты — по шаблону зоны,
            # копии частей — по шаблону изделия).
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
    parts.append(
        "Долг ТЕКСТОВОЙ части карточки, не ошибка данных и не соизменение.\n"
        "Записи 23 и 24 «проблемы/нерешенные проблемы.md» закрыты 2026-12-17:\n"
        "§4 НЕ входит в очередь С0 и разделяется ПО ЗОНАМ в стадии конвейера\n"
        "(материалы — Б2, изделия — С4, стандарты — Б1, технологии — Б3,\n"
        "реализации — С6 — директива владельца: «разделить по нескольким\n"
        "шагам в зависимости в каком каталоги нашли незаполненность»);\n"
        "очереди по зонам — разделы стадий реестра единого цикла и сводка ниже.\n")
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
                 "`алгоритмы/00_единый_алгоритм.md (раздел 3.1)` (Этап 2);\n"
                 "- копии реализаций (результаты/модели/**) приводятся к шаблону "
                 "перегенерацией, оригиналы — редактированием;\n"
                 "- `ediny-treker.yml` — пересоздаёт единый трекер вместе с "
                 "этим разделом (пуш карточек в main, ежедневно 23:20 по "
                 "Омску — UTC+6, ручной запуск).")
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
         "title": "Трекер 12 — Единый цикл базы: фундамент Б1–Б3 + полный цикл С1–С8",
         "build": lambda b, r: build_12(b)},
}


# ═════════════════════════ ТРЕКЕР 8 — моно↔поли согласованность ═════════════════════════
# Правила согласования пар моно↔поли (веб-поиск 2026-12-03) и константы
# MP_ZERKALO/MP_INVARIANT/MP_MONO_GE + хелперы mp_* — перенесены в
# scripts/fond_bazy.py (2026-12-09, аудит «все очереди трекера — в
# оптимальные стадии»: сбор sobrat_mono_poli() — ОДНО место логики F26
# для этого раздела и очереди Б2 единого цикла; формулировки и допуски
# не менялись — verbatim).


def build_8(b: Baza) -> str:
    zagolovok = ("Трекер 8 — моно↔поли: инварианты и направления свойств "
                 "(согласование пар вариант↔вариант внутри карточек)")
    parts = [shapka(8, "mono-poli", zagolovok, PRAVILA)]
    real = b.zone("реальные данные/материалы")
    fant = b.zone("фантастические данные/материалы")

    # сбор — fond_bazy.sobrat_mono_poli (одно место логики F26; та же
    # очередь — стадия Б2 единого цикла; формулировки и допуски verbatim)
    d_mp = fb.sobrat_mono_poli(real + fant)
    r_zerkalo = d_mp["zerkalo"]      # §1 химия не зеркальна
    r_napravl = d_mp["napravl"]      # §2 моно < поли (теплопроводность/окисление/цена)
    r_pogran = d_mp["pogran"]        # §2а моно < поли в пределах 10 % (погранично)
    r_pogran_ok = d_mp["pogran_ok"]  # §2а источники сверены (маркер в комментарии поля)
    r_invar = d_mp["invar"]          # §3 инварианты (Tпл/Cp/Моос/Пуассон)
    r_plotn = d_mp["plotn"]          # §4 плотность вне допуска
    r_plotn_ok = d_mp["plotn_ok"]    # §4 объяснено пористостью/сортаментом
    r_radiaciya = d_mp["radiaciya"]  # §5 радиация ≥ 2
    r_prochn = d_mp["prochn"]        # §6 прочность против направления класса

    ch = (f"Проверено пар: **{d_mp['pary']}** (реальных — "
          f"{d_mp['pary'] - d_mp['pary_fant']}; "
          f"фантастических — {d_mp['pary_fant']}).\n")
    ch += (f"Согласовано полностью: **{d_mp['pary'] - len({x.split(chr(96))[1] for x in (r_zerkalo + r_napravl + r_invar + r_plotn + r_radiaciya + r_prochn)})}** пар.\n")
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
                 "«нет данных» — заполнить свойства карточек. Таблица сгруппирована "
                 "по (изделие, часть, материал, прогноз) — альтернативы с общим "
                 "прогнозом одним списком (всего кандидатов — "
                 f"**{len(kandidaty)}**); полный плоский перечень — "
                 "`результаты/_ии_улучшения_изделий.md`. **Кандидат ≠ "
                 "готовое улучшение**: отбор и физическое обоснование — "
                 "разделы 4.10 (этап 3) и 3.10; реестр — "
                 "`результаты/_ии_улучшения_изделий.md` "
                 "(`scripts/ai_improvements.py`).\n")
    if kandidaty:
        parts.append("| Изделие | Часть | Материал | Прогноз | Альтернативы |")
        parts.append("|---|---|---|---|---|")
        # ревизия 2026-12-18 (запись 3 «проблемы/нерешенные проблемы.md»):
        # группировка (изделие, часть, материал, прогноз) → альтернативы
        # списком — рендер без повторения id изделия/части на каждой строке
        # (было 1971 строка, стало 629 групп; данные полны — все кандидаты)
        gruppy: dict[tuple[str, str, str, str], list[str]] = {}
        for k in kandidaty:
            kluch = (k["изделие"], k["часть"], k["материал"], k["прогноз"])
            gruppy.setdefault(kluch, []).append(k["альтернатива"])
        kand_rows = [
            f"| `{izd}` | {chast} | `{mat}` | {prog} | "
            + f"{len(alts)}: " + ", ".join(f"`{a}`" for a in alts) + " |"
            for (izd, chast, mat, prog), alts in sorted(gruppy.items())]
        parts.append("\n".join(clip(kand_rows, 300, "групп кандидатов")))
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
    # 2026-12-15 (fix, issue №3375): пометка «есть альтернативы» и приоритет
    # очереди — материалы, ОБЛАДАЮЩИЕ полем «альтернативы» (стемы ключей
    # с_полем): заполнение значимых_параметров такой записи сразу даёт
    # прогноз кандидата. Прежнее объединение ЗНАЧЕНИЙ полей помечало
    # материалы, являющиеся чьими-то альтернативами (al_6061-t6 — 91 запись),
    # у которых собственного поля нет и прогноз не разблокируется; материалы
    # с полем (koh_aqueous, ionogel, pu-238, karbon, fr4, low_iron_glass,
    # 9002-88-4, 7429-90-5…) оставались без пометки — противоречие с
    # заголовком очереди.
    s_altami9 = {pathlib.Path(rel).stem for rel in d["с_полем"]}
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
    parts.append("1. Блокирующее предусловие С7 (директива 2026-12-07): "
                 "null-долг свойств материалов — очередь Б2 Трекера 12 "
                 "(закрывается партиями по Трекеру 1): без заполненных "
                 "свойств прогноз — «нет данных по значимым», сравнение "
                 "«альтернатив» без свойств — фантазия; сначала null-долг, "
                 "затем шаги ниже.")
    parts.append("2. Заполнить поле «альтернативы» у материалов из очереди "
                 "раздела 1 — по разделу «Аналоги и заменители» карточки "
                 "(сущности базы в бэктиках; карточки нет — заглушку создаст "
                 "`sync_materials.py`, §15a.2).")
    parts.append("3. Заполнить значимые_параметры неделимых частей из очереди "
                 "раздела 5 (параметры материала, значимые в этой части, + "
                 "направление улучшения) — прогноз раздела 2 стартует с "
                 "«улучшение».")
    parts.append("4. Отобрать кандидата и обосновать физически — "
                 "`алгоритмы/00_единый_алгоритм.md` (разделы 4.10 — отбор "
                 "и обёртка, 3.10 — обёртка §12.7).")
    parts.append("5. Создать обёртку §12.7 в `работа и и/изделия/…` по "
                 "разделу 3.10 единого алгоритма; зеркало списка — тем же коммитом.")
    parts.append("6. Сверка: `python3 scripts/ai_improvements.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 9`.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 10 — реализации моделей ═════════════════════════
def build_10(b: Baza) -> str:
    """Тело Трекера 10: проценты выполнения реализаций моделей (realizations)."""
    zagolovok = ("Трекер 10 — реализации моделей: процент выполнения каждой "
                 "модели (expected_subsystems × подсистемы_покрыты; конвейер "
                 "создания — раздел 4.9 единого алгоритма, запрос 2026-12-04)")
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
        f"**{s['_покрытий_функций']}**; моделей с разбором канона до устройств "
        f"(канон_изделия): **{s['_моделей_с_каноном']}**, из них с expected "
        f"без опоры на канон (пересборка — раздел 8): "
        f"**{s['_expected_без_канона_моделей']}** "
        f"({s['_expected_без_канона_подсистем']} expected-подсистем).\n")
    parts.append(
        f"Привязка карточек к канонным устройствам (изменение 2026-12-09, "
        f"запрос пользователя: «одна фантастическая часть модели может "
        f"соответствовать набору из нескольких реальных изделий»: "
        f"канонных устройств **{s['_канонных_устройств']}**, покрыто "
        f"привязками **{s['_канонных_покрыто']}**; карточек с полем "
        f"реализует_канонное_изделие: **{s['_карточек_с_привязкой']}** из "
        f"**{s['_карточек']}**; привязок вне канона: "
        f"**{s['_привязок_вне_канона']}** — раздел 9.\n")

    # ── 1. процент выполнения по моделям ──
    parts.append("## 1. Процент выполнения по моделям\n")
    parts.append("Процент = |подсистемы_покрыты ∩ expected_subsystems| / "
                 "|expected_subsystems| × 100 — только по машиночитаемым полям "
                 "карточек (вычисляется `scripts/realizations.py`; вручную не "
                 "заполняется — F26). Очередь работ (раздел 4.9, этап 1): "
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
    parts.append("Что искать (раздел 4.9, этапы 2–5): полный канон модели "
                 "и реальные кандидаты на каждую непокрытую подсистему; "
                 "покрытие фиксируется `подсистемы_покрыты` карточки реализации "
                 "(раздел 3.5), обратная ссылка — в карточке модели тем же "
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
                 "заполнить канон по разделу 3.4 единого алгоритма (веб-поиск всех подсистем "
                 "модели по произведениям; раздел 4.9, этап 2).\n")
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
                 "expected_subsystems (раздел 3.5): значение вне перечня — "
                 "опечатка или несверенный канон, процент по нему не растёт. "
                 "Сначала expected (раздел 3.4), потом покрытие.\n")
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
                 "(раздел 3.5: подсистемы_покрыты — поле фиксации покрытия).\n")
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
                 "карточкой. Заполнение — Трекер 1 (раздел 3.1); приоритет — "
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
                 f"карточки, раздел 3.5): оценка — ИИ-решение, автоматически "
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

    # ── 8. очередь: expected без опоры на канон (изменение 2026-12-09) ──
    parts.append("## 8. Очередь: expected_subsystems без опоры на канон_изделия\n")
    parts.append("Изменение 2026-12-09 (запрос пользователя: «expected_subsystems "
                 "жёсткий лимит, а должен определяться из найденных "
                 "фантастических изделий»): expected выводится из канонных "
                 "изделий (разделы 3.4 и 4.2), стартовый набор типа (F80) — "
                 "ориентир. Пересборка — веб-поиск канона до устройств "
                 "(иерархия источников 2.3.1); полный список — реестр "
                 "`результаты/_реализации_моделей.md`, раздел 10.\n")
    s_bez_kan = [m for m in modeli if m["expected_без_канона"]]
    if s_bez_kan:
        parts.append(f"Моделей с expected без опоры на канон: "
                     f"**{s['_expected_без_канона_моделей']}** "
                     f"(expected-подсистем: **{s['_expected_без_канона_подсистем']}**; "
                     f"моделей с разбором канона: {s['_моделей_с_каноном']}).\n")
        parts.append("| Модель | expected без опоры на канон | Канонных подсистем |")
        parts.append("|---|---|---:|")
        rows = [f"| `{m['id']}` | "
                + ", ".join(f"`{p}`" for p in m["expected_без_канона"])
                + f" | {len(m['канон_подсистемы'])} |" for m in s_bez_kan]
        parts.append("\n".join(clip(rows, 40, "моделей")))
    else:
        parts.append("Все expected-подсистемы моделей с разбором канона "
                     "подтверждены канонными изделиями.")
    parts.append("")

    # ── 9. канонные устройства без реального покрытия (изменение 2026-12-09) ──
    parts.append("## 9. Канонные устройства без реального покрытия\n")
    parts.append("Одна фантастическая часть может соответствовать набору из "
                 "нескольких реальных изделий: карточка реализации несёт "
                 "`реализует_канонное_изделие` — точную строку из канон_изделия "
                 "базовой модели; несколько карточек с одной строкой — набор "
                 "изделий, карточка с набором используемых изделий — сборка "
                 "(разделы 3.5 и 4.9, этапы 4–5). Очередь: канонные устройства, "
                 "на которые не ссылается ни одна карточка — полный список в "
                 "реестре `результаты/_реализации_моделей.md`, раздел 11.\n")
    s_bez_pokrytiya = [m for m in modeli if m["канон_не_покрыто"]]
    if s_bez_pokrytiya:
        parts.append("| Модель | Канонных устройств | Покрыто | Без покрытия |")
        parts.append("|---|---:|---:|---:|")
        rows = [f"| `{m['id']}` | {m['канонных_устройств']} | "
                f"{len(m['канон_покрыто'])} | {len(m['канон_не_покрыто'])} |"
                for m in s_bez_pokrytiya]
        parts.append("\n".join(clip(rows, 40, "моделей")))
    else:
        parts.append("Все канонные устройства моделей покрыты привязками "
                     "карточек (или канон не разобран — раздел 3).")
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Заполнить expected_subsystems моделей из очереди раздела "
                 "3 — канон по веб-поиску (разделы 3.4 и 4.9, этап 2); без "
                 "перечня процент неопределим.")
    parts.append("2. Взять модель с минимальным процентом (раздел 1); для "
                 "непокрытых подсистем (раздел 2) — кандидаты: сначала база "
                 "(`реальные данные/изделия/` — плоская зона), затем веб-поиск "
                 "(раздел 4.9, этап 4).")
    parts.append("3. Покрытие фиксировать `подсистемы_покрыты` карточки "
                 "реализации по разделу 3.5 единого алгоритма; обратная ссылка в карточке "
                 "модели — тем же коммитом.")
    parts.append("4. ⊆-нарушения раздела 4 — сначала expected (раздел 3.4), "
                 "потом покрытие; опечатки — правкой карточки.")
    parts.append("5. Очередь раздела 8 — пересборка expected из канона "
                 "(модели, где стартовый набор типа не подтверждён "
                 "канонными устройствами): сначала веб-поиск канона до "
                 "устройств, потом корректировка expected (канон расширяет — "
                 "раздел 3.4, этап 2, п. 4).")
    parts.append("6. Очередь раздела 9 — канонные устройства без реального "
                 "покрытия: при создании/итерации реализации привязать "
                 "карточку полем реализует_канонное_изделие (точная строка "
                 "из канон_изделия модели; одна фантастическая часть — "
                 "набор реальных изделий: несколько карточек с одной "
                 "строкой или одна карточка-сборка).")
    parts.append("7. Итерации улучшения созданной реализации — раздел 4.10 "
                 "и 10 (реестр `результаты/_ии_улучшения_изделий.md`).")
    parts.append("8. Сверка: `python3 scripts/realizations.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 10`.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 11 — требования к реализациям ═════════════════════════
def build_11(b: Baza) -> str:
    """Тело Трекера 11: соответствие реализаций моделей требованиям Т01–Т12."""
    zagolovok = ("Трекер 11 — требования к реализациям моделей: соответствие "
                 "Т01–Т12 (критерий + метод + допуск + категория; конвейер — "
                 "раздел 4.11 единого алгоритма, запрос 2026-12-04)")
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
        "категориям (раздел 4.11, этап 4).\n")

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
    parts.append("Σ масса_kg карточек КАЖДОГО варианта (промышленный; "
                 "ии-улучшенный — части, сборочный корень-обёртка вне Σ: "
                 "его масса = Σ частей) ≤ "
                 f"физика_канон.масса_kg × 1.5; в таблице — вариант с "
                 "наибольшей Σ (нарушение — любой вариант сверх предела); "
                 f"без канонной массы допуск "
                 f"неопределим — очередь канона, Трекер 10 раздел 3 "
                 f"(моделей с каноном: {s['_моделей_канон']}).\n")
    if d["модели"]:
        parts.append("| Модель | Канон, кг | Σ варианта, кг | Вариант | Предел, кг | Статус |")
        parts.append("|---|---:|---:|---|---:|---|")
        rows = [f"| `{m['модель']}` | {m['канон_kg']:g} | {m['сумма_kg']:g} | "
                f"{m['вариант']} | {m['предел_kg']:g} | "
                f"{'ok' if m['ok'] else 'ПРЕВЫШЕН'} |"
                for m in d["модели"]]
        parts.append("\n".join(clip(rows, 25, "моделей")))
    else:
        parts.append("Моделей с канонной массой нет — сначала канон "
                     "(раздел 3.4, Трекер 10 раздел 3).")
    parts.append("")

    parts.append("## Порядок работ\n")
    parts.append("1. Критические (раздел 2): Т03 — имена-призраки в "
                 "`используемые_*` (`si`, `copper`, `aluminum`, `peek`, "
                 "`poliimid`, …) чинить дополнением `ALIASES` в "
                 "`scripts/sync_materials.py` или правкой ссылок на "
                 "канонические карточки (не карточками-заглушками); Т12 — "
                 "обратные ссылки в карточках моделей; Т02 — ⊆-нарушения "
                 "(сначала expected, раздел 3.4).")
    parts.append("2. Высокие (раздел 3): Т01 — оценка доли функций модели "
                 "с обоснованием (ИИ-решение по полю `функции` модели); "
                 "Т04 — метаданные.вариант + блок §12.7 у ии-улучшенных; "
                 "Т05 — массы с источником.")
    parts.append("3. Средние (раздел 4): Т06 — энергия/тепло; Т08 — ресурс "
                 "(computed_from или число ≥ 60); Т07 — превышения Σ масс "
                 "(легче кандидаты или пересверка канона).")
    parts.append("4. Низкие (раздел 5): Т09–Т11 — вместе с верификацией "
                 "карточки (раздел 2: извлечено → верифицировано).")
    parts.append("5. Сверка: `python3 scripts/check_requirements.py --check` "
                 "(реестр) и `python3 scripts/issue_trackers.py --report 11`; "
                 "после коммитов воркфлоу пересоздаст реестр и этот трекер.")
    parts.append("")
    return sobrat(parts)


# ═════════════════════════ ТРЕКЕР 12 — единый цикл базы ═════════════════════════
def build_12(b: Baza) -> str:
    """Тело Трекера 12: единый цикл базы — фундамент Б1–Б3 + полный цикл
    С1–С8 + Б1–Б3, метрики и очереди (единый алгоритм, запросы "
    2026-12-06/07)."""
    zagolovok = ("Трекер 12 — единый цикл базы: конвейер "
                 "С0→С1→С2→С3→С6→С4→С5→Б2→С7→С8→Б1→Б3 (С0 — соизменения, "
                 "бывшие Трекеры 6 и 7 — директива 2026-12-14; С6 — сразу "
                 "после С3: реализации — главный продукт базы, спрос "
                 "(реализации) ведёт снабжение (пул С4 и декомпозицию С5); "
                 "Б1/Б3 — последние, справочные) — конвейер — "
                 "единый алгоритм — алгоритмы/00_единый_алгоритм.md "
                 "(история порядков: 2026-12-05/06/07/09 — «Порядок работ» "
                 "ниже и konstanty.py)")
    parts = [shapka(12, "polnyi-cikl", zagolovok, PRAVILA)]
    d = mcyc.sobrat_dannye(b)
    s = d["сводка"]

    parts.append(
        f"Стадий: **{len(d['стадии'])}** (конвейер: С0 соизменения + цикл С1–С8 "
        f"+ фундамент; порядок — директива 2026-12-14: "
        f"{'→'.join(st['id'] for st in d['стадии'])} "
        f"(С0 — бывшие Трекеры 6 и 7, С6 — после С3, Б1/Б3 — последние "
        f"справочные), `konstanty.py: EDINYI_TSIKL`); моделей: **{s['_моделей']}** "
        f"(средний процент {s['_средний_процент']}%, полный цикл прошли "
        f"**{s['_моделей_полный_цикл']}**); **следующий шаг: "
        f"{s['_следующий_шаг']}**. Снимок фундамента: стандартов "
        f"{s['_standardov']} (висячих ссылок {s['_visyachih_na_standarty']}), "
        f"групп {s['_grupp']} (висячих {s['_visyachih_na_gruppy']}), "
        f"материалов {s['_materialov']} (cas заполнен "
        f"{s['_cas_zapolnen']}, без номера {s['_cas_bez_nomera']}; "
        f"null-долг свойств {s['_null_dolg_poley']} полей — блокирующая "
        f"очередь Б2: без заполненных свойств корректное выполнение С7 "
        f"невозможно (директива 2026-12-07; партиями Трекера 1); дублей "
        f"по CAS {s['_dubley_cas_grupp']} групп), "
        f"технологий {s['_tehnologiy']} (висячих "
        f"{s['_visyachih_na_tehnologii']}). Снимок цикла: произведений "
        f"{s['_произведений']} (висячих ссылок {s['_висячих_ссылок']}), "
        f"моделей без expected_subsystems {s['_моделей_без_expected']}, "
        f"с канон_изделия {s['_моделей_с_канон_изделий']} (изделия канона — "
        f"части моделей; без канон_изделия {s['_моделей_без_канон_изделий']} — "
        f"веб-поиск устройств канона; моделей с expected без опоры на канон "
        f"{s['_expected_без_канона_моделей']} "
        f"({s['_expected_без_канона_подсистем']} expected-подсистем) — "
        f"пересборка из канона, изменение 2026-12-09: Трекер 10, раздел 8), "
        f"без канонной массы {s['_моделей_без_канона_массы']} "
        f"(null по канону с обоснованием: "
        f"{s['_моделей_null_канона_массы']}), фантастических материалов "
        f"канона {s['_fant_materialov']}, изделий "
        f"{s['_изделий']} (без декомпозиции {s['_изделий_без_декомпозиции']}, "
        f"частей {s['_частей']}), кандидатов улучшений "
        f"{s['_кандидатов']} (без обёрток {s['_кандидатов_без_обёрток']}), "
        f"нарушений Т01–Т12 **{s['_нарушений']}** (критических — "
        f"{s['_нарушений_критических']}).\n")
    parts.append(
        "Единый цикл (алгоритмы/00_единый_алгоритм.md — запрос 2026-12-06 (гипотеза «все "
        "алгоритмы — части единого» подтверждена — 18 файлов 00–16 "
        "образуют уровни) интегрирует СУЩЕСТВУЮЩИЕ конвейеры в стадии: "
        "Б1 — 06 + 07 (справочники: стандарты, группы — раньше материалов, "
        "F6/F7); Б2 — 01 (материалы; null-долг свойств — БЛОКИРУЮЩАЯ "
        "очередь: без заполненных свойств корректное выполнение С7 "
        "невозможно — директива 2026-12-07; cas-без-номера и дубли CAS — "
        "фоновые потоки Трекера 1 партиями); Б3 — 03 (технологии); "
        "С1 — 08 (произведения); С2 — 04 + 09 + 14 этап 2 (модели, "
        "изделия канона — части моделей на уровне устройств (канон_изделия; "
        "запрос 2026-12-07: состав канона — не только материалы "
        "и технологии), "
        "фантастические материалы канона, expected_subsystems); С3 — 04 "
        "+ 15 (функции и ограничения → допуски Т01/Т07/Т08); С4 — 14 этап "
        "4 + 02 (пул реальных изделий); С5 — 02 (декомпозиция, полнота "
        "состава); С6 — 14 + 05 + 15 (реализация, ворота Т01–Т12 сразу; "
        "прогресс — realizations.py / Трекер 10, соответствие — "
        "check_requirements.py / Трекер 11); С7 — 13 + 10 (ии-улучшения; "
        "ai_improvements.py / Трекер 9); С8 — повторная сборка С6 на "
        "улучшенных изделиях (вариант «ии-улучшенный»; цикл С6→С7→С8 до "
        "сходимости: 100% подсистем + ии-вариант + ноль критических "
        "нарушений). Горизонтали единого алгоритма: 00 (конвейер каждой "
        "карточки), 11 (списки — финальный шаг), 12 (соизменения R1–R12), "
        "качество (Трекеры 5–8 через CI). Реестр прогресса — "
        "`результаты/_полный_цикл.md` (`scripts/master_cycle.py` — стадии "
        "Б1–Б3 собирает `fond_bazy.py`; обновляет воркфлоу «Единый цикл — "
        "реестр стадий Б1–Б3, С1–С8»). Скрипты НЕ выполняют цикл: метрики "
        "и очереди — снимок факта по машиночитаемым полям карточек; работа "
        "стадий (веб-поиск канона, подбор кандидатов, физическое "
        "обоснование) — ИИ-сессия (граница автоматизации — единый алгоритм, "
                 "раздел 1.4).\n")

    # ── 1. сводка по стадиям ──
    parts.append("## 1. Сводка по стадиям\n")
    parts.append("| Стадия | Что делает | Метрики | В очереди |")
    parts.append("|---|---|---|---:|")
    for st in d["стадии"]:
        metriki = "; ".join(f"{k}: {v}" for k, v in st["значения"])
        v_ocheredi = sum(q[2] for q in st["очереди"])
        parts.append(f"| **{st['id']}** {st['стадия']} | {st['шаг']} | "
                     f"{metriki} | {v_ocheredi} |")
    parts.append("")

    # ── 2+. очереди по стадиям ──
    # 2026-12-10 (дедупликация файла единого трекера — запрос пользователя:
    #   «мне кажется что в иссуе "единый трекер" и в файле проблем имеют
    #   большое дубрирование или не оптимальны»; анализ
    #   анализ/2026-12-10_анализ_слияния_воркфлоу.md): в ФАЙЛОВОЙ форме
    #   очереди стадий не рендерятся — 100 % их позиций уже есть в
    #   реестре результаты/_полный_цикл.md (тот же mcyc.sobrat_dannye,
    #   рендер master_cycle.reestr_md — сверка: 1026 из 1026 строк
    #   очередей совпадали дословно) и в тематических разделах «Трекер
    #   1/2/9/10/11» этого же файла; каждый id из очередей Трекера 12
    #   встречался в файле ещё раз (912 из 912). Трекер 12 в файле —
    #   НАВИГАЦИОННЫЙ раздел: сводка по стадиям (с размерами очередей) +
    #   указатели полных списков. Issue-режим (--report 12, диагностика)
    #   очереди рендерит как раньше.
    if REZHIM_FAYLA:
        parts.append("## 2. Очереди стадий — где полные списки\n")
        parts.append(
            "Полные списки очередей — реестр `результаты/_полный_цикл.md`\n"
            "(`scripts/master_cycle.py`, пересоздаётся ночной цепочкой реестров\n"
            "— nightly-registries.yml; разделы «N. <стадия>» с полными перечнями\n"
            "позиций; тот же сбор mcyc.sobrat_dannye — единый источник, F26).\n"
            "Детальные перечни по доменам — тематические разделы этого файла:\n"
            "С1 — произведения (висячие ссылки — Трекер 3); С2/С3 — модели,\n"
            "expected-подсистемы, функции (Трекер 10); С4 — пул изделий;\n"
            "С5 — декомпозиция, неделимые (Трекер 2); Б1 — справочники\n"
            "(Трекер 3); Б2 — материалы, null-долг свойств, CAS (Трекеры 1, 8);\n"
            "Б3 — технологии; С6 — реализации, привязки (Трекер 10);\n"
            "С7 — кандидаты улучшений (Трекер 9); С8 — осиротевшие и каскадная\n"
            "перепроверка (разделы 3–4 дайджеста в шапке этого файла;\n"
            "`python3 scripts/cascade_invalidate.py --report`).\n")
        nomer = 2
    else:
        nomer = 1
        for st in d["стадии"]:
            if not any(q[2] for q in st["очереди"]):
                continue
            nomer += 1
            parts.append(f"## {nomer}. Очередь {st['id']} — {st['стадия']}\n")
            parts.append(f"Шаг: «{st['шаг']}». Алгоритмы стадии: "
                         + ", ".join(f"`{a}`" for a in st["алгоритмы"]) + ".\n")
            for zagolovok_ocheredi, ochered, vsego in st["очереди"]:
                if not vsego:
                    continue
                parts.append(f"### {zagolovok_ocheredi} ({vsego} всего)\n")
                parts.append("\n".join(clip([f"- {x}" for x in ochered],
                                            25, "позиций")))
                parts.append("")

    # ── финальная. полный цикл по моделям ──
    if REZHIM_FAYLA:
        parts.append(f"## {nomer + 1}. Полный цикл по моделям\n")
        parts.append(
            f"Статус цикла («канон» / «в работе» / «повтор С6» / «полный\n"
            f"цикл») по каждой из {len(d['модели'])} моделей — реестр\n"
            "`результаты/_полный_цикл.md` (раздел «Полный цикл по моделям»,\n"
            "тот же сбор mcyc.sobrat_dannye) и раздел «Трекер 10» этого файла;\n"
            "дублирование таблицы здесь устранено 2026-12-10.\n")
    else:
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
    parts.append("1. Открытые задачи [взаимосвязь] (метка «взаимосвязь» — "
                 "соизменения R1–R12; создаёт и закрывает "
                 "file-dependencies.yml) — первоочередная работа каждой "
                 "сессии, прежде стадийных очередей: соизменения не "
                 "накапливаются (директива 2026-12-08); R7 — волна "
                 "свежести карточек зоны сразу после изменения шаблона "
                 "(линия следования одним коммитом: шаблон + алгоритм + "
                 "скрипт + воркфлоу + карточки волной), R10 — правка "
                 "md-ссылок сразу после удаления/переименования файла, "
                 "R11/R12 — пересмотр потребителей тем же коммитом. "
                 "Сверка: `python3 scripts/dependency_map.py --state`.")
    parts.append("2. Прочитать «Следующий шаг» реестра "
                 "`результаты/_полный_цикл.md` — первая стадия в порядке "
                 "EDINYI_TSIKL ("
                 + "→".join(st["id"] for st in d["стадии"])
                 + " — единый алгоритм, раздел 1.1, директива "
                 "2026-12-14: С0 соизменения — прежде контентных стадий; "
                 "С6 — сразу после С3 (спрос ведёт снабжение С4/С5, "
                 "заглушки легальны); Б2 перед С7 — гейт кандидата; "
                 "Б1/Б3 — последние, справочные; история порядков — "
                 "konstanty.py: «Б1→Б3→С1→С8» (голодал цикл, отменён "
                 "2026-12-07) → «С1→С5→Б1→Б3→С6→С8» (2026-12-07) → "
                 "нынешний (2026-12-14)) с непустой очередью; зависимости "
                 "не обходить (С1→С2→С3, С4→С5).")
    parts.append("3. Выполнить стадию по её алгоритмам (столбец "
                 "«алгоритмы»); новые карточки — с источниками (веб-поиск "
                 "канона С1–С3 и кандидатов С4/Б-стадий; каждый кандидат — с "
                 "численными параметрами).")
    parts.append("4. Долги Б2: null-долг свойств — БЛОКИРУЮЩАЯ очередь "
                 "(директива 2026-12-07, уточнение 2026-12-10: прогноз по "
                 "материалу с null-свойствами некорректен — гейт кандидата "
                 "С7, заполненные кандидаты не ждут глобального нуля — "
                 "ai_improvements.py: «нет данных по значимым»; до нуля "
                 "null-долга Б2 не считается закрытой; закрывается партиями "
                 "Трекера 1); cas-без-номера и дубли CAS — фоновые "
                 "(параллельными партиями Трекера 1, не дожидаясь цикла; "
                 "видны в метриках Б2, не блокируют «Следующий шаг»).")
    parts.append("5. Ворота С6/С8 — требования Т01–Т12 (раздел 4.11): "
                 "сразу при создании карточки, не «потом»; порядок "
                 "устранения нарушителей — критический → высокий → "
                 "средний → низкий (Трекер 11).")
    parts.append("6. Сходимость цикла — 100% подсистем модели + "
                 "ии-вариант + ноль критических нарушений; непокрываемое "
                 "по физике — честные «Ограничения» карточки, не "
                 "фантастические кандидаты.")
    parts.append("7. Сверка: `python3 scripts/master_cycle.py --check` "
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

    Файл полного списка (раздел единого трекера, REZHIM_FAYLA) — ЦЕЛИКОМ
    без лимита: лимит 65536 знаков — ограничение ТЕЛА issue GitHub, а не
    файла (до 2026-12-02 срез [:GITHUB_LIMIT] уродовал и файлы: 110 КБ
    байтов ≈ 65К символов кириллицы — списки обрывались на середине).
    Тело issue — с предохранительной отсечкой GITHUB_LIMIT (последний
    рубеж; обычно усечение делает sobrat_telo() ступенями до
    приемлемого размера).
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


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", action="store_true", help="перечень разделов")
    ap.add_argument("--report", type=int, metavar="N",
                    help="тело раздела N в stdout (issue-режим; диагностика — "
                         "полная генерация единого трекера: ediny_treker.py)")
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
            print(f"! Нет раздела {args.report}; см. --list")
            return 2
        print(sobrat_telo(args.report, b, root), end="")
        return 0

    # по умолчанию — все тела в stdout (диагностика; рабочая генерация —
    # ediny_treker.py: единый трекер проблемы/единый_трекер.md)
    for n, t in TRACKERY.items():
        print(f"{'=' * 20} ТРЕКЕР {n} — {t['title']} {'=' * 20}")
        print(sobrat_telo(n, b, root))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): протокол соизменения звена 2 — правка этого скрипта (пометка/порядок очереди значимых = материалы с заполненным полем «альтернативы», были — чьи-то альтернативы) пересмотрена против 00_единый_алгоритм.md (§4.8): алгоритм описывает очереди без семантики внутритрекерной пометки — формулировки не менялись, правки алгоритма не требуются.
# 2026-12-16 (R11, волна С0 — директива полного подбора, issue №3375): пересмотрен против шаблоны/шаблон_материала.md (правка — конвенция заполнения поля «альтернативы»: аналоги без карточек указываются стемами, заглушки §15a.2; стандарты не отсекают ИИ-альтернативы; поля и версия_схемы не менялись) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): протокол соизменения звена 2 — этот скрипт правился в партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)); против 00_единый_алгоритм.md (разделы 2.12 и 1.5): конвейер и CLI согласованы с новой формулировкой — правки алгоритма не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): протокол соизменения звена 2 — этот скрипт правился в партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)); против 00_единый_алгоритм.md (разделы 2.12 и 1.5): конвейер и CLI согласованы с новой формулировкой — правки алгоритма не требуются.
