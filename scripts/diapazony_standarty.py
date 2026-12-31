#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — аудиты фонда Б1/Б2 по обозначениям и диапазонам.

Библиотека сборщиков (вынесена из fond_bazy.py — запись 3.9
«проблемы/нерешенные проблемы.md» — разбиение гигантских модулей,
шаг 7, issue №3375; тела дословны, летопись-комментарии перенесены
с кодом; зависимости замкнуты — re, collections.Counter,
konstanty.NAIHUDSHIE_NAPRAVLENIYA/STUB_STATUSES,
mono_poli_materialov.status_of, baza.Baza — БЕЗ модуля-геттера;
позднее связывание скана диапазонов (Б2) и RE-семейства стандартов
(Б1) живёт в одном модуле — правило остатка записи 3.9: вынос
«диапазонов» ТОЛЬКО вместе с блоком стандартов). Скрипт НЕ чинит
карточки и НЕ имеет собственного реестра — отображение: разделы
Трекера 1 (issue_trackers.py, сбор — sobrat_dannye fond_bazy.py) и
стадии Б1–Б3 реестра единого цикла (master_cycle.py). Без CLI.
"""

from __future__ import annotations

import re
from collections import Counter

from baza import Baza
from konstanty import NAIHUDSHIE_NAPRAVLENIYA, STUB_STATUSES
from mono_poli_materialov import status_of

# ═════════════════════════════════════════════════════════════════════
# Наихудшие значения параметров-диапазонов (запись владельца 2026-12-20
# из «проблемы/нерешенные проблемы.md»: «если какие-либо параметры
# материала указываются диапазоном — брать не среднее, а наихудшее
# значение; для каждого параметра установить максимум или минимум;
# восстановить по комментариям; если не получится — долг веб-поиска
# в Б2»). Правило — «требования к ии/правило_наихудших_значений.md»,
# направления — konstanty.py NAIHUDSHIE_NAPRAVLENIYA (F26 — одно место
# логики). Повторяющийся аудит фонда Б2: скан ЧИСЛОВЫХ свойств
# (структурные варианты «существует: да» + экономика + скорость
# коррозии) каждой карточки материалов на:
#   1) ЗНАЧЕНИЕ-ДИАПАЗОН («896–910») — нарушение «одно значение —
#      одно свойство» (v6): заменить наихудшим значением направления;
#   2) ДИАПАЗОН В КОММЕНТАРИИ при одиночном значении («310 — номинал;
#      диапазон 290–330 (v6: …)», «AZoM: 345–483,3 — середина») —
#      очередь восстановления наихудшего по правилу §3 (паттерны
#      классифицируются для партий: v6-канон / середина / анизотропия /
#      пересчёт / зависит-от-условий / прочее). Ложные срабатывания
#      изымаются прежде сопоставления: обозначения стандартов (запись 2
#      2026-12-27) и ISO-даты комментариев партий (2026-12-31).
# Комментарии в разобранном YAML не живут — скан по сырому тексту
# front matter (c["path"]), как H1-стем в sobrat_skrytye_dubli.
# 2026-12-27 (запись 2 «проблемы/нерешенные проблемы.md» — ложные
# срабатывания на обозначениях стандартов: «ISO 527-2» давал мнимый
# «диапазон 527-2»; обнаружено партией pom, issue №3375): обозначения
# стандартов ИЗЫМАЮТСЯ из сканируемого текста прежде сопоставления —
# _bez_oboznachenij_standartov (ниже, при OBOZNACHENIYA_STANDARTOV_RE).
# 2026-12-31 (партия Б2, issue №3375 — тот же класс ложных
# срабатываний, расширение изъятия): ISO-даты комментариев-летописи
# («партия Б2 2026-12-31») DIAPAZON_RE парсит как «диапазон 2026–12»
# (сепаратор -{1,2} съедает дефис даты, второй номер — с ведущим
# минусом); cufe2p/cunisn модуль_сдвига попали в очередь только из-за
# даты. ISO-даты \d{4}-\d{2}-\d{2} изымаются тем же хелпером —
# DATY_ISO_RE (ниже, при OBOZNACHENIYA_STANDARTOV_DLYA_DIAPAZONOV_RE).
# ═════════════════════════════════════════════════════════════════════

DIAPAZON_RE = re.compile(
    r"(?<![\w.\-])(-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?\s*"
    r"(?:[–—…]|-{1,2}|\.\.)\s*"
    r"-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)(?![\w.\-])")

_KLASSY_KOMMENTARIYA = (
    ("анизотропия", re.compile(r"(ан|раз)н?изотроп|⊥|∥|ab-плоск|ось c", re.I)),
    ("пересчёт", re.compile(r"пересч[её]т|корреляци|интерполяц|≈", re.I)),
    ("v6-канон", re.compile(r"диапазон\s+\d|v6:\s*одно\s+значение", re.I)),
    ("середина", re.compile(r"\bсередин|\bсредн", re.I)),
    ("зависит-от-условий",
     re.compile(r"зависит|по состояни|по типам|по марк|от чистоты|"
                r"от обработки|от плотности|от температуры", re.I)),
)


def _klass_kommentariya(cmt: str) -> str:
    for name, rex in _KLASSY_KOMMENTARIYA:
        if rex.search(cmt):
            return name
    return "прочее"


def sobrat_diapazony_svoystv(real: list[dict]) -> dict:
    """Диапазоны в числовых свойствах материалов — две очереди (запись
    владельца 2026-12-20, правило «требования к ии/
    правило_наихудших_значений.md»): znacheniya — значение поля само
    диапазон (нарушение v6, заменить наихудшим); kommentarii —
    одиночное значение с диапазоном в комментарии (восстановить
    наихудшее из комментария; комментарий без диапазона — долг
    веб-поиска в Б2). Обозначения стандартов (ISO/ASTM/DIN/EN/JIS/
    ГОСТ + цифро-дефисный хвост) и ISO-даты комментариев партий
    («2026-12-31») изымаются из сканируемого текста прежде
    сопоставления (запись 2, 2026-12-27: «ISO 527-2» не
    даёт ложного «диапазона 527-2»; даты — партия Б2 2026-12-31).
    Возвращает {"znacheniya":
    [(стем, поле, значение)], "kommentarii": [(стем, поле, значение,
    класс, комментарий)], "znacheniy_vsego": N, "kommentariev_vsego":
    M, "po_klassam": {класс: счётчик}}.
    """
    poly_polya = {k.split(".", 1)[1]: k for k in NAIHUDSHIE_NAPRAVLENIYA}
    znacheniya: list[tuple[str, str, str]] = []
    kommentarii: list[tuple[str, str, str, str, str]] = []
    po_klassam: Counter = Counter()
    for c in real:
        if status_of(c["fm"]) in STUB_STATUSES or not status_of(c["fm"]):
            continue  # заглушки заполняются конвейером карточек
        try:
            text = c["path"].read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        m = re.match(r"^---\n(.*?)\n---", text, re.S)
        if not m:
            continue
        for ln in m.group(1).split("\n"):
            mm = re.match(r"^(\s+)([\wа-яёА-ЯЁ_]+)\s*:\s*(.*)$", ln)
            if not mm:
                continue
            pole = mm.group(2)
            if pole not in poly_polya:
                continue
            rest = mm.group(3)
            # отделить комментарий (первый # вне кавычек)
            q, cpos = None, -1
            for j, ch in enumerate(rest):
                if q:
                    if ch == q:
                        q = None
                elif ch in ('"', "'"):
                    q = ch
                elif ch == "#":
                    cpos = j
                    break
            val = (rest[:cpos] if cpos >= 0 else rest).strip().strip('"\'').strip()
            cmt = rest[cpos + 1:].strip() if cpos >= 0 else ""
            if val.startswith("не заполняется"):
                continue
            if "наихудш" in cmt.lower():
                continue  # значение уже взято наихудшим по правилу
                # (маркер «наихудшее … — правило наихудших значений» —
                # п. 3.1 правила; поле закрыто, в очередь не попадает)
            if "не диапазон" in cmt.lower():
                continue  # комментарий-якорь/чужой диапазон — пометка
                # «не диапазон …» закрывает поле (п. 3.2 правила
                # наихудших значений: якорь пересчёта или диапазон
                # другого варианта — восстановление не требуется;
                # код приведён к задокументированному намерению)
            stem = c["path"].stem
            # обозначения стандартов изымаются из текста прежде
            # сопоставления (запись 2, 2026-12-27): «ISO 527-2» —
            # не диапазон; хелпер определён ниже, при
            # OBOZNACHENIYA_STANDARTOV_RE (позднее связывание)
            if val and DIAPAZON_RE.search(_bez_oboznachenij_standartov(val)):
                znacheniya.append((stem, pole, val))
            elif val and cmt and DIAPAZON_RE.search(_bez_oboznachenij_standartov(cmt)):
                kls = _klass_kommentariya(cmt)
                po_klassam[kls] += 1
                kommentarii.append((stem, pole, val, kls, cmt[:160]))
    znacheniya.sort()
    kommentarii.sort(key=lambda t: (t[3], t[1], t[0]))
    return {"znacheniya": znacheniya,
            "kommentarii": kommentarii,
            "znacheniy_vsego": len(znacheniya),
            "kommentariev_vsego": len(kommentarii),
            "po_klassam": dict(po_klassam)}


# ═════════════════════════════════════════════════════════════════════
# Упоминания стандартов в карточках без карточки-справочника
# (запись 9 «проблемы/нерешенные проблемы.md», закрыта 2026-12-17):
# очередь кандидатов, найденная партиями веб-поиска, жила только в
# комментариях issue №3375 и терялась при их вытеснении. Повторяющийся
# аудит (как аудит дублей-заглушек — запись 5, партия 26): скан текста
# карточек (front matter + тело) на обозначения стандартов
# (ГОСТ/ISO/IEC/ASTM/DIN/EN/SAE/AMS/MIL/MS/IEEE/IS/GB) БЕЗ карточки в
# зоне стандартов. Две очереди: «кандидаты» — упомянуты вне зоны
# стандартов (создать заглушку по п. 5.1 правил коммитов — минимум
# обозначение, «долг поиска» в теле; заполнение — конвейер 3.6);
# «эквиваленты» — упомянуты в телах карточек стандартов (ISO 15156≈
# NACE MR0175, ISO 4649≈DIN 53516 — сверять при заполнении, не дубли).
# Сверка с карточками — по стему и по «семейству» обозначения: номер
# без суффикса-года/издания (ГОСТ 5520-79 ≈ карточка «ГОСТ 5520»;
# ASTM D696-24 ≈ «ASTM D696»; «DIN EN 16983» ≈ «EN 16983»; части
# (-1/-2/…) сохраняются — «ISO 9141-2» ≠ карточка «ISO 9141»).
# ═════════════════════════════════════════════════════════════════════

OBOZNACHENIYA_STANDARTOV_RE = re.compile(
    r"(?:\bГОСТ\s?Р?\s?\d{4,5}(?:[-–]\d{2,4})?"
    r"|\bISO\s?\d{2,5}(?:[-–]\d{1,2})?"
    r"|\bIEC\s?\d{2,6}(?:[-–]\d{1,2})?"
    r"|\bASTM\s?[A-Z]{1,2}\s?\d{2,4}(?:[-–]\d{2})?"
    r"|\bDIN\s?EN\s?\d{3,6}"
    r"|\bEN\s?\d{3}\s\d{3}(?:[-–]\d{1,2})?"   # ETSI-форма «EN 301 489»/«-17»
    r"|\bEN\s?\d{3,6}"
    r"|\bSAE\s?J\s?\d{3,4}"
    r"|\bAMS\s?\d{4,5}"
    r"|\bMIL-(?:STD|DTL|SPEC|PRF|S|C|A|D|W|H|L)-\d{3,5}[A-Z]{0,2}"
    r"|\bMS\d{4,5}"
    r"|\bIEEE\s?\d{3,4}"
    r"|\bIS\s?\d{4,5}"   # \b отсекает ADIS*/JIS-коды размеров
    r"|\bGB(?:\s?[-/]\s?T)?\s?\d{4,5}"
    r")")

# 2026-12-27 (запись 2 «проблемы/нерешенные проблемы.md» — ложные
# срабатывания DIAPAZON_RE на обозначениях стандартов, обнаружены
# партией pom, issue №3375): обозначения стандартов ИЗЫМАЮТСЯ из
# текста, сканируемого DIAPAZON_RE (sobrat_diapazony_svoystv,
# определена выше, — позднее связывание), прежде сопоставления:
# цифро-дефисные хвосты («ISO 527-2» → мнимый «диапазон 527-2»,
# то же «EN 301 489-17», «ГОСТ 5520-79», «DIN 53516-1»,
# «JIS B 0601-1») диапазонами не являются. Основа —
# OBOZNACHENIYA_STANDARTOV_RE (аудит кандидатов Б1; сам НЕ меняется —
# очередь Б1 не затронута), расширение для диапазонов: + JIS и
# голый DIN (запись называет семейства ISO/ASTM/DIN/EN/JIS/ГОСТ).
OBOZNACHENIYA_STANDARTOV_DLYA_DIAPAZONOV_RE = re.compile(
    OBOZNACHENIYA_STANDARTOV_RE.pattern
    + r"|\bJIS\s?[A-Z]\s?\d{2,5}(?:[-–]\d{1,2})?"
    + r"|\bDIN\s?\d{3,6}(?:[-–]\d{1,4})?")

# 2026-12-31 (партия Б2, issue №3375 — класс ложных срабатываний
# записи 2 2026-12-27): ISO-даты комментариев-летописи партий
# («партия Б2 2026-12-31») DIAPAZON_RE парсит как «диапазон 2026–12» —
# сепаратор -{1,2} съедает дефис даты, второй номер берётся с ведущим
# минусом (lookahead (?![\w.\-]) после «12» не спасает — второй номер
# поглощает «-31» целиком). Изымаются тем же хелпером
# _bez_oboznachenij_standartov: дата-в-комментарии — не разброс
# свойства (инцидент-детектор: cufe2p/cunisn модуль_сдвига_ГПа попали
# в очередь Б2 только из-за даты партии в комментарии).
DATY_ISO_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def _bez_oboznachenij_standartov(text: str) -> str:
    """Текст без обозначений стандартов и ISO-дат — для скана
    DIAPAZON_RE (запись 2, 2026-12-27; даты — 2026-12-31):
    «ISO 527-2» не даёт ложного «диапазона 527-2», «2026-12-31» —
    ложного «2026–12»; настоящий диапазон рядом с обозначением
    сохраняется («ASTM E8: 310–345» → «: 310–345» — остаётся
    в очереди)."""
    return DATY_ISO_RE.sub(
        " ",
        OBOZNACHENIYA_STANDARTOV_DLYA_DIAPAZONOV_RE.sub(" ", text))


def _kluch_standarta(oboznachenie: str) -> str:
    """Норм-ключ обозначения для сверки упоминаний с карточками:
    «класс:номер» с отбрасыванием суффикса-года/издания (ГОСТ — 2–4
    цифры, ASTM — 2 цифры; ISO/IEC годы идут после двоеточия — не
    попадают в захват; части -1/-2/… сохраняются). Серии
    «ГОСТ Р N» и «ГОСТ N» — одно семейство; «DIN EN N» и «EN N» — одно
    (CEN-стандарты); MIL-*-N — семейство номера (MIL-C-38999 и
    MIL-DTL-38999 — один стандарт в разных редакциях префикса)."""
    s = oboznachenie.upper().replace("–", "-")
    s = re.sub(r"\s+", " ", s).strip()
    m = re.match(r"^ГОСТ\s?Р?\s?(\d{4,5})(?:-(\d{2,4}))?$", s)
    if m:
        return "ГОСТ:" + m.group(1)
    m = re.match(r"^(?:DIN\s?)?EN\s?(\d{3})\s?(\d{3})(?:-(\d{1,2}))?$", s)
    if m:      # ETSI-форма «EN 301 489» ≡ «EN 301489» — дефис-часть после
        return "EN:" + m.group(1) + m.group(2) + (
            f":{m.group(3)}" if m.group(3) else "")
    m = re.match(r"^(?:DIN\s?)?EN\s?(\d{3,6})$", s)
    if m:
        return "EN:" + m.group(1)
    m = re.match(r"^DIN\s?(\d{3,6})$", s)
    if m:
        return "DIN:" + m.group(1)
    m = re.match(r"^(ISO|IEC)\s?(\d{2,6})(?:-(\d{1,2}))?$", s)
    if m:
        return f"{m.group(1)}:{m.group(2)}" + (
            f":{m.group(3)}" if m.group(3) else "")
    m = re.match(r"^ASTM\s?([A-Z]{1,2})\s?(\d{2,4})(?:-(\d{2}))?$", s)
    if m:
        return "ASTM:" + m.group(1) + m.group(2)
    m = re.match(r"^SAE\s?J\s?(\d{3,4})$", s)
    if m:
        return "SAEJ:" + m.group(1)
    m = re.match(r"^AMS\s?(\d{4,5})$", s)
    if m:
        return "AMS:" + m.group(1)
    m = re.match(
        r"^MIL-(?:STD|DTL|SPEC|PRF|S|C|A|D|W|H|L)-(\d{3,5})(?:[A-Z]{1,2})?$", s)
    if m:      # хвостовые буквы-ревизии (MIL-S-46850D) — не различие
        return "MIL:" + m.group(1)
    m = re.match(r"^MS(\d{4,5})$", s)
    if m:
        return "MS:" + m.group(1)
    m = re.match(r"^IEEE\s?(\d{3,4})$", s)
    if m:
        return "IEEE:" + m.group(1)
    m = re.match(r"^IS\s?(\d{4,5})$", s)
    if m:
        return "IS:" + m.group(1)
    m = re.match(r"^GB(?:\s?[-/]\s?T)?\s?(\d{4,5})$", s)
    if m:
        return "GBT:" + m.group(1) if "T" in s else "GB:" + m.group(1)
    return "?: " + s


def _upomyanutye_standarty(b: Baza) -> dict:
    """Обозначения стандартов, упомянутые в карточках, но не имеющие
    карточки-справочника (запись 9 «проблемы/нерешенные проблемы.md»):
    {кандидаты: {обозначение: {стем-источник: n}},
     эквиваленты: {обозначение: {стем стандартной карточки: n}}}.

    Кандидаты — упомянуты в карточках вне зоны стандартов (зоны данных,
    без копий-реализаций); эквиваленты — упомянуты в телах карточек
    стандартов (сверять при заполнении, не дубли; префикс карточки
    DIN EN ≡ EN). Сверка — по стему и _kluch_standarta (семейство
    обозначения: суффикс-год отброшен, часть сохранена)."""
    karty_standartov = b.zone("реальные данные/стандарты")
    kluchi_kart: dict[str, list[str]] = {}
    stemy_standartov = set()
    for c in karty_standartov:
        stem = c["path"].stem
        stemy_standartov.add(stem)
        kluchi_kart.setdefault(_kluch_standarta(stem), []).append(stem)
        ob = str((c["fm"] or {}).get("обозначение") or "")
        if ob:
            kluchi_kart.setdefault(_kluch_standarta(ob), []).append(stem)
    kandidaty: dict[str, dict[str, int]] = {}
    ekvivalenty: dict[str, dict[str, int]] = {}
    for c in b.cards:
        if c["zone"] == "реальные данные/стандарты":
            continue                     # сама зона — отдельный проход ниже
        if b.in_rezultaty(c):
            continue                      # копии-реализации не умножают очередь
        try:
            text = c["path"].read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in OBOZNACHENIYA_STANDARTOV_RE.finditer(text):
            ob = m.group(0).strip()
            # IEEE 19xx/20xx — год цитирования «(IEEE 2025)», не номер
            if re.match(r"^IEEE\s?(?:19|20)\d{2}$", ob):
                continue
            kluch = _kluch_standarta(ob)
            if kluch in kluchi_kart or ob in stemy_standartov:
                continue                  # карточка есть (точное/семейное совпадение)
            kandidaty.setdefault(ob, {}).setdefault(c["path"].stem, 0)
            kandidaty[ob][c["path"].stem] += 1
    for c in karty_standartov:
        try:
            text = c["path"].read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        # собственное обозначение карточки вырезаем (самоцитирование)
        for token in (c["path"].stem,
                      str((c["fm"] or {}).get("обозначение") or "")):
            if token:
                text = text.replace(token, " ")
        for m in OBOZNACHENIYA_STANDARTOV_RE.finditer(text):
            ob = m.group(0).strip()
            kluch = _kluch_standarta(ob)
            if kluch in kluchi_kart or ob in stemy_standartov:
                continue
            ekvivalenty.setdefault(ob, {}).setdefault(c["path"].stem, 0)
            ekvivalenty[ob][c["path"].stem] += 1
    return {"kandidaty": kandidaty, "ekvivalenty": ekvivalenty}
