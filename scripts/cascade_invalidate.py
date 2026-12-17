# 2026-12-17 (волна С0 — замыкание после партии 4 «вещества без CAS», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5 — извлечение CAS единым хелпером _cas_fm и очередь веществ без CAS — fond_bazy.py) — анализ: конвейеры и CLI этого скрипта от очереди веществ без CAS не зависят — правки не требуются.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — равные даты после fix CI, issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (конвенция ссылок «§»→«раздел N.N» — стиль, содержание не затронуто) — анализ: конвейеры и CLI этого скрипта от стиля ссылок не зависят — правки не требуются.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-15 (волна С0 — равные даты звеньев, issue №3375): пересмотрен против алгоритмы/00_единый_алгоритм.md после расширения enum классов материалов (+ «липид», партия Б2) — анализ: конвейер и структуры этого скрипта от enum класса материалов не зависят — правки не требуются
# 2026-12-15 (волна С0 — соизменение после фикса очереди С6 в
#   master_cycle.py, issue №3375): пересмотрен против
#   алгоритмы/00_единый_алгоритм.md (уточнение очереди С6 «процент < 100»
#   + порядок EDINYI_TSIKL в шапке) — анализ: граф зависимостей карточек — очереди стадий не задействованы — соизменений логики
#   не требуется
# 2026-12-14 (волна С0 — дрейф схемы, R11/R12, issue №3375): пересмотрен вместе с 10 карточными шаблонами (добавлено опц. поле «проверка_на_галлюцинации» — отдельный цикл проверки на галлюцинации, не цикл свежести; дрейф Трекера 7 §3 закрыт) — анализ: граф зависимостей строится по id/ссылкам/BOM — поле не участвует; свежесть каскада — по метаданные.обновлено (волна их не трогает)
# 2026-12-09 (аудит соответствия — запрос пользователя: «проверь полное
#   соответствие алгоритма, скриптов, воркфлоу и трекера, возможно ещё
#   где-то есть не попадающие в единый цикл очереди; если да — исправь»):
#   baza.collect_material_refs дополнен используемые_материалы
#   реализаций (33 висячих стема не попадали в очереди Трекеров 1/3 и
#   приоритет Б2) — ребро 2 этого графа пропускает источники из зоны
#   реализаций: их уже покрывает ребро 6 «используемые_*», без пропуска
#   были бы дубли рёбер и двойной счёт устаревших пар; граф и аудиты
#   (осиротевшие/устаревшие) по составу рёбер НЕ меняются.
# 2026-12-08 (Job ID 565515 «Оптимизация автоматизации» — звено 2
#   «алгоритмы ↔ скрипты», пересмотр против правки §2.10 единого алгоритма):
#   из блока инструкций валидации §2.10 удалена строка несуществующего
#   scripts/pre-commit-hook.py (скрипта нет с 78cd9c161); граф зависимостей, каскад и аудиты от §2.10 не зависят —
#   правки не требуются.

# 2026-12-08 (создан — задача пользователя: «так как алгоритм серьезно
#   изменился необходимо создать новые скрипты, воркфлоу и трекер»;
#   улучшение из анализа другого ИИ — анализ/2026-12-08_анализ_
#   аудита_другого_ии.md, П3 «отсутствие каскадной инвалидации»
#   (подтверждено): при изменении/аннулировании карточки-основания
#   зависимые карточки не помечались как «требующие перепроверки»).
"""cascade_invalidate.py — каскадная инвалидация зависимых карточек.

Каскадная перепроверка по обратным ссылкам (запрос 2026-12-08): при
изменении карточки-основания (материал, технология, стандарт, модель,
изделие-часть) зависимые карточки нужно перепроверить — раньше граф
связей строился трекерами только для поиска ВИСЯЧИХ ссылок, направление
«основание изменилось → кто зависимый» не собирался ни одним скриптом
(анализ другого ИИ, П3).

Контракт слоя 3 (сборщик; как fond_bazy.py — БЕЗ собственного реестра:
домен покрыт единым трекером — ediny_treker.py; --check покрывается
ediny_treker.py --check):

  sobrat_dannye(b) -> dict:
    rebra      — {rel_основания: [(rel_зависимого, тип_ребра)]} — обратные
                 зависимости: кто ссылается на карточку (все типы рёбер);
                 основание — резолвинг цели по стему файла или id (как у
                 трекеров: первый в сортировке, копии в результаты/модели
                 не приоритетны);
    vhozhdeniya — {rel: число входящих рёбер} — для аудита осиротевших
                 карточек (ediny_treker.py);
    ustarshie  — [(rel_зависимого, rel_основания, тип_ребра)] — пары, где
                 основание новее зависимого по метаданные.обновлено
                 (сравниваются только пары с датами у обоих);
    svodka     — счётчики: рёбра по типам, карточки с датами, устаревших
                 пар, топ оснований перепроверки.

  Типы рёбер (что с чем связывает):
    id/stem       — поля front matter: дочерние_части, родитель,
                    технологии_частей, исследовательская_группа,
                    модели_в_произведении, материалы BOM (baza.id_refs);
    материал      — ссылки на материалы в front matter и телах карточек
                    (baza.collect_material_refs — стемы + алиасы);
    md-ссылка     — Markdown-ссылки тел карточек (baza.md_links);
    базовая_модель — поле базовая_модель карточек реализаций
                    (результаты/модели/**/_index.md → модель);
    стандарт      — поле стандарты карточек материалов/технологий/изделий
                    (резолвинг по стему файла — как fond_bazy);
    используемое  — поля используемые_изделия/материалы/технологии
                    карточек реализаций (BOM реализаций);
    альтернатива  — поле альтернативы карточек материалов (аналоги).

Свежесть — машиночитаемое поле метаданные.обновлено (ISO ГГГГ-ММ-ДД;
его нет у плоских v9-частей — такие пары не сравниваются, шума нет).
Дата «проверено» не используется: перепроверка — про зависимость от
изменения основания, а не про протухание сверки.

Использование:
  python3 scripts/cascade_invalidate.py --report            # полный отчёт
  python3 scripts/cascade_invalidate.py --card <rel> [...]   # зависимые карточки
"""
from __future__ import annotations

import argparse
import pathlib
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

# 2026-12-10 (П6 — мемоизация сборщиков; аудит скриптов,
# анализ/2026-12-10_анализ_слияния_воркфлоу.md): сбор
# кэшируется декоратором baza.kesh_sobralki — один прогон
# ediny_treker.py звал этот сборщик 3 раза (напрямую + 2 раза
# внутри mcyc.sobrat_dannye: ediny_treker и build_12).
from baza import Baza, kesh_sobralki  # noqa: E402 — единый скан базы
from konstanty import ZONY_IZDELIYA  # noqa: E402 — зоны изделий

# сколько показывать в отчётах (полные списки — единый трекер и CLI)
TOP = 100

# тип ребра «базовая_модель»: карточки реализаций ссылаются на модели
ZONA_REALIZACII = "результаты/модели"
# поле стандарты есть у карточек материалов/технологий/изделий (fond_bazy)
ZONY_STANDARTOV = ("реальные данные/материалы", "реальные данные/технологии",
                   "реальные данные/изделия")


def _karta_celi(b: Baza) -> dict[str, dict]:
    """Резолвинг цели ребра: ключ (стем файла / id / стем без префикса)
    → карточка-основание. Первый по сортировке rel (копии в результаты/
    модели — позже алфавита зон, оригиналы зон данных — раньше)."""
    karta: dict[str, dict] = {}
    for c in sorted(b.cards, key=lambda x: x["rel"]):
        if c["zone"] == ZONA_REALIZACII:
            continue                    # копии реализаций — не основания
        for k in (c["path"].stem, c["id"]):
            if k and k not in karta:
                karta[k] = c
    return karta


def _data_kartochki(c: dict) -> str | None:
    """метаданные.обновлено (ISO) → строка; None — поля нет."""
    md = (c["fm"] or {}).get("метаданные")
    if not isinstance(md, dict):
        return None
    d = md.get("обновлено")
    return str(d).strip() if isinstance(d, str) and d.strip() else None


@kesh_sobralki
def sobrat_dannye(b: Baza) -> dict:
    """Каскадные зависимости + устаревшие зависимые (см. докстринг модуля)."""
    karta = _karta_celi(b)

    # rel_основания → {(rel_зависимого, тип_ребра)}
    rebra: dict[str, set[tuple[str, str]]] = defaultdict(set)

    # 1) id/stem-ссылки front matter (baza.id_refs: ключ → {rel: поля})
    for klyuch, istochniki in b.id_refs.items():
        cel = karta.get(klyuch)
        if cel is None:
            continue                    # висячая — Трекер 3, не каскад
        for rel_src in istochniki:
            if rel_src != cel["rel"]:
                rebra[cel["rel"]].add((rel_src, "id/stem"))

    # 2) ссылки на материалы (front matter + тела: стемы, алиасы).
    #    2026-12-09 (аудит соответствия): источники из зоны реализаций
    #    (результаты/модели) пропускаются — их покрывает ребро 6
    #    «используемые_*» (baza.collect_material_refs теперь их
    #    возвращает — без пропуска были бы дубли рёбер «материал» +
    #    «используемый материал» и двойной счёт устаревших пар)
    for stem, istochniki in b.collect_material_refs().items():
        cel = karta.get(stem)
        if cel is None:
            continue
        for rel_src in istochniki:
            if rel_src != cel["rel"] \
                    and b.by_rel[rel_src]["zone"] != ZONA_REALIZACII:
                rebra[cel["rel"]].add((rel_src, "материал"))

    # 3) md-ссылки тел карточек (baza.md_links: rel цели → источники)
    for cel_rel, istochniki in b.md_links.items():
        if cel_rel in b.by_rel and not b.by_rel[cel_rel]["zone"] == ZONA_REALIZACII:
            for rel_src in istochniki:
                if rel_src != cel_rel:
                    rebra[cel_rel].add((rel_src, "md-ссылка"))

    # 4) базовая_модель карточек реализаций → модель
    for c in b.zone(ZONA_REALIZACII):
        bm = str((c["fm"] or {}).get("базовая_модель") or "").strip()
        cel = karta.get(bm) if bm else None
        if cel is not None:
            rebra[cel["rel"]].add((c["rel"], "базовая_модель"))

    # 5) стандарты (front matter материалов/технологий/изделий → карточка
    #    стандарта; резолвинг по стему файла — как fond_bazy)
    stemy_standardov = {c["path"].stem: c for c in b.zone("реальные данные/стандарты")}
    for zona in ZONY_STANDARTOV:
        for c in b.zone(zona):
            for s in (c["fm"] or {}).get("стандарты") or []:
                s = str(s).strip()
                cel = stemy_standardov.get(s) if s else None
                if cel is not None:
                    rebra[cel["rel"]].add((c["rel"], "стандарт"))

    # 6) используемые_* карточек реализаций → изделия/материалы/технологии:
    #    collect_refs собирает ссылки только зон изделий и произведений,
    #    BOM-ссылки реализаций (используемые_изделия, используемые_
    #    материалы, используемые_технологии) графу зависимостей были
    #    неизвестны — без них изделия/материалы/технологии ложно
    #    считались осиротевшими; резолвинг — по стему или id
    POLE_ISPOLZUEMYE = (("используемые_изделия", "используемое"),
                        ("используемые_материалы", "используемый материал"),
                        ("используемые_технологии", "используемая технология"))
    for c in b.zone(ZONA_REALIZACII):
        for pole, tip in POLE_ISPOLZUEMYE:
            for v in (c["fm"] or {}).get(pole) or []:
                v = str(v).strip()
                cel = karta.get(v) if v else None
                if cel is not None:
                    rebra[cel["rel"]].add((c["rel"], tip))

    # 7) альтернативы материалов (материал → материал): поле альтернативы
    #    карточек материалов — машиночитаемые аналоги (стем/id в бэктиках)
    for zona in ("реальные данные/материалы", "фантастические данные/материалы",
                 "работа и и/материалы"):
        for c in b.zone(zona):
            for v in (c["fm"] or {}).get("альтернативы") or []:
                v = str(v).strip()
                cel = karta.get(v) if v else None
                if cel is not None and cel["rel"] != c["rel"]:
                    rebra[cel["rel"]].add((c["rel"], "альтернатива"))

    # ── входящие: rel основания → число ссылающихся на него (для аудита
    #    осиротевших: карточка без входящих — ни одна карточка на неё
    #    не ссылается; это НЕ приговор — только сигнал «кто должен был
    #    сослаться и не сослал») ──
    vhozhdeniya: dict[str, int] = {cel: len(par) for cel, par in rebra.items()}

    # ── устаревшие зависимые: основание новее зависимого ──
    daty = {c["rel"]: _data_kartochki(c) for c in b.cards}
    ustarshie: list[tuple[str, str, str]] = []
    for cel_rel, par in rebra.items():
        d_cel = daty.get(cel_rel)
        if not d_cel:
            continue
        for rel_src, tip in par:
            d_src = daty.get(rel_src)
            if d_src and d_cel > d_src:
                ustarshie.append((rel_src, cel_rel, tip))
    ustarshie.sort()

    # ── сводка ──
    po_tipam: dict[str, int] = defaultdict(int)
    for par in rebra.values():
        for _rel_src, tip in par:
            po_tipam[tip] += 1
    top_osnovaniy = sorted(
        ((cel, sum(1 for _r, _t in par if daty.get(cel) and daty.get(_r)
                   and daty[cel] > daty.get(_r, "")))
         for cel, par in rebra.items()),
        key=lambda x: -x[1])
    top_osnovaniy = [(cel, n) for cel, n in top_osnovaniy if n > 0][:TOP]

    return {
        "rebra": {k: sorted(v) for k, v in rebra.items()},
        "vhozhdeniya": dict(vhozhdeniya),
        "ustarshie": ustarshie,
        "svodka": {
            "kartochek": len(b.cards),
            "s_datami": sum(1 for d in daty.values() if d),
            "reber_vsego": sum(len(v) for v in rebra.values()),
            "reber_po_tipam": dict(sorted(po_tipam.items())),
            "osnovaniy_s_zavisimymi": len(rebra),
            "ustarevshih_par": len(ustarshie),
            "top_osnovaniy": top_osnovaniy,
        },
    }


def otchet(d: dict) -> str:
    """Полный отчёт каскадной перепроверки (CLI --report)."""
    s = d["svodka"]
    ch: list[str] = [
        "# Каскадная перепроверка зависимых карточек",
        "",
        f"Карточек: **{s['kartochek']}** (с метаданные.обновлено: "
        f"**{s['s_datami']}**); рёбер зависимостей: **{s['reber_vsego']}** "
        f"({', '.join(f'{t}: {n}' for t, n in s['reber_po_tipam'].items())}); "
        f"оснований с зависимыми: **{s['osnovaniy_s_zavisimymi']}**.",
        "",
        f"Устаревших пар (основание новее зависимого — перепроверить "
        f"зависимого): **{s['ustarevshih_par']}**.",
        "",
    ]
    if s["top_osnovaniy"]:
        ch.append("| Основание (изменено) | Устаревших зависимых |")
        ch.append("|---|---:|")
        for cel, n in s["top_osnovaniy"][:25]:
            ch.append(f"| `{cel}` | {n} |")
        ch.append("")
    if d["ustarshie"]:
        ch.append("## Полный список устаревших пар (зависимый ← основание)")
        ch.append("")
        for rel_src, cel, tip in d["ustarshie"][:TOP * 5]:
            ch.append(f"- `{rel_src}` ← `{cel}` ({tip})")
        if len(d["ustarshie"]) > TOP * 5:
            ch.append(f"- … ещё {len(d['ustarshie']) - TOP * 5} пар — "
                      "полный список: `python3 scripts/cascade_invalidate.py --report`")
        ch.append("")
    return "\n".join(ch)


def zavisimye_kartochki(b: Baza, d: dict, rel: str) -> str:
    """Зависимые карточки указанного основания (+свежесть)."""
    ch = [f"# Зависимые карточки: `{rel}`", ""]
    par = d["rebra"].get(rel)
    if not par:
        ch.append("Прямых зависимых нет (по id/stem, материалам, md-ссылкам, "
                  "базовая_модель, стандартам).")
        return "\n".join(ch) + "\n"
    cel = b.by_rel.get(rel)
    d_cel = _data_kartochki(cel) if cel else None
    ch.append(f"Всего зависимых: **{len(par)}**; дата основания: "
              f"**{d_cel or 'нет метаданные.обновлено'}**.")
    ch.append("")
    ch.append("| Зависимый | Тип ребра | Дата зависимого | Перепроверить? |")
    ch.append("|---|---|---|---|")
    for rel_src, tip in par:
        c = b.by_rel.get(rel_src)
        d_src = _data_kartochki(c) if c else None
        pere = ("**да**" if (d_cel and d_src and d_cel > d_src)
                else ("нет даты" if not d_src else "нет"))
        ch.append(f"| `{rel_src}` | {tip} | {d_src or '—'} | {pere} |")
    ch.append("")
    ch.append("Перепроверить = основание изменено ПОЗЖЕ зависимого "
              "(метаданные.обновлено): значения из основания могли измениться "
              "после последней сверки зависимого.")
    ch.append("")
    return "\n".join(ch)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--report", action="store_true",
                    help="полный отчёт каскадной перепроверки в stdout")
    ap.add_argument("--card", nargs="+", metavar="REL",
                    help="зависимые карточки указанного основания "
                         "(repo-относительный путь, например "
                         "'реальные данные/материалы/ti6al4v.md')")
    ap.add_argument("koren", nargs="?", help="корень базы (по умолчанию — "
                     "родитель scripts/)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve() if args.koren else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    b = Baza(root)
    print(f"База: {root}; карточек: {len(b.cards)}", file=sys.stderr)
    d = sobrat_dannye(b)

    if args.card:
        for rel in args.card:
            print(zavisimye_kartochki(b, d, rel))
        return 0
    print(otchet(d))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — партия 23, issue №3375): пересмотрен против алгоритмы/00_единый_алгоритм.md (правка — директива полного подбора §3.1 этап 4 / §4.8 этап 2: аналоги без карточек стемами, стандарты не отсекают ИИ-альтернативы) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения поля «альтернативы» и правил отбора С7 не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.
