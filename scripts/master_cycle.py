#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-05 (создание, запрос пользователя): «Общий алгоритм работы такой
#   (1 найти все произведения по вселенной Скайнет. 2 найти все модели
#   техники Скайнет. 3 найти все функции и ограничения каждой модели.
#   4 найти реальные изделия выполняющие похожие или те же функции. 5 выполнить
#   декомпозицию всех изделий. 6 на основе изделий создать реализацию каждой
#   модели на основе реальных изделий, материалов и технологий (модель должна
#   иметь схожие параметры и выполнять те же функции что и в произведениях).
#   7 попытаться улучшить каждое изделия путем изменения материалов и
#   добавления или изменения технологий производства изделий. 8 на основе
#   улучшенных изделий повторить шаг 6.). Но это общий алгоритм его нужно
#   конкретизировать и улучшить, создать скрипты воркфлоу и задачи,
#   интегрировать в него существующие алгоритмы, скрипты, воркфлоу и задачи» —
#   восемь шагов пользователя свёрнуты в стадии С1–С8 (единый источник —
#   konstanty.py: STADII_POLNOGO_TSIKLA), СУЩЕСТВУЮЩИЕ конвейеры встроены в
#   стадии как сборщики: realizations.py (С6 — проценты выполнения моделей),
#   check_requirements.py (С6 — соответствие Т01–Т12), ai_improvements.py
#   (С7 — очередь кандидатов ИИ-улучшений). Создан вместе с
#   алгоритмы/16_алгоритм_полного_цикла.md (звено 2: ALGORITM_SKRIPTY в
#   dependency_map.py), воркфлоу .github/workflows/master-cycle.yml (правило
#   R12) и Трекером 12 (issue_trackers.py — задача: очереди по стадиям;
#   импортирует sobrat_dannye) — линия следования одним коммитом.
#   Автоматизирован только ПРОГРЕСС: снимок факта по машиночитаемым полям
#   карточек (как в realizations.py — процент не генератор, а снимок);
#   веб-поиск канона, подбор кандидатов и физическое обоснование —
#   НЕ автоматизированы (граница автоматизации — алгоритм 14, этапы 2–5).
"""SkyNet — реестр полного цикла базы (алгоритм 16, стадии С1–С8).

Запрос пользователя 2026-12-05: общий алгоритм работы базы (произведения →
модели → функции/ограничения → реальные изделия → декомпозиция → реализации →
улучшения → повтор) — конкретизировать, улучшить и интегрировать в него
существующие алгоритмы, скрипты, воркфлоу и задачи. Конвейер (линия
следования — одним коммитом):

  С1 произведения (тип: произведение; фантастические данные/произведения)
  С2 модели (тип: модель_SkyNet; expected_subsystems — realizations.py)
  С3 функции и ограничения (функции, физика_канон.масса_kg)
  С4 пул реальных изделий (тип: изделие; категории KATEGORII_IZDELI)
  С5 декомпозиция (дочерние_части, полнота_состава)
  С6 реализации моделей (realizations.py: процент = |покрыто ∩ expected| /
    |expected| × 100; check_requirements.py: Т01–Т12)
  С7 ии-улучшения изделий (ai_improvements.py: «альтернативы» × BOM)
  С8 итерация цикла (метаданные.вариант = «ии-улучшенный»: повтор С6
    на улучшенных изделиях — цикл С6→С7→С8 до сходимости)
    → реестр результаты/_полный_цикл.md (этот скрипт)
    → очереди по стадиям — Трекер 12 (issue_trackers.py).

Скрипт НЕ создаёт карточки и НЕ ищет материалы: это снимок ПРОГРЕССА цикла по
машиночитаемым полям, не генератор (граница автоматизации — алгоритм 14).
Идемпотентен: повторный прогон генерирует тот же реестр.

Использование:
  python3 scripts/master_cycle.py [КОРЕНЬ]        # пересоздать реестр
  python3 scripts/master_cycle.py --check [КОРЕНЬ] # только сверка реестра
                                                   # (код выхода 1 — устарел)
"""
from __future__ import annotations

import datetime as _dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ai_improvements as aim  # noqa: E402 — С7: кандидаты ИИ-улучшений
import check_requirements as treq  # noqa: E402 — С6: соответствие Т01–Т12
import realizations as rlz  # noqa: E402 — С6/С8: проценты выполнения моделей
from baza import Baza  # noqa: E402 — единый скан базы
from konstanty import (  # noqa: E402 — единый источник констант
    KATEGORII_IZDELI,
    STADII_POLNOGO_TSIKLA,
)

TODAY = _dt.date.today().isoformat()
PUT_REESTRA = pathlib.Path("результаты") / "_полный_цикл.md"
GENERATOR = "scripts/master_cycle.py"


def _chislo(v) -> bool:
    """Значение — число (bool не считается)."""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _spisok(v) -> list:
    """Непустой список без пустых значений."""
    if not isinstance(v, list):
        return []
    return [str(x).strip() for x in v if str(x).strip()]


def _eto_chast(c: dict) -> bool:
    """Часть дерева изделия (§12.6, как в generate_lists.py): id-префикс
    «часть_», родитель, уровень_номер > 1 или маркер «_часть_» в имени
    плоского файла (типы карточек зоны — изделие|часть|сборка)."""
    fm = c["fm"] or {}
    rid = str(c["id"] or "")
    ur = fm.get("уровень_номер")
    try:
        ur = int(ur) if ur is not None else 0
    except (TypeError, ValueError):
        ur = 0
    return bool(rid.startswith("часть_") or fm.get("родитель") or ur > 1
                or "_часть_" in c["path"].name)


# ═══════════════════════ сбор данных (Трекер 12 + реестр) ═══════════════════════

def sobrat_dannye(b: Baza) -> dict:
    """Снимок полного цикла по стадиям С1–С8 (STADII_POLNOGO_TSIKLA).

    Возвращает словарь:
      стадии  — [{id, стадия, шаг, метрика, очередь, алгоритмы, значения:
                 [(метрика, число)], очереди: [(заголовок, [строки])]}] —
                 порядок STADII_POLNOGO_TSIKLA; значения и очереди — снимок
                 факта по машиночитаемым полям карточек;
      модели  — [{id, процент, карточек_ии, статус_цикла}] — С8 по каждой
                 модели (полный цикл / повтор С6 / в работе С6 / канон С2);
      сводка  — скалярные счётчики для шапки реестра и Трекера 12
                 (ключи с «_»; _следующий_шаг — первая стадия в порядке
                 С1→С8 с непустой очередью).
    """
    # ── С1: произведения × ссылки моделей ──
    proizvedeniya = b.tip("произведение")
    po_stemam = {c["path"].stem: c for c in proizvedeniya}
    visyachie: list[str] = []          # (модель → work_id без карточки)
    ssylki_na: set[str] = set()
    for m in b.tip("модель_SkyNet"):
        for w in _spisok((m["fm"] or {}).get("произведения")):
            if w in po_stemam:
                ssylki_na.add(w)
            else:
                visyachie.append(f"`{m['id'] or m['path'].stem}` → `{w}`")
    bez_modeley = sorted(set(po_stemam) - ssylki_na)

    # ── С2/С3: модели × функции и ограничения ──
    modeli = b.tip("модель_SkyNet")
    bez_funkciy: list[str] = []
    bez_kanona_massy: list[str] = []
    null_kanon_massa = 0      # терминальное «нет в каноне» (алгоритм 04-3)
    for m in modeli:
        mid = m["id"] or m["path"].stem
        fm = m["fm"] or {}
        if not _spisok(fm.get("функции")):
            bez_funkciy.append(mid)
        fk = fm.get("физика_канон")
        if isinstance(fk, dict) and fk.get("масса_kg") is None \
                and str(fk.get("примечание") or "").strip():
            # алгоритм 04, этап 3: «нет в каноне → null (обоснование в
            # примечании)» — исследование канона завершено: терминальное
            # состояние, НЕ очередь (прецедент П1: очередь = сигнал, не шум)
            null_kanon_massa += 1
        elif not (isinstance(fk, dict) and _chislo(fk.get("масса_kg"))
                  and fk["масса_kg"] > 0):
            bez_kanona_massy.append(mid)

    # ── С4/С5: изделия (типы зоны: изделие|часть|сборка, §12.6) ──
    izdeliya_vse = [c for c in b.zone("реальные данные/изделия")
                    if c["тип"] in ("изделие", "часть", "сборка")]
    verhnie = [c for c in izdeliya_vse if not _eto_chast(c)]
    chasti = [c for c in izdeliya_vse if _eto_chast(c)]

    # ── С4: пул реальных изделий (верхний уровень, по категориям) ──
    po_kategoriyam: dict[str, int] = {}
    for c in verhnie:
        kat = str((c["fm"] or {}).get("категория") or "без категории")
        po_kategoriyam[kat] = po_kategoriyam.get(kat, 0) + 1
    pustye_kategorii = [k for k in KATEGORII_IZDELI
                        if po_kategoriyam.get(k, 0) == 0]
    modeli_s_izdeliyami: set[str] = set()
    for rc in b.zone("результаты/модели"):
        if rc["тип"] != "реализация_модели":
            continue
        if _spisok((rc["fm"] or {}).get("используемые_изделия")):
            bm = str((rc["fm"] or {}).get("базовая_модель") or "").strip()
            if bm and bm != "None":
                modeli_s_izdeliyami.add(bm)

    # ── С5: декомпозиция (верхние: с дочерними / неделимые целиком) ──
    bez_dekompozitsii: list[str] = []
    nedelimye_tselikom = 0
    ne_provereno: list[str] = []
    provereno = 0
    for c in verhnie:
        cid = c["id"] or c["path"].stem
        fm = c["fm"] or {}
        if not _spisok(fm.get("дочерние_части")):
            # v11.1: лист без дочерних — ТОЛЬКО «неделимый»; «верхний» без
            # декомпозиции — недоделка (или ошибка уровня иерархии)
            if str(fm.get("уровень_иерархии") or "") == "неделимый":
                nedelimye_tselikom += 1
            else:
                bez_dekompozitsii.append(cid)
        ps = fm.get("полнота_состава")
        if isinstance(ps, dict) and str(ps.get("статус")) == "проверено":
            provereno += 1
        else:
            ne_provereno.append(cid)

    # ── С6/С8: реализации и требования (сборщики-конвейеры) ──
    d_rlz = rlz.sobrat_dannye(b)
    d_treq = treq.sobrat_dannye(b)
    s_rlz, s_treq = d_rlz["сводка"], d_treq["сводка"]

    # ── С7: кандидаты ИИ-улучшений ──
    d_aim = aim.sobrat_dannye(b)
    kandidaty = d_aim["кандидаты"] or []
    obertki = d_aim["обёртки"] or {}
    izdeliya_kandidaty = {k["изделие"] for k in kandidaty}
    bez_obertok = sorted(izdeliya_kandidaty - set(obertki))
    bez_parametrov = d_aim.get("без_параметров") or []

    # ── С8: цикл по моделям ──
    po_modelyam: list[dict] = []
    for m in d_rlz["модели"]:
        pr, ii = m["процент"], m["карточек_ии"]
        if pr is None:
            status = "канон (С2 — этап 2 алгоритма 14)"
        elif pr < 100:
            status = "в работе (С6)"
        elif ii:
            status = "полный цикл (С6+С7+С8)"
        else:
            status = "повтор С6 (итерация С8 — улучшенные изделия)"
        po_modelyam.append({"id": m["id"], "процент": pr,
                            "карточек_ии": ii, "статус_цикла": status})
    s_polnym_tiklom = [m for m in po_modelyam if m["процент"] == 100
                       and m["карточек_ии"] > 0]
    na_povtor = [m for m in po_modelyam if m["процент"] == 100
                 and m["карточек_ии"] == 0]

    # ── сборка стадий (порядок и формулировки — STADII_POLNOGO_TSIKLA) ──
    st_s1 = {"значения": [("карточек произведений", len(proizvedeniya)),
                           ("ссылок моделей резолвится", len(ssylki_na))],
             "очереди": [("висячие ссылки моделей на произведения", visyachie),
                         ("произведения без ссылок от моделей",
                          [f"`{w}`" for w in bez_modeley])]}
    st_s2 = {"значения": [("моделей (тип: модель_SkyNet)", len(modeli)),
                           ("с expected_subsystems", s_rlz["_с_ожидаемыми"])],
             "очереди": [("модели без expected_subsystems (канон)",
                          [f"`{m['id']}`" for m in d_rlz["модели"]
                           if not m["ожидаемые"]]),
                         ("карточки реализаций без карточки модели (сироты)",
                          [f"`{x}`" for x in d_rlz["сироты"]])]}
    st_s3 = {"значения": [("моделей с «функции»", len(modeli) - len(bez_funkciy)),
                           ("с канонной массой", len(modeli) - len(bez_kanona_massy)
                            - null_kanon_massa),
                           ("масса null по канону (обоснование)",
                            null_kanon_massa),
                           ("с expected_subsystems", s_rlz["_с_ожидаемыми"])],
             "очереди": [("модели без «функции»",
                          [f"`{x}`" for x in bez_funkciy]),
                         ("модели без канонной массы (физика_канон)",
                          [f"`{x}`" for x in bez_kanona_massy])]}
    st_s4 = {"значения": [("карточек изделий (верхний уровень)", len(verhnie)),
                           ("занято категорий",
                            f"{len(KATEGORII_IZDELI) - len(pustye_kategorii)}"
                            f" из {len(KATEGORII_IZDELI)}"),
                           ("моделей со ссылками на изделия в реализациях",
                            len(modeli_s_izdeliyami))],
             "очереди": [("категории изделий без карточек",
                          [f"`{k}`" for k in pustye_kategorii]),
                         ("модели без используемых_изделий в реализациях",
                          [f"`{m['id']}`" for m in d_rlz["модели"]
                           if m["id"] not in modeli_s_izdeliyami])]}
    st_s5 = {"значения": [("изделий верхнего уровня", len(verhnie)),
                           ("из них с декомпозицией (дочерние_части)",
                            len(verhnie) - len(bez_dekompozitsii)
                            - nedelimye_tselikom),
                           ("неделимых целиком (уровень «неделимый»)",
                            nedelimye_tselikom),
                           ("карточек частей", len(chasti)),
                           ("полнота состава проверена", provereno)],
             "очереди": [("изделия без декомпозиции (уровень не «неделимый»)",
                          [f"`{x}`" for x in bez_dekompozitsii]),
                         ("полнота состава не проверена (сверка с внешним "
                          "источником)", [f"`{x}`" for x in ne_provereno])]}
    st_s6 = {"значения": [("средний процент выполнения", s_rlz["_средний_процент"]),
                           ("моделей со 100% подсистем", s_rlz["_моделей_100"]),
                           ("карточек реализаций", s_rlz["_карточек"]),
                           ("нарушений Т01–Т12", s_treq["_нарушений"]),
                           ("— из них критических", s_treq["_критический"])],
             "очереди": [("модели с минимальным процентом (первые 10)",
                          [f"`{m['id']}` — {m['процент']}%"
                           for m in d_rlz["модели"]
                           if m["процент"] is not None][:10]),
                         ("заглушки материалов в реализациях (Трекер 1)",
                          [f"`{m['id']}`: {len(m['заглушки'])}"
                           for m in d_rlz["модели"] if m["заглушки"]])]}
    st_s7 = {"значения": [("кандидатов в очереди", len(kandidaty)),
                           ("изделий-предков с обёртками §12.7", len(obertki)),
                           ("кандидатов без обёрток", len(bez_obertok))],
             "очереди": [("изделия с кандидатами улучшений, но без обёрток",
                          [f"`{x}`" for x in bez_obertok]),
                         ("записи BOM без значимые_параметры (прогноз "
                          "заблокирован)",
                          [f"`{ch}` — материал `{st}`"
                           for ch, st, _izd in bez_parametrov])]}
    st_s8 = {"значения": [("моделей с ии-вариантом реализаций",
                           sum(1 for m in po_modelyam if m["карточек_ии"] > 0)),
                           ("моделей с полным циклом (100% + ии)",
                            len(s_polnym_tiklom)),
                           ("моделей на повторной сборке С6", len(na_povtor))],
             "очереди": [("модели со 100% подсистем без ии-варианта — "
                          "повторная сборка С6 на улучшенных изделиях",
                          [f"`{m['id']}`" for m in na_povtor])]}

    sborki = {"С1": st_s1, "С2": st_s2, "С3": st_s3, "С4": st_s4,
              "С5": st_s5, "С6": st_s6, "С7": st_s7, "С8": st_s8}
    stadii: list[dict] = []
    for opis in STADII_POLNOGO_TSIKLA:
        s = dict(opis)                       # id, стадия, шаг, метрика,
        s.update(sborki[opis["id"]])         # очередь, алгоритмы + значения
        stadii.append(s)

    # ── следующий шаг: первая стадия (С1→С8) с непустой очередью ──
    # (внутри стадии — первая НЕПУСТАЯ очередь: имя пустой очереди
    # вводило в заблуждение — «изделия без декомпозиции» при 0 строк)
    sleduyushchiy = next((f"{s['id']} — {s['стадия']}: {q[0]}"
                          for s in stadii
                          for q in s["очереди"] if q[1]), None)

    svodka = {
        "_дата": TODAY,
        "_произведений": len(proizvedeniya),
        "_висячих_ссылок": len(visyachie),
        "_произведений_без_моделей": len(bez_modeley),
        "_моделей": len(modeli),
        "_моделей_без_expected": s_rlz["_без_ожидаемых"],
        "_моделей_без_функций": len(bez_funkciy),
        "_моделей_без_канона_массы": len(bez_kanona_massy),
        "_моделей_null_канона_массы": null_kanon_massa,
        "_изделий": len(verhnie),
        "_частей": len(chasti),
        "_категорий_с_изделиями": len(KATEGORII_IZDELI) - len(pustye_kategorii),
        "_моделей_с_изделиями": len(modeli_s_izdeliyami),
        "_изделий_без_декомпозиции": len(bez_dekompozitsii),
        "_изделий_полнота_проверена": provereno,
        "_средний_процент": s_rlz["_средний_процент"],
        "_моделей_100": s_rlz["_моделей_100"],
        "_нарушений": s_treq["_нарушений"],
        "_нарушений_критических": s_treq["_критический"],
        "_кандидатов": len(kandidaty),
        "_изделий_с_обёртками": len(obertki),
        "_кандидатов_без_обёрток": len(bez_obertok),
        "_моделей_с_ии": sum(1 for m in po_modelyam if m["карточек_ии"] > 0),
        "_моделей_полный_цикл": len(s_polnym_tiklom),
        "_моделей_повтор_с6": len(na_povtor),
        "_следующий_шаг": sleduyushchiy or "все очереди пусты",
    }
    return {"стадии": stadii, "модели": po_modelyam, "сводка": svodka}


# ═══════════════════════ реестр полного цикла ═══════════════════════

def reestr_md(d: dict) -> str:
    """Текст реестра результаты/_полный_цикл.md."""
    s = d["сводка"]

    golova = [
        f"<!-- polnyi-cikl:reestr {json.dumps(s, ensure_ascii=False)} -->",
        "",
        "# Полный цикл базы — реестр стадий С1–С8",
        "",
        f"_Сгенерирован `{GENERATOR}` {TODAY}; обновляется воркфлоу «Полный "
        "цикл — реестр стадий С1–С8» (пуш карточек всех зон в main, ежедневно "
        "00:10 по Омску — UTC+6 — после реестров реализаций (23:40), "
        "требований (23:50) и трекеров; вручную). Восемь шагов полного цикла "
        "(произведения → модели → функции/ограничения → реальные изделия → "
        "декомпозиция → реализации → улучшения → повтор) — стадии С1–С8 "
        "(`konstanty.py: STADII_POLNOGO_TSIKLA`); конвейер — "
        "`алгоритмы/16_алгоритм_полного_цикла.md`; очереди по стадиям — "
        "issue «Трекер 12 — Полный цикл базы» (`scripts/issue_trackers.py`). "
        "Сборщики стадий: `realizations.py` (С6), `check_requirements.py` "
        "(С6), `ai_improvements.py` (С7)._",
        "",
        "> **Цикл С1→С8 — мастер-конвейер, не разовый план.** Автоматизирован "
        "только ПРОГРЕСС: метрики и очереди — снимок факта по "
        "машиночитаемым полям карточек; веб-поиск канона, подбор кандидатов "
        "и физическое обоснование — ИИ-сессия (граница автоматизации — "
        "алгоритм 14). С6→С7→С8 повторяются до сходимости (100% подсистем "
        "+ ии-вариант + ноль критических нарушений Т01–Т12). Реестр "
        "пересоздаётся автоматически — вручную не редактировать: правки "
        "затираются следующим прогоном.",
        "",
        "## 1. Сводка цикла",
        "",
        "| Стадия | Что делает | Метрики | В очереди |",
        "|---|---|---|---:|",
    ]
    for st in d["стадии"]:
        metriki = "; ".join(f"{k}: {v}" for k, v in st["значения"])
        v_ocheredi = sum(len(o) for _, o in st["очереди"])
        golova.append(f"| **{st['id']}** {st['стадия']} | {st['шаг']} | "
                      f"{metriki} | {v_ocheredi} |")
    golova += [
        "",
        f"**Следующий шаг (первая стадия с непустой очередью):** "
        f"{s['_следующий_шаг']}.",
        "",
    ]

    # ── 2–9. стадии ──
    chasti: list[str] = []
    for i, st in enumerate(d["стадии"], start=2):
        chasti += [f"## {i}. {st['id']} — {st['стадия']}", "",
                   f"Шаг пользователя: «{st['шаг']}». Алгоритмы стадии: "
                   + ", ".join(f"`{a}`" for a in st["алгоритмы"]) + ".", "",
                   "| Метрика | Значение |", "|---|---:|"]
        chasti += [f"| {k} | {v} |" for k, v in st["значения"]]
        chasti.append("")
        for zagolovok, ochered in st["очереди"]:
            chasti.append(f"**Очередь: {zagolovok}** — {len(ochered)}")
            if ochered:
                chasti.append("")
                chasti += [f"- {x}" for x in ochered]
            else:
                chasti.append("")
                chasti.append("Нарушений нет — стадия чистая.")
            chasti.append("")

    # ── 10. цикл по моделям ──
    chasti += ["## 10. Полный цикл по моделям", "",
               "Статус цикла каждой модели: «канон» — без expected_subsystems "
               "(сначала С2); «в работе» — С6 (процент < 100); «повтор С6» — "
               "100% подсистем без ии-варианта (итерация С8); «полный цикл» — "
               "100% + ии-вариант (С6+С7+С8).", "",
               "| Модель | Процент | Карточек ии-варианта | Статус цикла |",
               "|---|---:|---:|---|"]
    for m in d["модели"]:
        pr = f"{m['процент']}%" if m["процент"] is not None else "—"
        chasti.append(f"| `{m['id']}` | {pr} | {m['карточек_ии']} | "
                      f"{m['статус_цикла']} |")
    chasti.append("")

    chasti += [f"_Реестр пересоздаётся `{GENERATOR}`; изменение карточек любой "
               "зоны (произведения, модели, изделия, реализации, материалы) "
               "меняет метрики при следующем прогоне._", ""]
    return "\n".join(golova) + "\n" + "\n".join(chasti)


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
        print(f"РЕЕСТР: {PUT_REESTRA} актуален — стадий 8, моделей "
              f"{s['_моделей']}, средний процент {s['_средний_процент']}%, "
              f"полный цикл прошли {s['_моделей_полный_цикл']}")
        return 0

    put = root / PUT_REESTRA
    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(text, encoding="utf-8", newline="\n")
    print(f"Реестр: {put} — стадий 8; произведений {s['_произведений']}, "
          f"моделей {s['_моделей']} (средний процент "
          f"{s['_средний_процент']}%, полный цикл "
          f"{s['_моделей_полный_цикл']}), изделий {s['_изделий']}, "
          f"кандидатов улучшений {s['_кандидатов']}; следующий шаг: "
          f"{s['_следующий_шаг']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
