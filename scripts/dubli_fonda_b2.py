#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — дубли фонда Б2 (вынос из fond_bazy.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 6), issue №3375: блок «дубли фонда Б2»
вынесен из fond_bazy.py БЕЗ смены поведения — тела функций дословны,
летопись-комментарии перенесены вместе с кодом. Состав: единый хелпер
извлечения CAS (_cas_fm — запрос владельца 2026-12-17 «каскод ищется
2 раза», F26), сборщики sobrat_dubli_cas (дубли по CAS),
sobrat_dubli_zaglushek (аудит дублей-заглушек — партия 26, оптимизация
№24 реестра улучшений), sobrat_skrytye_dubli (скрытые дубли — запись
2026-12-19), sobrat_flagi_dubley (кросс-сверка детекторов — флаги
«проверка ДО веб-поиска», запись владельца № 2 2026-12-26),
sobrat_veschestva_bez_cas (вещества без CAS — обязанность чистых
классов) и их константы (_UDOBLIT_ZAGLUSHKI, TRANSLIT_STEMOV,
FORMULA_RE, MIN_LEN_IMENI, KASSY_SMSEY).

Зависимости замкнуты (re, baza.heading_stem — H1-стем, konstanty.
KLASSY_MATERIALOV/STUB_STATUSES, mono_poli_materialov.status_of) —
обратной зависимости от fond_bazy нет, вынос обошёлся без
модуля-геттера (прецеденты — dolgi_maskirovka, шаг 4;
mono_poli_materialov, шаг 5 той же записи). Потребители — ре-экспорт
имён в fond_bazy.py: внутренние вызовы _cas_statistika (_cas_fm) и
sobrat_dannye (сборщики ниже); treker1_materialy.py — fb.сборщики
(Трекер 1); issue_trackers.py — ре-экспорт и fb.*; master_cycle.py —
стадии Б2 через fb.sobrat_dannye. Без CLI.
Идемпотентен: повторный вызов сборщиков — тот же словарь.
"""
from __future__ import annotations

import re

from baza import heading_stem
from konstanty import KLASSY_MATERIALOV, STUB_STATUSES
from mono_poli_materialov import status_of


def _cas_fm(fm: dict | None) -> str:
    """Валидный CAS (N-N-N) из front matter карточки или "" — ЕДИНОЕ
    место извлечения CAS фонда Б2 (запрос владельца 2026-12-17 из
    «проблемы/нерешенные проблемы.md»: «каскод ищется 2 раза» —
    извлечение было продублировано в sobrat_dubli_cas и _cas_statistika
    (аудит дублей-заглушек добавил третье); F26 — одно место логики —
    потребители ниже, включая sobrat_veschestva_bez_cas)."""
    cas_s = str((fm or {}).get("cas") or "").strip().strip("'\"")
    return cas_s if re.fullmatch(r"\d{2,7}-\d{2}-\d", cas_s) else ""


def sobrat_dubli_cas(real: list[dict]) -> dict:
    """Дубли по CAS (запрос пользователя 2026-12-06): одна субстанция —
    одна карточка; cas валидного формата N-N-N (null/причина — не
    считается: без номера карточки не связываются). Перенесено из
    issue_trackers.build_1 без изменения алгоритма; извлечение CAS —
    хелпер _cas_fm (одно место логики — запрос владельца 2026-12-17).

    Возвращает {"dubli_cas": {cas: [стемы]}, "lishnih": N}.
    """
    po_cas: dict[str, list[str]] = {}
    for c in real:
        cas_s = _cas_fm(c["fm"])
        if cas_s:
            po_cas.setdefault(cas_s, []).append(c["path"].stem)
    dubli_cas = {cas: sorted(stems)
                 for cas, stems in po_cas.items() if len(stems) > 1}
    lishnih = sum(len(v) - 1 for v in dubli_cas.values())
    return {"dubli_cas": dubli_cas, "lishnih": lishnih}


# ── аудит дублей-заглушек веществ (остаточный долг записи 3
#    «проблемы/нерешенные проблемы.md», партия 26 2026-12-17):
#    нормализация для сравнения со стемом — одно место логики, F26 ──

_UDOBLIT_ZAGLUSHKI = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
TRANSLIT_STEMOV = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "h", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
    "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
}


def _norm_imeni(s: str) -> str:
    """Нормализация имени/формулы к стему: нижний регистр, подстрочные
    индексы → цифры, разделители → «_», посторонние символы (кроме «·»
    гидратов) убираются, края без «_»."""
    s = str(s).strip().lower().translate(_UDOBLIT_ZAGLUSHKI)
    s = re.sub(r"[\s-]+", "_", s)
    s = re.sub(r"[^\w·]", "", s)
    return s.strip("_")


def _translit_imeni(s: str) -> str:
    """Транслит кириллического имени по конвенции стемов базы
    (ж→zh, х→h, ц→ts, ч→ch, ш→sh, щ→shch; мягкий/твёрдый знак — пусто)."""
    return "".join(TRANSLIT_STEMOV.get(ch, ch) for ch in str(s).lower())


def sobrat_dubli_zaglushek(real: list[dict]) -> dict:
    """Аудит дублей-заглушек веществ (остаточный долг записи 3
    «проблемы/нерешенные проблемы.md» — партия 26 2026-12-17; встроен
    повторяющимся механизмом фонда Б2 — прогон с каждым пересозданием
    трекера/реестров): заглушка (статус STUB_STATUSES) сверяется с
    заполненными карточками по правилам партии 26 — (1) CAS: стем
    заглушки — номер CAS заполненной карточки; (2) H1-стем: публичное
    имя заголовка; (3) формула: первый токен «химический_состав» —
    остаток состава чисто описательный (без цифр/«+» — иначе это
    смешанный состав: ZrO₂ + 8Y₂O₃ ≠ ZrO₂), гидраты «·» — безводной
    частью; (4) нормализованное имя/транслит: поле «названия» и токены
    H1; (5) токен составного H1-стема («mgb2_sverhprovodnik» → mgb2).
    Найденный дубль — КАНДИДАТ: закрытие — алиас baza.ALIASES +
    удаление заглушки (прецеденты sic → 409-21-2, mgb2 →
    12007-25-9, партии 25/26) — решением сессии (граница
    автоматизации 1.4: скрипт собирает факт, сессия проверяет).

    Калибровка (2026-12-17): 64 заглушки × 357 заполненных — 0
    дублей (партия 26: прочие 64 — истинные пробелы); регрессия —
    симуляция mgb2/sic ловится, zro2 против 8ysz не ловится.

    Оптимизация (2026-12-19, реестр улучшений №24, приёмка §6.6): профиль
    каждой заполненной карточки (H1, названия, токены, формула) собирается
    ОДИН раз, сверка — по индексу вариантов (вместо повторного извлечения
    на каждую пару «заглушка × карточка» — было ~1.87 млн вызовов
    _norm_imeni за прогон). Порядок правил и вывод сохранён 1:1: сверка
    на текущей базе — вывод идентичен оригиналу (426 карточек зоны,
    0 дублей; калибровки партии 26 воспроизведены: mgb2/sic ловится,
    zro2 против 8ysz не ловится); замер 3.77 с → 0.07 с (53×).

    Возвращает {"dubli": [(стем, [(правило, стем-карточки), …])],
    "provereno_zaglushek": N, "provereno_kartochek": M}.
    """
    cas_re = re.compile(r"\d{2,7}-\d{2}-\d")
    stubs = [c for c in real if status_of(c["fm"]) in STUB_STATUSES]
    filled = [c for c in real if status_of(c["fm"]) not in STUB_STATUSES
              and status_of(c["fm"]) != ""]
    po_cas: dict[str, list[str]] = {}          # извлечение — _cas_fm (одно место)
    index: dict[str, list[tuple[str, str]]] = {}   # вариант → [(метка, стем)] — правила 2–5
    for c in filled:
        ct = c["path"].stem
        cas_s = _cas_fm(c["fm"])
        if cas_s:
            po_cas.setdefault(cas_s, []).append(ct)
        entries: list[tuple[str, str]] = []    # порядок правил 2→5 сохранён
        # (2) H1-стем: публичное имя заголовка
        h1 = heading_stem(c.get("text") or "")
        if h1:
            entries.append((h1, f"H1-стем «{h1}»"))
        # (3) формула: первый токен состава; остаток — чисто описательный,
        #     иначе смешанный состав (8ysz ≠ ZrO₂); гидраты — и целиком,
        #     и безводной частью
        sostav = str((c["fm"] or {}).get("химический_состав") or "").strip()
        if sostav:
            f_tok = re.split(r"[\s(,;]+", sostav)[0]
            rest = sostav[len(f_tok):].strip()
            rest_chist = not re.search(r"[0-9₀-₉+]", rest)
            lab = f"формула «{f_tok}»"
            entries.append((_norm_imeni(sostav), lab))
            if rest_chist:
                f_n = _norm_imeni(f_tok)
                entries.append((f_n, lab))
                entries.append((f_n.split("·", 1)[0], lab))
        # (4) нормализованное имя/транслит: «названия» + полный H1-заголовок
        imena = [str(v) for v in ((c["fm"] or {}).get("названия") or [])]
        m_h1 = re.search(r"^# (.+)$", c.get("text") or "", re.M)
        if m_h1:
            imena.append(m_h1.group(1))
        for im in imena:
            lab_t = f"транслит «{str(im)[:40]}»"
            entries.append((_translit_imeni(_norm_imeni(im)), lab_t))
            entries.append((_translit_imeni(str(im).lower()), lab_t))
            for tok in re.split(r"[\s,()/–-]+", str(im)):
                tokn = _norm_imeni(tok)
                if tokn:
                    entries.append((tokn, f"имя «{tok}»"))
        # (5) токен составного H1-стема (короткие 1-символьные стемы не
        #     сверяются — «w»/«si» совпадают с единицами формул; гард —
        #     при выборке ниже по len(st))
        if h1:
            for tok in re.split(r"[_\-]+", h1):
                if tok:
                    entries.append((tok, f"токен H1-стема «{h1}»"))
        for var, lab in entries:
            index.setdefault(var, []).append((lab, ct))

    dubli = []
    for s in stubs:
        st = s["path"].stem
        hits: list[tuple[str, str]] = []
        # (1) CAS: стем заглушки — CAS-номер заполненной карточки
        if cas_re.fullmatch(st):
            hits += [(f"cas {st}", t) for t in po_cas.get(st, [])]
        cas_fm = _cas_fm(s["fm"])
        if cas_fm and cas_fm != st:
            hits += [(f"cas {cas_fm}", t) for t in po_cas.get(cas_fm, [])]
        # правила 2–5 по индексу: одна находка на карточку (первая по
        # приоритету правил — порядок индексации), карта CAS-хита скипается
        seen = {t for _, t in hits} | {st}
        for lab, ct in index.get(st, []):
            if ct in seen:
                continue
            if len(st) < 2 and lab.startswith("токен H1-стема"):
                continue
            seen.add(ct)
            hits.append((lab, ct))
        if hits:
            useen: set[tuple[str, str]] = set()
            uniq = [h for h in hits if not (h in useen or useen.add(h))]
            dubli.append((st, uniq))
    return {"dubli": dubli,
            "provereno_zaglushek": len(stubs),
            "provereno_kartochek": len(filled)}


# шаблон химической формулы первого токена состава (гард правила 2):
# «TiN», «SiO2», «CuSO4·5H2O» — химия; «Сталь09Г2», «полимер» — текст
FORMULA_RE = re.compile(r"^(?:[A-Z][a-z]?\d*·?)+$")

# минимальная длина ключа полного имени (гард правила 3): короче —
# аббревиатуры, ложные пары (калибровка 2026-12-19: «cr» хром/CR неопрен,
# «ir» иридий/SNR, «tin» нитрид титана TiN/tin олово — все НЕ дубли)
MIN_LEN_IMENI = 4


def sobrat_skrytye_dubli(real: list[dict]) -> dict:
    """Аудит СКРЫТЫХ дублей среди ЗАПОЛНЕННЫХ карточек материалов
    (запись «нерешенные проблемы.md» 2026-12-19 — запрос владельца:
    «проверь возможно среди материалов есть скрытые дубли… (предположение:
    сравнивать тип материала, плотность, возможно есть более уникальны
    свойства материала, возможно электропроводность)»; встроен
    повторяющимся механизмом фонда Б2 — прогон с каждым пересозданием
    трекера/реестров; очередь — Трекер 1).

    Пары «все-ко-всем» по УНИКАЛЬНЫМ признакам ОДНОГО вещества:
    (1) CAS: одинаковый номер формата N-N-N у двух разных карточек;
    (2) формула: первый токен «химический_состав» — шаблон химической
        формулы (FORMULA_RE), остаток состава чисто описательный
        (без цифр/«+» — иначе смешанный состав: ZrO₂ + 8Y₂O₃ ≠ ZrO₂;
        у марок сталей/сплавов состав текстовый — вне правила),
        гидраты «·» — и целиком, и безводной частью;
    (3) полное имя: транслит нормализованного имени («названия» и
        H1-заголовок ТЕЛА карточки — не id-подобные тоже) с гардом
        длины ≥ MIN_LEN_IMENI; ТОКЕНЫ имён и физические свойства
        (плотность, электропроводность — предположение владельца)
        НЕ сверяются все-ко-всем: совпадения физики КЛАССОВ —
        не дубли (калибровка прототипа 2026-12-19: 28 групп
        одинаковых плотностей — стали ~7850, каучуки ~920, уран DU/
        U-235 ~19050 и т.п. — разные вещества; пары-аббревиатуры
        «cr»/«ir»/«tin» — ложные).

    Найденная пара — КАНДИДАТ: закрытие — алиас baza.ALIASES +
    удаление одной из карточек (прецеденты sic/mgb2, партии 25/26) —
    решением сессии (граница автоматизации 1.4: скрипт собирает факт,
    сессия проверяет).

    Калибровка (2026-12-19, база 426/384): правила 1–3 — 0 пар;
    регрессия — симуляция карточки-дубля (одинаковые CAS/имя/формула)
    ловится всеми тремя правилами.

    Возвращает {"pary": [(правило, стем1, стем2), …], "provereno": N}.
    """
    filled = [c for c in real if status_of(c["fm"]) not in STUB_STATUSES
              and status_of(c["fm"]) != ""]
    po_cas: dict[str, list[str]] = {}
    po_formule: dict[str, list[str]] = {}
    po_imeni: dict[str, list[str]] = {}
    for c in filled:
        ct = c["path"].stem
        fm = c["fm"] or {}
        # (1) CAS
        cas = _cas_fm(fm)
        if cas:
            po_cas.setdefault(cas, []).append(ct)
        # (2) формула (гард FORMULA_RE + чистый остаток состава)
        sostav = str(fm.get("химический_состав") or "").strip()
        if sostav:
            tok = re.split(r"[\s(,;]+", sostav)[0]
            rest = sostav[len(tok):].strip()
            rest_chist = not re.search(r"[0-9₀-₉+]", rest)
            if rest_chist and tok and FORMULA_RE.fullmatch(tok):
                k = _norm_imeni(tok).split("·", 1)[0]
                if k:
                    po_formule.setdefault(k, []).append(ct)
        # (3) полное имя: «названия» + H1-заголовок тела (не id-подобные
        # тоже); тело — после закрывающего «---» (комментарии front
        # matter не попадают; шаблон карточки — ровно 2 строки «---»:
        # открывающий и закрывающий)
        imena = [str(v) for v in (fm.get("названия") or [])]
        text = c.get("text") or ""
        chasti = re.split(r"^---\s*$", text, maxsplit=2, flags=re.M)
        telo = chasti[2] if len(chasti) >= 3 else ""
        m_h1 = re.search(r"^# (.+)$", telo, re.M)
        if m_h1:
            imena.append(m_h1.group(1))
        seen_local: set[str] = set()
        for im in imena:
            k = _translit_imeni(_norm_imeni(im))
            if k and len(k) >= MIN_LEN_IMENI and k not in seen_local:
                seen_local.add(k)
                po_imeni.setdefault(k, []).append(ct)

    pary: list[tuple[str, str, str]] = []
    seen_par: set[tuple[str, str, str]] = set()

    def _dobavit(rule: str, stems: list[str]):
        for i, a in enumerate(stems):
            for b2 in stems[i + 1:]:
                key = (rule, min(a, b2), max(a, b2))
                if key not in seen_par:
                    seen_par.add(key)
                    pary.append((rule, key[1], key[2]))

    for cas, stems in po_cas.items():
        if len(stems) > 1:
            _dobavit(f"cas {cas}", stems)
    for formul, stems in po_formule.items():
        if len(stems) > 1:
            _dobavit(f"формула «{formul}»", stems)
    for imya, stems in po_imeni.items():
        if len(stems) > 1:
            _dobavit(f"имя «{imya}»", stems)
    return {"pary": pary, "provereno": len(filled)}


def sobrat_flagi_dubley(real: list[dict],
                        dc: dict | None = None,
                        dz: dict | None = None,
                        sd: dict | None = None) -> dict:
    """Флаги-кандидаты дублей для очередей заполнения Б2 (запись
    владельца № 2 2026-12-26 из «проблемы/нерешенные проблемы.md»: «при
    работе с карточками всегда вначале проверять не является ли карточка
    дублем чтобы не проводить лишних вебпоисков»). Кросс-сверка
    ДЕТЕКТОРОВ дублей фонда Б2 — правила остаются в их единственном
    месте (F26), здесь только потребление: дубли по CAS —
    sobrat_dubli_cas, дубли-заглушки — sobrat_dubli_zaglushek, скрытые
    дубли — sobrat_skrytye_dubli (все три уже прогоняются в
    sobrat_dannye — результаты передаются, повторной сверки нет).
    Флаг прикрепляется к строкам очередей заполнения (null-долг,
    «причины „нет данных“», «изделие/габариты», приоритет заглушек), а
    карточки-кандидаты сортируются ВПЕРЁД — проверка дубля видна
    агенту ДО веб-поиска (первая очередь стадии Б2; Трекер 1).
    Граница автоматизации 1.4: кандидат — не приговор, слияние/алиас —
    решением сессии (прецеденты sic/mgb2).

    Возвращает {"flagi": {стем: [строки-флаги]}, "vsego": N}.
    """
    dc = dc if dc is not None else sobrat_dubli_cas(real)
    dz = dz if dz is not None else sobrat_dubli_zaglushek(real)
    sd = sd if sd is not None else sobrat_skrytye_dubli(real)
    flagi: dict[str, list[str]] = {}

    def _dobavit(stem: str, flag: str) -> None:
        spisok = flagi.setdefault(stem, [])
        if flag not in spisok:
            spisok.append(flag)

    for cas, stems in dc["dubli_cas"].items():
        gruppa = ", ".join(f"`{s}`" for s in stems)
        for st in stems:
            _dobavit(st, f"дубль по CAS {cas}: группа {gruppa}")
    for st, hits in dz["dubli"]:
        for pravilo, ct in hits:
            _dobavit(st, f"дубль-заглушка: {pravilo} → `{ct}`")
    for rule, a, b2 in sd["pary"]:
        _dobavit(a, f"скрытый дубль ↔ `{b2}` ({rule})")
        _dobavit(b2, f"скрытый дубль ↔ `{a}` ({rule})")
    return {"flagi": flagi, "vsego": len(flagi)}


# классы-смеси: CAS не нормируется (директива CAS 2026-12-06 — обоснование
# живёт в комментарии поля); остальные классы KLASSY_MATERIALOV — чистые
# вещества, обязанные нести номер либо причину
KASSY_SMSEY = {"сплав", "композит"}


def sobrat_veschestva_bez_cas(real: list[dict]) -> dict:
    """Вещества, обязанные иметь CAS, без номера (запрос владельца
    2026-12-17 из «проблемы/нерешенные проблемы.md»: «нигде не
    проверяется в едином трекере (некоторые вещества обязаны иметь
    кас)»): заполненные карточки (не заглушки) классов ЧИСТЫХ веществ —
    все классы KLASSY_MATERIALOV, кроме смесей «сплав»/«композит» —
    с cas null/без номера формата N-N-N. Закрытие очереди — номер CAS
    веб-поиском ЛИБО причина-обоснование в комментарии поля (растворы
    электролитов, товарные смеси, марки без номера — директива CAS
    2026-12-06; ПРИЗНАЁТСЯ ГЕНЕРАТОРОМ с 2026-12-26 — партия «вещества
    без CAS» по записи № 2: непустой комментарий-обоснование к cas либо
    значение-причина «не заполняется по причине: …» закрывают карточку —
    до этого признавался только номер, и карточки с причинами зависали в
    очереди вечно); извлечение CAS — хелпер _cas_fm (одно место логики).

    Возвращает {"ochered": [(стем, класс)], "vsego": N,
    "smesey_vne_proverki": M}.
    """
    ochered, smesi = [], 0
    for c in real:
        st = status_of(c["fm"])
        if st in STUB_STATUSES or not st:
            continue          # заглушки заполняются после карточек с данными
        klass = str((c["fm"] or {}).get("класс") or "").strip()
        if klass in KASSY_SMSEY:
            smesi += 1        # смеси — вне проверки обязанности
            continue
        if not _cas_fm(c["fm"]):
            # причина-обоснование закрывает карточку (директива CAS
            # 2026-12-06): комментарий к полю cas либо значение-причина
            m = re.search(r"^cas:\s*(.+)$", c["text"] or "", re.M)
            stroka = m.group(1).strip() if m else ""
            znach, _, komment = stroka.partition("#")
            prichina = (znach.strip().startswith("не заполняется")
                        or len(komment.strip()) >= 10)
            if not prichina:
                ochered.append((c["path"].stem, klass or "—"))
    ochered.sort(key=lambda par: (-KLASSY_MATERIALOV.index(par[1])
                                  if par[1] in KLASSY_MATERIALOV else 99, par[0]))
    return {"ochered": ochered, "vsego": len(ochered),
            "smesey_vne_proverki": smesi}
