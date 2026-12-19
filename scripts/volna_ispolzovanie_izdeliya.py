#!/usr/bin/env python3
# Волна 2026-12-19 — директива владельца (запись 2 «проблемы/нерешенные
# проблемы.md»): поле «использование» у 219 изделий зоны «реальные
# данные/изделия» (тип: изделие, вкл. компоненты) и поле «опорные_прототипы»
# у 41 модели. Одноразовая волна (исторический скрипт — в таблицу
# «Исторические» scripts/README.md тем же коммитом).
#
# Значения «использование»:
#   опорный_прототип_реализации — семантический набор прототипов по типам
#     моделей (18 изделий, см. OPORNYE ниже);
#   используется_в_реализации — вычислено из используемые_изделия 925
#     реализаций (стем-резолв как в check_requirements.py);
#   не_используется_в_реализации — остальные.
# Модели: опорные_прототипы — по типу_модели (гуманоидные → atlas и т. д.);
#   для подводных/надводного — ближайший узел + комментарий «долг поиска».
from __future__ import annotations

import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

# стем изделия → список СТЕМОВ ФАЙЛОВ моделей, где оно — опорный прототип
OPORNYE: dict[str, list[str]] = {
    "boston_dynamics_atlas": [
        "t600", "t70", "t700", "t800", "t850", "t888", "t900", "t950",
        "t_rip", "t3000", "t5000", "t1000", "t1001", "t_x", "rev9",
        "cameron_phillips", "marcus_wright",
    ],
    "tyazheloe_gusenichnoe_shassi_ripsaw_m5": ["hk_tank", "t400", "t500"],
    "legkaya_gusenichnaya_platforma_talon": ["t20", "t200", "t300", "t7t"],
    "gusenichnaya_platforma_themis": ["t1", "t600_early"],
    "kolesnoe_shassi_ninja_h2r": ["moto_terminator"],
    "patrulnyi_kolesnyi_ugv_guardium": ["t202"],
    "kolesnaya_platforma_kmp_1500p": ["t100_wheeled", "t204"],
    "legkii_bpla_planer_raven": ["aerostat", "aerostat_bomber"],
    "legkaya_rama_kvadrokoptera_f450": ["hk_drone"],
    "kanalnoventilyatornaya_platforma_thawk": ["hk_aerial"],
    "podvodnyi_dvizhitel_t500": ["hk_submarine", "hydrobot", "mk_sub"],
    "vodometnyi_dvizhitel_castoldi_td490hct": ["mk_naval"],
    "ibm_northpole": ["skynet_core", "skynet_defense_grid"],
    "brainchip_akida_2": ["skynet_core"],
    "nvidia_jetson_orin_nano": ["skynet_core"],
    "aesa_radar": ["skynet_defense_grid", "turret"],
    "eo_ir_kamera": ["skynet_defense_grid", "turret"],
    "minigun_m134": ["turret"],
}

# id моделей по файлу (узнаём реальные id карточек моделей)
def ref_to_stem(ref: str) -> str:
    s = str(ref).strip().lower().replace(" ", "_").rstrip("._-")
    return s[len("material_"):] if s.startswith("material_") else s


def main() -> int:
    # ── 1. используемые изделия реализаций (стемы) ──
    used: set[str] = set()
    for f in (ROOT / "результаты" / "модели").rglob("_index.md"):
        txt = f.read_text(encoding="utf-8")
        if not txt.startswith("---"):
            continue
        try:
            d = yaml.safe_load(txt.split("---")[1])
        except yaml.YAMLError:
            continue
        for x in d.get("используемые_изделия") or []:
            used.add(ref_to_stem(str(x)))

    # ── 2. id моделей и их прототипы (стем → [id моделей]) ──
    modeli: dict[str, dict] = {}   # стем файла модели → данные
    for f in (ROOT / "фантастические данные" / "модели").glob("*.md"):
        raw = f.read_text(encoding="utf-8")
        d = yaml.safe_load(raw.split("---")[1])
        modeli[f.stem] = {"fm": d, "path": f, "id": str(d.get("id")),
                          "тип_модели": str(d.get("тип_модели"))}
    # id карточек изделий (стем файла → id)
    izd_ids: dict[str, str] = {}
    for f in (ROOT / "реальные данные" / "изделия").glob("*.md"):
        txt = f.read_text(encoding="utf-8")
        d = yaml.safe_load(txt.split("---")[1])
        if d.get("тип") == "изделие":
            izd_ids[f.stem] = str(d.get("id"))

    # сверка OPORNYE со множествами
    opornye_stems = set(OPORNYE)
    missing_proto = opornye_stems - set(izd_ids)
    if missing_proto:
        print("ОШИБКА: изделия-прототипы не найдены:", missing_proto)
        return 1
    # каждая модель должна получить ≥1 прототип
    covered: set[str] = set()
    for stems in OPORNYE.values():
        covered.update(stems)
    all_models = set(modeli)   # стемы файлов
    uncovered = all_models - covered
    if uncovered:
        print("ОШИБКА: модели без прототипов:", uncovered)
        return 1
    # модели OPORNYE должны существовать
    fake = covered - all_models
    if fake:
        print("ОШИБКА: OPORNYE ссылается на несуществующие модели:", fake)
        return 1

    # ── 3. волна изделий: вставка поля «использование» ──
    cnt = {"опорный_прототип_реализации": 0, "используется_в_реализации": 0,
           "не_используется_в_реализации": 0, "пропущено (не тип изделие)": 0}
    for f in sorted((ROOT / "реальные данные" / "изделия").glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        parts = raw.split("---", 2)
        if len(parts) < 3:
            print("СБОЙ формата:", f)
            return 1
        fm_text = parts[1]
        d = yaml.safe_load(fm_text)
        if d.get("тип") != "изделие":
            cnt["пропущено (не тип изделие)"] += 1
            continue
        if d.get("использование") is not None:
            print("УЖЕ ЕСТЬ поле:", f)
            return 1
        stem = f.stem
        card_stems = {stem, ref_to_stem(str(d.get("id") or ""))} - {""}
        if stem in opornye_stems:
            val = "опорный_прототип_реализации"
        elif card_stems & used:
            val = "используется_в_реализации"
        else:
            val = "не_используется_в_реализации"
        cnt[val] += 1
        # вставка: после строки «подтип: ...» (или после «тип: изделие»)
        lines = fm_text.splitlines()
        ins_at = None
        for i, ln in enumerate(lines):
            if re.match(r"^подтип\s*:", ln):
                ins_at = i + 1
            elif re.match(r"^тип\s*:\s*изделие\s*$", ln) and ins_at is None:
                ins_at = i + 1
        if ins_at is None:
            print("НЕТ ЯКОРЯ подтип/тип:", f)
            return 1
        comment = ""
        if val == "опорный_прототип_реализации":
            mods = ", ".join(OPORNYE[stem][:3]) + ("…" if len(OPORNYE[stem]) > 3 else "")
            comment = f"  # волна 2026-12-19 (запись 2): опорный прототип моделей {mods}"
        lines.insert(ins_at, f"использование: {val}{comment}")
        new_fm = "\n".join(lines) + "\n"
        f.write_text("---" + new_fm + "---" + parts[2], encoding="utf-8")

    # ── 4. волна моделей: вставка поля «опорные_прототипы» ──
    m_cnt = 0
    for mstem, m in sorted(modeli.items()):
        mid = m["id"]
        f = m["path"]
        raw = f.read_text(encoding="utf-8")
        if "опорные_прототипы" in raw:
            print("УЖЕ ЕСТЬ опорные_прототипы:", f)
            return 1
        stems = [s for s, ms in OPORNYE.items() if mstem in ms]
        ids = [izd_ids[s] for s in stems]
        tip = m["тип_модели"]
        comment = ""
        if tip == "водный_подводный":
            comment = ("  # долг поиска: полная платформа AUV/ROV в базе нет — "
                       "прототип обозначен доступным подводным движителем")
        elif tip == "водный_надводный":
            comment = ("  # долг поиска: корпус надводного корабля в базе нет — "
                       "прототип обозначен доступным судовым водомётом")
        # вставка перед «физика_канон:»
        lines = raw.splitlines()
        ins_at = None
        for i, ln in enumerate(lines):
            if re.match(r"^физика_канон\s*:", ln):
                ins_at = i
                break
        if ins_at is None:
            print("НЕТ ЯКОРЯ физика_канон:", f)
            return 1
        lines.insert(ins_at, f"опорные_прототипы: [{', '.join(ids)}]{comment}")
        f.write_text("\n".join(lines) + "\n", encoding="utf-8")
        m_cnt += 1

    print("Волна изделий:", cnt)
    print("Волна моделей:", m_cnt, "карточек")
    return 0


if __name__ == "__main__":
    sys.exit(main())
