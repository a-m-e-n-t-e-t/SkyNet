#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Одноразовая миграция (партия AG, 2026-12-24, issue №3375) — НЕ запускать повторно.

Проблема (слепое пятно CI): партии Y/Z/AA/AB переноса устройств из ранних
репозиториев записали в карточки ЧАСТЕЙ (плоский v9, реальные данные/изделия)
доли `материалы_частей.доля_массы` уровня РОДИТЕЛЯ (доля материала во всём
изделии) вместо доли материала В САМОЙ ЧАСТИ — суммы 0.15–0.7 вместо 1.0
(41 файл, 15 устройств). Эталон конвенции — 3d_sic-mikropillarnyi_tritii-
betavoltaik_часть_case.md: единственный материал части — доля 1.0; доли в
записи материала — ОТНОСИТЕЛЬНО самой карточки (сумма = 1.0 ± 0.02, R6).

Правка (текстовая — не YAML-пересборка, форматирование и комментарии
сохраняются):
1) renormalization: доля_i → доля_i / сумма_долей_части (сохраняет
   соотношения материалов части; источник — записи родителя);
2) инвариант «доля_массы_родителя части = сумма долей её материалов в BOM
   родителя» — выравнивание двух частей LiftSystem (0.3→0.35, 0.2→0.15:
   машиночитаемый BOM родителя авторитетен, v11.1 — материалы_частей
   верхнего уровня = полный перечень).

Сущность-решение (закрывает класс проблемы): проверка суммы долей встроена
в scripts/check_cards.py (блокирующий CI) той же партией — раньше сумму
проверял только dependency_map.py (file-dependencies.yml, НЕ блокиратор) —
партии проходили preflight с невалидными долями.

После выполнения — исторический (таблица «Исторические» scripts/README.md).
"""

import pathlib
import re
import sys

import yaml

REPO = pathlib.Path(__file__).resolve().parent.parent
ZONY = ("реальные данные/изделия", "работа и и/изделия")
RE_DOLYA = re.compile(r"^(\s+)доля_массы:\s*([0-9]+(?:\.[0-9]+)?)\s*$")
RE_DOLYA_ROD = re.compile(
    r"^(\s+)доля_массы_родителя:\s*([0-9]+(?:\.[0-9]+)?)\s*$")


def fm_karty(text: str):
    """YAML front matter (между первыми --- … ---) — dict или None."""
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


def format_dolya(v: float) -> str:
    if abs(v - 1.0) < 1e-9:
        return "1.0"
    return f"{round(v, 6):g}"


def main() -> int:
    # индекс всех карточек зон изделий по id (для родителей)
    karty: dict[str, dict] = {}
    for zona in ZONY:
        for p in sorted((REPO / zona).glob("*.md")):
            fm = fm_karty(p.read_text(encoding="utf-8", errors="replace"))
            if fm and fm.get("id"):
                karty[str(fm["id"])] = fm

    vyrovnyano = []
    renorm_fajly = []

    for zona in ZONY:
        for p in sorted((REPO / zona).glob("*.md")):
            text = p.read_text(encoding="utf-8", errors="replace")
            fm = fm_karty(text)
            mp = fm.get("материалы_частей") if fm else None
            if not isinstance(mp, list):
                continue
            dolee = [float(z.get("доля_массы")) for z in mp
                     if isinstance(z, dict)
                     and isinstance(z.get("доля_массы"), (int, float))]
            if not dolee:
                continue
            s = sum(dolee)
            lines = text.split("\n")
            izmenil = False

            # ── 1) renormalization долей внутри блока материалы_частей ──
            if abs(s - 1.0) > 0.02:
                nach = next((i for i, ln in enumerate(lines)
                             if ln == "материалы_частей:"), None)
                if nach is not None:
                    i = nach + 1
                    while i < len(lines) and (lines[i].strip() == ""
                            or lines[i].startswith(" ")
                            or lines[i].startswith("- ")):
                        m = RE_DOLYA.match(lines[i])
                        if m:
                            novo = format_dolya(float(m.group(2)) / s)
                            if novo != m.group(2):
                                lines[i] = f"{m.group(1)}доля_массы: {novo}"
                                izmenil = True
                        i += 1

            # ── 2) доля_массы_родителя ← сумма долей части в BOM родителя ──
            if fm and str(fm.get("id", "")).startswith("часть_"):
                rod = str(fm.get("родитель") or "")
                rod_fm = karty.get(rod)
                if isinstance(rod_fm, dict):
                    rod_mp = rod_fm.get("материалы_частей")
                    if isinstance(rod_mp, list):
                        s_rod = sum(
                            float(z["доля_массы"]) for z in rod_mp
                            if isinstance(z, dict)
                            and str(z.get("часть")) == str(fm.get("id"))
                            and isinstance(z.get("доля_массы"), (int, float)))
                        osn = fm.get("основные") or {}
                        d_rod = osn.get("доля_массы_родителя")
                        if s_rod and isinstance(d_rod, (int, float)) \
                                and abs(s_rod - float(d_rod)) > 0.011:
                            for i, ln in enumerate(lines):
                                m = RE_DOLYA_ROD.match(ln)
                                if m:
                                    lines[i] = (f"{m.group(1)}"
                                                f"доля_массы_родителя: "
                                                f"{format_dolya(s_rod)}")
                                    izmenil = True
                                    vyrovnyano.append(
                                        f"{p.relative_to(REPO).as_posix()}: "
                                        f"{d_rod} → {format_dolya(s_rod)} "
                                        f"(по BOM родителя)")
                                    break

            if izmenil:
                p.write_text("\n".join(lines), encoding="utf-8")
                renorm_fajly.append(p.relative_to(REPO).as_posix())

    print(f"изменено файлов: {len(renorm_fajly)}")
    for r in renorm_fajly:
        print("  ", r)
    print("выравнивание доля_массы_родителя по BOM родителя:")
    for r in vyrovnyano:
        print("  ", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
