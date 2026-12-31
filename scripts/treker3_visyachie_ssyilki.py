#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Трекер 3 — висячие ссылки: материалы, технологии, группы, модели,
битые Markdown-ссылки, упомянутые стандарты (вынос из issue_trackers.py).

Запись 3.9 «проблемы/нерешенные проблемы.md» — разбиение гигантских
модулей, партия 2027-01-01 (шаг 14), issue №3375: build_3 вынесен из
issue_trackers.py БЕЗ смены поведения; тело дословно, кроме замен:
хелперы рендера issue_trackers (clip/shapka/sobrat/PRAVILA) вызываются
через модуль-геттер `it.` В МОМЕНТ ВЫЗОВА (прецеденты treker1_materialy
шаг 3, treker2_dekompoziciya шаг 13). Прямых чтений мутабельного режима
(REZHIM_FAYLA/SSYLKA_SPISKA) у build_3 нет — вынос механический.

Потребители — ре-экспорт имён в issue_trackers.py (реестр TRACKERY,
внутренние вызовы) — прецеденты: treker7_sootvetstvie (2026-12-31, шаг 2),
treker1_materialy (2026-12-31, шаг 3), treker10_realizacii (2027-01-01,
шаг 12), treker2_dekompoziciya (2027-01-01, шаг 13). Сбор — baza.Baza
(ссылки и стемы), fond_bazy.py (fb: упомянутые стандарты — запись 9,
ре-экспорт из diapazony_standarty.py), sync_materials.py (стемы
технологий). Без CLI.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

import issue_trackers as it  # noqa: E402 — хелперы рендера (геттер, момент вызова)
import fond_bazy as fb  # noqa: E402 — упомянутые стандарты (запись 9, кэш F26)
import sync_materials as sm  # noqa: E402 — стемы технологий (ref_to_stem)
from baza import Baza

def build_3(b: Baza) -> str:
    zagolovok = ("Трекер 3 — висячие ссылки: материалы, технологии, группы, "
                 "модели и битые Markdown-ссылки")
    parts = [it.shapka(3, "ssylki", zagolovok, it.PRAVILA)]

    # ── материалы ──
    refs = b.collect_material_refs()
    known_mat = b.material_stems()
    visyachie = {st: src for st, src in refs.items() if st not in known_mat}
    rows = [f"- `{stem}` — {len(src)} ссылок (например, `{sorted(src)[0]}`)"
            for stem, src in sorted(visyachie.items(), key=lambda kv: -len(kv[1]))]
    parts.append("## 1. Ссылки на несуществующие материалы\n")
    parts.append("Ссылки вида `material_<имя>` из BOM и технологий, для которых "
                 "нет карточки даже в виде пустого шаблона (ближайший прогон конвейера "
                 "карточек `card-pipeline.yml`, джоба `lists`, создаст шаблоны "
                 "автоматически — см. Трекер 1). "
                 "Ссылки из `используемые_материалы` реализаций (изменение "
                 "2026-12-09 — зона добавлена в сбор обратных ссылок) "
                 "автоматически не создаются: курировать — карточка по разделу "
                 "3.1, алиас (ALIASES) или правка поля/используемые_изделия "
                 "(Т03 — критический).\n")
    parts.append("\n".join(it.clip(rows, 15, "материалов")) if rows
                 else "Все ссылки на материалы резолвятся.")
    parts.append("")

    # ── технологии ──
    teh_known = b.tech_stems()
    teh_refs = Counter()
    teh_primer = defaultdict(list)
    for zone in ("реальные данные/изделия", "работа и и/изделия"):
        for c in b.zone(zone):
            for tp in c["fm"].get("технологии_частей") or []:
                t = str(tp.get("технология") or "")
                if not t:
                    continue
                st_ = sm.ref_to_stem(t).removeprefix("tekhnologia_")
                if st_ not in teh_known:
                    teh_refs[t] += 1
                    if len(teh_primer[t]) < 2:
                        teh_primer[t].append(c["rel"])
    rows2 = [f"- `{t}` — {n} ссылок (например, `{teh_primer[t][0]}`)"
             for t, n in teh_refs.most_common()]
    parts.append("## 2. Ссылки на несуществующие технологии\n")
    parts.append("`технологии_частей[].технология` из карточек изделий, для "
                 "которых нет карточки в `реальные данные/технологии/` "
                 "(создать карточку по `шаблоны/шаблон_технологии.md`).\n")
    parts.append("\n".join(it.clip(rows2, 20, "ссылок")) if rows2
                 else "Все ссылки на технологии резолвятся.")
    parts.append("")

    # ── группы ──
    grp_known = b.group_stems()
    grp_refs = Counter()
    grp_primer = defaultdict(list)
    for zone in ("реальные данные/изделия", "реальные данные/материалы",
                 "реальные данные/технологии", "работа и и/изделия"):
        for c in b.zone(zone):
            g = str(c["fm"].get("исследовательская_группа") or "")
            if g in ("", "None", "null", "требует_верификации"):
                continue
            if g not in grp_known:
                grp_refs[g] += 1
                if len(grp_primer[g]) < 2:
                    grp_primer[g].append(c["rel"])
    rows3 = [f"- `{g}` — {n} карточек (например, `{grp_primer[g][0]}`)"
             for g, n in grp_refs.most_common()]
    parts.append("## 3. Ссылки на несуществующие исследовательские группы\n")
    parts.append("Поле `исследовательская_группа` ссылается на группу без "
                 "карточки в `реальные данные/исследовательские_группы/` "
                 "(создать карточку или заменить на `null`).\n")
    parts.append("\n".join(it.clip(rows3, 20, "значений")) if rows3
                 else "Все ссылки на группы резолвятся.")
    parts.append("")

    # ── модели в произведениях ──
    modeli = b.model_ids()
    mod_bad = Counter()
    for c in b.zone("фантастические данные/произведения"):
        for m in c["fm"].get("модели_в_произведении") or []:
            if str(m) not in modeli:
                mod_bad[str(m)] += 1
    rows4 = [f"- `{m}` — {n} упоминаний" for m, n in mod_bad.most_common()]
    parts.append("## 4. Модели без карточки в «модели_в_произведении»\n")
    parts.append("\n".join(it.clip(rows4, 15, "моделей")) if rows4
                 else "Все модели произведений имеют карточки.")
    parts.append("")

    # ── битые Markdown-ссылки ──
    RE_MD = re.compile(r"\]\(([^)#\s]+?\.md)\)")
    md_tot = md_bad = 0
    vne_realizacii = Counter()
    for c in b.cards:
        txt = c["path"].read_text(encoding="utf-8", errors="replace")
        for m in RE_MD.finditer(txt):
            if m.group(1).lower().startswith(("http://", "https://", "/")):
                continue                   # абсолютные URL и пути от корня сайта
            md_tot += 1
            tgt = (c["path"].parent / m.group(1)).resolve()
            try:
                tgt.relative_to(b.root)
            except ValueError:
                continue                       # ссылки за пределы базы
            if not tgt.exists():
                md_bad += 1
                if not b.in_rezultaty(c):
                    vne_realizacii[f"{m.group(1)} ← {c['rel']}"] += 1
    parts.append("## 5. Битые Markdown-ссылки на файлы .md\n")
    parts.append(f"Проверено ссылок: **{md_tot}**, битых: **{md_bad}**.\n\n"
                 "Основная причина — копии в `результаты/модели/<модель>/…`: "
                 "карточки перенесены глубже по дереву, а относительные пути "
                 "вида `../../../материалы/…` остались от исходного "
                 "расположения и ведут мимо цели. Чинится перегенерацией "
                 "реализаций с пересчётом глубины путей.\n")
    rows5 = [f"- `{k}`" for k in vne_realizacii]
    n_vne = len(vne_realizacii)
    parts.append(f"**Вне зоны реализаций (настоящие ошибки): {n_vne}.**\n" +
                 ("\n".join(it.clip(rows5, 20, "ссылок"))
                  if rows5 else "Вне реализаций битых ссылок нет."))

    # ── обозначения стандартов в карточках без карточки-справочника
    #    (запись 9 «проблемы/нерешенные проблемы.md», закрыта 2026-12-17):
    #    очередь кандидатов жила только в комментариях issue №3375 и
    #    терялась при вытеснении комментариев; теперь — повторяющийся
    #    аудит (как аудит дублей-заглушек записи 5): сбор —
    #    scripts/fond_bazy.py _upomyanutye_standarty (тот же сбор — у
    #    master_cycle.py, стадия Б1); здесь — только рендеринг. Сверка —
    #    по стему и «семейству» обозначения (год/издание отброшены,
    #    части сохранены); кандидаты — упомянуты вне зоны стандартов
    #    (заглушки по п. 5.1 правил коммитов, заполнение — конвейер
    #    3.6); эквиваленты — упомянуты в телах карточек стандартов
    #    (ISO 15156≈NACE MR0175 — сверять, не дубли) ──
    up_st = fb.sobrat_dannye(b)["детально"]["упомянутые_стандарты"]
    kand = up_st["kandidaty"]
    ekv = up_st["ekvivalenty"]
    parts.append("")
    parts.append("## 6. Обозначения стандартов в карточках без карточки (кандидаты Б1 + эквиваленты)\n")
    parts.append(
        "Обозначения (ГОСТ/ISO/IEC/ASTM/DIN/EN/SAE/AMS/MIL/MS/IEEE/IS/GB), "
        "упомянутые в тексте карточек (поля + тела), для которых нет "
        "карточки в `реальные данные/стандарты/` — сверка по семейству "
        "обозначения (год/издание не считаются различием: «ГОСТ 5520-79» ≈ "
        "«ГОСТ 5520»; части считаются: «ISO 9141-2» ≠ «ISO 9141»). "
        "Кандидаты — создать заглушку по п. 5.1 правил коммитов (минимум "
        "обозначение + «долг поиска» в теле), полное заполнение — конвейер "
        "раздела 3.6; эквиваленты в телах карточек стандартов — сверить "
        "при заполнении, не дубли (префикс DIN EN ≡ EN). Очередь "
        "пересоздаётся с каждым прогоном трекера — больше не живёт в "
        "комментариях issue (запись 9 «нерешенные проблемы.md» закрыта "
        "2026-12-17).\n")
    parts.append(f"**Кандидатов: {len(kand)}. Эквивалентов: {len(ekv)}.**\n")
    rows6 = []
    for s, v in sorted(kand.items(), key=lambda kv: -sum(kv[1].values())):
        ist = sorted(v, key=lambda k: -v[k])
        rows6.append(f"- `{s}` — {sum(v.values())} упоминаний в {len(v)} карточках: "
                     + ", ".join(f"`{k}`" for k in ist[:4])
                     + ("…" if len(ist) > 4 else ""))
    parts.append("\n".join(rows6) if rows6
                 else "Упоминаний без карточек нет — все обозначения "
                      "резолвятся в карточки стандартов.")
    if ekv:
        parts.append("")
        rows6e = []
        for s, v in sorted(ekv.items(), key=lambda kv: -sum(kv[1].values())):
            rows6e.append(f"- `{s}` — {sum(v.values())} упоминаний в телах "
                          f"{len(v)} карточек стандартов: "
                          + ", ".join(f"`{k}`" for k in sorted(v)[:4]))
        parts.append("Эквиваленты в телах карточек стандартов (сверять, "
                     "не дубли):\n")
        parts.append("\n".join(rows6e))

    return it.sobrat(parts)
