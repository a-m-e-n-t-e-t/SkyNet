#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-04 (плоские изделия): скрипт ИСТОРИЧЕСКИЙ — правила аудита и обходы
# писались под структуру <подсистема>/<изделие>/<часть>/_index.md до
# уплощения зон изделий (migrate_ploskie_izdeliya.py).
# 2026-12-29 (запись 2.2 «нерешенные проблемы.md»): 0 карточек — выход 3
# «СТРУКТУРА НЕ РАСПОЗНАНА» (тихий ноль = ложно-зелёный результат запрещён).
"""Полный аудит декомпозиции изделий базы знаний SkyNet.

Проверяет согласованность:
  родитель.дочерние_части ↔ часть.родитель ↔ файловая система,
  материалы_частей / наследуемые_материалы / технологии_частей,
  суммы доля_массы, доля_массы_родителя, тело («Состав», «Декомпозиция» mermaid).

Выход: отчёт JSON + сводка в консоль.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
IZD = ROOT / "реальные данные" / "изделия"
MAT_DIR = ROOT / "реальные данные" / "материалы"
TEH_DIR = ROOT / "реальные данные" / "технологии"

mat_ids = {p.stem for p in MAT_DIR.glob("*.md") if not p.stem.startswith("_")}
teh_ids = {p.stem for p in TEH_DIR.glob("*.md") if not p.stem.startswith("_")}


def parse_card(path: pathlib.Path):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, text
    try:
        fm = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as e:
        return {"_yaml_error": str(e)}, text
    return (fm or {}), text


cards = {}  # id -> dict
for p in sorted(IZD.rglob("*.md")):
    if p.name != "_index.md" or p.parent.name.startswith("_"):
        continue
    rel = p.relative_to(ROOT).parent
    fm, text = parse_card(p)
    if fm is None or "_yaml_error" in fm:
        continue
    cid = fm.get("id")
    if cid:
        cards[cid] = {"fm": fm, "path": p, "rel": str(rel), "text": text}

# запись 2.2 «проблемы/нерешенные проблемы.md» (2026-12-29): при 0 найденных
# карточках аудит НЕ выполнялся — «НАЙДЕННЫЕ ПРОБЛЕМЫ: пусто» был бы
# ложно-зелёным (структура _index.md мертва после уплощения зон изделий);
# немедленный выход с кодом 3, отчёт не пишется
if not cards:
    print("СТРУКТУРА НЕ РАСПОЗНАНА: 0 карточек по схеме "
          "<изделие>/_index.md — зона изделий уплощена "
          "(migrate_ploskie_izdeliya.py); скрипт ИСТОРИЧЕСКИЙ "
          "(аудит структуры до уплощения). Аудит НЕ выполнялся, "
          "отчёт не создан; запуск на плоской базе бессмыслен.")
    sys.exit(3)

products = {k: v for k, v in cards.items() if v["fm"].get("тип") == "изделие"}
parts = {k: v for k, v in cards.items() if v["fm"].get("тип") in ("часть", "сборка")}

issues = []  # {type, id, detail}

def add(t, cid, detail):
    issues.append({"type": t, "id": cid, "detail": detail})

# ── A. Изделия без декомпозиции ──
no_decomp = []
for pid, c in sorted(products.items()):
    ch = c["fm"].get("дочерние_части") or []
    ch = [x for x in ch if isinstance(x, str)]
    if not ch:
        no_decomp.append(pid)

# ── B/C/D. Связность родитель ↔ части ──
for pid, c in sorted(products.items()):
    ch = [x for x in (c["fm"].get("дочерние_части") or []) if isinstance(x, str)]
    for child in ch:
        if child not in parts:
            add("B_нет_карточки_части", pid, f"дочерние_части ссылается на {child}, карточки нет")
    # файлы частей в папке изделия, которых нет в списке
    on_disk = {d.name for d in c["path"].parent.iterdir() if d.is_dir() and d.name.startswith("часть_")}
    declared_dirs = set()
    for child in ch:
        if child in parts:
            declared_dirs.add(parts[child]["path"].parent.name)
    for d in sorted(on_disk - declared_dirs):
        # папка есть, а в дочерние_части не входит — проверить, чей родитель у карточки
        sub = list((c["path"].parent / d).glob("_index.md"))
        if sub:
            fm2, _ = parse_card(sub[0])
            if fm2 and isinstance(fm2, dict):
                real_parent = fm2.get("родитель")
                if real_parent != pid:
                    add("D_часть_на_диске_не_в_дочерних", pid,
                        f"папка {d}: родитель карточки = {real_parent}")
                else:
                    add("C_часть_не_в_дочерних", pid, f"папка {d} есть, в дочерние_части не включена")

for cid_, c in sorted(parts.items()):
    fm = c["fm"]
    parent = fm.get("родитель")
    if not parent:
        add("C_часть_без_родителя", cid_, "родитель пуст")
    elif parent not in cards:
        add("B_родитель_не_существует", cid_, f"родитель {parent} не найден")
    else:
        pch = [x for x in (cards[parent]["fm"].get("дочерние_части") or []) if isinstance(x, str)]
        if cid_ not in pch:
            add("C_часть_не_в_дочерних", parent, f"{cid_} есть на диске, но нет в дочерние_части")
        # размещение: папка части должна лежать внутри папки родителя
        if c["path"].parent.parent != cards[parent]["path"].parent:
            add("D_не_в_папке_родителя", cid_,
                f"лежит в {c['rel']}, а родитель в {cards[parent]['rel']}")

# ── E. материалы_частей ──
def rows(fm, key):
    r = fm.get(key) or []
    return [x for x in r if isinstance(x, dict)]

for pid, c in sorted(cards.items()):
    fm = c["fm"]
    ch = [x for x in (fm.get("дочерние_части") or []) if isinstance(x, str)]
    mr = rows(fm, "материалы_частей")
    seen_parts = set()
    # I-проверки — только для родителей (листу наследуемые не требуются, канон marx)
    parent_node = bool(ch)
    for r in mr:
        p_ = r.get("часть")
        seen_parts.add(p_)
        if pid in products or cards[pid]["fm"].get("тип") == "сборка":
            if p_ not in ch:
                add("E_материал_чужой_части", pid, f"материалы_частей: {p_} не входит в дочерние_части")
        else:  # сама часть
            if p_ != pid:
                add("E_материал_не_себя", pid, f"материалы_частей: {p_} ≠ id карточки")
        m_ = r.get("материал")
        if m_ not in mat_ids:
            add("E_материал_отсутствует", pid, f"материал {m_} нет в каталоге")
        d_ = r.get("доля_массы")
        if not isinstance(d_, (int, float)) or not (0 < d_ <= 1.0001):
            add("E_доля_вне_диапазона", pid, f"{p_}: доля_массы = {d_}")
    if pid in products and ch:
        for child in ch:
            if child not in seen_parts:
                add("E_части_без_материала", pid, f"{child}: нет записи в материалы_частей")
        if mr:
            s = sum(r.get("доля_массы") or 0 for r in mr)
            if abs(s - 1.0) > 0.02:
                add("E_сумма_долей", pid, f"Σ доля_массы = {round(s,4)} ≠ 1.0")

# ── F. доля_массы_родителя в карточке части vs строка родителя ──
for cid_, c in sorted(parts.items()):
    fm = c["fm"]
    parent = fm.get("родитель")
    if parent not in cards:
        continue
    pm = {r.get("часть"): r for r in rows(cards[parent]["fm"], "материалы_частей")}
    row = pm.get(cid_)
    own = fm.get("основные") or {}
    dmr = own.get("доля_массы_родителя") if isinstance(own, dict) else None
    if row is None:
        if dmr is not None:
            add("F_нет_строки_в_родителе", cid_, f"в карточке доля_массы_родителя={dmr}, но в родителе строки нет")
    elif isinstance(dmr, (int, float)):
        pd_ = row.get("доля_массы")
        if isinstance(pd_, (int, float)) and abs(float(dmr) - float(pd_)) > 0.011:
            add("F_доля_расхождение", cid_,
                f"доля_массы_родителя={dmr} vs в родителе {pd_}")

# ── G. масса: parent_масса × доля ≈ масса части ──
for cid_, c in sorted(parts.items()):
    fm = c["fm"]
    parent = fm.get("родитель")
    if parent not in cards:
        continue
    pm = {r.get("часть"): r for r in rows(cards[parent]["fm"], "материалы_частей")}
    row = pm.get(cid_)
    if not row:
        continue
    own = fm.get("основные") or {}
    m_child = own.get("масса_kg") if isinstance(own, dict) else None
    pown = cards[parent]["fm"].get("основные") or {}
    m_par = pown.get("масса_kg") if isinstance(pown, dict) else None
    if not isinstance(m_par, (int, float)):
        if isinstance(m_par, dict):
            m_par = m_par.get("nominal")
    if isinstance(m_child, (int, float)) and isinstance(m_par, (int, float)):
        expect = float(m_par) * float(row.get("доля_массы") or 0)
        if abs(float(m_child) - expect) / max(expect, 1e-9) > 0.15:
            add("G_масса_не_бьётся", cid_,
                f"масса={m_child} кг, а родитель {m_par}×{row.get('доля_массы')}={round(expect,2)}")

# ── H. технологии_частей ──
for pid, c in sorted(cards.items()):
    fm = c["fm"]
    for r in rows(fm, "технологии_частей"):
        t_ = r.get("технология")
        if t_ not in teh_ids:
            add("H_технология_отсутствует", pid, f"технология {t_} нет в каталоге")
        p_ = r.get("часть")
        ch = [x for x in (fm.get("дочерние_части") or []) if isinstance(x, str)]
        if pid in products and ch and p_ not in ch:
            add("H_технология_чужой_части", pid, f"{p_} не в дочерних")

# ── I. наследуемые_материалы vs материалы_частей ──
for pid, c in sorted(cards.items()):
    fm = c["fm"]
    agg = {}
    for r in rows(fm, "материалы_частей"):
        key = (r.get("материал"), r.get("форма"))
        agg.setdefault(key, []).append(r)
    nm = rows(fm, "наследуемые_материалы")
    nm_keys = {(r.get("материал"), r.get("форма")) for r in nm}
    if parent_node and agg and not nm:
        add("I_нет_наследуемых", pid, "материалы_частей заполнены, наследуемые_материалы пусты")
    for key in (agg if parent_node else {}):
        if key not in nm_keys:
            add("I_нет_строки_агрегации", pid, f"{key[0]} ({key[1]}) не агрегирована")
    for r in nm:
        key = (r.get("материал"), r.get("форма"))
        if key not in agg:
            add("I_лишняя_агрегация", pid, f"{key[0]} ({key[1]}) без источников")
        else:
            s = round(sum(x.get("суммарная_доля_массы") or 0 for x in nm
                          if (x.get("материал"), x.get("форма")) == key), 4)
            e = round(sum(x.get("доля_массы") or 0 for x in agg[key]), 4)
            if abs(s - e) > 0.011:
                add("I_агрегация_не_бьётся", pid, f"{key[0]} ({key[1]}): {s} vs {e}")

# ── J. тело: «Состав», mermaid, материалы ──
stub_re = re.compile(r"(не указаны|требуется декомпозиция|Дочерних частей нет)", re.I)
for pid, c in sorted(cards.items()):
    fm = c["fm"]
    ch = [x for x in (fm.get("дочерние_части") or []) if isinstance(x, str)]
    text = c["text"]
    m = re.search(r"## Состав\s*\n(.*?)(?=\n## |\n---\s*\n|\Z)", text, re.S)
    body = m.group(1) if m else ""
    if ch and body and stub_re.search(body):
        add("J_состав_противоречит", pid, "в «Состав» написано «части не указаны», но дочерние_части заполнены")
    # mermaid
    mm = re.search(r"```mermaid\s*\n(.*?)```", text, re.S)
    if ch:
        if not mm:
            add("J_нет_mermaid", pid, "нет графа декомпозиции")
        else:
            for child in ch:
                if child not in mm.group(1):
                    add("J_mermaid_без_части", pid, f"{child} отсутствует в mermaid")
    # материалы в теле vs B-BOM
    sec = re.search(r"## Используемые материалы\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if sec:
        body_mats = set(re.findall(r"`([A-Za-z0-9_\-\.]+)`", sec.group(1)))
        bom_mats = {r.get("материал") for r in rows(fm, "материалы_частей")}
        extra = {x for x in body_mats if x and not x.startswith(("часть", "izdelie"))}
        if bom_mats and (extra - bom_mats):
            add("J_тело_материалы_лишние", pid,
                f"в теле материалы вне B-BOM: {sorted(extra - bom_mats)}")
        missing = bom_mats - body_mats
        if bom_mats and missing:
            add("J_тело_материалы_не_все", pid, f"в теле нет B-BOM материалов: {sorted(missing)}")

# ── K. уровень_номер / иерархия ──
for cid_, c in sorted(cards.items()):
    fm = c["fm"]
    n = fm.get("уровень_номер")
    ch = [x for x in (fm.get("дочерние_части") or []) if isinstance(x, str)]
    uh = fm.get("уровень_иерархии")
    if cid_ in products and n != 1:
        add("K_уровень", cid_, f"изделие с уровень_номер={n}")
    if cid_ in parts and isinstance(n, int) and not (2 <= n <= 4):
        add("K_уровень", cid_, f"часть с уровень_номер={n}")
    if ch and uh == "неделимый":
        add("K_уровень", cid_, "неделимый, но есть дочерние_части")

# ── Сводка ──
print(f"Изделий: {len(products)}; частей: {len(parts)}; всего карточек: {len(cards)}")
print(f"Изделий БЕЗ декомпозиции: {len(no_decomp)}")
by_type = {}
for i in issues:
    by_type.setdefault(i["type"], []).append(i)
print("\n═══ НАЙДЕННЫЕ ПРОБЛЕМЫ ═══")
for t in sorted(by_type):
    print(f"\n── {t}: {len(by_type[t])} ──")
    for i in by_type[t][:12]:
        print(f"  {i['id']}: {i['detail']}")
    if len(by_type[t]) > 12:
        print(f"  … и ещё {len(by_type[t])-12}")

out = {"no_decomposition": no_decomp, "issues": issues,
       "counts": {"products": len(products), "parts": len(parts),
                  "issues": len(issues)}}
pathlib.Path("decomposition_report.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\nПолный отчёт: decomposition_report.json ({len(issues)} проблем)")
