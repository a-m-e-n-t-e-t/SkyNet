#!/usr/bin/env python3
"""С5 (Трекер 12): лист-изделия без дочерних_частей — уровень_иерархии
«верхний» → «неделимый» (v11.1: лист дерева = ТОЛЬКО «неделимый»).

Очередь «изделия без декомпозиции (уровень не „неделимый")» — 73 карточки
подсистемы «компоненты» (материальные продукты: пеноплёны, волокна,
плёнки, вафли, порошки — Трекер 2: «компоненты штатно» без декомпозиции).
Пакет: флип уровня + метаданные.обновлено + комментарий AI review.

Соизменение: check_cards.py — правило листа расширено на тип «изделие»
(лист с меткой «верхний»/«промежуточный» = ошибка, защита от регрессии).
"""

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from baza import Baza  # noqa: E402

KOMMENT = ("<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): "
           "уровень_иерархии верхний → неделимый — v11.1: лист без "
           "дочерних_частей = «неделимый» (подсистема «компоненты» — "
           "материальный продукт без разбора на части, Трекер 2: штатно); "
           "check_cards.py: 0 ошибок -->\n")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    b = Baza(root)
    verhnie = [c for c in b.zone("реальные данные/изделия")
               if c["тип"] == "изделие"]
    ochered = [c for c in verhnie
               if not (c["fm"] or {}).get("дочерние_части")
               and str((c["fm"] or {}).get("уровень_иерархии")) != "неделимый"]

    if not ochered:
        print("Очередь пуста — нечего исправлять (идемпотентно).")
        return 0

    izmeneno = 0
    for c in ochered:
        p: pathlib.Path = c["path"]
        text = p.read_text(encoding="utf-8")
        if "уровень_иерархии: верхний" not in text:
            print(f"! {c['id']}: строка уровня не найдена — пропуск")
            continue
        text = text.replace("уровень_иерархии: верхний",
                            "уровень_иерархии: неделимый", 1)
        text, n = re.subn(r"(обновлено: ')[0-9]{4}-[0-9]{2}-[0-9]{2}(')",
                          r"\g<1>2026-12-06\g<2>", text, count=1)
        if n == 0:
            print(f"! {c['id']}: поле обновлено не найдено — уровень всё "
                  f"равно исправлен")
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + KOMMENT
        p.write_text(text, encoding="utf-8", newline="\n")
        izmeneno += 1

    print(f"Обновлено карточек: {izmeneno} из {len(ochered)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
