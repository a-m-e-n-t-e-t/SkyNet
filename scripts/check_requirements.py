#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-08 (волна «соизменения не накапливаются», запрос пользователя:
#   «проверь, мне кажется, что соизменения при работе с трекером 12
#   не происходят, а накапливаются»): пересмотрен против
#   алгоритмы/00_единый_алгоритм.md и шаблонов (звено 2 «алгоритмы ↔
#   скрипты» и R11 — потребитель шаблонов) — реализуемые конвейеры и
#   зашитые структуры соответствуют, изменений не требуется.
# 2026-12-07 (вечер, поле канон_изделия, R11): пересмотрен против
#   шаблоны/шаблон_модели.md (добавлено опц. YAML-поле «канон_изделия» —
#   изделия канона, части моделей на уровне устройств; запрос 2026-12-07:
#   «в С2 ищутся и оцениваются только материалы и технологии, но не
#   изделия — как части модели») — соизменений не требуется: ворота
#   Т01–Т12 считаются по expected_subsystems, физика_канон,
#   реализация_промышленная/ии и используемые_* — новое опц. поле в
#   требованиях не участвует (изделия канона — ориентир кандидатов С6).
# 2026-12-07 (единый алгоритм — запрос пользователя: «вместо множества алгоритмов создай 1 и оптимизируй его (порядок выполнения, дублирование и так далее); одна из проблем — разделы Б1–Б3 должны быть между разделами С4–С7; замени существующие алгоритмы на 1 общий на GitHub»):
#   соизменён вместе с алгоритмы/ (18 файлов 00–17 объединены в
#   00_единый_алгоритм.md; соответствие старых номеров — раздел 0) и
#   scripts/konstanty.py (EDINYI_TSIKL: фундамент Б1–Б3 перенесён внутрь
#   цикла — между С5 и С6; поля «алгоритмы» стадий → 00_единый_алгоритм.md).
# 2026-12-04 (создание, запрос пользователя): «возможно для реализации моделей
#   нужно иметь какие либо требования (проанализируй работу алисы ии там были
#   как пара из требований: функциональность и соответствие реальны и
#   фантастических подсистем, но также нужны дополнительные требования)
#   составь алгоритм, скрипт, воркфлоу и задачу для требований к реализации» —
#   анализ работы Алисы ИИ (диалог «Эндоскелет Т-800: модернизация», режим
#   «Эксперт», v1→v28): пара требований (функциональность +
#   соответствие подсистем) дополнена до системы Т01–Т12; каждая контрольная
#   точка — КРИТЕРИЙ + МЕТОД + ДОПУСК + КАТЕГОРИЯ (приём аудита чужого ИИ:
#   210 точек по 14 системам). Реестр требований — konstanty.py
#   (TREBOVANIYA_REALIZACII, единый источник); создан вместе с
#   алгоритмы/15_алгоритм_требований_к_реализации.md (звено 2:
#   ALGORITM_SKRIPTY в dependency_map.py), воркфлоу
#   .github/workflows/requirements.yml (правило R12) и Трекером 11
#   (issue_trackers.py — задача: очереди нарушителей; импортирует
#   sobrat_dannye) — линия следования одним коммитом.
"""SkyNet — реестр соответствия реализаций моделей требованиям (единый алгоритм, раздел 4.11).

Гипотеза пользователя 2026-12-04: реализации моделей нужны требования — в
работе Алисы ИИ была пара (функциональность = покрытие_функций_pct;
соответствие реальных и фантастических подсистем = подсистемы_покрыты ⊆
expected_subsystems), но нужны и дополнительные. Конвейер (линия следования —
одним коммитом):

  карточки реализаций (тип: реализация_модели, результаты/модели/**)
    × карточки моделей (expected_subsystems, физика_канон,
      реализация_промышленная/реализация_ии — фантастические данные/модели)
    × карточки-носители (материалы/изделия/технологии — реальные зоны)
    → проверка Т01–Т12 (TREBOVANIYA_REALIZACII, konstanty.py):
      критерий + метод (машиночитаемое поле) + допуск + категория
    → реестр результаты/_требования_реализаций.md (этот скрипт)
    → очереди нарушителей по категориям — Трекер 11 (issue_trackers.py);
      порядок устранения: критический → высокий → средний → низкий.

Скрипт НЕ оценивает покрытие функций и НЕ ищет цены веб-поиском: он сверяет
МАШИНОЧИТАЕМУЮ полноту и пороги (снимок факта по карточкам); оценка доли
покрытых функций, подбор цен и физическое обоснование — ИИ-сессия (алгоритм
15, этапы 2–3). Идемпотентен: повторный прогон генерирует тот же реестр.

Использование:
  python3 scripts/check_requirements.py [КОРЕНЬ]        # пересоздать реестр
  python3 scripts/check_requirements.py --check [КОРЕНЬ] # только сверка реестра
                                                        # (код выхода 1 — устарел)
"""
from __future__ import annotations

import datetime as _dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sync_materials as sm  # noqa: E402 — ref_to_stem/resolve_alias
from baza import Baza  # noqa: E402 — единый скан базы
from konstanty import (  # noqa: E402 — единый источник требований
    DOPUSK_MASSY_KANONA, KATEGORII_TREBOVANII, MIN_RESURS_LET,
    TREBOVANIYA_REALIZACII,
)

TODAY = _dt.date.today().isoformat()
PUT_REESTRA = pathlib.Path("результаты") / "_требования_реализаций.md"
GENERATOR = "scripts/check_requirements.py"

# зоны-носители для Т03: только РЕАЛЬНЫЕ зоны (фантастические материалы
# носителями промышленной реализации быть не могут)
ZONY_NOSITELEI = {
    "используемые_материалы": (
        ("реальные данные/материалы", "работа и и/материалы"),
        "фантастические данные/материалы"),
    "используемые_изделия": (
        ("реальные данные/изделия", "работа и и/изделия"), None),
    "используемые_технологии": (
        ("реальные данные/технологии", "работа и и/технологии"), None),
}

# статус «зрелости» карточки для Т04: ии-улучшенный требует блок §12.7
VARIANTY = ("промышленный", "ии-улучшенный")


def _chislo(v) -> bool:
    """Значение — число (bool не считается)."""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _variant(fm: dict) -> str:
    md = fm.get("метаданные")
    if isinstance(md, dict) and md.get("вариант"):
        return str(md["вариант"])
    return ""


# ═══════════════════════ сбор данных (Трекер 11 + реестр) ═══════════════════════

def sobrat_dannye(b: Baza) -> dict:
    """Соответствие реализаций моделей требованиям Т01–Т12.

    Возвращает словарь:
      требования — [{id, название, группа, категория, критерий, метод,
        допуск, обязательность, применимо, нарушителей, очередь:
        [(путь карточки, деталь нарушения)]}] — порядок TREBOVANIYA_REALIZACII;
      модели      — агрегаты Т07: [{модель, канон_kg, сумма_kg, предел_kg, ok}];
      сводка      — счётчики для шапки: _карточек, _моделей, _нарушений_всего,
        по категориям _критический…_низкий, _применимо_всего.
    """
    # ── индексы носителей для Т03 ──
    nositeli: dict[str, dict[str, dict]] = {f: {} for f in ZONY_NOSITELEI}
    fantasticheskie: set[str] = set()
    for pole, (realnye, fant) in ZONY_NOSITELEI.items():
        for zone in realnye:
            for c in b.zone(zone):
                for k in {c["path"].stem, sm.ref_to_stem(c["id"] or "")} - {""}:
                    nositeli[pole].setdefault(k, c)
        if fant:
            for c in b.zone(fant):
                for k in {c["path"].stem, sm.ref_to_stem(c["id"] or "")} - {""}:
                    fantasticheskie.add(k)

    # ── карточки реализаций и их модели ──
    realizacii = [c for c in b.zone("результаты/модели")
                  if c["тип"] == "реализация_модели"]
    modeli_po_id = {c["id"]: c for c in b.tip("модель_SkyNet")}

    # очереди по требованиям: id → [(rel, деталь)]
    narusheniya: dict[str, list[tuple[str, str]]] = {t["id"]: []
                                                     for t in TREBOVANIYA_REALIZACII}
    primenimo = {t["id"]: 0 for t in TREBOVANIYA_REALIZACII}

    def narushit(tid: str, rel: str, detal: str) -> None:
        narusheniya[tid].append((rel, detal))

    # ── агрегат Т07: модели с канонной массой ──
    massy: dict[str, float] = {}

    for c in realizacii:
        fm = c["fm"] or {}
        rel = c["rel"]
        mid = str(fm.get("базовая_модель") or "")
        model = modeli_po_id.get(mid)
        mfm = (model["fm"] or {}) if model else {}

        for t in TREBOVANIYA_REALIZACII:
            if t["обязательность"] != "агрегат модели":
                primenimo[t["id"]] += 1

        # Т01 — покрытие функций: число 0–100
        pf = fm.get("покрытие_функций_pct")
        if not (_chislo(pf) and 0 <= pf <= 100):
            narushit("Т01", rel, "покрытие_функций_pct не число 0–100")

        # Т02 — подсистемы: непустое и ⊆ expected_subsystems
        ozhid = [str(x) for x in mfm.get("expected_subsystems") or [] if x]
        pods = [str(p) for p in fm.get("подсистемы_покрыты") or [] if p]
        if not pods:
            narushit("Т02", rel, "подсистемы_покрыты не заполнены")
        else:
            vne = [p for p in pods if p not in ozhid]
            if vne:
                narushit("Т02", rel, "вне expected: " + ", ".join(vne))

        # Т03 — реальный носитель: ссылки резолвятся в реальные зоны
        for pole, (realnye, _fant) in ZONY_NOSITELEI.items():
            for m in fm.get(pole) or []:
                stem = sm.resolve_alias(sm.ref_to_stem(str(m)))
                if stem in fantasticheskie:
                    narushit("Т03", rel, f"{pole}: `{m}` — фантастический носитель")
                elif stem not in nositeli[pole]:
                    narushit("Т03", rel, f"{pole}: `{m}` — карточки нет")

        # Т04 — вариант: enum + блок §12.7 у ии-улучшенного
        var = _variant(fm)
        if var not in VARIANTY:
            narushit("Т04", rel, f"метаданные.вариант = {var!r} вне enum")
        elif var == "ии-улучшенный":
            if not (fm.get("предок") and fm.get("улучшения")):
                narushit("Т04", rel, "ии-улучшенный без блока §12.7 "
                                     "(предок/улучшения)")

        # Т05 — масса: число > 0
        massa = (fm.get("основные") or {}).get("масса_kg")
        if not (_chislo(massa) and massa > 0):
            narushit("Т05", rel, f"основные.масса_kg = {massa!r} не число > 0")
        elif model:
            massy[mid] = massy.get(mid, 0.0) + float(massa)

        # Т06 — энергия и тепло: числа ≥ 0
        osn = fm.get("основные") or {}
        for pole in ("выработка_энергии_W", "выработка_тепла_W"):
            if not (_chislo(osn.get(pole)) and osn[pole] >= 0):
                narushit("Т06", rel, f"основные.{pole} = {osn.get(pole)!r} "
                                     "не число ≥ 0")

        # Т08 — ресурс: computed_from либо число ≥ минимума модели
        nasl = fm.get("наследуемые") or {}
        lt = nasl.get("lifetime_years")
        tv = mfm.get("требования_выживаемости") or {}
        srok = tv.get("срок_службы") or {}
        mininum = srok.get("минимально_приемлемый_лет") or MIN_RESURS_LET
        if isinstance(lt, dict) and lt.get("computed_from"):
            pass                       # наследуется от модели — корректно
        elif _chislo(lt) and lt >= mininum:
            pass
        else:
            narushit("Т08", rel, f"наследуемые.lifetime_years = {lt!r} "
                                 f"(< {mininum} или не число/computed_from)")

        # Т09–Т11 — производственно-экономическая полнота
        dop = fm.get("дополнительные") or {}
        if not (_chislo(dop.get("цена_usd")) and dop["цена_usd"] > 0):
            narushit("Т09", rel, f"дополнительные.цена_usd = "
                                 f"{dop.get('цена_usd')!r} не число > 0")
        if not (_chislo(dop.get("время_сборки_ч")) and dop["время_сборки_ч"] > 0):
            narushit("Т10", rel, f"дополнительные.время_сборки_ч = "
                                 f"{dop.get('время_сборки_ч')!r} не число > 0")
        uo = dop.get("уникальные_особенности")
        if not (isinstance(uo, str) and uo.strip()):
            narushit("Т11", rel, "дополнительные.уникальные_особенности — "
                                 "непустой текст")

        # Т12 — двусторонняя связь: id в обратном списке модели
        cid = str(c["id"] or "")
        if not model:
            narushit("Т12", rel, f"базовая_модель {mid!r} без карточки модели")
        else:
            obratno = (mfm.get("реализация_промышленная") if var != "ии-улучшенный"
                       else mfm.get("реализация_ии")) or []
            if cid not in {str(x) for x in obratno}:
                kuda = ("реализация_промышленная" if var != "ии-улучшенный"
                        else "реализация_ии")
                narushit("Т12", rel, f"`{cid}` нет в {kuda} модели {mid}")

    # ── Т07 — массо-габаритный допуск: агрегат по модели ──
    agregaty = []
    for mid, model in sorted(modeli_po_id.items()):
        mfm = model["fm"] or {}
        kanon = (mfm.get("физика_канон") or {}).get("масса_kg")
        if not _chislo(kanon) or kanon <= 0:
            continue                       # без канона допуск неопределим
        suma = massy.get(mid, 0.0)
        predel = float(kanon) * DOPUSK_MASSY_KANONA
        ok = suma <= predel
        primenimo["Т07"] += 1
        agregaty.append({"модель": mid, "канон_kg": float(kanon),
                         "сумма_kg": round(suma, 3),
                         "предел_kg": round(predel, 3), "ok": ok})
        if not ok:
            narusheniya["Т07"].append(
                (f"модель {mid}", f"Σ масса_kg = {suma:g} > канон {kanon:g} "
                                  f"× {DOPUSK_MASSY_KANONA} = {predel:g}"))

    # ── требования: сортировка вывода (категория → id) ──
    trebovaniya = []
    for t in TREBOVANIYA_REALIZACII:
        trebovaniya.append({
            **t,
            "применимо": primenimo[t["id"]] if t["обязательность"] != "агрегат модели"
            else primenimo[t["id"]],
            "нарушителей": len(narusheniya[t["id"]]),
            "очередь": sorted(narusheniya[t["id"]]),
        })

    svodka = {
        "_дата": TODAY,
        "_карточек": len(realizacii),
        "_требований": len(trebovaniya),
        "_применимо": sum(t["применимо"] for t in trebovaniya),
        "_нарушений": sum(t["нарушителей"] for t in trebovaniya),
        "_критический": sum(t["нарушителей"] for t in trebovaniya
                             if t["категория"] == "критический"),
        "_высокий": sum(t["нарушителей"] for t in trebovaniya
                        if t["категория"] == "высокий"),
        "_средний": sum(t["нарушителей"] for t in trebovaniya
                        if t["категория"] == "средний"),
        "_низкий": sum(t["нарушителей"] for t in trebovaniya
                       if t["категория"] == "низкий"),
        "_моделей_канон": len(agregaty),
    }
    return {"требования": trebovaniya, "модели": agregaty, "сводка": svodka}


# ═══════════════════════ реестр соответствия ═══════════════════════

def reestr_md(d: dict) -> str:
    """Текст реестра результаты/_требования_реализаций.md."""
    s = d["сводка"]

    golova = [
        f"<!-- trebovaniya:reestr {json.dumps(s, ensure_ascii=False)} -->",
        "",
        "# Требования к реализациям моделей — реестр соответствия",
        "",
        f"_Сгенерирован `{GENERATOR}` {TODAY}; обновляется воркфлоу «Требования "
        "к реализациям — реестр соответствия» (пуш карточек моделей и "
        "реализаций в main, ежедневно 23:50 по Омску — UTC+6, вручную). "
        "Система требований Т01–Т12 — `алгоритмы/"
        "15_алгоритм_требований_к_реализации.md`; реестр требований "
        "(`konstanty.py: TREBOVANIYA_REALIZACII`) — критерий + метод + допуск "
        "+ категория. Очереди нарушителей — issue «Трекер 11 — Требования "
        "к реализациям моделей» (`scripts/issue_trackers.py`)._",
        "",
        "> **Реестр — снимок факта, не приговор.** Порядок устранения — по "
        "категориям (критический → высокий → средний → низкий); оценка доли "
        "покрытых функций и подбор цен — ИИ-сессия по единому алгоритму (раздел 4.11), "
        "автоматизированы только полнота и пороги машиночитаемых полей. "
        "Реестр пересоздаётся автоматически — вручную не редактировать: "
        "правки затираются следующим прогоном.",
        "",
        "## 1. Сводка",
        "",
        "| Метрика | Значение |",
        "|---|---:|",
        f"| Карточек реализаций (тип: реализация_модели) | {s['_карточек']} |",
        f"| Требований (Т01–Т12) | {s['_требований']} |",
        f"| Применений требований (карточка × требование + агрегаты Т07) | {s['_применимо']} |",
        f"| Нарушений — всего | {s['_нарушений']} |",
        f"| — критический (Т02, Т03, Т12) | {s['_критический']} |",
        f"| — высокий (Т01, Т04, Т05) | {s['_высокий']} |",
        f"| — средний (Т06, Т07, Т08) | {s['_средний']} |",
        f"| — низкий (Т09, Т10, Т11) | {s['_низкий']} |",
        f"| Моделей с канонной массой (агрегат Т07) | {s['_моделей_канон']} |",
        "",
    ]

    # ── 2. соответствие по требованиям ──
    chasti = ["## 2. Соответствие по требованиям", "",
              "Порядок устранения — по категориям (аудит чужого ИИ: "
              "критический → высокий → средний → низкий), внутри категории — "
              "по числу нарушителей. «Применимо» — карточки (для Т07 — модели "
              "с канонной массой), к которым требование относится.", ""]
    chasti.append("| Требование | Категория | Критерий | Допуск | Применимо | "
                  "Нарушений |")
    chasti.append("|---|---|---|---|---:|---:|")
    poryadok = sorted(d["требования"],
                       key=lambda t: (KATEGORII_TREBOVANII.index(t["категория"]),
                                      -t["нарушителей"], t["id"]))
    for t in poryadok:
        chasti.append(f"| {t['id']} {t['название']} | {t['категория']} | "
                      f"{t['критерий']} | {t['допуск']} | {t['применимо']} | "
                      f"{t['нарушителей']} |")
    chasti.append("")

    # ── 3–6. очереди по категориям ──
    for kat in KATEGORII_TREBOVANII:
        nomer = KATEGORII_TREBOVANII.index(kat) + 3
        chasti.append(f"## {nomer}. Очередь: {kat} "
                      f"({', '.join(t['id'] for t in poryadok if t['категория'] == kat)})"
                      "\n")
        for t in paryadok_kategorii(d, kat):
            chasti.append(f"### {t['id']} — {t['название']} "
                          f"({t['нарушителей']} нарушителей)\n")
            if not t["очередь"]:
                chasti.append("Нарушителей нет — требование выполнено.\n")
                continue
            chasti.append("| Карточка | Нарушение |")
            chasti.append("|---|---|")
            for rel, detal in t["очередь"][:60]:
                chasti.append(f"| `{rel}` | {detal} |")
            if len(t["очередь"]) > 60:
                chasti.append(f"| … ещё {len(t['очередь']) - 60} — полный "
                              "список в Трекере 11 |")
            chasti.append("")

    # ── 7. агрегат Т07 ──
    chasti += ["## 7. Агрегат Т07: масса реализаций против канона", "",
               f"Σ масса_kg карточек реализации модели ≤ физика_канон.масса_kg "
               f"× {DOPUSK_MASSY_KANONA} (без канонной массы модели допуск "
               "неопределим — очередь канона, Трекер 10 раздел 3).", ""]
    if d["модели"]:
        chasti.append("| Модель | Канон, кг | Σ реализаций, кг | Предел, кг | Статус |")
        chasti.append("|---|---:|---:|---:|---|")
        for m in d["модели"]:
            chasti.append(f"| `{m['модель']}` | {m['канон_kg']:g} | "
                          f"{m['сумма_kg']:g} | {m['предел_kg']:g} | "
                          f"{'ok' if m['ok'] else 'ПРЕВЫШЕН'} |")
    else:
        chasti.append("Моделей с канонной массой нет — сначала канон "
                      "(раздел 3.4, Трекер 10 раздел 3).")
    chasti.append("")

    chasti += [f"_Реестр пересоздаётся `{GENERATOR}`; изменение карточек "
               "реализаций или моделей меняет соответствие при следующем "
               "прогоне. Очереди нарушителей — Трекер 11 (задача)._", ""]
    return "\n".join(golova) + "\n" + "\n".join(chasti)


def paryadok_kategorii(d: dict, kat: str) -> list[dict]:
    """Требования категории в порядке устранения (по числу нарушителей)."""
    spisok = [t for t in d["требования"] if t["категория"] == kat]
    return sorted(spisok, key=lambda t: (-t["нарушителей"], t["id"]))


# ═══════════════════════ CLI ═══════════════════════

def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check_only = "--check" in sys.argv
    root = pathlib.Path(args[0]).resolve() if args else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    b = Baza(root)
    d = sobrat_dannye(b)
    text = reestr_md(d)
    s = d["сводка"]

    if check_only:
        put = root / PUT_REESTRA
        if not put.is_file():
            print(f"ПРОВЕРКА: реестра нет — {PUT_REESTRA}; запустите без --check")
            return 1
        if put.read_text(encoding="utf-8") != text:
            print(f"ПРОВЕРКА: реестр устарел — {PUT_REESTRA}; "
                  f"запустите без --check для пересоздания")
            return 1
        print(f"РЕЕСТР: {PUT_REESTRA} актуален — карточек {s['_карточек']}, "
              f"нарушений {s['_нарушений']} (критических "
              f"{s['_критический']})")
        return 0

    put = root / PUT_REESTRA
    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(text, encoding="utf-8", newline="\n")
    print(f"Реестр: {put} — карточек {s['_карточек']}, нарушений "
          f"{s['_нарушений']} (критических {s['_критический']}, высоких "
          f"{s['_высокий']}, средних {s['_средний']}, низких {s['_низкий']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
