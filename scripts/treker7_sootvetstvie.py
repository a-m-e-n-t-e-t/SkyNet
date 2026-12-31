#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Трекер 7 — соответствие карточек шаблонам зон (вынос из issue_trackers.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2026-12-31 (шаг 2), issue №3375: группа Трекера 7
(_dannye_7, _chasti_7_do_t4, _chasti_7_t4, _chasti_7_posle_t4, build_7,
telo_7_dreif, telo_7_tela) вынесена из issue_trackers.py БЕЗ смены
поведения; тела функций дословны, кроме вызовов хелперов рендера
(clip/table/shapka/sobrat/PRAVILA) — они живут в issue_trackers.py и
ЧИТАЮТ его мутабельный режим рендера (REZHIM_FAYLA/METKA_OTCHETA/
UROVEN_USECHENIYA/SSYLKA_SPISKA), поэтому вызываются через модуль-
геттер `it.` В МОМЕНТ ВЫЗОВА: механика ре-экспорта ЗНАЧЕНИЙ режима
поведение не сохраняет (ediny_treker.py ставит it.REZHIM_FAYLA = True
вокруг вызова билдера — импорт-время значение было бы устаревшим).

Потребители — ре-экспорт имён в issue_trackers.py (реестры TRACKERY и
CHASTI_TREKEROV; внутренние вызовы _dannye_7) — прецеденты: ре-экспорт
fond_bazy (2026-12-06, F26) и razbor_kartochek (2026-12-31, шаг 1 этой
записи). Прямых потребителей вне issue_trackers.py нет (проверено grep
по scripts/). Сбор — razbor_shablona/_ssylki_bom/net_razdely_kartochki
из razbor_kartochek.py (единое место логики — F26). Без CLI.
"""
from __future__ import annotations

import pathlib
from collections import Counter, defaultdict

import sync_materials as sm  # noqa: F401 — resolve_alias/ref_to_stem (§применения_структур)
from baza import Baza  # noqa: F401 — единый скан базы
from konstanty import SHABLONY_SOOTVETSTVIYA, TOP  # noqa: F401 — константы конвенции
from razbor_kartochek import (  # noqa: F401 — единое место разбора шаблонов/карточек
    _ssylki_bom,
    net_razdely_kartochki,
    razbor_shablona,
)


def _dannye_7(b: Baza, root: pathlib.Path) -> tuple[dict, dict]:
    """Сбор статистики соответствия карточек шаблонам (Трекер 7).

    Единое место сбора для полного тела (build_7 — standalone
    --report 7) и частей консолидации (telo_7_dreif — стадия С0,
    telo_7_tela — стадия Б2; директива 2026-12-24 «1 трекер на
    стадию», запись 2, консолидация 2026-12-28: С0 — 6+7+0,
    Б2 — 1+8+часть 7). Возвращает (st, shablony): st — статистика
    по зонам, shablony — разборы шаблонов зон.
    """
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
    return st, shablony


def _chasti_7_do_t4(st: dict, shablony: dict) -> list[str]:
    """Части тела Трекера 7 ДО §4: Сводка, §1–§3 — дрейф схемы.

    Используются полным телом (build_7) и частью стадии С0
    (telo_7_dreif) — консолидация «1 трекер на стадию», 2026-12-28.

    """
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    parts: list[str] = []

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
    parts.append(it.table(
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
        parts.append("\n".join(it.clip(det, TOP, "карточек")))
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
        parts.append("\n".join(it.clip(det, TOP, "карточек")))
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
        parts.append("\n".join(it.clip(det_f, TOP, "карточек")))
    parts.append("")
    return parts


def _chasti_7_t4(st: dict, zony: set[str] | None = None) -> list[str]:
    """§4 Трекера 7 — разделы тела карточки (покрытие шаблоном).

    zony=None — все зоны (полное тело build_7); иначе — только
    указанные зоны: часть консолидации стадии Б2 (материалы) —
    очереди прочих зон маршрутизируются по стадиям реестра
    единого цикла (запись 24 — директива владельца 2026-12-17).
    """
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    parts: list[str] = []

    # ── 4. разделы тела ──
    parts.append("## 4. Разделы тела карточки (покрытие шаблоном)\n")
    parts.append(
        "Долг ТЕКСТОВОЙ части карточки, не ошибка данных и не соизменение.\n"
        "Записи 23 и 24 «проблемы/нерешенные проблемы.md» закрыты 2026-12-17:\n"
        "§4 НЕ входит в очередь С0 и разделяется ПО ЗОНАМ в стадии конвейера\n"
        "(материалы — Б2, изделия — С4, стандарты и исследовательские группы —\n"
        "Б1, технологии — Б3, реализации — С6, произведения — С1,\n"
        "фантастические модели и фантастические материалы — С2,\n"
        "ИИ-обёртки работа и и/ — С7 — директива владельца: «разделить по\n"
        "нескольким шагам в зависимости в каком каталоги нашли\n"
        "незаполненность»; запись 2 «проблемы/нерешенные проблемы.md»\n"
        "2026-12-27: разделение было неполным — долги тел произведений\n"
        "не попадали в очередь С1 (С1/С2 «чистые» при непустом долге) —\n"
        "добавлены недостающие зоны);\n"
        "очереди по зонам — разделы стадий реестра единого цикла и сводка ниже.\n")
    det = []
    for zona in sorted(st):
        if zony is not None and zona not in zony:
            continue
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
             for zona in sorted(st) if zony is None or zona in zony
             for rel, razd in st[zona]["sp_razd"]]
    if det_f:
        parts.append("\n".join(it.clip(det_f, TOP, "карточек")))
        parts.append("")
    parts.append("Разделы — каркас повествования по шаблону; фактические данные "
                 "всё равно лежат в front matter (F26), поэтому отсутствие раздела "
                 "не ошибка данных, а долг текстовой части карточки.")
    parts.append("")
    return parts


def _chasti_7_posle_t4(st: dict, shablony: dict) -> list[str]:
    """Части тела Трекера 7 ПОСЛЕ §4: §5 — версия схемы (дрейф)."""
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    parts: list[str] = []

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
        parts.append("\n".join(it.clip(det, TOP, "карточек")))
    else:
        parts.append("Версии схем соответствуют шаблонам.")
    parts.append("")
    return parts


def build_7(b: Baza, root: pathlib.Path) -> str:
    """Тело Трекера 7 (полное): соответствие карточек шаблонам v10/v11.

    Разделы собираются из частей (_chasti_7_*): полное тело —
    standalone-режим (--report 7); единый трекер использует части
    консолидации telo_7_dreif (стадия С0) и telo_7_tela (стадия Б2) —
    директива 2026-12-24 «1 трекер на стадию», запись 2.
    """
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    zagolovok = ("Трекер 7 — соответствие карточек шаблонам: ключи front matter, "
                 "поля вне схемы, разделы тела, версия схемы")
    st, shablony = _dannye_7(b, root)
    parts = [it.shapka(7, "shablony", zagolovok, it.PRAVILA)]
    parts += _chasti_7_do_t4(st, shablony)
    parts += _chasti_7_t4(st)
    parts += _chasti_7_posle_t4(st, shablony)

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
    return it.sobrat(parts)


def telo_7_dreif(b: Baza, root: pathlib.Path) -> str:
    """Часть Трекера 7 для раздела «Стадия С0 — соизменения» (консолидация
    2026-12-28, директива 2026-12-24 «1 трекер на стадию»): дрейф схемы —
    Сводка, §1–§3, §5; §4 «разделы тела карточки» — в стадии Б2 и по
    зонам в реестре единого цикла (запись 23). Без шапки трекера —
    тело-часть консолидируемого раздела."""
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    st, shablony = _dannye_7(b, root)
    parts = [
        "**Трекер 7 — дрейф схемы** (Сводка, §1–§3, §5; §4 «разделы тела "
        "карточки» — стадия Б2, очереди по зонам — реестр единого цикла).\n",
    ]
    parts += _chasti_7_do_t4(st, shablony)
    parts += _chasti_7_posle_t4(st, shablony)
    return it.sobrat(parts)


def telo_7_tela(b: Baza, root: pathlib.Path) -> str:
    """Часть Трекера 7 §4 для раздела «Стадия Б2 — материалы» (консолидация
    2026-12-28): разделы тела карточек материалов — очередь заполнения
    заглушек (запись 23: текстовый долг, не соизменение). Без шапки
    трекера — тело-часть консолидируемого раздела."""
    import issue_trackers as it  # noqa: PLC0415 — хелперы рендера и их режим (геттер, момент вызова)

    st, _shablony = _dannye_7(b, root)
    parts = [
        "**Трекер 7 §4 — разделы тела карточки, зона материалы** (долг "
        "ТЕКСТОВОЙ части, не соизменение — запись 23; очереди прочих зон — "
        "в реестре единого цикла по стадиям, запись 24).\n",
    ]
    parts += _chasti_7_t4(st, zony={"реальные данные/материалы"})
    return it.sobrat(parts)
