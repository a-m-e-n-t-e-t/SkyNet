#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-26 (Трекер 0 §3, очередь С0 — 27 рассинхронов id ↔ файл/тип,
# issue №3375): скрипт ИСТОРИЧЕСКИЙ — одноразовая миграция: приведение id
# карточек частей к конвенции §15a.1 («часть_<изделие>_<имя>» для файла
# «<изделие>_часть_<имя>.md»; формула — baza.py konflikty_struktury §3:
# «часть_» + stem.replace(«_часть_», «_», 1), дефисы имени сохраняются).
# Части, созданные партиями 2026-12-25 (glyukoznyi_bte_zebda, m112,
# m2a1-7, mr-103g, r23m, rimator — перенос устройств с укороченным id
# «часть_<имя>»), получали рассинхрон id ↔ стем файла. Миграция: замена
# старого id на конвенционный в 27 карточках частей и 6 родительских
# изделиях (id, материалы_частей.часть, дочерние_части, тела) — 33 файла,
# 182 вхождения; «_список_частей.md» — генерируемый артефакт, не правится
# (пересоздаёт конвейер карточек после пуша). Идемпотентен: повторный
# прогон — 0 замен; НЕ запускать для повторных эффектов.
"""Миграция id частей к конвенции §15a.1 (Трекер 0 §3, 27 рассинхронов).

Порядок:
  1. Сбор пар (старый id → новый id): по 27 файлам частей — фактический id
     front matter и конвенционный id из стема файла (формула baza.py §3).
  2. Замены в 27 карточках частей и 6 родительских изделиях —
     идемпотентные строковые замены (старый id не входит в новый).
  3. Контроль: повторный скан правленых файлов — старых id нет;
     конвенционная формула — 0 рассинхронов по 27 файлам.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ZONA = ROOT / "реальные данные" / "изделия"
IZDELIYA = [
    "glyukoznyi_bte_zebda",
    "m112_podryvnoi_zaryad",
    "m2a1-7_ognemyot",
    "mr-103g_dvigatel_korrekcii",
    "r23m_kartech",
    "rimator_maskirovochnyi_kostyum",
]


def novyi_id(stem: str) -> str:
    """Конвенционный id части: «часть_» + стем без «_часть_» (baza.py §3)."""
    return "часть_" + stem.replace("_часть_", "_", 1)


def sobrat_pary() -> list[tuple[str, str, pathlib.Path]]:
    """Пары (старый id, новый id, файл части) по файлам 6 изделий."""
    pary: list[tuple[str, str, pathlib.Path]] = []
    for izd in IZDELIYA:
        for p in sorted(ZONA.glob(f"{izd}_часть_*.md")):
            m = re.search(r"^id:\s*(\S+)\s*$", p.read_text(encoding="utf-8"),
                          re.MULTILINE)
            old = m.group(1) if m else ""
            new = novyi_id(p.stem)
            if old and old != new:
                pary.append((old, new, p))
    return pary


def main() -> int:
    pary = sobrat_pary()
    print(f"пар к миграции: {len(pary)}")
    if not pary:
        print("рассинхронов нет — миграция не требуется")
        return 0
    # файлы к правке: 27 частей + родительские изделия
    faily = {p for _, _, p in pary}
    faily |= {ZONA / (izd + ".md") for izd in IZDELIYA
              if (ZONA / (izd + ".md")).exists()}
    vsego = 0
    for f in sorted(faily):
        t = f.read_text(encoding="utf-8")
        ishod = t
        for old, new, _ in pary:
            if old in t:
                t = t.replace(old, new)
        if t != ishod:
            n = sum(ishod.count(old) for old, _, _ in pary)
            vsego += n
            f.write_text(t, encoding="utf-8")
            print(f"  правка: {f.relative_to(ROOT)} ({n} замен)")
    print(f"итого замен: {vsego}")
    # контроль: повторный скан — старых id нет, формула чиста
    ostalos = 0
    for f in sorted(faily):
        t = f.read_text(encoding="utf-8")
        for old, _, _ in pary:
            if old in t:
                ostalos += t.count(old)
    ras = sum(1 for _, new, p in pary
              if novyi_id(p.stem) != new or
              re.search(r"^id:\s*(\S+)", p.read_text(encoding="utf-8"),
                        re.MULTILINE).group(1) != new)
    print(f"контроль: старых id осталось {ostalos}; рассинхронов по формуле {ras}")
    return 0 if (ostalos == 0 and ras == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
