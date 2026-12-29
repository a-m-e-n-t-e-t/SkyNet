#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-11 (автоматизация отбора кандидатов — шаг 9 задачи цикла, Job ID
#   565564): вынесен из локальных скриптов сессий цикла в репозиторий, чтобы
#   любая ИИ-сессия отбирала кандидатов воспроизводимо, без песочницы.
#   Цикл «проверка на галлюцинации» — ОТДЕЛЬНАЯ петля поддержки базы (не цикл
#   свежести и не пересмотр по трекеру): каждая карточка несёт YAML-поле
#   «проверка_на_галлюцинации» (дата проверки + комментарий «отдельный цикл»).
#   Кандидаты: карточка БЕЗ даты проверки ИЛИ дата изменения карточки (последний
#   коммит файла) новее даты проверки. Очередь — от старых к новым по дате
#   изменения (п. 3–4 задачи цикла). Сами проверки содержимого (сверка
#   утверждений с источниками и базой, исправление галлюцинаций) выполняет
#   ИИ-сессия цикла; этот скрипт — только отбор кандидатов (пп. 2–4).
# 2026-12-29 (записи 2.3 + 3.4 + 3.10/4.7 «нерешенные проблемы.md»):
#   детектор схлопнутой истории (мелкий клон / один коммит / одна дата
#   > 90 % / очередь = вся база) — предупреждение + устаревшие НЕ в
#   очереди; фильтры области --zona/--tip/--posle/--bez-daty.
"""Очередь кандидатов цикла «проверка на галлюцинации» (отдельный цикл).

Отбор карточек базы знаний SkyNet для проверки на галлюцинации:
  - у карточки нет поля «проверка_на_галлюцинации» (даты проверки нет вообще),
    ИЛИ
  - дата изменения карточки (последний коммит файла) новее даты проверки.
Очередь сортируется от старых к новым по дате изменения.

Запуск (из корня репозитория или любой папки):
    python3 scripts/proverka_gallyutsinatsiy.py              # сводка + превью 40
    python3 scripts/proverka_gallyutsinatsiy.py --json       # JSON в stdout
    python3 scripts/proverka_gallyutsinatsiy.py --out файл.json
    python3 scripts/proverka_gallyutsinatsiy.py --limit 20
    python3 scripts/proverka_gallyutsinatsiy.py --zona "реальные данные/материалы"   # фильтр по зоне
    python3 scripts/proverka_gallyutsinatsiy.py --tip материал                        # фильтр по типу
    python3 scripts/proverka_gallyutsinatsiy.py --posle 2026-12-01                    # изменённые после даты
    python3 scripts/proverka_gallyutsinatsiy.py --bez-daty                            # только без поля проверки

Схлопнутая история (записи 2.3/3.4 «нерешенные проблемы.md», 2026-12-29):
мелкий клон или история из одного коммита дают дату изменения = дате HEAD
для всего дерева — «устаревшие» ложны на 100 % базы. При подозрении
(мелкий клон / один коммит / одна дата > 90 % карточек / очередь = вся
база) скрипт печатает предупреждение, НЕ включает устаревшие в очередь
(«к проверке» — только карточки без поля) и несёт причину в
статистике («даты_недостоверны»). Достоверные даты: git fetch --unshallow
(локальный клон) или fetch-depth: 0 (воркфлоу).

Формат поля в карточке:
    проверка_на_галлюцинации: ГГГГ-ММ-ДД   # проверка на галлюцинации —
                                           # отдельный цикл (не цикл свежести
                                           # и не пересмотр по трекеру)

Только stdlib; сбор — ЕДИНЫЙ скан baza.Baza (запись 4.1, 2026-12-29):
зоны — ZONY_PLANO из konstanty.py (единый источник констант), реализации —
результаты/модели ВСЕХ глубин (как check_cards.collect_cards после
унификации 2.4/3.1).
"""
import argparse
import json
import pathlib
import re
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from konstanty import ZONY_PLANO  # noqa: E402 — единый источник зон
from baza import Baza  # noqa: E402 — единый скан базы (запись 4.1)
import dependency_map as dm  # noqa: E402 — istoriya_nadezhna: доверие git-истории (ревизия 2026-12-29)

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Поле «проверка на галлюцинации» — дата отдельного цикла (см. шапку).
RE_PROVERKA = re.compile(r"^проверка_на_галлюцинации:\s*(\d{4}-\d{2}-\d{2})", re.M)


def collect_cards() -> list[dict]:
    """Все карточки базы: ЕДИНЫЙ скан baza.Baza (запись 4.1 «нерешенные
    проблемы.md», 2026-12-29) — то же множество файлов, что у check_cards /
    generate_lists / трекеров; реализации — ВСЕХ глубин (прежде ручная
    glob-выборка с фильтром «глубина ровно 4»: 27 карточек — корневые
    «доработанная ии реализация» и их части — физически не попадали в
    очередь галлюцинаций). Тип — ожидаемый тип зоны (ZONY_PLANO), как у
    check_cards (фильтр --tip сохраняет прежнюю семантику); повреждённые
    файлы (b.broken) — тоже кандидаты: поле проверки может быть в
    непарсируемом front matter, текст читается regex'ом."""
    b = Baza(ROOT)
    zona_tip = {rel: tip for rel, _kind, tip, _shablon in ZONY_PLANO}
    cards: list[dict] = []
    for c in b.cards:
        if c["zone"] == "результаты/модели":
            cards.append({"path": c["path"], "зона": c["zone"],
                          "тип": "реализация_модели"})
        elif c["zone"] in zona_tip:
            cards.append({"path": c["path"], "зона": c["zone"],
                          "тип": zona_tip[c["zone"]]})
    for rel, _prichina in b.broken:
        zone = "/".join(pathlib.Path(rel).parts[:2])
        tip = "реализация_модели" if zone == "результаты/модели" \
            else zona_tip.get(zone, "")
        if tip:
            cards.append({"path": ROOT / rel, "зона": zone, "тип": tip})
    return cards


def git_dates(paths: list[pathlib.Path]) -> dict[str, str]:
    """Дата последнего коммита, коснувшегося каждого файла (ГГГГ-ММ-ДД).

    Запись 3.3 «нерешенные проблемы.md» (2026-12-29): ЕДИНЫЙ кэш дат —
    dependency_map.daty_failov (один полный git log на процесс, кэш
    _DATY_KESH; прежде здесь был собственный полный git log — второй
    обход всей истории за ночной прогон ediny_treker, ~1,4 с). Дни —
    срез ISO-UTC-даты daty_failov; мелкий клон — MelkiiKlon (обход —
    флаг --daty-nedostovereny, как у ediny_treker)."""
    polnye = dm.daty_failov(ROOT)
    return {rel: d[:10] for rel, d in polnye.items()}


def _podozrenie_istorii(rows: list[dict], missing: list[dict],
                        stale: list[dict]) -> str:
    """Признаки схлопнутой git-истории (записи 2.3/3.4 «нерешенные
    проблемы.md», 2026-12-29): '' — даты надёжны; иначе причина.

    Мелкий клон / один коммит — общий источник dm.istoriya_nadezhna
    (ревизия автоматики 2026-12-29: прежде копия проверки здесь и в
    dependency_map.daty_failov); эвристики вырожденной выборки (одна
    дата > 90 % карточек, очередь = вся база) — локальные: в вырожденной
    истории дата изменения = дате HEAD для всего дерева, «устаревшие
    проверки» ложны на 100 % базы."""
    osnovanie = dm.istoriya_nadezhna(ROOT)
    if osnovanie:
        return osnovanie
    dated = [r for r in rows if r["изменён"]]
    # ДОЛЕВЫЕ эвристики вырожденности (> 90 % одной датой; очередь =
    # 100 % базы) — только на достаточно большой базе (≥ 100 карточек):
    # на малой выборке (мини-репо, подвыборка зоны) доли вырождены
    # по построению — ложный сигнал «схлопнутой истории» (вскрыт
    # регрессионным тестом записи 4.9, 2026-12-29); абсолютные признаки
    # (мелкий клон, один коммит) работают на любом размере
    if dated and len(rows) >= 100:
        same = max(Counter(r["изменён"] for r in dated).values())
        if same / len(rows) > 0.9:
            return (f"одна дата изменения у {same} из {len(rows)} карточек "
                    "(> 90 %) — похоже на squash-волну")
        if stale and len(missing) + len(stale) == len(rows):
            return ("очередь «к проверке» = 100 % базы при ненулевых "
                    "устаревших — типичный признак схлопнутой истории")
    return ""


def build_queue() -> tuple[dict, list[dict], list[dict]]:
    """Собирает карточки; возвращает (статистика, очередь, все_строки).

    При подозрении схлопнутой истории (запись 3.4) устаревшие проверки
    в очередь НЕ включаются (их «устаревание» — артефакт дат): очередь —
    только карточки без поля проверки; наивный счёт устаревших остаётся
    в статистике с причиной в «даты_недостоверны»."""
    cards = collect_cards()
    dates = git_dates([c["path"] for c in cards])
    rows: list[dict] = []
    missing: list[dict] = []
    stale: list[dict] = []
    unknown: list[dict] = []
    for c in cards:
        rel = str(c["path"].relative_to(ROOT))
        text = c["path"].read_text(encoding="utf-8", errors="replace")
        m = RE_PROVERKA.search(text)
        check = m.group(1) if m else None
        mod = dates.get(rel)
        row = {"файл": rel, "тип": c["тип"], "зона": c["зона"],
               "изменён": mod, "проверка": check}
        rows.append(row)
        if check is None:
            missing.append(row)
        elif mod is not None and mod > check:
            stale.append(row)
        elif mod is None:
            unknown.append(row)
    podozrenie = _podozrenie_istorii(rows, missing, stale)
    queue = sorted(missing if podozrenie else missing + stale,
                   key=lambda r: (r["изменён"] or "", r["файл"]))
    stats = {
        "всего_карточек": len(rows),
        "с_датой_проверки": len(rows) - len(missing),
        "без_даты_проверки": len(missing),
        "устаревших_проверок": len(stale),
        "к_проверке": len(queue),
        "дата_изменения_неизвестна": len(unknown),
        # записи 2.3/3.4: '' — даты надёжны, устаревшие в очереди;
        # иначе — причина, устаревшие НЕ в очереди
        "даты_недостоверны": podozrenie,
    }
    return stats, queue, rows


def report(stats: dict, queue: list[dict], limit: int) -> None:
    """Человекочитаемая сводка + превью очереди."""
    print(json.dumps(stats, ensure_ascii=False))
    print()
    ned = str(stats.get("даты_недостоверны") or "")
    if ned:
        print("⚠ ПОХОЖЕ НА СХЛОПНУТУЮ ИСТОРИЮ (squash/мелкий клон) — даты "
              f"изменений НЕДОСТОВЕРНЫ: {ned}.")
        print("  Устаревшие проверки НЕ включены в очередь («к проверке» — "
              "только карточки без поля проверки).")
        print()
    if not queue:
        print("Очередь пуста: у всех карточек дата проверки не старее даты "
              "изменения (проверка на галлюцинации — отдельный цикл).")
        return
    print("ОЧЕРЕДЬ ПРОВЕРКИ НА ГАЛЛЮЦИНАЦИИ (от старых к новым), "
          f"первые {min(limit, len(queue))}:")
    for r in queue[:limit]:
        prov = r["проверка"] or "нет даты"
        izm = r["изменён"] or "неизвестно"
        print(f"  {izm} | проверка: {prov:10s} | {r['тип']:19s} | {r['файл']}")
    if len(queue) > limit:
        print(f"  ... и ещё {len(queue) - limit}")
    print()
    print("Правило цикла: проверка на галлюцинации — ОТДЕЛЬНЫЙ цикл поддержки "
          "базы (не цикл свежести и не пересмотр по трекеру); обработка — от "
          "старых к новым; после проверки обновить поле "
          "«проверка_на_галлюцинации» датой проверки.")


def main() -> int:
    """Точка входа: MelkiiKlon (мелкий клон без обхода) — человекочитаемая
    диагностика без трейсбека (записи 2.1/3.3 «нерешенные проблемы.md»,
    2026-12-29: git_dates теперь на общем кэше daty_failov)."""
    try:
        _main()
        return 0
    except dm.MelkiiKlon as e:
        print(f"! {e}")
        return 2


def _main() -> None:
    ap = argparse.ArgumentParser(
        description="Очередь кандидатов цикла «проверка на галлюцинации» "
                    "(отдельный цикл, не цикл свежести и не пересмотр по трекеру)")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемый JSON (статистика + очередь) в stdout")
    ap.add_argument("--out", metavar="ФАЙЛ",
                    help="записать JSON (статистика + очередь) в файл")
    ap.add_argument("--limit", type=int, default=40,
                    help="сколько строк превью печатать (по умолчанию 40)")
    ap.add_argument("--zona", metavar="ЗОНА",
                    help="фильтр очереди по зоне (значения ZONY_PLANO или "
                         "результаты/модели) — запись 3.10/4.7")
    ap.add_argument("--tip", metavar="ТИП",
                    help="фильтр очереди по типу карточки")
    ap.add_argument("--posle", metavar="ДАТА",
                    help="фильтр: только карточки, изменённые после ДАТА "
                         "(ГГГГ-ММ-ДД)")
    ap.add_argument("--bez-daty", action="store_true",
                    help="только карточки без поля проверки (ядро очереди, "
                         "запись 2.7)")
    ap.add_argument("--daty-nedostovereny", action="store_true",
                    help="обход мелкого клона (запись 2.1/3.3): очередь без "
                         "карты дат git с предупреждением — только карточки "
                         "без поля проверки")
    args = ap.parse_args()

    if args.daty_nedostovereny:
        dm.obezredit_melkii_klon(ROOT)
        print("Обход мелкого клона: --daty-nedostovereny — даты недостоверны, "
              "устаревшие НЕ в очереди", file=sys.stderr)

    stats, queue, _rows = build_queue()
    # ограничители области (записи 3.10/4.7): партиями «по типу/зоне» без
    # постфильтрации вывода; применяются к очереди (все режимы вывода)
    filtry: list[str] = []
    if args.zona:
        queue = [r for r in queue if r["зона"] == args.zona]
        filtry.append(f"зона={args.zona}")
    if args.tip:
        queue = [r for r in queue if r["тип"] == args.tip]
        filtry.append(f"тип={args.tip}")
    if args.posle:
        queue = [r for r in queue if (r["изменён"] or "") > args.posle]
        filtry.append(f"изменён после {args.posle}")
    if args.bez_daty:
        queue = [r for r in queue if r["проверка"] is None]
        filtry.append("без даты проверки")
    if filtry:
        stats = dict(stats)
        stats["фильтр"] = "; ".join(filtry)
        stats["к_проверке_после_фильтра"] = len(queue)
    payload = {"статистика": stats, "очередь": queue}
    if args.out:
        out = pathlib.Path(args.out)
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")
        print(f"Очередь записана: {out}", file=sys.stderr)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=1))
    else:
        report(stats, queue, args.limit)


if __name__ == "__main__":
    sys.exit(main())
