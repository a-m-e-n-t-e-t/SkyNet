#!/usr/bin/env python3
"""Подбор CAS-номеров для карточек материалов через Wikipedia REST API.

Скрипт-помощник миграции cas (директива шаблона v10.3+: cas обязателен).
Запрашивает HTML английской Wikipedia по названию и ищет CAS-номер
в infobox (рядом с подписью «CAS Number»). Ничего не пишет в базу —
только отчёт JSON на stdout.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
import urllib.parse

REST = "https://en.wikipedia.org/api/rest_v1/page/html/"
UA = "SkyNet-base/1.0 (cas research)"

# CAS-номер не далее ~300 символов после подписи «CAS» (infobox)
RE_AFTER = re.compile(r"CAS[\s\S]{0,300}?(\d{2,7}-\d{2}-\d)\b")
# «CAS» не далее ~120 символов ПЕРЕД номером (ссылка PubChem и т.п.)
RE_BEFORE = re.compile(r"(\d{2,7}-\d{2}-\d)\b[\s\S]{0,120}?CAS")
RE_VALIDATE = re.compile(r"^\d{2,7}-\d{2}-\d$")


def page_html(title: str) -> str:
    """HTML страницы через curl (urllib блокируется 403 на этом IP)."""
    url = REST + urllib.parse.quote(title.replace(" ", "_"), safe="")
    out = subprocess.run(
        ["curl", "-s", "-m", "25", "--compressed", "-H", f"User-Agent: {UA}",
         url], capture_output=True, check=True).stdout
    return out.decode("utf-8", "replace")


def find_cas(html: str) -> list[str]:
    out: list[str] = []
    for rx in (RE_AFTER, RE_BEFORE):
        for m in rx.finditer(html):
            v = m.group(1)
            if RE_VALIDATE.match(v) and v not in out:
                out.append(v)
    return out


def main(pairs_json: str) -> None:
    """pairs_json: [{'stem': 'aluminum', 'title': 'Aluminium'}, ...]"""
    pairs = json.loads(pairs_json)
    res = {}
    for p in pairs:
        try:
            cas = find_cas(page_html(p["title"]))
            res[p["stem"]] = {"title": p["title"], "cas": cas,
                              "ok": len(cas) > 0}
        except Exception as e:  # noqa: BLE001
            res[p["stem"]] = {"title": p["title"], "cas": [], "error": str(e)}
        time.sleep(1.2)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "[]")
