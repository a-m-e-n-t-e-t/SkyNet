#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-26 (Трекер 11 §3/§4 — Т05/Т06 артефакты 'None'/'null' строкой,
# issue №3375): скрипт ИСТОРИЧЕСКИЙ — одноразовая миграция: замена строковых
# артефактов сериализации в значениях front matter на канонический YAML null.
# Инцидент: партии-генераторы (937f7452f — 18 карточек технологий 2026-11-30;
# 9abe4b066 «BZ» — 92 карточки-копии 2026-12-25) записали str(None) в YAML:
# голое «None» PyYAML парсирует как СТРОКУ (YAML 1.1 null = null/~/пусто),
# Т06 ловил «'None' не число», поля несли мусор вместо незаполненного
# значения. Каноническое состояние незаполненного поля — null (как 418 полей
# зоны технологий). Миграция: замена значений None/'None'/'null'/'nan'/NaN/
# inf/-inf на null в 57 файлах (136 полей; факт_2 'True' в части ipg_yls-eco
# удалён вручную — мусор без информации). Чек класса встроен в check_cards.py
# find_strochnye_artefakty тем же коммитом (живой слой, категория — ошибка
# линтера). Идемпотентен: повторный прогон — 0 замен; НЕ запускать повторно.
"""Миграция строковых артефактов сериализации ('None'/'null' строкой) в null.

Порядок:
  1. Сбор: все *.md карточек четырёх зон данных — front matter парсится,
     рекурсивный поиск строковых значений из ARTIFAKTY_STROK (как чек
     check_cards.py find_strochnye_artefakty).
  2. Замена в тексте front matter: значение-артефакт позиции
     «ключ: значение» (в т.ч. flow-списки {k: v}) → null; комментарии
     строки сохраняются.
  3. Контроль: повторный парс правленых файлов — 0 артефактов;
     идемпотентность — повторный прогон 0 замен.
"""
import pathlib
import re
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_cards import ARTIFAKTY_STROK  # noqa: E402 — базовый список (расширен
# проверкой чека); миграция заменяет только числовые/null-артефакты (True/
# False-строки решаются сессией — семантика не механическая) — поэтому
# счётчик ниже ограничен ими же, контроль идемпотентен
ZAMENYAEMYE = frozenset(("None", "null", "nan", "NaN", "inf", "-inf"))

ROOT = pathlib.Path(__file__).resolve().parent.parent
ZONY = ("реальные данные", "фантастические данные", "результаты", "работа и и")

# значение-артефакт позиции «: значение» до конца строки/запятой/скобки:
#  'ключ: None' / 'ключ: 'None'' / '{k: None}' / 'ключ: null'(строка);
#  MULTILINE — конец строки $ на каждой строке многострочного FM
RE_ZNACHENIE = re.compile(
    r"(?<=: )(?:'|\")?(None|null|nan|NaN|inf|-inf)(?:'|\")?"
    r"(?=\s*(?:#|$|,|\}))", re.MULTILINE)


def _zamena(m: re.Match) -> str:
    """Замена артефакта на null; голый null — без изменения (no-op)."""
    return m.group(0) if m.group(0) == "null" else "null"


def sobrat() -> list[tuple[pathlib.Path, int]]:
    """Файлы с артефактами: (путь, число замен)."""
    itogi: list[tuple[pathlib.Path, int]] = []
    for zona in ZONY:
        for p in sorted((ROOT / zona).rglob("*.md")):
            try:
                raw = p.read_text(encoding="utf-8")
                if not raw.startswith("---"):
                    continue
                fm_text = raw.split("---", 2)[1]
                data = yaml.safe_load(fm_text)
            except Exception:
                continue
            if not isinstance(data, dict):
                continue
            if _schet(data):
                itogi.append((p, _schet(data)))
    return itogi


def _schet(node) -> int:
    """Число строковых артефактов (заменяемых) в разобранном front matter."""
    if isinstance(node, dict):
        return sum(_schet(v) for v in node.values())
    if isinstance(node, list):
        return sum(_schet(v) for v in node)
    return int(isinstance(node, str) and node.strip() in ZAMENYAEMYE)


def main() -> int:
    itogi = sobrat()
    if not itogi:
        print("0 файлов с артефактами — миграция не требуется (идемпотентность).")
        return 0
    vsego = 0
    for p, _ in itogi:
        raw = p.read_text(encoding="utf-8")
        chasti = raw.split("---", 2)
        do = chasti[1]
        posle = RE_ZNACHENIE.sub(_zamena, do)
        n = sum(1 for a, b in zip(do.split("\n"), posle.split("\n")) if a != b)
        if n:
            chasti[1] = posle
            p.write_text("---".join(chasti), encoding="utf-8", newline="\n")
            vsego += n
            print(f"  {p.relative_to(ROOT)}: {n} полей")
    # контроль
    ostalos = sobrat()
    print(f"Заменено {vsego} полей в {sum(1 for _ in itogi)} файлах; "
          f"после контроля осталось артефактов: {len(ostalos)}")
    return 0 if not ostalos else 1


if __name__ == "__main__":
    raise SystemExit(main())
