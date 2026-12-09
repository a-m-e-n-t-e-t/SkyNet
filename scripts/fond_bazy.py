#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-09 (аудит соответствия — запрос пользователя: «проверь полное
#   соответствие алгоритма, скриптов, воркфлоу и трекера, возможно ещё
#   где-то есть не попадающие в единый цикл очереди; если да — исправь»):
#   пересмотрен против расширения baza.collect_material_refs (зона
#   реализаций — используемые_материалы): очередь Б2 «заглушки материалов
#   с обратными ссылками (приоритет заполнения — Трекер 1)» теперь
#   учитывает ссылки из реализаций — КОД не менялся (данные из refs);
#   очередь пересборки С6 («канонные устройства без реального покрытия»)
#   описана в konstanty С6 и вычисляется master_cycle.py (st_s6) тем же
#   коммитом.
# 2026-12-08 (Job ID 565515 «Оптимизация автоматизации» — звено 2
#   «алгоритмы ↔ скрипты», пересмотр против правки §2.10 единого алгоритма):
#   из блока инструкций валидации §2.10 удалена строка несуществующего
#   scripts/pre-commit-hook.py (скрипта нет с 78cd9c161); сбор фундамента Б1–Б3 и CLI от §2.10 не зависят —
#   правки не требуются.

# 2026-12-08 (волна «правильный порядок выполнения» — звено 2 «алгоритмы ↔
#   скрипты»): пересмотрен против алгоритмы/00_единый_алгоритм.md (§10, п. 12)
#   — правки не требуются, потому что: волна изменила только тексты
#   автоматики (issue_trackers.py/ediny_treker.py) и карту звена 2
#   (dependency_map.py); fond_bazy.py собирает стадии Б1–Б3 (без реестра)
#   — затронутых текстов и карт не содержит, контракт sobrat_dannye(b)
#   не менялся.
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
# 2026-12-06 (создание, единый алгоритм — запрос пользователя): «проверь,
#   все ли алгоритмы являются частью единого алгоритма (предположение что
#   да); создай единый алгоритм работы, оптимизируй и улучши его; на основе
#   улучшенного алгоритма пересоздай скрипты, воркфлоу и задачи-трекеры» —
#   гипотеза подтверждена: 18 алгоритмов (00–16) образуют единый алгоритм
#   работы базы (уровни: универсальный конвейер 00 → фундамент Б1–Б3
#   (06/07 → 01/03) → полный цикл С1–С8 (16) → горизонтали (11 списки,
#   12 соизменения, качество — Трекеры 5–8) → управление (трекеры 0–12,
#   реестры, воркфлоу)); пробел «фундамент — только предусловия алгоритма
#   16, не стадии» закрыт стадиями Б1–Б3 (konstanty.py: STADII_FUNDAMENTA,
#   EDINYI_TSIKL). Этот сборщик — фонд стадии фундамента: переносит
#   подсчёт null-долга и дублей по CAS из issue_trackers.py (Трекер 1)
#   ЦЕЛИКОМ без изменения алгоритма (одно место логики — F26), добавляет
#   снимок справочников/материалов/технологий (Б1–Б3) и висячие ссылки
#   на стандарты (пробел Трекера 3: стандарты не отслеживались).
#   Потребители: master_cycle.py (стадии Б1–Б3 реестра единого цикла —
#   импорт sobrat_dannye, как realizations/check_requirements/
#   ai_improvements для С6–С8) и issue_trackers.py (Трекер 1 —
#   sobrat_null_dolg/sobrat_dubli_cas и хелперы; Трекер 12 — через
#   master_cycle). Контракт слоя 3 с документированным отступлением:
#   собственного реестра НЕТ — фундамент отображается в реестре единого
#   цикла (результаты/_полный_цикл.md, master_cycle.py), детальные
#   списки — в Трекерах 1/3 (F26: не дублировать); CLI --check —
#   master_cycle.py --check (проверяет реестр с Б-стадиями).
# 2026-12-07 (директива пользователя): «нулл-долг требуется сделать
#   блокирующим, так как без него невозможно корректное выполнение
#   пункта С7» — проверено по коду ai_improvements.py: prognoz_kandidata
#   сравнивает числовые значения параметров заменяемого материала и
#   «альтернативы» (_znachenie_parametra читает блоки свойств
#   структурных_вариантов); null-свойство → «нет данных по значимым» —
#   прогноз невозможен. ВНЕСЕНО соизменение (одним коммитом с
#   konstanty.py, master_cycle.py, issue_trackers.py, алгоритмами 16/17):
#   null-долг — не только метрика, но и ОЧЕРЕДЬ стадии Б2 (st_b2;
#   блокирует С7 — до нуля null-долга С7 не выполняется); cas-без-номера
#   и дубли по CAS — по-прежнему фоновые потоки (не блокируют).
"""SkyNet — сборщик фундамента базы (единый алгоритм, стадии Б1–Б3).

Фундамент — предпосылки сборки реализаций (запрос 2026-12-07:
внутри цикла, между С5 и С6): справочники (стандарты,
исследовательские группы) → материалы → технологии; заполняется по
ссылкам, собранным стадиями С4–С5 (единый алгоритм, раздел 1.2). Стадии Б1–Б3 (konstanty.py:
STADII_FUNDAMENTA) делают работу фундамента видимой единому циклу:
метрики (снимок факта по машиночитаемым полям карточек) и очереди
(что чинит ИИ-сессия) — как стадии С1–С8.

Перенесено из issue_trackers.py (Трекер 1) без изменения алгоритма:
  • sobrat_null_dolg() — заполненность значений полей (директивы
    2026-12-02/03/06: null — долг; значение-причина — осознанно;
    «нет данных» — долг поиска; причины-«изделие»/«габариты» —
    переписать на вещество/вариант);
  • sobrat_dubli_cas() — дубли по CAS (запрос 2026-12-06: одна
    субстанция — одна карточка);
  • хелперы статусовариантной логики (status_of, ne_zapolneno,
    osoznanno_nezapolneno, prichina_* и др.).

Скрипт НЕ чинит карточки и НЕ имеет собственного реестра: это снимок
ПРОГРЕССА (граница автоматизации — единый алгоритм, раздел 1.4); отображение — реестр
единого цикла (master_cycle.py, стадии Б1–Б3) и Трекеры 1/3
(issue_trackers.py). Идемпотентен: повторный вызов — тот же словарь.

Использование (потребителями слоя 3):
  import fond_bazy as fb
  d = fb.sobrat_dannye(b)            # стадии Б1–Б3 (сводка + списки)
  n = fb.sobrat_null_dolg(real)      # null-долг (Трекер 1, verbatim)
  k = fb.sobrat_dubli_cas(real)      # дубли по CAS (Трекер 1, verbatim)
"""
from __future__ import annotations

import re
from collections import Counter

from baza import Baza  # noqa: F401 — единый скан базы (тип для подсказок)
from konstanty import PRICHINA_NEZAPOLNENIYA, STUB_STATUSES


# ═══════════════════ хелперы карточек материалов ═══════════════════
# Перенесены из issue_trackers.py (2026-12-06, единый алгоритм 17):
# единственное место логики — потребители импортируют (F26).

def status_of(fm: dict) -> str:
    """Статус карточки: метаданные.статус (v10.1) или верхний статус (старый формат)."""
    md = fm.get("метаданные")
    if isinstance(md, dict) and md.get("статус"):
        return str(md["статус"])
    return str(fm.get("статус") or "")


def poly_bez_mono(fm: dict) -> bool:
    """Пара моно↔поли (раздел 3.1, этап 2): поликристаллический вариант
    (существует: да) есть, а монокристаллического ответа (существует: да/нет) нет."""
    sv = [v for v in (fm.get("структурные_варианты") or []) if isinstance(v, dict)]
    poly = any(str(v.get("вариант")) == "поликристаллический"
               and str(v.get("существует")) == "да" for v in sv)
    mono = any(str(v.get("вариант")) == "монокристаллический"
               and str(v.get("существует")) in ("да", "нет") for v in sv)
    return poly and not mono


def mono_bez_poly(fm: dict) -> bool:
    """Пара моно↔поли (раздел 3.1, этап 2), обратное направление:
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


# причины, ссылающиеся на использование в изделии (директива
# пользователя 2026-12-06): причина незаполнения поля МАТЕРИАЛА не
# ссылается на конкретное изделие (компонент, корпус, прибор,
# устройство, батарея, ячейка, держатель, посадка, герметизация) —
# материал в другом изделии без этого корпуса; свойство узла
# формулируется «свойство конструкции узла, не материала» (без
# перечисления деталей конкретного изделия). Не ошибка линтера —
# долг партиями (раздел Трекера 1), как причины-«нет данных».
IZDELIYA_V_PRICHINE_RE = re.compile(
    r"компонент|корпус|прибор|устройств|издели[яиею]|батаре"
    r"|(?<![\d]-)ячейк"
    r"|держател|посадк|герметизирован",
    re.IGNORECASE)

# причины, ссылающиеся на форму выпуска/габариты части в одном
# применении (директива пользователя 2026-12-06): «тонкая пластина
# 0.355 мм», «плёнка 25 мкм», «слой 10–100 нм» — габариты есть
# свойство ЧАСТИ изделия, не материала (у того же материала в другом
# изделии — другие габариты). Физика формы-класса формулируется от
# ВАРИАНТА (HV: толщина образца ≥ 1.5× диагонали отпечатка — ISO 6507;
# Charpy: субразмеры от 2.5×10 мм — ASTM E23/ISO 148; растяжение
# плёнок <1 мм — ASTM D882), не от части в применении. Не ошибка
# линтера — долг партиями (раздел Трекера 1).
GABARITY_V_PRICHINE_RE = re.compile(
    r"тонк(ая|ой|ие|их|ое|им|ого|ому|ую)|ультратонк|тонкоплёночн"
    r"|тонкостенн|тонкослойн|\d+([.,]\d+)?\s*(нм|мкм|мм)\b",
    re.IGNORECASE)


def prichina_izdeliya(val) -> bool:
    """Значение-причина ссылается на использование материала в конкретном
    изделии (компонент/корпус/прибор/ячейка…) — переписать на вещество
    (директива 2026-12-06): долг, раздел Трекера 1, не ошибка линтера."""
    return osoznanno_nezapolneno(val) and bool(
        IZDELIYA_V_PRICHINE_RE.search(val))


def prichina_gabaritov(val) -> bool:
    """Значение-причина ссылается на форму выпуска/габариты части в одном
    применении («тонкая пластина 0.355 мм») — переписать на физику
    вещества либо ВАРИАНТА формы (директива 2026-12-06): долг, раздел
    Трекера 1, не ошибка линтера."""
    return osoznanno_nezapolneno(val) and bool(
        GABARITY_V_PRICHINE_RE.search(val))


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


# ═══════════════ подсчёт null-долга (перенос из Трекера 1) ═══════════════

def sobrat_null_dolg(real: list[dict]) -> dict:
    """Заполненность значений полей карточек материалов (директивы
    2026-12-02/03/06). Перенесено из issue_trackers.build_1 БЕЗ изменения
    алгоритма (2026-12-06, единый алгоритм): то же поведение, те же
    структуры — рендеринг остался в Трекере 1, подсчёт — здесь.

    Возвращает словарь с ключами: zap_b/null_b/prich_b (блок → счётчик),
    zap_p/null_p/prich_p (поле → счётчик), netd_b/netd_p/netd_karty,
    izd_b/izd_p/izd_karty, gab_b/gab_p/gab_karty, blok_polya (поле → блок),
    karty_null [(стем, {блок: {поля}})], zap_vsego/null_vsego/netd_vsego/
    izd_vsego/gab_vsego/prich_vsego/otsl_vsego (итоги).
    """
    zap_b: Counter = Counter()    # блок → заполнено
    null_b: Counter = Counter()   # блок → null без причины (долг)
    prich_b: Counter = Counter()  # блок → осознанно не заполнено (причина)
    zap_p: Counter = Counter()
    null_p: Counter = Counter()
    prich_p: Counter = Counter()
    netd_b: Counter = Counter()   # блок → причина-«нет данных» (директива 2026-12-03)
    netd_p: Counter = Counter()   # поле → причина-«нет данных»
    netd_karty: dict[str, dict[str, set[str]]] = {}  # стем → блок → поля
    izd_b: Counter = Counter()    # блок → причина-«изделие» (директива 2026-12-06)
    izd_p: Counter = Counter()    # поле → причина-«изделие»
    izd_karty: dict[str, dict[str, set[str]]] = {}
    gab_b: Counter = Counter()     # блок → причина-«габариты части»
    gab_p: Counter = Counter()     # поле → причина-«габариты части»
    gab_karty: dict[str, dict[str, set[str]]] = {}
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
                        if prichina_izdeliya(val):
                            izd_b[blok] += 1
                            izd_p[k] += 1
                            izd_karty.setdefault(
                                c["path"].stem, {}).setdefault(
                                    blok, set()).add(k)
                        if prichina_gabaritov(val):
                            gab_b[blok] += 1
                            gab_p[k] += 1
                            gab_karty.setdefault(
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
    izd_vsego = sum(izd_b.values())
    gab_vsego = sum(gab_b.values())
    prich_vsego = sum(prich_b.values())
    otsl_vsego = zap_vsego + null_vsego + prich_vsego
    karty_null.sort(key=lambda x: (
        -len({p for s in x[1].values() for p in s}), x[0]))
    return {
        "zap_b": zap_b, "null_b": null_b, "prich_b": prich_b,
        "zap_p": zap_p, "null_p": null_p, "prich_p": prich_p,
        "netd_b": netd_b, "netd_p": netd_p, "netd_karty": netd_karty,
        "izd_b": izd_b, "izd_p": izd_p, "izd_karty": izd_karty,
        "gab_b": gab_b, "gab_p": gab_p, "gab_karty": gab_karty,
        "blok_polya": blok_polya, "karty_null": karty_null,
        "zap_vsego": zap_vsego, "null_vsego": null_vsego,
        "netd_vsego": netd_vsego, "izd_vsego": izd_vsego,
        "gab_vsego": gab_vsego, "prich_vsego": prich_vsego,
        "otsl_vsego": otsl_vsego,
    }


def sobrat_dubli_cas(real: list[dict]) -> dict:
    """Дубли по CAS (запрос пользователя 2026-12-06): одна субстанция —
    одна карточка; cas валидного формата N-N-N (null/причина — не
    считается: без номера карточки не связываются). Перенесено из
    issue_trackers.build_1 без изменения алгоритма.

    Возвращает {"dubli_cas": {cas: [стемы]}, "lishnih": N}.
    """
    po_cas: dict[str, list[str]] = {}
    for c in real:
        cas_s = str(c["fm"].get("cas") or "").strip().strip("'\"")
        if re.fullmatch(r"\d{2,7}-\d{2}-\d", cas_s):
            po_cas.setdefault(cas_s, []).append(c["path"].stem)
    dubli_cas = {cas: sorted(stems)
                 for cas, stems in po_cas.items() if len(stems) > 1}
    lishnih = sum(len(v) - 1 for v in dubli_cas.values())
    return {"dubli_cas": dubli_cas, "lishnih": lishnih}


# ═══════════════════ сбор данных (стадии Б1–Б3) ═══════════════════

def _cas_statistika(real: list[dict]) -> dict:
    """Статистика поля cas: заполнен (формат N-N-N) / null — не долг:
    конвенция директивы CAS 2026-12-06 — обоснование смесей/сплавов
    без номера живёт в комментарии поля (`cas: null  # смесь компонентов`),
    карточки с null не создают дубли (без номера не связываются);
    CAS идентифицирует вещество независимо от формы выпуска."""
    zap = null_ili_prichina = 0
    for c in real:
        if status_of(c["fm"]) in STUB_STATUSES or not status_of(c["fm"]):
            continue      # заглушки заполняются после карточек с данными
        val = (c["fm"] or {}).get("cas")
        cas_s = str(val or "").strip().strip("'\"")
        if re.fullmatch(r"\d{2,7}-\d{2}-\d", cas_s):
            zap += 1
        else:
            # null (явный/пустой) и значение-причина — без номера
            null_ili_prichina += 1
    return {"заполнен": zap, "null_без_номера": null_ili_prichina}


def _visyachie_na_standarty(b: Baza) -> dict[str, list[str]]:
    """Висячие ссылки на стандарты (пробел Трекера 3 — стандарты не
    отслеживались): поле `стандарты: [<id>]` карточек материалов,
    технологий и изделий ссылается на стандарт без карточки в
    `реальные данные/стандарты/`. Возвращает {значение: [стемы-источники]}."""
    stemy = {c["path"].stem for c in b.zone("реальные данные/стандарты")}
    visyachie: dict[str, list[str]] = {}
    for zona in ("реальные данные/материалы", "реальные данные/технологии",
                 "реальные данные/изделия"):
        for c in b.zone(zona):
            for s in (c["fm"] or {}).get("стандарты") or []:
                s = str(s).strip()
                if s and s not in ("None", "null") and s not in stemy:
                    visyachie.setdefault(s, []).append(c["path"].stem)
    return visyachie


def _visyachie_na_gruppy(b: Baza) -> dict[str, list[str]]:
    """Висячие ссылки на исследовательские группы (как Трекер 3 §3):
    поле `исследовательская_группа` карточек ссылается на группу без
    карточки; «требует_верификации» — не ссылка. {значение: [стемы]}."""
    stemy = b.group_stems()
    visyachie: dict[str, list[str]] = {}
    for zona in ("реальные данные/изделия", "реальные данные/материалы",
                 "реальные данные/технологии", "работа и и/изделия"):
        for c in b.zone(zona):
            g = str((c["fm"] or {}).get("исследовательская_группа") or "")
            if g in ("", "None", "null", "требует_верификации"):
                continue
            if g not in stemy:
                visyachie.setdefault(g, []).append(c["path"].stem)
    return visyachie


def _visyachie_na_tehnologii(b: Baza) -> dict[str, list[str]]:
    """Висячие ссылки на технологии (как Трекер 3 §2): технологии_частей
    изделий без карточки технологии. {значение: [стемы-источники]}."""
    stemy = b.tech_stems()
    visyachie: dict[str, list[str]] = {}
    for zona in ("реальные данные/изделия", "работа и и/изделия"):
        for c in b.zone(zona):
            for tp in (c["fm"] or {}).get("технологии_частей") or []:
                t = str((tp or {}).get("технология") or "")
                if not t:
                    continue
                st_ = re.sub(r"^tekhnologia_", "", t)
                if st_ not in stemy:
                    visyachie.setdefault(t, []).append(c["path"].stem)
    return visyachie


def sobrat_dannye(b: Baza) -> dict:
    """Снимок фундамента базы по стадиям Б1–Б3 (STADII_FUNDAMENTA).

    Возвращает словарь:
      б1/б2/б3 — {значения: [(метрика, число/строка)],
                  очереди: [(заголовок, [строки])]} — снимок факта
                  по машиночитаемым полям карточек;
      детально — структуры для потребителей (null_dolg, dubli_cas,
                cas_statistika, справочники, висячие ссылки);
      сводка   — скалярные счётчики с ключами «_» (шапка реестра
                 единого цикла и Трекера 12).
    """
    # ── Б1: справочники (стандарты F6, группы F7) ──
    standardy = b.zone("реальные данные/стандарты")
    gruppy = b.zone("реальные данные/исследовательские_группы")
    vis_st = _visyachie_na_standarty(b)
    vis_gr = _visyachie_na_gruppy(b)

    # ── Б2: материалы (real) + фантастические (для С2 канона) ──
    real = b.zone("реальные данные/материалы")
    nd = sobrat_null_dolg(real)
    dc = sobrat_dubli_cas(real)
    cas_s = _cas_statistika(real)
    zaglushki = [c for c in real if status_of(c["fm"]) in STUB_STATUSES]
    # обратные ссылки на заглушки (приоритет заполнения — Трекер 1):
    # сколько карточек ссылаются на материал без данных
    refs = b.collect_material_refs()
    zaglushki.sort(key=lambda c: -len(refs.get(c["path"].stem, ())))
    priorit_zaglushki = [
        (c["path"].stem, len(refs.get(c["path"].stem, ())))
        for c in zaglushki if refs.get(c["path"].stem)]
    fant = b.zone("фантастические данные/материалы")

    # ── Б3: технологии ──
    tehnologii = b.zone("реальные данные/технологии")
    vis_teh = _visyachie_na_tehnologii(b)

    # ── сборка стадий (формулировки — STADII_FUNDAMENTA в konstanty.py) ──
    st_b1 = {"значения": [("карточек стандартов", len(standardy)),
                           ("карточек исследовательских групп", len(gruppy))],
             "очереди": [("висячие ссылки на стандарты (создать карточку "
                          "по единому алгоритму, раздел 3.6)",
                          [f"`{s}` — {len(v)} ссылок"
                           for s, v in sorted(vis_st.items(),
                                              key=lambda kv: -len(kv[1]))]),
                         ("висячие ссылки на исследовательские группы "
                          "(создать карточку по единому алгоритму, раздел 3.7)",
                          [f"`{g}` — {len(v)} карточек"
                           for g, v in sorted(vis_gr.items(),
                                              key=lambda kv: -len(kv[1]))])]}
    st_b2 = {"значения": [("карточек материалов", len(real)),
                           ("заглушек (пустой_шаблон + заглушка)",
                            len(zaglushki)),
                           ("cas заполнен (N-N-N)", cas_s["заполнен"]),
                           ("cas null — без номера (смеси/сплавы; "
                            "обоснование — комментарий поля)",
                            cas_s["null_без_номера"]),
                           ("null-долг свойств (без причины — блокирует "
                            "С7, директива 2026-12-07; Трекер 1)",
                            f"{nd['null_vsego']} полей / "
                            f"{len(nd['karty_null'])} карточек"),
                           ("дублей по CAS (лишних карточек)",
                            len(dc["dubli_cas"]))],
             "очереди": [("заглушки материалов с обратными ссылками "
                          "(приоритет заполнения — Трекер 1)",
                          [f"`{s}` — {n} ссылок"
                           for s, n in priorit_zaglushki[:10]]),
                         ("null-долг свойств — БЛОКИРУЮЩАЯ очередь "
                          "(директива 2026-12-07: без заполненных свойств "
                          "прогноз С7 по значимым_параметрам и "
                          "«альтернативы» некорректны — «нет данных по "
                          "значимым» (ai_improvements.py); до нуля "
                          "null-долга С7 не выполняется; cas-без-номера "
                          "и дубли по CAS — фоновые, не блокируют)",
                          [f"`{stem}` — "
                           f"{sum(len(p) for p in bloki.values())} "
                           "null-полей"
                           for stem, bloki in nd["karty_null"]])]}
    st_b3 = {"значения": [("карточек технологий", len(tehnologii))],
             "очереди": [("висячие ссылки на технологии (создать карточку "
                          "по единому алгоритму, раздел 3.3)",
                          [f"`{t}` — {len(v)} ссылок"
                           for t, v in sorted(vis_teh.items(),
                                              key=lambda kv: -len(kv[1]))])]}

    svodka = {
        "_standardov": len(standardy),
        "_grupp": len(gruppy),
        "_visyachih_na_standarty": len(vis_st),
        "_visyachih_na_gruppy": len(vis_gr),
        "_materialov": len(real),
        "_zaglushek": len(zaglushki),
        "_zaglushek_s_sylkami": len(priorit_zaglushki),
        "_cas_zapolnen": cas_s["заполнен"],
        "_cas_bez_nomera": cas_s["null_без_номера"],
        "_null_dolg_poley": nd["null_vsego"],
        "_null_dolg_kartochek": len(nd["karty_null"]),
        "_dubley_cas_grupp": len(dc["dubli_cas"]),
        "_dubley_cas_lishnih": dc["lishnih"],
        "_fant_materialov": len(fant),
        "_tehnologiy": len(tehnologii),
        "_visyachih_na_tehnologii": len(vis_teh),
    }
    return {"б1": st_b1, "б2": st_b2, "б3": st_b3,
            "детально": {"null_dolg": nd, "dubli_cas": dc,
                         "cas_statistika": cas_s,
                         "стандарты": standardy, "группы": gruppy,
                         "материалы": real, "фант_материалы": fant,
                         "технологии": tehnologii,
                         "висячие_стандарты": vis_st,
                         "висячие_группы": vis_gr,
                         "висячие_технологии": vis_teh},
            "сводка": svodka}
