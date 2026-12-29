# 2026-12-23 (дедубликация трекера — запись «углубленно проверить после
# выполнения преведущей задачи обновленный единый трекер на дублирование
# в нем данных и изменить генератор единого трекера так чтобы он
# генерировался без дублирования данных» — проблемы/нерешенные
# проблемы.md, issue №3375): маркер-сводка графа — ключ _top_osnovaniy удалён (дубль таблицы «Топ оснований перепроверки»; полный граф с пометками ustarel — GraphML) — правка ТОЛЬКО рендера
# вывода (данные, сборщики и CLI не менялись); критерии и конвейеры
# соответствуют единому алгоритму — пересмотр против
# алгоритмы/00_единый_алгоритм.md: правки алгоритма не требуются.
# 2026-12-23 (вынос графа из единого трекера — запись «необходимо вынести
# из единого трекера граф зависимостей в отдельный файл и подумать возможно
# стоит хранить граф зависимостей в специальном формате в котором хранят
# графы и подобрать подобный формат и хранить в нем граф (изменив генератор
# графа так чтобы он создавал граф в этом формате)» — проблемы/
# нерешенные проблемы.md, issue №3375): НОВОЕ — GraphML-экспорт
# graphml_xml()/zapisy_graphml(): ПОЛНЫЙ граф (узлы-карточки + рёбра
# «зависимый → основание» с типом ребра и пометкой устаревшей пары)
# пишется в ОТДЕЛЬНЫЙ файл результаты/_граф_зависимостей.graphml — формат
# GraphML, стандарт хранения графов (networkx.read_graphml, Gephi, yEd,
# Cytoscape, Neo4j apoc.import.graphml); выбор формата: против DOT
# (визуализация Graphviz, атрибуты строковые), GEXF (экосистема Gephi),
# JSON node-link (только networkx) — GraphML даёт типизированные атрибуты
# узлов/рёбер и широчайшую поддержку инструментов; md-реестр (reestr_md)
# сжат до КОМПАКТНОЙ сводки (маркер + сводка + рёбра по типам + топ-25
# оснований) — полный список рёбер и таблица односторонних альтернатив из
# трекера УДАРЁНЫ (их теперь несёт GraphML — заодно дедубликация трекера,
# запись 2 «нерешенных проблем»); единый прогон ediny_treker.py --out
# пишет GraphML в root/PUT_GRAFA тем же сканом; CLI --out — ручной экспорт
# GraphML (путь аргументом, по умолчанию root/PUT_GRAFA); данные и сборщик
# не менялись (reestr_md(b, d_k) и graphml_xml(b, d_k) получают уже
# собранный каскад — кеш @kesh_sobralki).
# 2026-12-23 (слияние генераторов И ФАЙЛОВ — запись «…слить эти файлы с
# единым трекером без потерь данных», проблема/нерешенные проблемы.md,
# issue №3375): текст шапки реестра (reestr_md) и docstring переведены
# на единый ночной прогон «Единый трекер базы» (ediny_treker.py --out);
# реестр встраивается РАЗДЕЛОМ «Реестр 6» в файл трекера (бывший файл
# результаты/_граф_зависимостей.md удалён); запись отдельного файла —
# только ручной экспорт --out; данные и CLI не менялись (reestr_md(b,
# d_k) получает уже собранный каскад — кеш @kesh_sobralki).
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-20 (улучшение 3 «проблемы/реестр_улучшений.md» — симметрия рёбер графа АП12, закрыто; issue №3375): соизменение R12 равными датами с cascade_invalidate.py — в сводку маркера добавлен ключ _odnostoronnih_alternativ, в реестр — строка сводки и раздел «Симметрия рёбер: односторонние альтернативы (АП12)» (список пар A → B без обратного — сигнал недобора аналогов); данные собирает каскад (simmetriya) — своя логика не добавлена.
# 2026-12-20 (улучшение 4 «проблемы/реестр_улучшений.md» — экспорт графа зависимостей, закрыто; issue №3375): создан — обёртка над собранным (А2-9 — анализ/2026-12-10_анализ_ии_улучшений.md; П14 — анализ/2026-12-08_анализ_аудита_другого_ии.md: «карта взаимосвязей уже есть — dependency_map.py; граф карточек собирает cascade_invalidate.py — экспорт тривиально добавить позже»): данные графа собирает cascade_invalidate.py (рёбра всех типов: id/stem, материал, md-ссылка, базовая_модель, стандарт, используемые_*, альтернатива) — новый генератор слоя 4 пишет ежедневный реестр «результаты/_граф_зависимостей.md» (машиночитаемый маркер-сводка + полный список рёбер «зависимый → основание» по типам + топ оснований перепроверки — снимок для внешних инструментов графа и для навигации «кто зависит от чего»); воркфлоу «Ночной цикл реестров» — новая джоба graf-zavisimostei последней в цепочке (needs polnyi-cikl — порядок коммитов реестров сохранён; path-фильтр: + export_grafa.py, + cascade_invalidate.py — соизменение R12 равными датами); scripts/README.md — строка классификации (слой 4, генератор); строка №4 реестра улучшений удалена этим же коммитом (летопись — этот комментарий, анализ и git).
"""export_grafa.py — экспорт графа зависимостей карточек (GraphML + сводка).

Два вывода (данные уже собирает cascade_invalidate.py — sobrat_dannye(b)
строит рёбра всех типов: id/stem, материал, md-ссылка, базовая_модель,
стандарт, используемые_*, альтернатива):

  1. GraphML — ПОЛНЫЙ граф в стандартном формате хранения графов:
     результаты/_граф_зависимостей.graphml (PUT_GRAFA). Узлы — карточки,
     участвующие хотя бы в одном ребре (идентификатор узла — rel файла);
     рёбра — направление «зависимый → основание» (source=зависимый,
     target=основание: при изменении основания зависимого перепроверить).
     Атрибуты узлов: id (стем/id), zona, obnovleno (метаданные.обновлено —
     пусто, если поля нет); атрибуты рёбер: tip (тип ребра каскада),
     ustarel (основание новее зависимого — устаревшая пара каскада);
     атрибуты графа — счётчики сводки. Читается networkx
     (nx.read_graphml), Gephi, yEd, Cytoscape, Neo4j
     (apoc.import.graphml). Пересоздаёт воркфлоу «Единый трекер базы»
     (ediny_treker.py --out пишет root/PUT_GRAFA тем же сканом);
     идемпотентно (дат не несёт — прогон по той же базе даёт тот же
     файл); руками не редактировать.

  2. md-сводка — КОМПАКТНЫЙ раздел «Реестр 6» единого трекера (маркер-
     сводка + сводка + рёбра по типам + топ-25 оснований перепроверки);
     полный список рёбер и односторонних альтернатив — в GraphML
     (рёбра tip=альтернатива без обратного — АП12; вынос 2026-12-23 —
     запись «вынести граф» «проблемы/нерешенные проблемы.md»).

Контракт слоя 4 (генератор реестра — как lint_backlog.py):

  - CLI: --out [ФАЙЛ.graphml] (ручной экспорт GraphML; по умолчанию
    root/PUT_GRAFA), --json — сводка в stdout; без флагов файл НЕ
    пишется (GraphML пишет единый прогон ediny_treker.py --out);
  - идемпотентно: повторный прогон по той же базе даёт тот же файл;
  - пересоздаёт воркфлоу «Единый трекер базы» (ediny-treker.yml —
    единый ночной прогон реестров и трекера ediny_treker.py
    --out; по пушу карточек workflow_run после конвейера; вручную —
    workflow_dispatch).

Использование:
  python3 scripts/export_grafa.py --out            # GraphML → root/PUT_GRAFA
  python3 scripts/export_grafa.py --out /tmp/g.graphml
  python3 scripts/export_grafa.py --json           # сводка в stdout
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from konstanty import segodnya  # noqa: E402 — единая инъекция даты (запись 4.2 «нерешенные проблемы.md»)
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from baza import Baza                       # noqa: E402 — единый скан базы
from cascade_invalidate import (            # noqa: E402 — сбор рёбер графа
    sobrat_dannye, _data_kartochki)

PUT_OTCHYOTA = "результаты/_граф_зависимостей.md"    # бывший md-реестр (слит в трекер 2026-12-23)
PUT_GRAFA = "результаты/_граф_зависимостей.graphml"  # GraphML полного графа (вынос 2026-12-23)
MARKER = "graf-zavisimostei:reestr"
# сколько оснований показывать в топе перепроверки (полный список — GraphML
# и расчёт по рёбрам ustarel)
TOP_V_VYVODE = 25


def _uzly_grafa(d: dict) -> set[str]:
    """Узлы графа: карточки, участвующие хотя бы в одном ребре."""
    uzly: set[str] = set(d["rebra"].keys())
    for par in d["rebra"].values():
        for rel_src, _tip in par:
            uzly.add(rel_src)
    return uzly


def _svodka(d: dict) -> dict:
    """Машиночитаемая сводка для маркера и --json.

    2026-12-23 (дедубликация — запись «углубленно проверить …
    обновленный единый трекер на дублирование», issue №3375): ключ
    _top_osnovaniy УБРАН из маркера — дублировал таблицу «Топ оснований
    перепроверки» reestr_md (полный граф с пометками ustarel — GraphML,
    PUT_GRAFA).
    """
    s = d["svodka"]
    return {
        "_дата": segodnya(),   # единая инъекция даты (запись 4.2)
        "_kartochek": s["kartochek"],
        "_s_datami": s["s_datami"],
        "_reber": s["reber_vsego"],
        "_reber_po_tipam": s["reber_po_tipam"],
        "_osnovaniy_s_zavisimymi": s["osnovaniy_s_zavisimymi"],
        "_ustarevshih_par": s["ustarevshih_par"],
        "_odnostoronnih_alternativ": s["odnostoronnih_alternativ"],
        "_graf": PUT_GRAFA,
    }


def graphml_xml(b: Baza, d: dict) -> str:
    """GraphML-текст полного графа зависимостей (см. докстринг модуля).

    Идемпотентность: дат прогона не несёт — рёбра и узлы сортируются,
    атрибуты — только данные базы (числа сводки, зоны, даты карточек).
    Направление рёбер — «зависимый → основание» (source → target): обход
    от изменённого основания — по входящим в узел рёбрам (target=узел).
    """
    s = d["svodka"]
    ustarevshie = {(rel_src, cel, tip) for rel_src, cel, tip in d["ustarshie"]}

    # плоский список рёбер (зависимый, основание, тип) — сортировка
    pary: list[tuple[str, str, str]] = []
    for cel, spisok in d["rebra"].items():
        for rel_src, tip in spisok:
            pary.append((rel_src, cel, tip))
    pary.sort()

    # узлы — карточки, участвующие хотя бы в одном ребре
    uzly = _uzly_grafa(d)

    ch: list[str] = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<graphml xmlns="http://graphml.graphdrawing.org/xmlns"',
        '         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"',
        '         xsi:schemaLocation="http://graphml.graphdrawing.org/xmlns '
        'http://graphml.graphdrawing.org/xmlns/1.0/graphml.xsd">',
        # атрибуты графа — счётчики сводки каскада (JSON-конвенция: ключи
        # артефакта — латиницей snake_case, данные — кириллицей)
        '  <key id="g0" for="graph" attr.name="kartochek" attr.type="int"/>',
        '  <key id="g1" for="graph" attr.name="reber" attr.type="int"/>',
        '  <key id="g2" for="graph" attr.name="s_datami" attr.type="int"/>',
        '  <key id="g3" for="graph" attr.name="osnovaniy_s_zavisimymi" attr.type="int"/>',
        '  <key id="g4" for="graph" attr.name="ustarshih_par" attr.type="int"/>',
        '  <key id="g5" for="graph" attr.name="odnostoronnih_alternativ" attr.type="int"/>',
        # атрибуты узлов: id карточки, зона, метаданные.обновлено
        '  <key id="n0" for="node" attr.name="id" attr.type="string"/>',
        '  <key id="n1" for="node" attr.name="zona" attr.type="string"/>',
        '  <key id="n2" for="node" attr.name="obnovleno" attr.type="string"/>',
        # атрибуты рёбер: тип ребра каскада, пометка устаревшей пары
        '  <key id="e0" for="edge" attr.name="tip" attr.type="string"/>',
        '  <key id="e1" for="edge" attr.name="ustarel" attr.type="boolean"/>',
        '  <graph id="graf_zavisimostei" edgedefault="directed">',
        f'    <data key="g0">{s["kartochek"]}</data>',
        f'    <data key="g1">{s["reber_vsego"]}</data>',
        f'    <data key="g2">{s["s_datami"]}</data>',
        f'    <data key="g3">{s["osnovaniy_s_zavisimymi"]}</data>',
        f'    <data key="g4">{s["ustarevshih_par"]}</data>',
        f'    <data key="g5">{s["odnostoronnih_alternativ"]}</data>',
    ]
    for rel in sorted(uzly):
        c = b.by_rel.get(rel)
        ch += [
            f'    <node id="{escape(rel)}">',
            f'      <data key="n0">{escape(str(c["id"]) if c else rel)}</data>',
            f'      <data key="n1">{escape(c["zone"] if c else "")}</data>',
            f'      <data key="n2">{escape((_data_kartochki(c) if c else "") or "")}</data>',
            '    </node>',
        ]
    for i, (rel_src, cel, tip) in enumerate(pary):
        ust = "true" if (rel_src, cel, tip) in ustarevshie else "false"
        ch += [
            f'    <edge id="e{i}" source="{escape(rel_src)}" target="{escape(cel)}">',
            f'      <data key="e0">{escape(tip)}</data>',
            f'      <data key="e1">{ust}</data>',
            '    </edge>',
        ]
    ch += ['  </graph>', '</graphml>', '']
    return "\n".join(ch)


def zapisy_graphml(b: Baza, d: dict, put: pathlib.Path) -> pathlib.Path:
    """Записать GraphML-файл полного графа (единочный прогон / --out)."""
    put.parent.mkdir(parents=True, exist_ok=True)
    put.write_text(graphml_xml(b, d), encoding="utf-8", newline="\n")
    return put


def reestr_md(b: Baza, d: dict) -> tuple[str, dict]:
    """Компактная md-сводка графа (раздел «Реестр 6» трекера) + маркер.

    Полный граф — GraphML (PUT_GRAFA): список рёбер, типы, пометки
    устаревания и односторонние альтернативы несёт он — md-раздел не
    дублирует данные графа (вынос 2026-12-23; дедубликация — запись 2
    «проблемы/нерешенные проблемы.md»).
    """
    s = d["svodka"]
    sv = _svodka(d)
    ch: list[str] = [
        f"<!-- {MARKER} {json.dumps(sv, ensure_ascii=False)} -->",
        "",
        "# Граф зависимостей карточек — сводка (полный граф — GraphML)",
        "",
        "_Сгенерирован `scripts/export_grafa.py`; пересоздаётся воркфлоу "
        "«Единый трекер базы» `ediny-treker.yml` — единый ночной прогон "
        "реестров и трекера `ediny_treker.py --out` (по пушу карточек — "
        "workflow_run после конвейера; ежедневно 23:00 по Омску — UTC+6; "
        "вручную — workflow_dispatch). Данные собирает "
        "`cascade_invalidate.py`: рёбра всех типов, направление "
        "«зависимый → основание» — при изменении основания зависимого "
        "перепроверить (каскадная перепроверка). ПОЛНЫЙ граф вынесен в "
        "отдельный файл `" + PUT_GRAFA + "` (запись «вынести граф "
        "зависимостей», проблемы/нерешенные проблемы.md, закрыта "
        "2026-12-23) — формат GraphML, стандарт хранения графов "
        "(networkx/Gephi/yEd/Neo4j): узлы-карточки, рёбра «зависимый → "
        "основание» с типом и пометкой устаревшей пары; полный список "
        "рёбер и односторонних альтернатив — там же. Сводка и топ "
        "оснований — ниже (навигация очереди С0); руками не редактировать: "
        "правки затираются прогоном._",
        "",
        "## Сводка",
        "",
        "| Метрика | Значение |",
        "|---|---:|",
        f"| карточек | {s['kartochek']} |",
        f"| с полем метаданные.обновлено | {s['s_datami']} |",
        f"| рёбер зависимостей (все — в GraphML) | {s['reber_vsego']} |",
        f"| узлов в GraphML (участники рёбер) | {len(_uzly_grafa(d))} |",
        f"| оснований с зависимыми | {s['osnovaniy_s_zavisimymi']} |",
        f"| устаревших пар (основание новее — перепроверить зависимого) "
        f"| {s['ustarevshih_par']} |",
        f"| односторонних альтернатив (АП12 — улучшение 3; полный список "
        f"— GraphML) | {s['odnostoronnih_alternativ']} |",
        "",
        "Рёбра по типам (полный список — GraphML, атрибут tip):",
        "",
        "| Тип ребра | Рёбер |",
        "|---|---:|",
    ]
    for tip, n in s["reber_po_tipam"].items():
        ch.append(f"| {tip} | {n} |")
    ch += [
        "",
        "## Топ оснований перепроверки",
        "",
        f"Основания с наибольшим числом устаревших зависимых (первые "
        f"{TOP_V_VYVODE}; полный граф — GraphML, атрибут ustarel рёбер):",
        "",
        "| Основание | Устаревших зависимых |",
        "|---|---:|",
    ]
    for cel, n in s["top_osnovaniy"][:TOP_V_VYVODE]:
        ch.append(f"| `{cel}` | {n} |")
    ch.append("")
    return "\n".join(ch), sv


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Экспорт графа зависимостей карточек — GraphML + сводка "
                    "(обёртка над собранным каскадом)")
    ap.add_argument("koren", nargs="?", default=str(
        pathlib.Path(__file__).resolve().parent.parent),
                    help="корень базы знаний (по умолчанию — родитель scripts/)")
    ap.add_argument("--out", nargs="?", const=PUT_GRAFA, metavar="ФАЙЛ",
                    help="ручной экспорт графа в GraphML (по умолчанию — "
                         f"{PUT_GRAFA}; полный граф: узлы-карточки, рёбра "
                         "«зависимый → основание», формат — стандарт "
                         "networkx/Gephi/yEd/Neo4j)")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемая сводка в stdout (файл не пишется)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve()
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    b = Baza(root)
    print(f"База: {root}; карточек: {len(b.cards)}", file=sys.stderr)
    d = sobrat_dannye(b)

    if args.json:
        print(json.dumps(_svodka(d), ensure_ascii=False, indent=1))
        return 0

    if args.out:
        put = pathlib.Path(args.out)
        if not put.is_absolute():
            put = root / put
        zapisy_graphml(b, d, put)
        print(f"GraphML графа записан: {put} ({put.stat().st_size // 1024} КБ, "
              f"рёбер: {d['svodka']['reber_vsego']}, узлов: "
              f"{len(_uzly_grafa(d))})")
        return 0
    # без --out файл не пишется: GraphML — за единым прогоном
    # ediny_treker.py --out (вынос графа 2026-12-23)
    print(f"Сводка (граф зависимостей) — рёбер: {d['svodka']['reber_vsego']}"
          f" ({', '.join(f'{t}: {n}' for t, n in d['svodka']['reber_po_tipam'].items())}); "
          f"устаревших пар {d['svodka']['ustarevshih_par']}; "
          f"GraphML — {PUT_GRAFA} (пишет ediny_treker.py --out)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
