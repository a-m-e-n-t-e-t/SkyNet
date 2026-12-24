#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Одноразовая миграция (партия AH, 2026-12-24, issue №3375) — НЕ запускать повторно.

Проблема (найдена партией AH, верифицировано парсером yaml.safe_load —
правило §2.2 правил коммитов: мнимые дефекты верифицировать машинно): в 94
из 148 карточек технологий строка «прототип: null» (добавлялась массовой
правкой поля v9.12) вклинилась МЕЖДУ ключом «область_применения:» и его
списком-значением. YAML свернул последовательность в строковый скаляр:
- «область_применения» = None (область применения ПОТЕРЯНА как данные);
- «прототип» = мусорная строка «null - листовая_штамповка - ...».

check_cards.py поле проверял только на присутствие — дефект проходил CI
(слепое пятно). Формат правки: строку «прототип: null» перенести ПОСЛЕ
последнего элемента списка «область_применения» (позиция по шаблону
технологии: поле после области применения, блок «Классификация»);
элементы списка уже лежали правильными строками — свёртка была только
парсинговой, содержимое не теряется. Текстовая правка (не YAML-пересборка).

Сущность-решение (закрывает класс): check_cards.py — валидация
«область_применения — непустой список» и «прототип — null или корректный
id (не YAML-свёртка „null - …“)» той же партией.

После выполнения — исторический (таблица «Исторические» scripts/README.md).
"""

import pathlib
import re
import sys

import yaml

REPO = pathlib.Path(__file__).resolve().parent.parent
ZONA = pathlib.Path("реальные данные/технологии")


def fm_karty(text: str):
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    try:
        data = yaml.safe_load(parts[1])
    except Exception:
        return None
    return data if isinstance(data, dict) else None


def main() -> int:
    ispravleno = []
    ostayutsya = []
    for p in sorted((REPO / ZONA).glob("*.md")):
        if p.name.startswith("_"):
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        fm = fm_karty(text)
        if fm is None:
            ostayutsya.append((p.name, "front matter не парсится"))
            continue
        if isinstance(fm.get("область_применения"), list) \
                and fm.get("прототип") is None:
            continue  # уже корректно
        lines = text.split("\n")
        # шаблон: «область_применения:» → «прототип: null» → элементы «  - …»
        nach = None
        for i, ln in enumerate(lines):
            if ln == "область_применения:":
                nach = i
                break
        if nach is None or nach + 1 >= len(lines) \
                or not lines[nach + 1].startswith("прототип:"):
            ostayutsya.append((p.name, "шаблон дефекта не найден"))
            continue
        prot = lines[nach + 1]
        # хвост списка область_применения — идущие подряд «  - …»
        i = nach + 2
        poslednii = nach + 1
        while i < len(lines) and lines[i].lstrip().startswith("- "):
            poslednii = i
            i += 1
        # перенос строки прототипа за список
        del lines[nach + 1]
        lines.insert(poslednii, prot)
        p.write_text("\n".join(lines), encoding="utf-8")
        # верификация парсером
        novo = fm_karty(p.read_text(encoding="utf-8"))
        if not (isinstance(novo.get("область_применения"), list)
                and novo.get("прототип") is None):
            ostayutsya.append((p.name, "после правки парсинг не сходится"))
            continue
        ispravleno.append(p.name)
    print(f"исправлено файлов: {len(ispravleno)}")
    for n in ispravleno:
        print("  ", n)
    print(f"требуют ручного разбора: {len(ostayutsya)}")
    for n, prich in ostayutsya:
        print("  ", n, "|", prich)
    return 0 if not ostayutsya else 1


if __name__ == "__main__":
    sys.exit(main())
