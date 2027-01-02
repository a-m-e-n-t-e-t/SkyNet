"""HTTP-проверка ссылок карточек (link rot) — улучшение №18 «проблемы/
реестр_улучшений.md» (анализ Q-р2-4.2 / П6 / №6), 2027-01-02.

ВНЕ CI (по условию реестра): запуск вручную/сессией по потребности —
еженедельный батч 100–200 URL. Сбор URL — из тел всех карточек
(https?://…; полный перечень, детерминированный порядок). Проверка —
HEAD с fallback GET (многие хосты отвечают 405 на HEAD); белый список
403-доменов (защиты Cloudflare и аналоги — 403/429/503 от них помечается
«защита», не «бито» — прецеденты: ggbearings.com, globalspec.com).
Ошибки сети (DNS/timeout) — «недоступен». Артефакт — stdout (--json);
файлы не пишутся (артефакты — воркфлоу; здесь только отчёт сессии).

CLI:
  python3 scripts/proverka_ssylok.py [--limit N] [--json] [корень]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

# домены, чьи 403/429/501/503 — защита от ботов, не битая ссылка
# (прецеденты сессий 2026-12-31/2027-01-01: GGB и GlobalSpec заблокировали
# автоматический фетч при живой странице в браузере)
BELII_SPISOK_403 = {
    "ggbearings.com", "globalspec.com", "agilent.com", "scribd.com",
    "sciencedirect.com", "link.springer.com", "pubs.aip.org",
    "pubs.acs.org", "journals.sagepub.com", "researchgate.net",
}
URL_RE = re.compile(r"https?://[^\s)\]»\"'>]+")
TIMEOUT = 10
UA = "SkyNet-link-rot-check/1.0 (repo: a-m-e-n-t-e-t/SkyNet)"


def sobrat_ssylok(root: pathlib.Path) -> dict[str, list[str]]:
    """URL → отсортированный список карточек (repo-относительные пути)."""
    from baza import Baza  # noqa: PLC0415 — единый скан базы
    b = Baza(root)
    karta: dict[str, list[str]] = {}
    for c in b.cards:
        for m in URL_RE.finditer(c["text"] or ""):
            url = m.group(0).rstrip(".,;")
            karta.setdefault(url, []).append(c["rel"])
    return {u: sorted(set(v)) for u, v in sorted(karta.items())}


def proverit_url(url: str) -> str:
    """HEAD → при 405/403-подобных — GET; вердикт: ok / защита / бито /
    недоступен / редирект."""
    dom = url.split("/", 3)[2].lower() if url.count("/") >= 3 else ""
    zash = any(dom == d or dom.endswith("." + d) for d in BELII_SPISOK_403)
    zagolovki = {"User-Agent": UA, "Accept": "*/*"}
    zaprosy = ("HEAD", "GET")
    prichina_seti = ""
    posledniy = ""
    for metod in zaprosy:
        try:
            zap = urllib.request.Request(url, headers=zagolovki, method=metod)
            with urllib.request.urlopen(zap, timeout=TIMEOUT) as otv:
                if 200 <= otv.status < 400:
                    return "ok"
                posledniy = str(otv.status)
        except urllib.error.HTTPError as e:
            posledniy = str(e.code)
            if e.code == 405:
                continue            # HEAD не поддержан — пробуем GET
            if e.code in (403, 429, 501, 503):
                return "защита" if zash else "запрещено"
            if e.code in (301, 302, 303, 307, 308):
                return "редирект"
            break
        except (OSError, urllib.error.URLError, ValueError) as e:
            posledniy = "недоступен"
            prichina_seti = type(e).__name__
            break
    if posledniy == "недоступен":
        return f"недоступен ({prichina_seti})"
    return f"бито ({posledniy})"


def main() -> int:
    ap = argparse.ArgumentParser(
        description="HTTP-проверка ссылок карточек (link rot), вне CI — "
                    "улучшение №18 «проблемы/реестр_улучшений.md»")
    ap.add_argument("--limit", type=int, default=150,
                    help="батч URL за прогон (реестр: 100–200)")
    ap.add_argument("--json", action="store_true", help="JSON в stdout")
    ap.add_argument("koren", nargs="?",
                    help="корень базы (по умолчанию — родитель scripts/)")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve() if args.koren else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    karta = sobrat_ssylok(root)
    urls = list(karta)[:args.limit]
    itog: list[dict] = []
    for u in urls:
        verdikt = proverit_url(u)
        itog.append({"url": u, "verdikt": verdikt,
                     "kartochki": karta[u]})
    svodka: dict[str, int] = {}
    for x in itog:
        osnova = x["verdikt"].split(" (")[0]
        svodka[osnova] = svodka.get(osnova, 0) + 1
    if args.json:
        print(json.dumps({"svodka": svotka_ok(svodka),
                          "vsego_url_v_baze": len(karta),
                          "provereno": len(itog),
                          "rezultaty": itog},
                         ensure_ascii=False, indent=1))
        return 0
    print(f"Проверено {len(itog)} из {len(karta)} URL "
          f"(батч --limit {args.limit}); сводка:")
    for k in sorted(svodka):
        print(f"  {k}: {svodka[k]}")
    bitye = [x for x in itog if x["verdikt"].startswith("бито")]
    if bitye:
        print("Битые ссылки:")
        for x in bitye:
            print(f"  [{x['verdikt']}] {x['url']} ← {', '.join(x['kartochki'])}")
    return 0


def svotka_ok(sv: dict) -> dict:
    """Ключи сводки латиницей snake_case (конвенция У2)."""
    zameny = {"ok": "ok", "защита": "zashchita", "запрещено": "zapreshcheno",
              "редирект": "redirect", "недоступен": "nedostupen", "бито": "bito"}
    out = {}
    for k, v in sv.items():
        kluch = k.split(" (")[0]           # «недоступен (URLError)» → недоступен
        for ru, la in zameny.items():
            if kluch.startswith(ru):
                kluch = la + kluch[len(ru):]
        out[kluch] = out.get(kluch, 0) + v
    return out


if __name__ == "__main__":
    sys.exit(main())
