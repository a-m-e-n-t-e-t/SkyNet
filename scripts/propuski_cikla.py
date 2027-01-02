"""Парсер реестра временных пропусков подшагов единого цикла.

Запрос владельца 2027-01-01 (комментарий к промпту основного цикла,
issue №3375): механизм временного пропуска минимальных подшагов единого
цикла — чтобы очереди, которые не могут исполняться прямо сейчас (плановая
дата, ожидание решения владельца, ожидание ресурса), не блокировали
«Следующий шаг», но и не терялись (прецедент — «временный пропуск Orb»
записи 1 «нерешенные проблемы.md»).

Реестр — `проблемы/пропуски_цикла.md` (ручной; правила ведения — в шапке).
Формат строки: `| дата | подшаг | причина | условие возврата |`;
подшаг — id стадии (`B2`) или `стадия:подстрока очереди` (`B2: cas null`).
Исключение — С0: соизменения прежде контентных стадий (директива
2026-12-14), строки пропуска С0 парсером игнорируются (в сводку не попадают).

Потребитель — master_cycle.py (выбор «Следующего шага»: пропущенный подшаг
не выбирается, очередь остаётся видимой в трекере) и ediny_treker.py
(дайджест — счётчик и список). Механизм не закрывает очереди и не снимает
долги.
"""
from __future__ import annotations

import pathlib
import re

PUT_PROPUSKOV = pathlib.Path("проблемы/пропуски_цикла.md")
_ZAPRESHCHEN = {"С0", "C0"}     # С0 не пропускается (директива 2026-12-14);
                                # латинское C0 — страховка от набора в латинице
_STROKA_RE = re.compile(
    r"^\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*$")


def chitat_propuski(root: pathlib.Path) -> list[dict]:
    """Строки реестра пропусков → [{podshag, prichina, uslovie, data}].

    Файл отсутствует / заголовок без строк — пустой список (механизм
    нейтрален к базе без пропусков). Строки-разделители и шапка таблицы
    пропускаются; С0-строки отбрасываются (_ZAPRESHCHEN).
    """
    put = root / PUT_PROPUSKOV
    if not put.is_file():
        return []
    vyhod: list[dict] = []
    for ln in put.read_text(encoding="utf-8").splitlines():
        m = _STROKA_RE.match(ln.strip())
        if not m:
            continue
        data, podshag, prichina, uslovie = (x.strip() for x in m.groups())
        if data in ("", "дата") or set(data) <= {"-", ":"}:
            continue                                   # шапка/разделитель
        if podshag.split(":", 1)[0].strip().upper() in _ZAPRESHCHEN:
            continue                                   # С0 — не пропускается
        vyhod.append({"data": data, "podshag": podshag,
                      "prichina": prichina, "uslovie": uslovie})
    return vyhod


def propushen(stadia_id: str, ochered: str,
              propuski: list[dict]) -> dict | None:
    """Подходящая строка пропуска для (стадия, очередь) или None.

    Совпадение: подшаг = id стадии (целиком), либо `id:подстрока` —
    подстрока содержится в названии очереди (первая непустая очередь
    стадии, как их выдаёт master_cycle.sobrat_dannye).
    """
    for p in propuski:
        ps = p["podshag"]
        if ":" in ps:
            sid, _, khvost = ps.partition(":")
            if (sid.strip().upper() == stadia_id.upper()
                    and khvost.strip() in (ochered or "")):
                return p
        elif ps.strip().upper() == stadia_id.upper():
            return p
    return None


def stemy_propusheno(root: pathlib.Path, stadia_id: str) -> frozenset[str]:
    """Стемы карточек, поставленных на временный пропуск УРОВНЯ КАРТОЧКИ:
    строки реестра с подшагом «<стадия>: <стем>» (третья форма подшага —
    для очередей карточек, например очереди Б2 «новые опциональные поля»
    и «долг поиска»; запрос владельца 2027-01-01 — «механизм не был
    реализован до конца»). Сборщики очередей исключают такие карточки;
    очередь остаётся видимой в трекере без пропущенных карточек, долг не
    снимается. С0-строки отброшены chitat_propuski."""
    return frozenset(
        p["podshag"].split(":", 1)[1].strip()
        for p in chitat_propuski(root)
        if p["podshag"].split(":", 1)[0].strip().upper() == stadia_id.upper()
        and ":" in p["podshag"])
