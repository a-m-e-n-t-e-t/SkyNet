#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — хелперы карточек материалов и пары моно↔поли (вынос из fond_bazy.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 5), issue №3375: блок «хелперы карточек
материалов + моно↔поли» вынесен из fond_bazy.py БЕЗ смены поведения —
тела функций дословны, летопись-комментарии перенесены вместе с кодом.
Состав: хелперы статусо-вариантной логики (status_of, poly_bez_mono,
mono_bez_poly, VARIANT_NAMED_KEYS, variant_bez_dannyh, variant_bez_ceny,
schisla, material_bez_chisel) и хелперы пар/инвариантов моно↔поли
(MP_ZERKALO, MP_INVARIANT, MP_MONO_GE, mp_chislo, mp_para, mp_osnovnoy,
mp_obyasneno) с единым сбором sobrat_mono_poli (рендер Трекера 8 —
issue_trackers.py build_8 через fb.sobrat_mono_poli; очередь Б2
единого цикла — master_cycle.py, тот же сбор).

Зависимости замкнуты (только встроенные типы; без re/Counter/baza/
konstanty) — обратной зависимости от fond_bazy нет, вынос обошёлся без
модуля-геттера (прецедент — dolgi_maskirovka, шаг 4 той же записи).
Потребители — ре-экспорт имён в fond_bazy.py: внутренние вызовы
status_of/schisla/material_bez_chisel/variant_bez_dannyh в сборщиках
fond_bazy (null-долг, дубли, диапазоны, новыеполя), прямой импорт из
fond_bazy в treker1_materialy.py (build_1), fb.sobrat_mono_poli и
ре-экспорт хелперов в issue_trackers.py (build_8 и Трекер 1) —
прецеденты: ре-экспорт razbor_kartochek/treker7_sootvetstvie/
treker1_materialy (2026-12-31, шаги 1–3 записи 3.9), dolgi_maskirovka
(шаг 4), fond_bazy (2026-12-06, F26). Без CLI.
Идемпотентен: повторный вызов сборщиков — тот же словарь.
"""
from __future__ import annotations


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


# ═══════════ моно↔поли: хелперы пар и инвариантов (Трекер 8) ═══════════
# Перенесены из issue_trackers.py (2026-12-09, аудит соответствия — запрос
# пользователя: «в трекере существуют очереди проблем не включенные в единый
# цикл; включи все очереди проблем даже пустые в оптимальные стадии»):
# инварианты пар — свойство карточек материалов (домен фундамента Б2), а
# очередь Б2 «пары с нарушенными инвариантами» и раздел «Трекер 8»
# используют ОДИН сбор — одно место логики, F26.
#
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
# инварианты фазы (блок, поле, отн. допуск, абс. допуск)
MP_INVARIANT = (("термические", "температура_плавления_C", 0.0, 5.0),
                ("термические", "теплоёмкость_Дж_кг_К", 0.02, 0.0),
                ("механические", "твердость_мооса", 0.0, 0.5),
                ("механические", "коэффициент_пуассона", 0.05, 0.0),
                ("механические", "коэффициент_демпфирования", 0.25, 0.0))
# направление моно ≥ поли (блок, поле, допуск пограничности)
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


def sobrat_mono_poli(karty: list[dict]) -> dict:
    """Инварианты и направления пар моно↔поли (Трекер 8; единый сбор для
    раздела трекера и очереди Б2 единого цикла — F26).

    karty — карточки материалов (реальные + фантастические); возвращает:
      pary            — число проверенных реальных пар;
      pary_fant       — число фантастических пар;
      zerkalo/napravl/pogran/pogran_ok/invar/plotn/plotn_ok/radiaciya/
      prochn          — списки строк-нарушений (§1–§6 Трекера 8).
    """
    pary = []
    for c in karty:
        pr = mp_para(c["fm"])
        if pr:
            pary.append((c, pr[0], pr[1]))

    zerkalo: list[str] = []     # §1 химия не зеркальна
    napravl: list[str] = []     # §2 моно < поли
    pogran: list[str] = []      # §2а погранично (±10 %)
    pogran_ok: list[str] = []   # §2а источники сверены
    invar: list[str] = []       # §3 инварианты фазы
    plotn: list[str] = []       # §4 плотность вне допуска
    plotn_ok: list[str] = []    # §4 объяснено пористостью/сортаментом
    radiaciya: list[str] = []   # §5 радиация ≥ 2
    prochn: list[str] = []      # §6 прочность против направления класса
    for c, mono, poly in pary:
        stem = c["path"].stem
        kl = str(c["fm"].get("класс") or "—")
        for sreda in MP_ZERKALO:
            a = mp_chislo(mono, "химическая_стойкость", sreda)
            p = mp_chislo(poly, "химическая_стойкость", sreda)
            if a is not None and p is not None and a != p:
                zerkalo.append(f"- `{stem}`: {sreda} — моно {a:.0f} / поли "
                               f"{p:.0f} (основной — {mp_osnovnoy(c['fm'])[:4]}; "
                               "химия инвариантна — зеркалировать на основной)")
        for blok, pole, dop in MP_MONO_GE:
            a = mp_chislo(mono, blok, pole)
            p = mp_chislo(poly, blok, pole)
            if a is None or p is None or a >= p:
                continue
            if dop and (p - a) <= dop * max(abs(a), abs(p)):
                if mp_obyasneno(c):
                    pogran_ok.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                                     "(источники обоих вариантов сверены: "
                                     "расхождение в пределах неопределённости "
                                     "источников — маркер «источники сверены» "
                                     "в комментарии поля)")
                else:
                    pogran.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                                  "(перекрытие источников ±10 % — проверить "
                                  "источники обоих вариантов; сверка — "
                                  "маркер «источники сверены» в комментарии "
                                  "поля)")
            else:
                napravl.append(f"- `{stem}`: {pole} — моно {a:g} < поли {p:g} "
                               "(ГЗ-рассеяние/ГЗ-диффузия: моно не может быть ниже)")
        for blok, pole, rtol, atol in MP_INVARIANT:
            a = mp_chislo(mono, blok, pole)
            p = mp_chislo(poly, blok, pole)
            if a is None or p is None:
                continue
            if abs(a - p) > max(atol, rtol * max(abs(a), abs(p))):
                invar.append(f"- `{stem}`: {pole} — моно {a:g} / поли {p:g} "
                             "(инвариант фазы — должно совпадать)")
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
                plotn.append(f"- `{stem}`: моно {a:g} / поли {p:g} — {dev * 100:.1f} % "
                             "(допуск {d:.1f} %; беспористая фаза — одинаково)".format(d=dop * 100))
            elif dev > 0.005:
                plotn_ok.append(f"- `{stem}`: {dev * 100:.1f} % — объяснено "
                                f"{'пористостью ' + str(por) + ' %' if por is not None else 'сортаментом/пористостью'}")
        a = mp_chislo(mono, "химическая_стойкость", "радиация")
        p = mp_chislo(poly, "химическая_стойкость", "радиация")
        if a is not None and p is not None and abs(a - p) > 1:
            radiaciya.append(f"- `{stem}`: моно {a:.0f} / поли {p:.0f} "
                             "(±1 — физика ГЗ-стоков/охрупчивания; больше — проверить)")
        for pole in ("предел_прочности_МПа", "предел_текучести_МПа"):
            a = mp_chislo(mono, "механические", pole)
            p = mp_chislo(poly, "механические", pole)
            if a is None or p is None:
                continue
            if kl == "металл" and p < a:
                prochn.append(f"- `{stem}` ({kl}): {pole} — поли {p:g} < моно {a:g} "
                              "(Холл–Петч: пластичный поли не слабее моно при 20 °C)")
            elif kl != "металл" and a < p:
                prochn.append(f"- `{stem}` ({kl}): {pole} — моно {a:g} < поли {p:g} "
                              "(хрупкие: ГЗ — слабые пути, моно не слабее поли)")

    return {"pary": len(pary),
            "pary_fant": sum(1 for c, _, _ in pary
                             if "фантастические" in c["zone"]),
            "zerkalo": zerkalo, "napravl": napravl, "pogran": pogran,
            "pogran_ok": pogran_ok, "invar": invar, "plotn": plotn,
            "plotn_ok": plotn_ok, "radiaciya": radiaciya, "prochn": prochn}
