#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Чеклист карточек по типам — автоматический отчёт (запись владельца
2026-12-21, «проблемы/нерешенные проблемы.md»): «нужно создать
универсальный чеклист по типам карточек… и создать автоматический скрипт
для их проверки через воркфлоу». Документ чеклиста —
«требования к ии/чеклист_карточек.md» (пункты [CI] этого скрипта и
check_cards.py/validate_templates.py; пункты [сессия] — работа ИИ).

Проверки (автоматизируемые пункты, не покрытые CI-скриптами):
  П1 — раздел тела «Источники» присутствует и непустой — ВСЕ типы;
  П2 — раздел «Источники» содержит ≥1 URL — только типы, где источники
       веб-доступны (материал, изделие/часть/сборка, модель_SkyNet,
       реализация_модели, технология, стандарт, группа);
       произведение/фант_материал — канон-носители без URL допустимы
       (проверяется только П1); обёртка §12.7 — П1.

Отчёт — диагностика, НЕ блокиратор пуша (блокирующие — три формата,
раздел 14 правил коммитов): нарушения — долги качества, закрываются
партиями. CLI: [--json] [--out ФАЙЛ] [--strict] [корень].

R12: воркфлоу-потребитель — шаг «Чеклист карточек» ci.yml (соизменён
тем же коммитом, что и этот скрипт).
"""

import argparse
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from baza import Baza  # noqa: E402

RE_URL = re.compile(r"https?://[^\s\)\]>\"'»]+")
RE_RAZDEL = re.compile(r"^##\s+.*Источники\s*$", re.M)

# типы с веб-доступными источниками (П2); остальным достаточно П1
TIPI_S_URL = {"материал", "изделие", "часть", "сборка", "модель_SkyNet",
              "реализация_модели", "технология", "стандарт",
              "исследовательская_группа"}


def razdel_istochniki(body: str):
    """(есть_раздел, непустой, есть_url) для раздела «Источники»."""
    m = RE_RAZDEL.search(body)
    if not m:
        return False, False, False
    tekst = body[m.end():]
    sled = re.search(r"^##\s+", tekst, re.M)
    if sled:
        tekst = tekst[:sled.start()]
    tekst = tekst.strip()
    return True, bool(tekst), bool(RE_URL.search(tekst))


def proverit(root: pathlib.Path):
    """Прогон чеклиста по всем карточкам; возвращает отчёт-словарь."""
    baza = Baza(root)
    po_tipam = defaultdict(Counter)
    narushiteli = []
    for c in baza.cards:
        tip = c["тип"] or "—"
        zona_rel = c["zone"] if isinstance(c["zone"], str) else str(c["rel"])
        est, nepust, url = razdel_istochniki(c["text"] or "")
        # обёртка §12.7 (дельта ИИ-улучшения, зона «работа и и»): достаточно П1 —
        # первичный источник дельты вывод ИИ без URL (конвенция обёрток),
        # подтверждающие источники — в карточке предка (F26: одно значение —
        # одно место); чеклист §2 «кроме … обёртка — канон-источник или
        # непустой раздел», докстринг «обёртка §12.7 — П1»
        eto_obertka = zona_rel.startswith("работа и и")
        po_tipam[tip]["всего"] += 1
        oshibki = []
        if not est:
            oshibki.append("П1: нет раздела «Источники»")
            po_tipam[tip]["П1 нет раздела"] += 1
        elif not nepust:
            oshibki.append("П1: раздел «Источники» пуст")
            po_tipam[tip]["П1 пустой раздел"] += 1
        elif tip in TIPI_S_URL and not url and not eto_obertka:
            oshibki.append("П2: нет URL в разделе «Источники»")
            po_tipam[tip]["П2 нет URL"] += 1
        if oshibki:
            po_tipam[tip]["нарушения"] += 1
            narushiteli.append({"файл": c["rel"], "тип": tip,
                                "ошибки": oshibki})
    svodka = {
        tip: {k: v for k, v in st.items()}
        for tip, st in sorted(po_tipam.items())
    }
    return {"карточек": len(baza.cards), "сводка": svodka,
            "нарушений": len(narushiteli), "нарушители": narushiteli}


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Чеклист карточек по типам (отчёт; документ — "
                    "требования к ии/чеклист_карточек.md)")
    ap.add_argument("--json", action="store_true", help="JSON-вывод")
    ap.add_argument("--out", help="записать отчёт в файл")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 при нарушениях (по умолчанию отчёт — exit 0)")
    ap.add_argument("koren", nargs="?", default=".",
                    help="корень базы (по умолчанию текущий каталог)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve()
    otchet = proverit(root)

    if args.json:
        tekst = json.dumps(otchet, ensure_ascii=False, indent=1)
    else:
        stroki = [
            "=== ЧЕКЛИСТ КАРТОЧЕК ПО ТИПАМ ===",
            f"карточек: {otchet['карточек']}; нарушений: {otchet['нарушений']}",
            "",
            "| Тип | Всего | П1 нет раздела | П1 пустой | П2 нет URL | Нарушений |",
            "|---|---:|---:|---:|---:|---:|",
        ]
        for tip, st in otchet["сводка"].items():
            stroki.append(
                f"| {tip} | {st['всего']} | {st.get('П1 нет раздела', 0)} "
                f"| {st.get('П1 пустой раздел', 0)} "
                f"| {st.get('П2 нет URL', 0)} | {st.get('нарушения', 0)} |")
        if otchet["нарушители"]:
            stroki.append("")
            stroki.append("Топ-20 нарушителей:")
            for n in otchet["нарушители"][:20]:
                stroki.append(f"- {n['файл']} ({n['тип']}): "
                              + "; ".join(n["ошибки"]))
        if otchet["нарушений"] == 0:
            stroki.insert(1, "ЧЕКЛИСТ ВЫПОЛНЕН — нарушений нет")
        else:
            stroki.insert(1, "ЧЕКЛИСТ: есть долги качества (не блокиратор "
                             "пуша — закрываются партиями)")
        tekst = "\n".join(stroki)

    if args.out:
        pathlib.Path(args.out).write_text(tekst + "\n", encoding="utf-8")
        print(tekst[:2000])
    else:
        print(tekst[:4000])
    return 1 if (args.strict and otchet["нарушений"]) else 0


if __name__ == "__main__":
    sys.exit(main())
