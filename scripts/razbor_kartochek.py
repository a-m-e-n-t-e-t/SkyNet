#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — разбор карточек против шаблона зоны (библиотека, без CLI).

Вынесен из scripts/issue_trackers.py (запись 3.9 «проблемы/
нерешенные проблемы.md» — разбиение гигантских модулей; партия
2026-12-31, issue №3375): 5 функций блока «разбор карточки против
шаблона зоны» не зависят от режимов рендера трекера (REZHIM_FAYLA /
METKA_OTCHETA / UROVEN_USECHENIYA) — вынос БЕЗ смены поведения,
тела функций дословны. Потребители — через ре-экспорт имён в
issue_trackers.py (прецедент — ре-экспорт fond_bazy, 2026-12-06,
одно место логики F26): master_cycle.py (it.razbor_shablona /
it.net_razdely_kartochki) и внутренние вызовы issue_trackers.py
(_dannye_7, --diff) работают как прежде.

Контракт разбора (структура шаблонов зашита ЗДЕСЬ, карта
SKRIPTY_SHABLONOV в dependency_map.py — потребители R11):
- обязательные поля шаблона помечены комментарием «# →»; условные —
  «# → … обязательно при/если …» (RE_OBYAZATELNO_USLOVNO);
- разделы тела — заголовки «## …» («Чек-лист …» → «Чек-лист»);
- версия схемы — метаданные.версия_схема front matter шаблона.
"""
from __future__ import annotations

import pathlib
import re
import sys
from collections import defaultdict

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
# sync_materials.py — единственный источник псевдонимов материалов (ALIASES)
import sync_materials as sm  # noqa: E402
from baza import Baza  # noqa: E402 — единый скан базы
from konstanty import SHABLONY_SOOTVETSTVIYA, TIPY_UZLOV  # noqa: E402

RE_OBYAZATELNO_USLOVNO = re.compile(
    r"обязательно[^\n]{0,40}?(?:при|если)", re.IGNORECASE)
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


def diff_kartochki(b: Baza, root: pathlib.Path, cel: str) -> tuple[str, int]:
    """Мигратор-дифф «шаблон зоны → карточка» (улучшение №7 «проблемы/
    реестр_улучшений.md», А2-4/Q5.1 — генератор диффа для ускорения волн
    R7): полные структурные отличия ОДНОЙ карточки от шаблона зоны —
    отсутствующие обязательные/условные поля, дрейф полей вне шаблона,
    расхождение версия_схемы, недостающие разделы тела — одной командой
    (`--diff`). Заготовка для пересмотра R7: правка полей — решение
    сессии, авто-миграция НЕ выполняется (семантика — ИИ, критерий §6.6
    единого алгоритма). Цель — относительный путь, стем файла или id;
    возвращает (текст отчёта, код: 0 — карточка найдена / 2 — нет)."""
    naid = [c for c in b.cards
            if c["rel"] == cel or c["path"].stem == cel
            or str((c["fm"] or {}).get("id") or "") == cel]
    if not naid:
        print(f"! Карточка не найдена: {cel} (цель — rel-путь, стем или id)",
              file=sys.stderr)
        return "", 2
    if len(naid) > 1:
        print(f"! Цель неоднозначна ({len(naid)} совпадений) — взята первая: "
              f"{naid[0]['rel']}", file=sys.stderr)
    c = naid[0]
    zona = c["zone"]
    if zona not in SHABLONY_SOOTVETSTVIYA:
        return (f"КАРТОЧКА: {c['rel']}\nЗОНА: {zona} — без сверки шаблоном "
                f"(вне SHABLONY_SOOTVETSTVIYA)\n"), 0
    # плоские части/сборки v9 зоны изделий — вне сверки (как build_7)
    if zona == "реальные данные/изделия" and c["тип"] in ("часть", "сборка"):
        return (f"КАРТОЧКА: {c['rel']}\nЗОНА: {zona}; тип {c['тип']} — плоский v9, "
                "вне сверки шаблоном (как Трекер 7)\n"), 0
    put = root / "шаблоны" / SHABLONY_SOOTVETSTVIYA[zona]
    if not put.exists():
        return (f"КАРТОЧКА: {c['rel']}\nЗОНА: {zona} — файл шаблона не найден: "
                f"{put.name}\n"), 0
    sh = razbor_shablona(put)
    fm = c["fm"] or {}
    karty_kl = set(map(str, fm.keys()))

    # обёртки §12.7 и полные ИИ-сборки «работа и и/» — по шаблону типа
    # (объединение ключей; логика build_7, та же директива 2026-12-17)
    sh_tip_predka = None
    if zona.startswith("работа и и/"):
        tip_predka = str(fm.get("тип") or "")
        imja_tipa = {"материал": "шаблон_материала.md", "изделие": "шаблон_изделия.md",
                     "технология": "шаблон_технологии.md", "часть": "шаблон_изделия.md",
                     "сборка": "шаблон_изделия.md"}.get(tip_predka)
        if imja_tipa:
            put_tipa = root / "шаблоны" / imja_tipa
            if put_tipa.exists():
                sh_tip_predka = razbor_shablona(put_tipa)
                if "предок" not in fm:       # полная ИИ-сборка — полная замена
                    sh = sh_tip_predka
    ozhidaemye = set(sh["ключи"])
    if sh_tip_predka:
        ozhidaemye |= sh_tip_predka["ключи"]

    # условные поля — обязательность по данным карточки (как build_7)
    net_ucl: set[str] = set()
    if zona == "реальные данные/материалы":
        sv = fm.get("структурные_варианты") or []
        sush = [v for v in sv if isinstance(v, dict) and str(v.get("существует")) == "да"]
        if "сравнение_структур" in sh["условные"] and "сравнение_структур" not in karty_kl \
                and len(sush) >= 2:
            net_ucl.add("сравнение_структур")
        if "применения_структур" in sh["условные"] and "применения_структур" not in karty_kl:
            stem = sm.resolve_alias(sm.ref_to_stem(fm.get("id") or c["path"].stem))
            if len(_ssylki_bom(b).get(stem, set())) >= 2:
                net_ucl.add("применения_структур")

    net_ob = sh["обязательные"] - karty_kl
    lish = karty_kl - ozhidaemye
    text = c.get("text") or c["path"].read_text(encoding="utf-8")
    net_razd, uslovnye_razd = net_razdely_kartochki(zona, sh, fm, text)
    meta = fm.get("метаданные")
    vers = str(meta.get("версия_схемы")) if isinstance(meta, dict) and \
        meta.get("версия_схемы") not in (None, "") else None
    vers_sh = sh["версия_схемы"]

    raznoe = sum(1 for x in (net_ob, net_ucl, lish, net_razd) if x) + \
        (1 if vers is None or (vers_sh not in (None, "", "None") and vers != str(vers_sh)
         and not (sh_tip_predka and sh_tip_predka["версия_схемы"] not in (None, "", "None")
                  and vers == str(sh_tip_predka["версия_схемы"]))) else 0)

    # какой шаблон реально сверялся: для «работа и и/» — шаблон типа
    # (полная ИИ-сборка без «предок») или зона + тип (обёртка §12.7)
    shablon_v_otchete = SHABLONY_SOOTVETSTVIYA[zona]
    if zona.startswith("работа и и/") and sh_tip_predka:
        imja_tipa = ({"материал": "шаблон_материала.md", "изделие": "шаблон_изделия.md",
                      "технология": "шаблон_технологии.md", "часть": "шаблон_изделия.md",
                      "сборка": "шаблон_изделия.md"}.get(str(fm.get("тип") or ""))
                      or "шаблон типа")
        shablon_v_otchete = (imja_tipa if "предок" not in fm
                              else f"{SHABLONY_SOOTVETSTVIYA[zona]} + {imja_tipa} (обёртка)")
    vers_v_otchete = (sh["версия_схемы"] if sh["версия_схемы"] not in (None, "", "None")
                      else "—")

    ch = []   # строки отчёта
    ch.append("Мигратор-дифф шаблон → карточка (улучшение №7 реестра улучшений; "
              "правки полей — решение сессии, авто-миграция не выполняется)")
    ch.append(f"КАРТОЧКА: {c['rel']}")
    ch.append(f"ЗОНА: {zona}; СВЕРКА ПО ШАБЛОНУ: {shablon_v_otchete} "
               f"(версия схемы: {vers_v_otchete})")
    ch.append("ОБЯЗАТЕЛЬНЫЕ поля шаблона, отсутствующие в карточке: "
              + (", ".join(sorted(net_ob)) if net_ob else "— нет"))
    ch.append("УСЛОВНЫЕ поля (обязательность по данным карточки), отсутствующие: "
              + (", ".join(sorted(net_ucl)) if net_ucl else "— нет"))
    ch.append("ПОЛЯ карточки ВНЕ шаблона (дрейф схемы): "
              + (", ".join(sorted(lish)) if lish else "— нет"))
    if vers is None:
        ch.append("ВЕРСИЯ СХЕМЫ: в карточке нет")
    elif vers_sh in (None, "", "None") or vers == str(vers_sh) or \
            (sh_tip_predka and sh_tip_predka["версия_схемы"] not in (None, "", "None")
             and vers == str(sh_tip_predka["версия_схемы"])):
        ch.append(f"ВЕРСИЯ СХЕМЫ: совпадает ({vers})")
    else:
        ch.append(f"ВЕРСИЯ СХЕМЫ: карточка {vers} ≠ шаблон {vers_sh} (дрейф)")
    ch.append("РАЗДЕЛЫ ТЕЛА, отсутствующие: "
              + (", ".join(net_razd) if net_razd else "— нет (покрытие полное)"))
    ch.append("ИТОГ: " + (f"{raznoe} отлич(ий) — карточка требует пересмотра "
                "R7 (заготовка выше)" if raznoe else
                "структура соответствует шаблону — соизменения полей "
                "не требуются (протокол пересмотра R7 — раздел 11 правил коммитов)"))
    return "\n".join(ch) + "\n", 0
