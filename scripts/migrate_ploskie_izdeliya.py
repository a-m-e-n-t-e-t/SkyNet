#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция зон изделий на плоские файлы (запрос пользователя 2026-12-04:
«файлы изделий и их частей нужно переместить в 1 папку и автоматически
переименовать файлы (формат имени файла части <имя_изделия>_часть_<имя части>)»).

ЧТО ДЕЛАЕТ (одним прогоном; повторный прогон — пустой, идемпотентен):
  1) все карточки зон «реальные данные/изделия/**» и «работа и и/изделия/**»
     переносятся git mv в корень своей зоны (1 папка) с переименованием:
       • изделие: папка <подсистема>/<имя>/_index.md → файл <имя>.md;
       • часть/сборка (уровни 2–4): папка <подсистема>/<имя>/часть_<изделие>_<часть>/_index.md
         → файл <изделие>_часть_<часть>.md (формат запроса: имя файла части =
         <имя_изделия>_часть_<имя части>; корневое изделие — предок с типом
         «изделие»; имя части — стем папки без префикса «часть_<изделие>_»);
  2) классификатор компонентов (компоненты/<класс>/<имя>/) переносится в
     плоские файлы <имя>.md, а класс (композитные|мембраны|механические|
     термические|электромеханические|электронные — существовал только в пути,
     нигде в front matter) сохраняется машиночитаемым полем
     дополнительные.класс_компонента (F26: классификация — в карточке, не в
     навигации) + честное метаданные.обновлено = дата миграции;
  3) предок_путь обёрток §12.7 (вёл в папку предка) → плоский путь
     <зона>/<имя>.md (как у обёрток материалов/технологий);
  4) md-ссылки всех .md базы пересчитываются: цели в зонах изделий ведут на
     новые плоские файлы, относительные пути — от нового места источника
     (включая битые формы «<папка>/.md» и «<папка>.md» — приводятся к файлу);
  5) текстовые упоминания полных старых путей (папка/, папка/_index.md,
     папка/.md, папка.md, папка) заменяются на новые плоские пути.

Скрипт исторический (одноразовая миграция): пути и правила соответствуют
состоянию базы на 2026-12-04. После миграции скрипты-потребители обновлены
(см. коммит), списки/проблемы/реестры перегенерированы их генераторами.
"""
from __future__ import annotations

import os
import pathlib
import posixpath
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
ZONY = ("реальные данные/изделия", "работа и и/изделия")
DATA = "2026-12-04"
KLASSY = ("композитные", "мембраны", "механические", "термические",
          "электромеханические", "электронные")

# md-ссылки: путь допускает ПРОБЕЛЫ (зоны «реальные данные», «работа и и»),
# якорь #… после .md сохраняется; URL и корневые пути отсеиваются в zamenit
RE_MD = re.compile(r"\]\(([^)#\n]+?\.md)(#[^)\s]*)?\)")


def read_fm(path: pathlib.Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            try:
                return yaml.safe_load("\n".join(lines[1:i])) or {}
            except yaml.YAMLError:
                return {}
    return {}


def git(*args: str) -> None:
    subprocess.run(["git", "-c", "core.quotepath=false", *args],
                   cwd=ROOT, check=True, capture_output=True, text=True)


def main() -> int:
    # ── 1. карта переноса ──────────────────────────────────────────────────
    perenos: dict[str, str] = {}          # старый файл _index.md → новый файл
    po_papkam: dict[str, str] = {}         # старая папка карточки → новый файл
    po_id: dict[str, dict] = {}            # id → запись о карточке
    kartochki: list[dict] = []

    for zone in ZONY:
        for p in sorted((ROOT / zone).rglob("_index.md")):
            fm = read_fm(p)
            kartochki.append({"path": p,
                              "rel": p.relative_to(ROOT).as_posix(),
                              "fm": fm or {}, "stem": p.parent.name,
                              "zone": zone})
            if fm.get("id"):
                po_id.setdefault(str(fm["id"]), kartochki[-1])

    if not kartochki:
        print("плоские изделия: карточек _index.md в зонах нет — миграция уже проведена")
        return 0

    def koren(rec):
        cur, seen = rec, set()
        while cur is not None and str(cur["fm"].get("id")) not in seen:
            if cur["fm"].get("тип") == "изделие":
                return cur
            seen.add(str(cur["fm"].get("id")))
            cur = po_id.get(str(cur["fm"].get("родитель") or ""))
        return None

    voprosy: list[str] = []
    for rec in kartochki:
        zone = rec["zone"]
        if rec["fm"].get("тип") == "изделие":
            novoe = f"{zone}/{rec['stem']}.md"
        else:
            rp = koren(rec)
            if rp is None:
                voprosy.append(f"нет корневого изделия: {rec['rel']} "
                               f"({rec['fm'].get('id')})")
                continue
            rstem = rp["stem"]
            ost = rec["stem"]                    # часть_<изделие>_<имя>
            osnovanie = rstem.removesuffix("__ии")
            for pref in (f"часть_{rstem}_", f"часть_{osnovanie}_", "часть_"):
                if ost.startswith(pref):
                    ost = ost[len(pref):]
                    break
            novoe = f"{zone}/{rstem}_часть_{ost}.md"
        rec["novoe"] = novoe
        perenos[rec["rel"]] = novoe
        po_papkam[rec["path"].parent.relative_to(ROOT).as_posix()] = novoe

    if voprosy:
        print("ОШИБКИ карты переноса:")
        for v in voprosy:
            print("  !", v)
        return 1

    po_novym: dict[str, str] = {}
    for st, nov in perenos.items():
        if nov in po_novym:
            print(f"! коллизия имён: {nov} ← {st} и {po_novym[nov]}")
        po_novym[nov] = st
        if len(pathlib.Path(nov).name) > 80:
            print(f"! имя файла длиннее 80: {nov}")
    if len(po_novym) != len(perenos):
        return 1

    po_tipam = {}
    for rec in kartochki:
        po_tipam[rec["fm"].get("тип")] = po_tipam.get(rec["fm"].get("тип"), 0) + 1
    print("карта: {} файлов ({})".format(
        len(perenos), ", ".join(f"{k} {v}" for k, v in sorted(po_tipam.items()))))

    # ── 2. цель ссылки: старый путь → новый ────────────────────────────────
    def cel(T: str) -> str | None:
        """repo-относит. путь-цель старой базы → новый; None = не менялась.

        Формы: файл _index.md, папка, папка/, папка/.md, папка.md (две
        последние — реально встречавшиеся битые ссылки на папку карточки)."""
        k = T.rstrip("/")
        if k in perenos:
            return perenos[k]
        if k in po_papkam:
            return po_papkam[k]
        if T.endswith(".md"):
            b = T[:-3].rstrip("/")
            if b in po_papkam:
                return po_papkam[b]
        return None

    # ── 3. новые тексты всех .md базы ──────────────────────────────────────
    vse_md = [p for p in ROOT.rglob("*.md") if ".git/" not in str(p)]
    izmeneniya: dict[str, str] = {}        # путь (НОВЫЙ) → новый текст

    for p in vse_md:
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        nov_rel = perenos.get(rel, rel)
        src_old = str(pathlib.Path(rel).parent)             # старое место
        src_new = str(pathlib.Path(nov_rel).parent)         # новое место
        peremeshchen = rel != nov_rel
        nov_text = text

        # 3а. md-ссылки: цель — из СТАРОГО места источника; результат —
        # относительный путь от НОВОГО места (если двигались цель или источник)
        def zamenit(m: re.Match) -> str:
            t, anchor = m.group(1), m.group(2) or ""
            if t.lower().startswith(("http://", "https://", "/", "mailto:")):
                return m.group(0)
            cel_rel = posixpath.normpath(posixpath.join(src_old, t))  # noqa: B023 — src_old: zamenit вызывается в той же итерации (RE_MD.sub ниже)
            if cel_rel.startswith(".."):
                return m.group(0)                    # за пределами базы
            nov = cel(cel_rel)
            if nov is None and not peremeshchen:  # noqa: B023 — peremeshchen: zamenit вызывается в той же итерации (RE_MD.sub ниже)
                return m.group(0)
            nov = nov or cel_rel
            if nov.startswith("..") or nov.startswith("/"):
                return m.group(0)
            return f"]({os.path.relpath(nov, src_new)}{anchor})"  # noqa: B023 — src_new: zamenit вызывается в той же итерации (RE_MD.sub ниже)

        nov_text = RE_MD.sub(zamenit, text)

        # 3б. полные старые пути в тексте/YAML (предок_путь, «канонический
        # предок: …» и др.): глубокие папки первыми; голая папка — только с
        # защитой от совпадения-префикса (не заменяем «…asrg» внутри
        # «…asrg_2», «…asrg/что-то» и уже переписанных путей)
        for star in sorted(po_papkam, key=len, reverse=True):
            if star not in nov_text:
                continue
            nov = po_papkam[star]
            for forma in (star + "/_index.md", star + "/.md", star + ".md",
                          star + "/"):
                if forma in nov_text:
                    nov_text = nov_text.replace(forma, nov)
            nov_text = re.sub(re.escape(star) + r"(?![\w./\-])", nov, nov_text)

        # 3в. компоненты: класс из пути → дополнительные.класс_компонента
        m = re.match(r"^[^/]+/изделия/компоненты/([^/]+)/[^/]+/_index\.md$", rel)
        if m:
            klass = m.group(1)
            if klass not in KLASSY:
                print(f"! неизвестный класс компонентов: {klass} ({rel})")
                return 1
            nov_text = re.sub(r"^дополнительные:$",
                              f"дополнительные:\n  класс_компонента: {klass}",
                              nov_text, count=1, flags=re.M)
            # честное обновление: метаданные.обновлено = дата миграции
            nov_text = re.sub(r"^(\s*обновлено:)\s*\S+", rf"\1 '{DATA}'",
                              nov_text, count=1, flags=re.M)

        if nov_text != text:
            izmeneniya[nov_rel] = nov_text

    # ── 4. перенос и запись ───────────────────────────────────────────────
    for rec in kartochki:
        git("mv", rec["rel"], rec["novoe"])
    print(f"git mv: {len(kartochki)} файлов")

    for nov_rel, nov_text in izmeneniya.items():
        (ROOT / nov_rel).write_text(nov_text, encoding="utf-8")
    print(f"тексты переписаны: {len(izmeneniya)} файлов")

    # ── 5. пустые папки (git mv не убирает оставшиеся пустые каталоги) ────
    udaleno = 0
    for zone in ZONY:
        for d in sorted((x for x in (ROOT / zone).rglob("*") if x.is_dir()),
                        reverse=True):
            try:
                d.rmdir()
                udaleno += 1
            except OSError:
                pass
    print(f"пустых папок удалено: {udaleno}")
    print("миграция завершена; далее — обновление скриптов-потребителей и "
          "перегенерация списков/проблем/реестров их генераторами")
    return 0


if __name__ == "__main__":
    sys.exit(main())
