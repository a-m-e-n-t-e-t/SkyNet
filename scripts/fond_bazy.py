# 2026-12-19 (реестр улучшений №24 — оптимизация sobrat_dubli_zaglushek, приёмка §6.6, issue №3375): ВНЕСЕНО — индекс вариантов вместо повторного извлечения профиля на каждую пару «заглушка × карточка» (было ~1,87 млн вызовов _norm_imeni за прогон O(заглушки×карточки)); профиль каждой заполненной карточки собирается один раз, правила 2–5 и вывод сохранены 1:1 (сверка на текущей базе — вывод идентичен: 57 заглушек × 369 карточек, 0 дублей; калибровки партии 26 воспроизведены: mgb2/sic ловится, zro2 против 8ysz не ловится); замер 3,77 с → 0,07 с (53×, зона выросла с 18.12). Сигнатура и CLI не менялись — потребители (issue_trackers.py, master_cycle.py) без правок; протокол пересмотра R12 — проблемы/протоколы_пересмотров.md. Патч-прототип — анализ/Патч_оптимизация_fond_bazy_dubli_fast.py; строка реестра удалена тем же коммитом.
# 2026-12-18 (ревизия автоматики — правило 8 «требования к ии/правила_коммитов.md», запись 3 «нерешенные проблемы.md»): шапка укомпакована — датированные протоколы пересмотров старше последних 3 удалены (полная история — git log этого файла и реестр проблемы/протоколы_пересмотров.md, правило 11); ниже — последние записи. Логика кода не менялась.
# 2026-12-17 (запрос владельца из «проблемы/нерешенные проблемы.md»: «кажется кас код ищется 2 раза и нигде не проверяется в едином трекере (некоторые вещества обязаны иметь кас)» — issue №3375): ВНЕСЕНО: (1) извлечение CAS сведено в единый хелпер _cas_fm — было продублировано в sobrat_dubli_cas и _cas_statistika (+ третий экземпляр добавил аудит дублей-заглушек) — F26 одно место логики; (2) НОВАЯ sobrat_veschestva_bez_cas — очередь веществ классов чистых веществ (KLASSY_MATERIALOV без смесей «сплав»/«композит» — KASSY_SMSEY) с cas null/без номера — раньше в трекере была только метрика cas-статистики, очереди обязанности не было; результат — в ст_б2 (значение + очередь), сводку (_bez_casa), детально; рендер — Трекер 1 (issue_trackers.py тем же коммитом). Соизменения тем же коммитом: issue_trackers.py, алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5), scripts/README.md, R12-комментарии ediny-treker.yml и nightly-registries.yml, волна равных дат (шаблоны/скрипты/воркфлоу/карточки).
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-17 (остаточный долг записи 3 «проблемы/нерешенные проблемы.md» — партия 26, issue №3375): ВНЕСЁНО — аудит дублей-заглушек веществ встроен повторяющимся механизмом фонда Б2 (раз в цикл трекера): НОВАЯ sobrat_dubli_zaglushek(real) — сверка заглушек (STUB_STATUSES) с заполненными карточками по правилам партии 26 (CAS, H1-стем, формула включая гидраты «·», нормализованное имя/транслит, токен составного H1-стема; калибровка на живой базе: 64/357 — 0 дублей, регрессия mgb2/sic ловится, zro2 против смешанного состава 8ysz не ложится — остаток состава без цифр/«+»), результат — в ст_б2 (значение + очередь «дубли-заглушки веществ»), сводку (_dubley_zaglushek) и детально; рендер — Трекер 1 (issue_trackers.py, тем же коммитом). Соизменения тем же коммитом: issue_trackers.py (раздел аудита в Трекере 1 + сводка; правка устаревшей ссылки «ALIASES в sync_materials.py» → baza.py), алгоритмы/00_единый_алгоритм.md (раздел 1.5 — сборщик Б1–Б3; раздел 2.2 п. 3 — ALIASES в baza.py + повторяющийся аудит), scripts/README.md, R12-комментарии ediny-treker.yml и nightly-registries.yml (запускают issue_trackers.py/master_cycle.py — потребители).
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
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

# 2026-12-10 (П6 — мемоизация сборщиков; аудит скриптов,
# анализ/2026-12-10_анализ_слияния_воркфлоу.md): сбор
# кэшируется декоратором baza.kesh_sobralki — один прогон
# ediny_treker.py звал этот сборщик 2 раза (дважды внутри
# mcyc.sobrat_dannye: ediny_treker и build_12).
from baza import Baza, heading_stem, kesh_sobralki  # noqa: F401 — единый скан базы (тип для подсказок; heading_stem — H1-стем карточки: правило аудита дублей-заглушек)
from konstanty import (KLASSY_MATERIALOV, PRICHINA_NEZAPOLNENIYA,  # noqa: F401 — KLASSY_MATERIALOV: классы чистых веществ для проверки обязанности CAS
                       STUB_STATUSES)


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
# 2026-12-17 (запись 1 «проблемы/нерешенные проблемы.md», правило §6
# правил коммитов — единый маркер): добавлена альтернатива
# долг[а-яё]*\s+поиск[а-яё]* — причина, несущая ЯВНЫЙ маркер «долг
# поиска» / «долги поиска», считается долгом поиска независимо от
# остальной формулировки (аудит: 1521 причина с маркером, из них старым
# regex ловилась 1 — трекер не видел долги, проблемы терялись).
NET_DANNYH_RE = re.compile(
    r"(в\s+источник\w*\s+карточки\s+чис|чис\w*\s+нет\b|нет\s+данных"
    r"|нет\s+в\s+источник|не\s+найдено|нет\s+в\s+свободном\s+доступе"
    r"|не\s+публику\w*|отсутств\w*\s+данн\w*"
    r"|долг[а-яё]*\s+поиск[а-яё]*)",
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
    веб-поиском либо причина-обоснование в комментарии поля (растворы
    электролитов, товарные смеси, марки без номера — директива CAS
    2026-12-06); извлечение CAS — хелпер _cas_fm (одно место логики).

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
            ochered.append((c["path"].stem, klass or "—"))
    ochered.sort(key=lambda par: (-KLASSY_MATERIALOV.index(par[1])
                                  if par[1] in KLASSY_MATERIALOV else 99, par[0]))
    return {"ochered": ochered, "vsego": len(ochered),
            "smesey_vne_proverki": smesi}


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
        if _cas_fm(c["fm"]):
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


def och(zagolovok: str, spisok: list, top: int | None = 15):
    """Очередь стадии: (заголовок, показ ≤ top позиций, всего — РЕАЛЬНЫЙ
    размер). Колонка «В очереди» сводки стадий суммирует «всего», а не
    длину усечённого показа — запись 4 «нерешенные проблемы.md»
    (2026-12-18): сводка раздела 1 обязана показывать реальное число
    проблем, как разделы 0–12; top=None — показ без усечения.
    """
    spisok = list(spisok)
    return (zagolovok, spisok[:top] if top is not None else spisok,
            len(spisok))


@kesh_sobralki
def sobrat_dannye(b: Baza) -> dict:
    """Снимок фундамента базы по стадиям Б1–Б3 (STADII_FUNDAMENTA).

    Возвращает словарь:
      б1/б2/б3 — {значения: [(метрика, число/строка)],
                  очереди: [(заголовок, показ ≤15, всего)]} — снимок
                  факта по машиночитаемым полям карточек;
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
    up_st = _upomyanutye_standarty(b)   # упоминания без карточек — запись 9

    # ── Б2: материалы (real) + фантастические (для С2 канона) ──
    real = b.zone("реальные данные/материалы")
    nd = sobrat_null_dolg(real)
    dc = sobrat_dubli_cas(real)
    dz = sobrat_dubli_zaglushek(real)   # повторяющийся аудит дублей-заглушек (запись 3)
    bvc = sobrat_veschestva_bez_cas(real)  # вещества без CAS — обязанность чистых классов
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

    # ── Б2: материальные очереди Трекера 1 и инварианты Трекера 8
    #    (аудит 2026-12-09: все очереди трекера — в оптимальные стадии;
    #    формулировки списков — как в разделах Трекеров 1/8, сбор — здесь,
    #    одно место логики F26; порядок: блокирующие → контентное
    #    заполнение → фоновые долги партиями → ВЕРИФИКАЦИЯ последней —
    #    директива владельца 2026-12-19: сверка со вторыми источниками
    #    финальна по финальным данным, контентные очереди закрываются
    #    раньше, один батч веб-поиска по всему заполненному) ──
    known_mat = b.material_stems()
    visyachie_mat = {st: src for st, src in refs.items()
                     if st not in known_mat}
    stroki_visyachih = [
        f"`{s}` — {len(src)} ссылок" for s, src in
        sorted(visyachie_mat.items(), key=lambda kv: -len(kv[1]))]
    izvlecheny = [c["path"].stem for c in real
                  if status_of(c["fm"]) == "извлечено"]
    klass_proch = [c["path"].stem for c in real
                   if status_of(c["fm"]) not in STUB_STATUSES
                   and status_of(c["fm"]) != ""
                   and str(c["fm"].get("класс")) == "прочее"]
    bez_sostava = [c["path"].stem for c in real
                   if status_of(c["fm"]) not in STUB_STATUSES
                   and (c["fm"].get("химический_состав") in (None, "", "null"))]
    avto_var: list[tuple[str, str]] = []
    for c in real:
        for v in c["fm"].get("структурные_варианты") or []:
            if isinstance(v, dict) and variant_bez_dannyh(v):
                avto_var.append((c["path"].stem, str(v.get("id")
                                                     or v.get("вариант"))))
                break
    kachestvennye = [c["path"].stem for c in real
                     if status_of(c["fm"]) not in STUB_STATUSES
                     and status_of(c["fm"]) != ""
                     and material_bez_chisel(c["fm"])]
    bez_tseny_var: list[tuple[str, str]] = []
    for c in real:
        for v in c["fm"].get("структурные_варианты") or []:
            if isinstance(v, dict) and variant_bez_ceny(v):
                bez_tseny_var.append((c["path"].stem, str(v.get("id") or "")))
    gruppy_trev = [c["path"].stem for c in real
                   if str(c["fm"].get("исследовательская_группа") or "")
                   == "требует_верификации"]
    bez_mono = [c for c in real if poly_bez_mono(c["fm"])]
    bez_poly = [c for c in real if mono_bez_poly(c["fm"])]
    # инварианты пар моно↔поли (Трекер 8 §1–§6): уникальные стемы-нарушители
    mp = sobrat_mono_poli(real + fant)
    mp_narushiteli: dict[str, list[str]] = {}
    for vid in ("zerkalo", "napravl", "invar", "plotn", "radiaciya", "prochn"):
        for line in mp[vid]:
            mp_narushiteli.setdefault(line.split("`")[1], []).append(vid)
    stroki_mp = [f"`{stem}` — {', '.join(sorted(set(vidy)))}"
                 for stem, vidy in sorted(mp_narushiteli.items())]
    # причины-«нет данных» / «изделие» / «габариты» (фоновые — партиями)
    def _stroki_prichin(karty_prichin: dict) -> list[str]:
        return [f"`{stem}` — {len({p for s in po_blokam.values() for p in s})}"
                " полей"
                for stem, po_blokam in sorted(
                    karty_prichin.items(),
                    key=lambda x: (-len({p for s in x[1].values()
                                         for p in s}), x[0]))]
    stroki_netd = _stroki_prichin(nd["netd_karty"])
    stroki_izd_gab = [
        f"`{stem}` — изделие {len({p for s in nd['izd_karty'].get(stem, {}).values() for p in s})} / "
        f"габариты {len({p for s in nd['gab_karty'].get(stem, {}).values() for p in s})}"
        for stem in sorted(set(nd["izd_karty"]) | set(nd["gab_karty"]))]
    stroki_dubley = [
        f"CAS `{cas}` — {len(stems)} карточки: " + ", ".join(f"`{s}`" for s in stems)
        for cas, stems in sorted(dc["dubli_cas"].items(),
                                 key=lambda kv: (-len(kv[1]), kv[0]))]
    stroki_dubley_zaglushek = [
        f"`{st}` — " + "; ".join(f"{pravilo} → `{ct}`" for pravilo, ct in hits)
        for st, hits in dz["dubli"]]
    stroki_bez_casa = [f"`{st}` ({kl})" for st, kl in bvc["ochered"]]

    # ── сборка стадий (формулировки — STADII_FUNDAMENTA в konstanty.py) ──
    st_b1 = {"значения": [("карточек стандартов", len(standardy)),
                           ("карточек исследовательских групп", len(gruppy)),
                           ("упоминаний-кандидатов стандартов в карточках "
                            "без карточки (заглушки по п. 5.1; Трекер 3 "
                            "§6)", len(up_st["kandidaty"])),
                           ("упоминаний-эквивалентов в телах карточек "
                            "стандартов (сверять, не дубли; Трекер 3 §6)",
                            len(up_st["ekvivalenty"]))],
             "очереди": [och("висячие ссылки на стандарты (создать карточку "
                          "по единому алгоритму, раздел 3.6)",
                          [f"`{s}` — {len(v)} ссылок"
                           for s, v in sorted(vis_st.items(),
                                              key=lambda kv: -len(kv[1]))],
                          top=None),
                         och("висячие ссылки на исследовательские группы "
                          "(создать карточку по единому алгоритму, раздел 3.7)",
                          [f"`{g}` — {len(v)} карточек"
                           for g, v in sorted(vis_gr.items(),
                                              key=lambda kv: -len(kv[1]))],
                          top=None),
                         och("обозначения-кандидаты стандартов — упомянуты в "
                          "карточках (поля + тела), карточки нет "
                          "(запись 9 «нерешенные проблемы.md» закрыта "
                          "2026-12-17 — очередь больше не живёт в "
                          "комментариях issue: пересоздаётся с каждым "
                          "прогоном; создать заглушку по п. 5.1 правил "
                          "коммитов — минимум обозначение, «долг поиска» "
                          "в теле; полное заполнение — конвейер 3.6; "
                          "Трекер 3 §6)",
                          [f"`{s}` — {sum(v.values())} упоминаний "
                           f"({len(v)} карточек: "
                           + ", ".join(f"`{k}`" for k in sorted(v)[:3])
                           + ("…" if len(v) > 3 else "") + ")"
                           for s, v in sorted(up_st["kandidaty"].items(),
                                              key=lambda kv: -sum(
                                                  kv[1].values()))]),
                         och("упоминания-эквиваленты в телах карточек "
                          "стандартов — сверить при заполнении, не дубли "
                          "(префикс DIN EN ≡ EN; запись 9; Трекер 3 §6)",
                          [f"`{s}` — {sum(v.values())} упоминаний "
                           f"({len(v)} карточек)"
                           for s, v in sorted(up_st["ekvivalenty"].items(),
                                              key=lambda kv: -sum(
                                                  kv[1].values()))])]}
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
                            len(dc["dubli_cas"])),
                           ("дублей-заглушек веществ (аудит партий 25/26; "
                            "Трекер 1)", len(dz["dubli"])),
                           ("веществ без CAS (классы чистых веществ; "
                            "обязанность номера либо причина — запрос "
                            "владельца 2026-12-17; Трекер 1)", bvc["vsego"]),
                           ("верификация: извлечено → верифицировано "
                            "(Трекер 1)", len(izvlecheny)),
                           ("причин-«нет данных» полей (долг поиска; "
                            "Трекер 1)", nd["netd_vsego"]),
                           ("причин-«изделие/габариты» полей (переписать; "
                            "Трекер 1)", nd["izd_vsego"] + nd["gab_vsego"]),
                           ("пар моно↔поли с нарушенными инвариантами "
                            "(Трекер 8 §1–§6)", len(mp_narushiteli))],
             "очереди": [och("заглушки материалов с обратными ссылками "
                          "(приоритет заполнения — Трекер 1)",
                          [f"`{s}` — {n} ссылок"
                           for s, n in priorit_zaglushki[:10]]),
                         och("null-долг свойств — БЛОКИРУЮЩАЯ очередь "
                          "(директива 2026-12-07, уточнение 2026-12-10: "
                          "прогноз по материалу с null-свойствами "
                          "некорректен — гейт кандидата С7, заполненные "
                          "кандидаты не ждут глобального нуля — «нет данных "
                          "по значимым» (ai_improvements.py); до нуля "
                          "null-долга Б2 не считается закрытой; "
                          "cas-без-номера "
                          "и дубли по CAS — фоновые, не блокируют)",
                          [f"`{stem}` — "
                           f"{sum(len(p) for p in bloki.values())} "
                           "null-полей"
                           for stem, bloki in nd["karty_null"]],
                          top=None),
                         och("висячие ссылки на материалы — упомянуты в базе, "
                          "карточки нет вовсе (Трекер 3/1; Т03 — "
                          "критический; ссылки из BOM закроет прогон "
                          "конвейером карточек (card-pipeline.yml) "
                          "заглушками, ссылки из реализаций — "
                          "курирование: карточка по разделу 3.1, алиас "
                          "или правка поля)",
                          stroki_visyachih),
                         och("заполненные с классом «прочее» — уточнить класс "
                          "(Трекер 1)",
                          [f"`{s}`" for s in klass_proch]),
                         och("заполненные без химического состава (Трекер 1)",
                          [f"`{s}`" for s in bez_sostava]),
                         och("варианты без блоков данных — авто-варианты, "
                          "заполнить при верификации (Трекер 1)",
                          [f"`{s}` → `{v}`" for s, v in avto_var]),
                         och("только качественные данные — числа к следующему "
                          "циклу (Трекер 1)",
                          [f"`{s}`" for s in kachestvennye]),
                         och("варианты без цены без обоснования — фоновая, "
                          "партиями (Трекер 1)",
                          [f"`{s}` → `{v}`" for s, v in bez_tseny_var]),
                         och("исследовательская_группа: требует_верификации — "
                          "определить по источникам (Трекер 1)",
                          [f"`{s}`" for s in gruppy_trev]),
                         och("пара моно↔поли — вариант без ответа о втором "
                          "(Трекер 1; поли без моно + моно без поли)",
                          [f"`{c['path'].stem}` ({c['fm'].get('класс') or '—'})"
                           for c in bez_mono + bez_poly]),
                         och("пары моно↔поли с нарушенными инвариантами "
                          "(Трекер 8 §1–§6: zerkalo стойкость / napravl "
                          "направление / invar инварианты / plotn "
                          "плотность / radiaciya радиация / prochn "
                          "прочность; полный разбор пары — раздел "
                          "«Трекер 8» единого трекера)",
                          stroki_mp),
                         och("причины «нет данных» — долг поиска в других "
                          "источниках, фоновая партиями (Трекер 1; "
                          "директива 2026-12-03)",
                          stroki_netd),
                         och("причины «изделие/габариты части» — переписать на "
                          "вещество/вариант, фоновая партиями (Трекер 1; "
                          "директива 2026-12-06)",
                          stroki_izd_gab),
                         och("дубли по CAS — слить в одну карточку, фоновая "
                          "партиями (Трекер 1; запрос 2026-12-06)",
                          stroki_dubley),
                         och("дубли-заглушки веществ — заглушка совпадает с "
                          "заполненной карточкой по правилам партии 26 (CAS, "
                          "H1-стем, формула включая гидраты, имя/транслит, "
                          "токен составного H1-стема); закрытие — алиас "
                          "ALIASES scripts/baza.py + удаление заглушки "
                          "(прецеденты sic/mgb2, партии 25/26; Трекер 1; "
                          "остаточный долг записи 3 «нерешенные "
                          "проблемы.md» закрыт 2026-12-17)",
                          stroki_dubley_zaglushek),
                         och("вещества без CAS — классы чистых веществ "
                          "обязаны нести номер либо причину-обоснование "
                          "(запрос владельца 2026-12-17: «некоторые "
                          "вещества обязаны иметь кас»; смеси "
                          "«сплав»/«композит» — вне проверки; закрытие — "
                          "веб-поиск номера либо причина в комментарии "
                          "поля — директива CAS 2026-12-06; Трекер 1)",
                          stroki_bez_casa),
                         och("верификация: извлечено → верифицировано — сверка "
                          "со вторым независимым источником — ПОСЛЕДНЯЯ "
                          "очередь Б2 (директива владельца 2026-12-19, "
                          "запись «проблемы/нерешенные проблемы.md»: "
                          "порядок проблем внутри шага — под оптимальное "
                          "решение; сверка финальна по финальным данным: "
                          "контентные очереди заполнения закрываются "
                          "раньше, один батч веб-поиска по всему "
                          "заполненному, повторных раундов нет; Трекер 1; "
                          "заодно числа качественных карточек и цены "
                          "вариантов)",
                          [f"`{s}`" for s in izvlecheny])]}
    st_b3 = {"значения": [("карточек технологий", len(tehnologii))],
             "очереди": [och("висячие ссылки на технологии (создать карточку "
                          "по единому алгоритму, раздел 3.3)",
                          [f"`{t}` — {len(v)} ссылок"
                           for t, v in sorted(vis_teh.items(),
                                              key=lambda kv: -len(kv[1]))],
                          top=None)]}

    svodka = {
        "_standardov": len(standardy),
        "_grupp": len(gruppy),
        "_visyachih_na_standarty": len(vis_st),
        "_visyachih_na_gruppy": len(vis_gr),
        "_upomyanutyh_standartov": len(up_st["kandidaty"]),
        "_ekvivalentov_standartov": len(up_st["ekvivalenty"]),
        "_materialov": len(real),
        "_zaglushek": len(zaglushki),
        "_zaglushek_s_sylkami": len(priorit_zaglushki),
        "_cas_zapolnen": cas_s["заполнен"],
        "_cas_bez_nomera": cas_s["null_без_номера"],
        "_null_dolg_poley": nd["null_vsego"],
        "_null_dolg_kartochek": len(nd["karty_null"]),
        "_dubley_cas_grupp": len(dc["dubli_cas"]),
        "_dubley_cas_lishnih": dc["lishnih"],
        "_dubley_zaglushek": len(dz["dubli"]),
        "_bez_casa": bvc["vsego"],
        "_visyachih_materialov": len(visyachie_mat),
        "_izvlecheny": len(izvlecheny),
        "_klass_prochee": len(klass_proch),
        "_bez_sostava": len(bez_sostava),
        "_avto_variantov": len(avto_var),
        "_kachestvennyh": len(kachestvennye),
        "_variantov_bez_tseny": len(bez_tseny_var),
        "_grupp_trebuet_verifikacii": len(gruppy_trev),
        "_par_bez_otveta": len(bez_mono) + len(bez_poly),
        "_mp_narushiteley": len(mp_narushiteli),
        "_prichin_netd_poley": nd["netd_vsego"],
        "_prichin_izd_gab_poley": nd["izd_vsego"] + nd["gab_vsego"],
        "_fant_materialov": len(fant),
        "_tehnologiy": len(tehnologii),
        "_visyachih_na_tehnologii": len(vis_teh),
    }
    return {"б1": st_b1, "б2": st_b2, "б3": st_b3,
            "детально": {"null_dolg": nd, "dubli_cas": dc,
                         "dubli_zaglushek": dz,
                         "veschestva_bez_cas": bvc,
                         "cas_statistika": cas_s,
                         "стандарты": standardy, "группы": gruppy,
                         "материалы": real, "фант_материалы": fant,
                         "технологии": tehnologii,
                         "висячие_стандарты": vis_st,
                         "упомянутые_стандарты": up_st,
                         "висячие_группы": vis_gr,
                         "висячие_технологии": vis_teh},
            "сводка": svodka}

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (R11, волна С0 — директива полного подбора, issue №3375): пересмотрен против шаблоны/шаблон_материала.md (правка — конвенция заполнения поля «альтернативы»: аналоги без карточек указываются стемами, заглушки §15a.2; стандарты не отсекают ИИ-альтернативы; поля и версия_схемы не менялись) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): протокол соизменения звена 2 — этот скрипт правился в партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)); против 00_единый_алгоритм.md (разделы 2.12 и 1.5): конвейер и CLI согласованы с новой формулировкой — правки алгоритма не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): пересмотрен против правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)) — анализ: правка алгоритма — раздел 4.0 (описание С0 без разделов тела) и konstanty.py STADIYA_SOIZMENENY: конвейеры карточек, структура шаблонов и обязательные поля не менялись (перераспределение очередей между стадиями — логика master_cycle.py, не шаблоны и не карточки) — правки не требуются.

# 2026-12-18 (партия записи 4 «нерешенные проблемы.md», issue №3375): очереди стадий Б1–Б3 переведены на кортеж (заголовок, показ ≤15, всего — реальный размер) через хелпер och() — колонка «В очереди» сводки стадий единого трекера/реестра считает «всего», а не длину усечённого показа: раньше Б2 показывала 126 (сумма срезов [:15]) при реальных 90+64+… из разделов Трекера 1. Потребители 3-кортежа соизменены тем же коммитом: master_cycle.py (сбор стадий С0–С8 и рендер реестра), ediny_treker.py (колонка раздела 1), issue_trackers.py (issue-режим Трекера 12).
