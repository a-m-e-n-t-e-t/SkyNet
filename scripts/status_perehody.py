#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — контроль переходов статусов карточек по git-истории.

Улучшение 2 «проблемы/реестр_улучшений.md» («Скриптовой контроль переходов
статусов карточек (детект нелегальных переходов по git-истории поля)»,
анализ/2026-12-10_анализ_полного_прочтения.md, Б13): реализация §2.14
единого алгоритма — таблицы переходов («переходы, не указанные в таблице, —
запрещены»: назад / скип звена / значение вне цепочки — маскировка
качества статусом без работы, анти-паттерн раздела 9).

Машины состояний — konstanty.py: PEREHODY_STATUSOV (§2.14, 1:1 таблице):
  1. реальные данные/материалы, поле «статус»:
     пустой_шаблон → извлечено → верифицировано → оптимизировано
  2. фантастические данные/модели, поле «статус_реальности»:
     canon → canon_realizable → real
  3. результаты/модели (реализации), поле «версия»:
     реальная → ии-улучшенная
  Зона «реальные данные/изделия» машиной НЕ покрыта (анализ 2026-12-22 —
  konstanty.py: имя «статус» в изделиях носит и метаданные.статус, и
  полнота_состава.статус с одинаковым отступом — pickaxe-регулярка не
  различает вложенные поля; конвенция «пустой_шаблон» заглушек изделий
  закреплена шаблоном и алгоритмом §3.2 без машины состояний).

Метод. pickaxe `git log --reverse -G"<строка поля>" -p`: коммит матчится,
если в его diff добавлена/удалена строка `поля: значение` (любое изменение
значения поля — добавление+удаление строк — матчится всегда; правки тела
без поля значения не меняют). Pickaxe сверяет регулярное выражение со
строкой диффа БЕЗ знака +/- — якорь «^[ \t]*поля:» ловит и добавленные,
и удалённые строки (контекстных строк нет: --unified=0). Для каждой
пары (коммит, файл) берётся ПОСЛЕДНЯЯ добавленная строка поля в диффе
= значение на коммите; файлы без добавленной строки (контекстные правки
того же коммита) не пишутся. Хронология значений файла сравнивается с
цепочкой: легален ТОЛЬКО переход на следующее звено (индекс +1). Рождение
файла со значением — начальное состояние (перехода нет, не нарушение);
удаление файла / исчезновение поля — конец слежения (не нарушение;
отсутствие обязательного поля ловит check_cards.py). Слияния git log -p
по умолчанию пропускает — линейная история несёт все правки.

Запуск: python3 scripts/status_perehody.py [КОРЕНЬ] [--после ХЕШ]
  КОРЕНЬ по умолчанию — родитель scripts/ (репозиторий базы);
  --после ХЕШ — контролировать только коммиты после ХЕША (диапазон
  ХЕШ..HEAD): для проверки партии сессии (история до ХЕША уже проверена
  ранее; файлы, рождённые до ХЕША, входят в слежение со состояния на ХЕШЕ).
Выход: 0 — нелегальных переходов нет; 1 — есть (полный список в выводе);
2 — ошибка окружения (не репозиторий / нет git). Аудит диагностический:
сессия запускает вручную (полный проход по истории — секунды; в префлайт
партии и CI не включён — тройка блокирующих префлайта остаётся прежней;
критерий приёмки §6.6 (а) — вычислимо).
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from konstanty import PEREHODY_STATUSOV  # noqa: E402 — путь скрипта

ZAPIS = "\x01"  # маркер начала записи коммита в --format
RAZDEL = "\x02"  # разделитель полей записи коммита


def _git(koren: pathlib.Path, *args: str) -> bytes:
    """Вывод git-команды в репозитории (пустые байты при ошибке)."""
    zap = subprocess.run(["git", "-C", str(koren), *args],
                         check=False,  # PLW1510: код возврата обрабатывается вручную
                         capture_output=True)
    return zap.stdout if zap.returncode == 0 else b""


def _znachenie(syroe: str) -> str | None:
    """Значение из правой части YAML-строки «поле: значение».

    Кавычки снимаются; хвостовой комментарий «# …» — только вне кавычек;
    пустое значение — None (нет поля = не отслеживаем).
    """
    syroe = syroe.strip()
    if not syroe or syroe.startswith("#"):
        return None
    if syroe[0] in ("'", '"'):
        kon = syroe.find(syroe[0], 1)
        if kon < 1:
            return None
        return syroe[1:kon].strip()
    return syroe.split("#", 1)[0].strip() or None


def sobrat_istoriyu(koren: pathlib.Path, zona: str, pole: str
                    ) -> dict[str, list[tuple[str, str, str, str]]]:
    """История поля: файл → [(полный хеш, короткий, дата, значение)].

    Только события, изменившие строку поля (pickaxe); реверс-хронология
    (--reverse) задаёт порядок переходов. Полная история — фильтр
    диапазона (--после) применяется к парам переходов ниже: состояние
    ДО границы известно, переход через границу проверяется.
    """
    shablon = rf"^[ \t]*{re.escape(pole)}:"
    vyhod = _git(koren, "-c", "core.quotePath=false", "log", "--reverse",
                 "--no-renames", "--date=short",
                 f"--format={ZAPIS}%H{RAZDEL}%h{RAZDEL}%ad",
                 f"-G{shablon}", "-p", "--unified=0", "--", zona)
    istoriya: dict[str, list[tuple[str, str, str, str]]] = {}
    kommit: tuple[str, str, str] | None = None
    fail: str | None = None          # текущий файл диффа
    kandidat: str | None = None       # последняя добавленная строка поля
    udalyon = False                   # файл удалён в этом диффе

    def _zapis_sobytiya() -> None:
        """Закрыть текущий (коммит, файл): запись или удаление."""
        nonlocal fail, kandidat, udalyon
        if kommit is None or not fail:
            fail, kandidat, udalyon = None, None, False
            return
        if udalyon:
            istoriya.pop(fail, None)   # удаление файла — конец слежения
        elif kandidat is not None:
            znach = _znachenie(kandidat)
            if znach is None:
                istoriya.pop(fail, None)  # поле пусто/повреждено — конец
            else:
                istoriya.setdefault(fail, []).append(
                    (kommit[0], kommit[1], kommit[2], znach))
        fail, kandidat, udalyon = None, None, False

    for stroka in vyhod.decode("utf-8", "replace").splitlines():
        if stroka.startswith(ZAPIS):
            _zapis_sobytiya()          # новый коммит — закрыть предыдущий
            chasti = stroka[1:].split(RAZDEL)
            if len(chasti) == 3:
                kommit = (chasti[0], chasti[1], chasti[2])
            continue
        if stroka.startswith("diff --git "):
            _zapis_sobytiya()          # новый файл диффа — закрыть прежний
            continue
        if stroka.startswith("+++ b/"):
            fail = stroka[6:].strip()
            continue
        if stroka.startswith("+++ /dev/null"):
            udalyon = True
            continue
        if stroka.startswith("--- a/") or stroka.startswith("--- /dev/null"):
            continue                   # источник диффа — не нужен
        if stroka.startswith("@@") or stroka.startswith("\\"):
            continue                   # маркеры ханка/«no newline»
        if stroka.startswith(("+++", "---")):
            continue
        if stroka.startswith("+"):
            m_stroka = re.match(
                rf"\+[ \t]*{re.escape(pole)}:[ \t]*(.*)$", stroka)
            if kommit and fail and m_stroka:
                kandidat = m_stroka.group(1)   # правая часть «поля: значение»
            continue
        # контекстные/удалённые строки значения не меняют
    _zapis_sobytiya()                  # закрыть последний файл последнего коммита
    return istoriya


def proverit_perehody(istoriya: dict[str, list[tuple[str, str, str, str]]],
                      tsep: tuple[str, ...],
                      novye: set[str] | None = None
                      ) -> list[tuple[str, str, str, str, str]]:
    """Нелегальные переходы файла: (файл, коммит1, коммит2, было, стало).

    Легален только переход на следующее звено цепочки (индекс +1);
    назад, скип и значения вне цепочки — нарушения. novye — множество
    полных хешей нового диапазона (--после): проверяются только пары,
    у которых НОВЫЙ коммит в диапазоне (переход через границу виден,
    состояние до границы известно из полной истории); None — все пары.
    """
    narusheniya: list[tuple[str, str, str, str, str]] = []
    indeksy = {znach: i for i, znach in enumerate(tsep)}
    for fail in sorted(istoriya):
        sobytiya = istoriya[fail]
        for preved, tek in zip(sobytiya, sobytiya[1:]):
            if preved[3] == tek[3]:
                continue               # значение не менялось (контекстный коммит)
            if novye is not None and tek[0] not in novye:
                continue               # переход до границы — уже проверено ранее
            if preved[3] not in indeksy:
                vid = "значение вне машины состояний"
            elif tek[3] not in indeksy:
                vid = "новое значение вне машины состояний"
            elif indeksy[tek[3]] != indeksy[preved[3]] + 1:
                vid = ("назад" if indeksy[tek[3]] < indeksy[preved[3]]
                       else "скип звена")
            else:
                continue               # легальный переход
            narusheniya.append(
                (fail, preved[1], tek[1], preved[3], f"{tek[3]} — {vid}"))
    return narusheniya


def main() -> int:
    argv = sys.argv[1:]
    diapazon = None
    poz = []                            # позиционные аргументы (КОРЕНЬ)
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--после" and i + 1 < len(argv):
            diapazon = argv[i + 1] + "..HEAD"
            i += 2
            continue
        if a.startswith("--после="):
            diapazon = a.split("=", 1)[1].strip() + "..HEAD"
            i += 1
            continue
        if a == "--после":               # значение не передано
            print("! --после требует хеш коммита")
            return 2
        if not a.startswith("--"):
            poz.append(a)
        i += 1
    koren = pathlib.Path(poz[0]).resolve() if poz else \
        pathlib.Path(__file__).resolve().parent.parent
    if not (koren / ".git").exists():
        print(f"! {koren} — не репозиторий git (контроль по истории невозможен)")
        return 2
    if not _git(koren, "rev-parse", "--git-dir"):
        print("! git-история не читается")
        return 2

    vsego_narusheniy = 0
    novye = None
    if diapazon:
        granitsa = diapazon.split("..")[0]
        polnyi = _git(koren, "rev-parse", "--verify", granitsa + "^{commit}")
        if not polnyi:
            print(f"! хеш {granitsa} не резолвится — диапазон не задан")
            return 2
        novye = set(_git(koren, "rev-list", granitsa + "..HEAD")
                    .decode("utf-8", "replace").split())
    for (zona, pole), tsep in sorted(PEREHODY_STATUSOV.items()):
        istoriya = sobrat_istoriyu(koren, zona, pole)
        narusheniya = proverit_perehody(istoriya, tsep, novye)
        rozhdeny = sum(1 for s in istoriya.values() if s)
        perehody = sum(1 for s in istoriya.values()
                        for a, b in zip(s, s[1:])
                        if a[3] != b[3]
                        and (novye is None or b[0] in novye))
        legal = perehody - len(narusheniya)
        print(f"== {zona} | поле «{pole}» ==")
        print(f"   файлов в слежении: {rozhdeny}; переходов значения: "
              f"{perehody} (легальных {legal}, нелегальных {len(narusheniya)})")
        for fail, k1, k2, bylo, stalo in narusheniya:
            print(f"   ! {fail}: {k1} → {k2}: «{bylo}» → «{stalo}»")
        vsego_narusheniy += len(narusheniya)

    print()
    if vsego_narusheniy:
        print(f"ИТОГО нелегальных переходов: {vsego_narusheniy} — "
              f"машина состояний §2.14 нарушена (устранить и зафиксировать)")
        return 1
    print("ИТОГО нелегальных переходов: 0 — машина состояний §2.14 соблюдена "
          "(все переходы смежные, вперёд по цепочке)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
