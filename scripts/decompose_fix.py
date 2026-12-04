#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-04 (плоские изделия): скрипт ИСТОРИЧЕСКИЙ — работал
# со структурой реальные данные/изделия/<подсистема>/<изделие>/<часть>/_index.md
# до уплощения зон изделий (migrate_ploskie_izdeliya.py); пути в списках и
# обходы rglob("_index.md") — исторические, на плоской базе находят 0 карточек
# (идемпотентный пустой прогон), НЕ перезапускать для повторных эффектов.
"""Полная декомпозиция изделий SkyNet: восстановление согласованности.

Этапы (идемпотентно, детерминированно):
  1. Хирургия структуры: битые front matter (приклеенный «---», пустая строка),
     неверный тип (изделие → часть), перенос частей 3-го уровня в папки сборок.
  2. Масс-бюджеты: доля_массы каждой части; Σ = 1.0000 у каждого родителя.
     Изделия корзины C — из scripts/decomposition_budgets.py (BUDGETS_C);
     корзины A (массы бьются) — доли из масс; B (доли карточек бьются) — из долей;
     смешанные — якоря sourcing-масс + мягкие части закрывают остаток.
     Сборки — пропорциональное замыкание детей в массу сборки.
  3. B-BOM: материалы_частей (по self-строкам детей / доминанте сборки),
     наследуемые_материалы (агрегация F29), ремапы материалов и технологий.
     Комментарии-провенанс (# …) в начале блоков сохраняются.
  4. Тела карточек: «Состав», «Декомпозиция» (mermaid), «Используемые материалы»,
     строки массы/доли в таблицах «Технические характеристики».
  5. дата_обновления → сегодня для изменённых карточек.

Использование: python3 scripts/decompose_fix.py [КОРНЕЙ] [--dry]
"""
from __future__ import annotations

import argparse
import os
import pathlib
import re
import subprocess
import sys
from collections import OrderedDict

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from decomposition_budgets import BUDGETS_C, REMAP_MAT, REMAP_TEH, SOFT_SUFFIXES  # noqa: E402

import yaml  # noqa: E402

TODAY = "2026-11-29"
DRY = False
REPORT = []


def log(msg):
    REPORT.append(msg)
    print(msg)


# ══════════════════════ разбор карточек ══════════════════════

def split_fm(text):
    """→ (fm_lines, body_start_idx) | (None, 0)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], i + 1
    return None, 0


class Node:
    def __init__(self, path):
        self.path = path
        self.orig = path.read_text(encoding="utf-8")
        fm_lines, body_start = split_fm(self.orig)
        self.fm_lines = fm_lines
        self.body_lines = self.orig.split("\n")[body_start:]
        self.fm = yaml.safe_load("\n".join(fm_lines)) or {}
        self.children = [c for c in (self.fm.get("дочерние_части") or []) if isinstance(c, str)]

    @property
    def id(self):
        return self.fm.get("id")

    @property
    def typ(self):
        return self.fm.get("тип")

    def mass(self):
        m = (self.fm.get("основные") or {}).get("масса_kg")
        if isinstance(m, dict):
            m = m.get("nominal")
        return float(m) if isinstance(m, (int, float)) else None

    def share_of_parent(self):
        d = (self.fm.get("основные") or {}).get("доля_массы_родителя")
        return float(d) if isinstance(d, (int, float)) else None

    def rows(self, key):
        return [r for r in (self.fm.get(key) or []) if isinstance(r, dict)]

    def text(self):
        return "---\n" + "\n".join(self.fm_lines) + "\n---\n" + "\n".join(self.body_lines)

    def dirty(self):
        return self.text() != self.orig


# ── построчные правки front matter ──

def find_key_line(lines, key, indent=0):
    pat = re.compile(r"^" + " " * indent + re.escape(key) + r":")
    for i, ln in enumerate(lines):
        if pat.match(ln):
            return i
    return None


def set_scalar(lines, key, value, indent=0):
    """Скалярный ключ; dict-значение заменяется целиком. True при изменении."""
    i = find_key_line(lines, key, indent)
    if i is None:
        return False
    inline = re.match(r"^\s*" + re.escape(key) + r":\s*(\S.*)$", lines[i])
    if inline:
        new = " " * indent + f"{key}: {value}"
        if lines[i] == new:
            return False
        lines[i] = new
        return True
    # блочное значение: поглотить строки с большей вложенностью
    j = i + 1
    while j < len(lines) and (lines[j].startswith(" " * (indent + 2)) or lines[j].strip() == ""):
        if lines[j].strip() == "" and j + 1 < len(lines) and not lines[j + 1].startswith(" " * (indent + 2)):
            break
        j += 1
    lines[i:j] = [" " * indent + f"{key}: {value}"]
    return True


def replace_block(lines, key, new_rows, after_key=None):
    """Заменить строки блока top-level ключа (вставить при отсутствии),
    сохранив ведущие комментарии."""
    start = find_key_line(lines, key)
    if start is not None:
        end = len(lines)
        for i in range(start + 1, len(lines)):
            if re.match(r"^[^\s#-]", lines[i]):
                end = i
                break
        old = lines[start + 1:end]
        keep = []
        for ln in old:
            if ln.lstrip().startswith("#") or ln.strip() == "":
                keep.append(ln)
            else:
                break
        block = [key + ":"] + keep + new_rows
        if lines[start:end] == block:
            return False
        lines[start:end] = block
        return True
    # ключа нет — вставить после after_key (или в конец)
    block = [key + ":"] + new_rows
    if after_key:
        a = find_key_line(lines, after_key)
        if a is not None:
            end = len(lines)
            for i in range(a + 1, len(lines)):
                if re.match(r"^[^\s#-]", lines[i]):
                    end = i
                    break
            lines[end:end] = [""] + block
            return True
    lines.extend([""] + block)
    return True


def fmt_share(d):
    s = f"{d:.4f}".rstrip("0")
    return s + "0" if s.endswith(".") else s


def fmt_mass(v):
    if v >= 0.01 and abs(v - round(v)) < 5e-4:
        return str(int(round(v)))
    return f"{v:.4g}"


# ══════════════════════ этап 1: хирургия структуры ══════════════════════

BROKEN_FM = [
    "реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_case/_index.md",
    "реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_isotope/_index.md",
    "реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_substrate/_index.md",
]
RETYPE_TO_PART = BROKEN_FM + [
    "реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_soc/_index.md",
    "реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_case/_index.md",
    "реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_electrolyte/_index.md",
]

MOVE_DIRS = [
    ("приводная_система/bldc_enkoder", "часть_bldc_enkoder_core",
     ["часть_bldc_enkoder_core_stator", "часть_bldc_enkoder_core_rotor", "часть_bldc_enkoder_core_encoder"]),
    ("встроенное_оружие/minigun_m134", "часть_minigun_m134_core",
     ["часть_minigun_m134_core_barrels", "часть_minigun_m134_core_rotor", "часть_minigun_m134_core_motor"]),
    ("приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov",
     "часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core",
     ["часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core_silovye_provoda",
      "часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core_signalnye_provoda",
      "часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core_ekran",
      "часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core_zashchitnaya_obmotka"]),
]


def fix_structure(root: pathlib.Path):
    for rel in BROKEN_FM:
        p = root / rel
        t = p.read_text(encoding="utf-8")
        t2 = re.sub(r"^---\n\n+", "---\n", t)
        t2 = re.sub(r"(\d{4}-\d{2}-\d{2})---\n", r"\1\n---\n", t2)
        if t2 != t:
            p.write_text(t2, encoding="utf-8")
            log(f"  хирургия: {rel.split('/')[-2]}: восстановлен закрывающий «---»")
    js = root / RETYPE_TO_PART[3]
    t = js.read_text(encoding="utf-8")
    t2 = t.replace(
        "  архитектура: 'NVIDIA Orin: 6× Arm Cortex-A78AE + Ampere GPU (1024 CUDA, 32 Tensor)' — '| DSP/PVA/DLA-ускорители'",
        "  архитектура: 'NVIDIA Orin: 6× Arm Cortex-A78AE + Ampere GPU (1024 CUDA, 32 Tensor) | DSP/PVA/DLA-ускорители'",
    )
    if t2 != t:
        js.write_text(t2, encoding="utf-8")
        log("  хирургия: jetson soc: починена YAML-строка «архитектура»")
    for rel in RETYPE_TO_PART:
        p = root / rel
        lines = p.read_text(encoding="utf-8").split("\n")
        for i, ln in enumerate(lines):
            if ln == "тип: изделие":
                lines[i] = "тип: часть"
                p.write_text("\n".join(lines), encoding="utf-8")
                log(f"  хирургия: {rel.split('/')[-2]}: тип изделие → часть")
                break


def add_new_parts(root: pathlib.Path):
    """Создать недостающие части для изделий без декомпозиции (медный провод)."""
    from decompose_new_parts import NEW_PARTS
    from decomposition_budgets import BUDGETS_C
    for pid, texts in NEW_PARTS.items():
        prod = None
        for p in (root / "реальные данные" / "изделия").rglob("_index.md"):
            lines = p.read_text(encoding="utf-8").split("\n")
            if any(ln == f"id: {pid}" for ln in lines[:60]):
                prod = p
                break
        if prod is None:
            log(f"  ⚠ новые части: изделие {pid} не найдено")
            continue
        kids = []
        for text in texts:
            m = re.search(r"^id: (\S+)", text, re.M)
            kid = m.group(1)
            d = prod.parent / kid
            if not d.exists():
                (d).mkdir(parents=True, exist_ok=True)
                (d / "_index.md").write_text(text, encoding="utf-8")
                log(f"  новые части: {kid} (родитель {pid})")
            kids.append(kid)
        # дочерние_части в карточке изделия
        fm_lines, _ = split_fm(prod.read_text(encoding="utf-8"))
        replace_block(fm_lines, "дочерние_части", [f"  - {k}" for k in kids],
                      after_key="родитель")
        # технологии: самоссылки изделия → на новую часть (жила), + изоляция
        if pid == "izdelie_mednyi_provod":
            teh_rows = [
                "  - часть: часть_mednyi_provod_zhila",
                "    технология: volochenie",
                "    доля_использования: 1.0",
                "    материалы_для_процесса:",
                "      - материал: copper",
                "        роль: обрабатываемый",
                "  - часть: часть_mednyi_provod_zhila",
                "    технология: otzhig",
                "    доля_использования: 1.0",
                "    материалы_для_процесса:",
                "      - материал: copper",
                "        роль: обрабатываемый",
                "  - часть: часть_mednyi_provod_izolyatsiya",
                "    технология: izolirovannye_emalyu",
                "    доля_использования: 1.0",
                "    материалы_для_процесса:",
                "      - материал: poliimid",
                "        роль: обрабатываемый",
            ]
            replace_block(fm_lines, "технологии_частей", teh_rows)
        new_text = "---\n" + "\n".join(fm_lines) + "\n---\n" + "\n".join(
            prod.read_text(encoding="utf-8").split("\n")[split_fm(prod.read_text(encoding="utf-8"))[1]:])
        prod.write_text(new_text, encoding="utf-8")
        log(f"  новые части: {pid}: дочерние_части ← {len(kids)} записей")


def move_dirs(root: pathlib.Path):
    import shutil
    for sub, core, kids in MOVE_DIRS:
        base = root / "реальные данные" / "изделия" / sub
        for kid in kids:
            src, dst = base / kid, base / core / kid
            if src.is_dir() and not dst.exists():
                if DRY:
                    log(f"  [dry] git mv {kid} → {core}/")
                    continue
                try:
                    subprocess.run(["git", "mv", str(src), str(dst)], cwd=root, check=True)
                except subprocess.CalledProcessError:
                    shutil.move(str(src), str(dst))     # вне git-окружения
                log(f"  перенос: {kid} → {core}/")


# ══════════════════════ этап 2: масс-бюджеты ══════════════════════

def int_close(shares: dict, soft_ids: list) -> OrderedDict:
    q = OrderedDict((cid, int(round(v * 10000))) for cid, v in shares.items())
    resid = 10000 - sum(q.values())
    if resid != 0:
        target = next((c for c in soft_ids if c in q and q[c] > 0), None)
        if target is None:
            target = max(q, key=q.get)
        q[target] += resid
    return q


def build_budgets(nodes: dict):
    budgets = {}
    problems = []
    for pid, n in nodes.items():
        if n.typ != "изделие" or not n.children:
            continue
        if n.fm.get("подсистема") == "компоненты":
            continue
        M = n.mass()
        if M is None:
            problems.append(f"{pid}: нет масса_kg")
            continue
        kids = n.children
        if pid in BUDGETS_C:
            b = BUDGETS_C[pid]
            missing = [c for c in kids if c not in b]
            extra = [c for c in b if c not in kids]
            if missing or extra:
                problems.append(f"{pid}: бюджет не покрывает детей (нет {missing}, лишние {extra})")
                continue
            q = OrderedDict((c, int(round(b[c] * 10000))) for c in kids)
            if sum(q.values()) != 10000:
                problems.append(f"{pid}: Σ бюджета = {sum(q.values())/10000}")
                continue
            budgets[pid] = q
            continue
        ms = [nodes[c].mass() if c in nodes else None for c in kids]
        ds = [nodes[c].share_of_parent() if c in nodes else None for c in kids]
        soft = [c for c in kids if c.endswith(SOFT_SUFFIXES)]
        if all(m is not None for m in ms):
            sm = sum(ms)
            if abs(sm - M) / M <= 0.12:
                shares = {c: m / M for c, m in zip(kids, ms)}
            elif all(d is not None for d in ds) and 0.88 <= sum(ds) <= 1.05:
                shares = {c: d for c, d in zip(kids, ds)}
            else:
                fixed_sum = sum(m for c, m in zip(kids, ms) if c not in soft)
                soft_sum = sum(m for c, m in zip(kids, ms) if c in soft)
                shares = {}
                for c, m in zip(kids, ms):
                    if c in soft and soft_sum > 0:
                        shares[c] = m / soft_sum * max(M - fixed_sum, 0)
                    elif c in soft:
                        shares[c] = max(M - fixed_sum, 0) / max(len(soft), 1)
                    else:
                        shares[c] = m
                s = sum(shares.values())
                shares = {c: v / s for c, v in shares.items()}
        elif all(d is not None for d in ds) and 0.5 <= sum(ds) <= 1.5:
            shares = {c: d for c, d in zip(kids, ds)}
            s = sum(shares.values())
            shares = {c: v / s for c, v in shares.items()}
        else:
            problems.append(f"{pid}: нет ни масс, ни долей — бюджет не построен")
            continue
        budgets[pid] = int_close(shares, soft)
    for pid, n in nodes.items():
        if n.typ != "сборка" or not n.children:
            continue
        M = n.mass()
        kids = n.children
        if M is None:
            problems.append(f"{pid}: у сборки нет масса_kg")
            continue
        ms = [nodes[c].mass() if c in nodes else None for c in kids]
        ds = [nodes[c].share_of_parent() if c in nodes else None for c in kids]
        if all(m is not None for m in ms) and sum(ms) > 0:
            shares = {c: m for c, m in zip(kids, ms)}
        elif all(d is not None for d in ds) and sum(ds) > 0:
            shares = {c: d for c, d in zip(kids, ds)}
        else:
            shares = {c: 1.0 for c in kids}
        s = sum(shares.values())
        shares = {c: v / s for c, v in shares.items()}
        budgets[pid] = int_close(shares, [])
    for p in problems:
        log("  ⚠ бюджет: " + p)
    return budgets


# ══════════════════════ этап 3: B-BOM ══════════════════════

def self_row(node):
    rows = node.rows("материалы_частей")
    own = [r for r in rows if r.get("часть") == node.id]
    if own:
        return own
    if node.typ == "сборка" and rows:
        return [max(rows, key=lambda r: float(r.get("доля_массы") or 0))]
    return []


def bom_blocks(node, budgets, nodes):
    budget = budgets.get(node.id)
    rows_out = []
    for child in node.children:
        cn = nodes.get(child)
        if cn is None or budget is None:
            old = [r for r in node.rows("материалы_частей") if r.get("часть") == child]
            for r in old:
                rows_out.append((child, REMAP_MAT.get(r.get("материал"), r.get("материал")),
                                 r.get("форма"), r.get("доля_массы")))
            continue
        share = budget[child] / 10000
        sr = self_row(cn)
        if not sr:
            log(f"  ⚠ {node.id}: у {child} нет self-строки материала")
        for r in sr:
            rows_out.append((child, REMAP_MAT.get(r.get("материал"), r.get("материал")),
                             r.get("форма"), share))
    lines = []
    for part, mat, forma, share in rows_out:
        lines.append(f"  - часть: {part}")
        lines.append(f"    материал: {mat}")
        if forma not in (None, "", "null"):
            lines.append(f"    форма: {forma}")
        lines.append(f"    доля_массы: {fmt_share(share)}")
    if not lines:
        lines = ["  []"]
    agg = OrderedDict()
    for part, mat, forma, share in rows_out:
        key = (mat, forma)
        if key not in agg:
            agg[key] = {"sum": 0.0, "parts": []}
        agg[key]["sum"] += float(share)
        agg[key]["parts"].append(part)
    nl = []
    for (mat, forma), v in agg.items():
        nl.append(f"  - материал: {mat}")
        if forma not in (None, "", "null"):
            nl.append(f"    форма: {forma}")
        nl.append(f"    суммарная_доля_массы: {fmt_share(v['sum'])}")
        nl.append("    источники_частей:")
        for p in v["parts"]:
            nl.append(f"      - {p}")
    if not nl:
        nl = ["  []"]
    return lines, nl


def remap_teh_rows(node):
    changed = False
    for i, ln in enumerate(node.fm_lines):
        m = re.match(r"^(\s*)технология: (\S+)$", ln)
        if m and m.group(2) in REMAP_TEH:
            node.fm_lines[i] = f"{m.group(1)}технология: {REMAP_TEH[m.group(2)]}"
            changed = True
        m = re.match(r"^(\s*- материал: )(\S+)$", ln)
        if m and m.group(2) in REMAP_MAT:
            node.fm_lines[i] = f"{m.group(1)}{REMAP_MAT[m.group(2)]}"
            changed = True
        m = re.match(r"^(\s*материал: )(\S+)$", ln)
        if m and m.group(2) in REMAP_MAT and i > 0 and \
                re.match(r"^\s*- часть:", node.fm_lines[i - 1]):
            node.fm_lines[i] = f"{m.group(1)}{REMAP_MAT[m.group(2)]}"
            changed = True
    return changed


# ══════════════════════ этап 4: тела ══════════════════════

def sections(body):
    """Разбить тело на [(заголовок, [строки])]; прелюдия — заголовок ''."""
    out = []
    cur, cur_lines = "", []
    for ln in body.split("\n"):
        if re.match(r"^## ", ln):
            out.append((cur, cur_lines))
            cur, cur_lines = ln.strip(), []
        else:
            cur_lines.append(ln)
    out.append((cur, cur_lines))
    return out


def render(sects):
    parts = []
    for i, (h, ls) in enumerate(sects):
        if h == "":
            parts.append("\n".join(ls))
        else:
            parts.append(h + "\n" + "\n".join(ls))
    return "\n".join(parts)


def set_section(body, title, content_lines, after=None):
    """Заменить/вставить секцию с отделяющими пустыми строками."""
    if content_lines and content_lines[-1] != "":
        content_lines = content_lines + [""]
    sects = sections(body)
    head = [f"## {title}", ""]
    for i, (h, _) in enumerate(sects):
        if h == f"## {title}":
            sects[i] = (h, head[1:] + content_lines)
            return render(sects)
    anchor_ids = [f"## {after}"] if after else []
    for ai, (h, _) in enumerate(sects):
        if h in anchor_ids:
            sects.insert(ai + 1, (f"## {title}", head[1:] + content_lines))
            return render(sects)
    sects.append((f"## {title}", head[1:] + content_lines))
    return render(sects)


def rel_mat_link(node, root):
    mat = (root / "реальные данные" / "материалы").resolve()
    return pathlib.Path(os.path.relpath(mat, node.path.parent.resolve())).as_posix()


def gen_sostav(node, nodes):
    kids = node.children
    if not kids:
        return None
    typ = "Сборка" if node.typ == "сборка" else "Изделие верхнего уровня"
    lvl = node.fm.get("уровень_номер")
    out = [f"{typ} (уровень {lvl}), состоит из {len(kids)} частей:", ""]
    for j, c in enumerate(kids):
        cn = nodes.get(c)
        sub = cn.fm.get("подтип") if cn else None
        if not sub:
            sub = "часть " + c.replace(f"часть_{node.id}_", "")
        tail = "." if j == len(kids) - 1 else ";"
        out.append(f"- `{c}` — {sub}{tail}")
    return out


def gen_mermaid(node):
    out = ["```mermaid", "graph TD", f'    {node.id}["{node.id}"]']
    for i, c in enumerate(node.children, 1):
        out.append(f'    n{i}["{c}"]')
        out.append(f"    {node.id} --> n{i}")
    out.append("```")
    return out


def gen_materials(node, nodes):
    seen, rows = set(), []
    if node.children:
        for child in node.children:
            cn = nodes.get(child)
            if cn is None:
                continue
            for r in self_row(cn):
                key = (REMAP_MAT.get(r.get("материал"), r.get("материал")), r.get("форма"))
                if key not in seen:
                    seen.add(key)
                    rows.append(key)
    else:
        for r in node.rows("материалы_частей"):
            if r.get("часть") != node.id:
                continue
            key = (REMAP_MAT.get(r.get("материал"), r.get("материал")), r.get("форма"))
            if key not in seen:
                seen.add(key)
                rows.append(key)
    link = rel_mat_link(node, ROOT)
    out = []
    for mat, forma in rows:
        f = f" (форма: {forma})" if forma not in (None, "", "null") else ""
        out.append(f"- `{mat}`{f} → [`{mat}`]({link}/{mat}.md)")
    return out or ["- — материалы в карточке не указаны —"]


def sync_body_table(node, new_m=None, new_d=None):
    m = new_m if new_m is not None else node.mass()
    d = new_d if new_d is not None else node.share_of_parent()
    body = "\n".join(node.body_lines)
    changed = False
    if m is not None:
        new = re.sub(r"^(\| масса \|)[^|]*(\| kg \|)", rf"\g<1> {fmt_mass(m)} \g<2>",
                     body, count=1, flags=re.M)
        if new != body:
            body, changed = new, True
    if d is not None:
        new = re.sub(r"^(\| доля массы родителя \|)[^|]*(\| — \|)",
                     rf"\g<1> {fmt_share(d)} \g<2>", body, count=1, flags=re.M)
        if new != body:
            body, changed = new, True
    if changed:
        node.body_lines = body.split("\n")
    return changed


# ══════════════════════ главный проход ══════════════════════

ROOT = None


def main():
    global ROOT, DRY
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()
    ROOT = pathlib.Path(args.root).resolve()
    DRY = args.dry

    log("═ Этап 1: хирургия структуры")
    fix_structure(ROOT)
    move_dirs(ROOT)
    add_new_parts(ROOT)

    nodes = {}
    for p in sorted((ROOT / "реальные данные" / "изделия").rglob("_index.md")):
        if p.parent.name.startswith("_"):
            continue
        try:
            n = Node(p)
        except yaml.YAMLError:
            log(f"  ⚠ YAML не разобран: {p}")
            continue
        if n.id is None or n.typ not in ("изделие", "часть", "сборка"):
            continue
        nodes[n.id] = n

    log(f"═ Загружено узлов: {len(nodes)} "
        f"(изделий {sum(1 for n in nodes.values() if n.typ == 'изделие')}, "
        f"сборок {sum(1 for n in nodes.values() if n.typ == 'сборка')}, "
        f"частей {sum(1 for n in nodes.values() if n.typ == 'часть')})")

    log("═ Этап 2: масс-бюджеты")
    budgets = build_budgets(nodes)
    log(f"  бюджетов: {len(budgets)} "
        f"(изделий {sum(1 for i in budgets if nodes[i].typ == 'изделие')}, "
        f"сборок {sum(1 for i in budgets if nodes[i].typ == 'сборка')})")

    log("═ Этапы 3–5: применение")
    touched = 0
    eff_mass = {}                                  # nid → новая масса (нисходяще)
    order = sorted(nodes.values(), key=lambda n: (n.fm.get("уровень_номер") or 1, n.id or ""))
    for node in order:
        nid = node.id
        if node.typ == "изделие" and node.fm.get("подсистема") == "компоненты":
            continue
        changed = False
        parent_id = node.fm.get("родитель")
        node_mass_changed = None
        node_share_changed = None
        if node.typ in ("часть", "сборка") and parent_id in budgets:
            share = budgets[parent_id].get(nid)
            if share is not None:
                M = eff_mass.get(parent_id, nodes[parent_id].mass())
                old_m = node.mass()
                if M is not None:
                    new_m = share / 10000 * M
                    eff_mass[nid] = new_m
                    if set_scalar(node.fm_lines, "масса_kg", fmt_mass(new_m), indent=2):
                        changed = True
                        node_mass_changed = new_m
                        # синхронизировать вырожденные пределы масштабирования
                        # (min/max, равные старой массе, — авто-производные)
                        if old_m is not None:
                            new_s, om = fmt_mass(new_m), float(old_m)
                            for i, ln in enumerate(node.fm_lines):
                                m2 = re.match(r"^(\s{4,})масса_kg: (\S+)$", ln)
                                if not m2:
                                    continue
                                try:
                                    v = float(m2.group(2))
                                except ValueError:
                                    continue
                                if abs(v - om) / max(om, 1e-12) < 0.01:
                                    node.fm_lines[i] = f"{m2.group(1)}масса_kg: {new_s}"
                                    changed = True
                if set_scalar(node.fm_lines, "доля_массы_родителя",
                              fmt_share(share / 10000), indent=2):
                    changed = True
                    node_share_changed = share / 10000
        elif node.mass() is not None:
            eff_mass[nid] = node.mass()
        if node.children and node.typ in ("изделие", "сборка"):
            b1, b2 = bom_blocks(node, budgets, nodes)
            changed |= replace_block(node.fm_lines, "материалы_частей", b1)
            changed |= replace_block(node.fm_lines, "наследуемые_материалы", b2,
                                     after_key="материалы_частей")
        elif not node.children and find_key_line(node.fm_lines, "наследуемые_материалы") \
                and node.typ == "часть":
            # лист с существующим блоком наследуемых — пересобрать по self-строкам
            own = [(r.get("материал"), r.get("форма"))
                   for r in node.rows("материалы_частей") if r.get("часть") == node.id]
            agg = OrderedDict()
            for mat, forma in own:
                agg.setdefault((mat, forma), {"sum": 0.0, "parts": []})["sum"] += \
                    float(next((r.get("доля_массы") for r in node.rows("материалы_частей")
                                if r.get("часть") == node.id and r.get("материал") == mat
                                and r.get("форма") == forma), 0) or 0)
                agg[(mat, forma)]["parts"].append(node.id)
            nl = []
            for (mat, forma), v in agg.items():
                nl.append(f"  - материал: {mat}")
                if forma not in (None, "", "null"):
                    nl.append(f"    форма: {forma}")
                nl.append(f"    суммарная_доля_массы: {fmt_share(v['sum'])}")
                nl.append("    источники_частей:")
                for p_ in v["parts"]:
                    nl.append(f"      - {p_}")
            changed |= replace_block(node.fm_lines, "наследуемые_материалы", nl or ["  []"],
                                     after_key="материалы_частей")
        changed |= remap_teh_rows(node)
        if node.children:
            body = "\n".join(node.body_lines)
            new = set_section(body, "Состав", gen_sostav(node, nodes))
            if new != body:
                node.body_lines, changed = new.split("\n"), True
            body = "\n".join(node.body_lines)
            new = set_section(body, "Декомпозиция", gen_mermaid(node))
            if new != body:
                node.body_lines, changed = new.split("\n"), True
        body = "\n".join(node.body_lines)
        new = set_section(body, "Используемые материалы", gen_materials(node, nodes),
                          after="Используемые технологии")
        if new != body:
            node.body_lines, changed = new.split("\n"), True
        changed |= sync_body_table(node, node_mass_changed, node_share_changed)
        if changed:
            set_scalar(node.fm_lines, "дата_обновления", TODAY)
        if changed and not DRY:
            node.path.write_text(node.text(), encoding="utf-8")
            touched += 1
        elif changed and DRY:
            log(f"  [dry] изменится: {nid}")
    log(f"  изменено карточек: {touched}")
    pathlib.Path("decompose_report.txt").write_text("\n".join(REPORT), encoding="utf-8")


if __name__ == "__main__":
    main()
