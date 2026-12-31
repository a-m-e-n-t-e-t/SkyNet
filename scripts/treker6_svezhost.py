#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Трекер 6 — свежесть взаимосвязей по датам файлов: линия следования
шаблоны → алгоритмы → скрипты → воркфлоу → карточки (R7/R11/R12) и
enum-синхронизация шаблоны ↔ check_cards.py (вынос из issue_trackers.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2027-01-01 (шаг 15), issue №3375: блок enum-соответствий
ENUM_SOOTVETSTVIYA, хелпер enum_iz_shablona и build_6 вынесены из
issue_trackers.py БЕЗ смены поведения; тела дословны, кроме замен:
хелперы рендера issue_trackers (clip/table/shapka/sobrat/PRAVILA/TOP)
вызываются через модуль-геттер `it.` В МОМЕНТ ВЫЗОВА (прецеденты
treker1_materialy шаг 3, treker2_dekompoziciya шаг 13,
treker3_visyachie_ssyilki шаг 14). Прямых чтений мутабельного режима
(REZHIM_FAYLA/SSYLKA_SPISKA) у build_6 нет — вынос механический.

Потребители — ре-экспорт build_6 в issue_trackers.py (реестр TRACKERY)
— прецеденты: treker7_sootvetstvie (2026-12-31, шаг 2),
treker1_materialy (2026-12-31, шаг 3), treker10_realizacii (2027-01-01,
шаг 12), treker2_dekompoziciya (2027-01-01, шаг 13),
treker3_visyachie_ssyilki (2027-01-01, шаг 14). Сбор — dependency_map.py
(даты файлов — daty_istorii.py, протоколы пересмотра —
protokoly_peresmotra.py, карты R7/R11/R12 — pravila_sozmenenij.py),
check_cards.py (enum-константы §6). Без CLI.
"""
from __future__ import annotations

import datetime as _dt
import pathlib
import re

import issue_trackers as it  # noqa: E402 — хелперы рендера (геттер, момент вызова)
import dependency_map as dm  # noqa: E402 — карты R7/R11/R12, даты файлов, протоколы
import check_cards as cc  # noqa: E402 — enum-константы для Трекера 6 §6
from baza import Baza


# ═════════════════════════ ТРЕКЕР 6 — свежесть ═════════════════════════

# enum-соответствия «шаблон/поле → переменная check_cards.py» (§6):
# прямая сверка enum'ов шаблона и линтера — снятие маскировки (если шаблон
# расширен, а скрипт — нет, check_cards молча пропускает/отклоняет значения)
ENUM_SOOTVETSTVIYA = [
    ("шаблоны/шаблон_материала.md", "класс", "KLASSY_MATERIALOV"),
    ("шаблоны/шаблон_материала.md", "вариант", "VARIANTY_STRUKTUR"),
    ("шаблоны/шаблон_материала.md", "агрегатное_состояние", "AGREGATNYE_SOSTOYANIYA"),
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
    parts = [it.shapka(6, "svezhost", zagolovok, it.PRAVILA)]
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
    parts.append(it.table([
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
    parts.append(it.table(["шаблон", "изменён", "алгоритм", "изменён",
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
    parts.append(it.table(["алгоритм", "изменён", "скрипт", "изменён",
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
    parts.append(it.table(["шаблон", "изменён", "потребителей",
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
    parts.append(it.table(["воркфлоу", "изменён", "запускает скриптов",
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
    parts.append(it.table(["шаблон", "изменён", "карточек", "подтверждено",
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
        parts.append("\n".join(it.clip(stroki, it.TOP, "карточек")))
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
    parts.append(it.table(["шаблон · поле", "значений в шаблоне",
                       "значений в скрипте", "статус"], rows))
    parts.append("\nРассинхронов: "
                 + ("**нет** — enum'ы шаблонов и линтера совпадают"
                    if rassinhronov == 0
                    else f"**{rassinhronov}** — расширить check_cards.py "
                         f"(или шаблон) и подтвердить по правилу R11"))
    parts.append("")
    return it.sobrat(parts)
