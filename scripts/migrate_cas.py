#!/usr/bin/env python3
"""Миграция поля cas в карточки материалов (директива шаблона, 2026-12-03).

Шаблон v10.3+ требует поле cas (CAS-номер при наличии) и предписывает:
«при нахождении CAS-номер — изменить значение поля (id) и переименовать
файл». Скрипт:
1. вставляет строку `cas: …` сразу после `id: material_…`;
2. при наличии CAS: меняет id на `material_<cas>`, переименовывает файл
   `<stem>.md` → `<cas>.md`;
3. обновляет ссылки по всей базе:
   - пути `материалы/<stem>.md` → `материалы/<cas>.md`;
   - полные id `material_<stem>` → `material_<cas>` (по границам id:
     символы id — буквы/цифры/дефис/подчёркивание).

Формат mapping.json:
[
  {"stem": "aluminum", "cas": "7429-90-5", "comment": "алюминий (элемент)"},
  {"stem": "ss_316l", "reason": "сплав — единого CAS-номера нет"}
]
В коммит идёт только готовый результат; отчёт — на stdout.
"""
from __future__ import annotations

import json
import pathlib
import re
import shutil
import sys

KOREN = pathlib.Path(__file__).resolve().parent.parent
MAT = KOREN / "реальные данные" / "материалы"
RE_ID = re.compile(r"^id:\s*material_(?P<stem>[^\s#]+)\s*(?P<komment>#.*)?$",
                   re.MULTILINE)
# символы id: буквы, цифры, дефис, подчёркивание
GR = r"[A-Za-z0-9_-]"


def kartochki_vse() -> list[pathlib.Path]:
    return [p for p in KOREN.rglob("*.md")
            if ".git" not in p.parts and "проблемы" not in p.parts]


def migratsiya(mapping_path: str, dry: bool = False,
               refs_only: bool = False) -> None:
    mapping = json.loads(pathlib.Path(mapping_path).read_text(encoding="utf-8"))
    pereimenovanija: dict[str, str] = {}   # stem → cas
    stat = {"cas": 0, "null": 0}

    if refs_only:
        # восстановительный режим: карточки уже мигрированы, правим только
        # ссылки (BOM «материал: <стем>», пути, id) по mapping без записи карточек
        for item in mapping:
            if item.get("cas") and not item.get("keep_name"):
                pereimenovanija[item["stem"]] = item["cas"]
        _obnovit_ssylki(pereimenovanija)
        print(f"[refs-only] обновлены ссылки для {len(pereimenovanija)} стемов")
        return

    for item in mapping:
        stem = item["stem"]
        put = MAT / f"{stem}.md"
        text = put.read_text(encoding="utf-8")
        m = RE_ID.search(text)
        if not m or m.group("stem") != stem:
            raise SystemExit(f"ОШИБКА: id в {stem}.md не material_{stem}")
        cas = item.get("cas")
        komment = item.get("comment") or item.get("reason") or ""
        keep_name = bool(item.get("keep_name"))

        if cas:
            nov_stroka = (f"cas: '{cas}'"
                          + (f"   # {komment}" if komment else ""))
            stat["cas"] += 1
            if not keep_name:
                pereimenovanija[stem] = cas
            # id-строка → material_<cas> (при keep_name id сохраняет имя —
            # CAS-дубликат между маркой и канонической карточкой);
            # cas-строка вставляется следом
            id_znach = cas if not keep_name else m.group("stem")
            text = text[:m.start()] + f"id: material_{id_znach}" + "\n" + \
                nov_stroka + text[m.end():]
        else:
            nov_stroka = (f"cas: null"
                          + (f"   # {komment}" if komment else ""))
            stat["null"] += 1
            zamena = m.group(0).rstrip()
            text = text[:m.start()] + zamena + "\n" + nov_stroka + \
                text[m.end():]

        if dry:
            print(f"[dry] {stem}: {nov_stroka}")
            continue
        novy_put = put
        if cas and not keep_name:
            novy_put = MAT / f"{cas}.md"
            if novy_put.exists():
                raise SystemExit(f"ОШИБКА: {novy_put} уже существует")
        novy_put.write_text(text, encoding="utf-8")
        if cas and novy_put != put:
            put.unlink()

    if pereimenovanija and not dry:
        _obnovit_ssylki(pereimenovanija)

    print(f"Итог: cas присвоен {stat['cas']}, null с причиной {stat['null']}")
    if pereimenovanija:
        print(f"Переименований: {len(pereimenovanija)}")
    if dry:
        print("[dry-run: изменения не записаны]")


def _obnovit_ssylki(pereimenovanija: dict[str, str]) -> None:
    """Правка ссылок по всей базе для переименованных стемов.

    Три формы ссылок:
    - пути `материалы/<stem>.md` → `материалы/<cas>.md`;
    - полные id `material_<stem>` → `material_<cas>` (границы id);
    - значения BOM-front matter `материал: <stem>` (§12.6) — их отслеживает
      sync_materials.py (walk_struct_refs: материалы_частей,
      материалы_для_процесса, наследуемые_материалы) — без правки
      синхронизация создаст заглушки по старым именам.
    """
    # символы id: буквы, цифры, дефис, подчёркивание
    gr = r"[A-Za-z0-9_-]"
    zameny_path = [(f"материалы/{stem}.md", f"материалы/{cas}.md")
                   for stem, cas in pereimenovanija.items()]
    zameny_id = [(re.compile(rf"(?<!{gr})material_{re.escape(stem)}(?!{gr})"),
                  f"material_{cas}")
                 for stem, cas in pereimenovanija.items()]
    zameny_bom = [
        (re.compile(rf"^(\s*(?:-\s*)?материал:\s*)(material_)?{re.escape(stem)}(\s*(?:#.*)?)$",
                    re.MULTILINE),
         (lambda mm, cas=cas: mm.group(1)
          + (f"material_{cas}" if mm.group(2) else cas) + mm.group(3)))
        for stem, cas in pereimenovanija.items()]
    izmeneno = 0
    for p in kartochki_vse():
        t = p.read_text(encoding="utf-8")
        t0 = t
        for st, nov in zameny_path:
            if st in t:
                t = t.replace(st, nov)
        for rx, nov in zameny_id:
            t = rx.sub(nov, t)
        for rx, zamena in zameny_bom:
            t = rx.sub(zamena, t)
        if t != t0:
            p.write_text(t, encoding="utf-8")
            izmeneno += 1
    print(f"Ссылки (пути/id/BOM) обновлены в {izmeneno} файлах")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    migratsiya(sys.argv[1], dry="--dry" in sys.argv,
               refs_only="--refs-only" in sys.argv)
