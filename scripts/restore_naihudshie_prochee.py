#!/usr/bin/env python3
"""Предпросмотр/применение восстановления наихудших значений — класс
«прочее» (простые диапазоны в комментариях без паттернов v6-канона/
середины/анизотропии/пересчёта/зависит-от-условий — их очереди
остаются сессии). Строгие условия:
  1) значение — одиночное число, без маркера «наихудшее»;
  2) комментарий содержит РОВНО ОДИН диапазон A–B;
  3) класс комментария «прочее» (по паттернам fond_bazy);
  4) значение = конец или середина (±5 %) диапазона — диапазон
     согласован со значением (не температуры измерения, не чужие
     единицы);
  5) разброс < ×30;
  6) температурные поля (Tmin/Tmax/Tпл): механическая замена ТОЛЬКО
     когда значение уже равно наихудшему концу (иначе семантика
     «рабочего диапазона-конверта» не отличима от разброса предела —
     сессия решает вручную).
Режим: --preview | --apply. Миграция одноразовая (правила 9.1):
после выполнения — таблица «Исторические» scripts/README.md.
"""
import re
import sys
import pathlib

ROOT = pathlib.Path('/home/z/my-project/skynet')
sys.path.insert(0, str(ROOT / 'scripts'))
from konstanty import NAIHUDSHIE_NAPRAVLENIYA  # noqa

ZONA = ROOT / 'реальные данные' / 'материалы'
RE_DIAP = re.compile(
    r"(?<![\w.\-])(-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?\s*"
    r"(?:[–—…]|-{1,2}|\.\.)\s*"
    r"-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)(?![\w.\-])")
NUM = r"-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?"
# паттерны классов — копия fond_bazy._KLASSY_KOMMENTARIYA (историческая
# миграция: копия стабилизирует поведение)
_KLASSY = (
    ("анизотропия", re.compile(r"(ан|раз)н?изотроп|⊥|∥|ab-плоск|ось c", re.I)),
    ("пересчёт", re.compile(r"пересч[её]т|корреляци|интерполяц|≈", re.I)),
    ("v6-канон", re.compile(r"диапазон\s+\d|v6:\s*одно\s+значение", re.I)),
    ("середина", re.compile(r"\bсередин|\bсредн", re.I)),
    ("зависит-от-условий",
     re.compile(r"зависит|по состояни|по типам|по марк|от чистоты|"
                r"от обработки|от плотности|от температуры", re.I)),
)
TEMP_POLYA = {"минимальная_рабочая_температура_C",
              "максимальная_рабочая_температура_C",
              "температура_плавления_C"}
# вето сессии (протокол анализа): steel_4140 удлинение — диапазон
# «11–26 (все состояния)» из makeitfrom СПАНОВИТ нескольких состояний
# (закалённые), база карточки — отожжённая (25,7); механическая замена
# на 11 смешала бы состояния — сессия правит вручную пометкой
VETO = {("steel_4140.md", "относительное_удлинение_pct")}


def klass(cmt: str) -> str:
    for name, rex in _KLASSY:
        if rex.search(cmt):
            return name
    return "прочее"


def fl(s):
    return float(s.replace(' ', '').replace(',', '.'))


def fmt(x):
    if x == int(x):
        return str(int(x))
    s = repr(x)
    if 'e' in s or 'E' in s:
        mant, ex = s.replace('E', 'e').split('e')
        if '.' not in mant:
            mant += '.0'
        return f'{mant}e{ex}'
    return s


def blizko(v, x, dolya=0.05):
    """v ≈ x в пределах dolya (5 % по умолчанию, концы — 2 %)."""
    return abs(v - x) <= dolya * max(abs(x), abs(v), 1e-300)


def main():
    rezhim = sys.argv[1] if len(sys.argv) > 1 else '--preview'
    izmen, pomety, propusk = [], [], []
    for path in sorted(ZONA.glob('*.md')):
        text = path.read_text(encoding='utf-8')
        m = re.match(r'^---\n(.*?)\n---', text, re.S)
        if not m:
            continue
        novy = text
        for ln in m.group(1).split('\n'):
            mm = re.match(r'^(\s+)([\wа-яёА-ЯЁ_]+)\s*:\s*(.*)$', ln)
            if not mm:
                continue
            pole = mm.group(2)
            if pole not in {k.split('.', 1)[1] for k in NAIHUDSHIE_NAPRAVLENIYA}:
                continue
            rest = mm.group(3)
            q, cpos = None, -1
            for j, ch in enumerate(rest):
                if q:
                    if ch == q:
                        q = None
                elif ch in ('"', "'"):
                    q = ch
                elif ch == '#':
                    cpos = j
                    break
            if cpos < 0:
                continue
            val = rest[:cpos].strip().strip('"\'').strip()
            cmt = rest[cpos + 1:].strip()
            if (path.name, pole) in VETO:
                propusk.append((path.name, pole, 'вето сессии (смешение состояний)'))
                continue
            if 'наихудш' in cmt.lower() or val.startswith('не заполняется'):
                continue
            try:
                v = fl(val)
            except ValueError:
                continue
            if klass(cmt) != 'прочее':
                continue
            diapy = list(RE_DIAP.finditer(cmt))
            if len(diapy) != 1:
                continue
            g = diapy[0].group(1).strip()
            dm = re.match("^(" + NUM + r")\s*(?:[–—…]|-{1,2}|\.\.)\s*(" + NUM + r")$", g)
            if not dm:
                continue
            a_s, b_s = dm.group(1), dm.group(2)
            try:
                a, b = fl(a_s), fl(b_s)
            except ValueError:
                continue
            # (4) значение согласовано с диапазоном: конец (±2 %) или середина (±5 %)
            mid = (a + b) / 2
            konec = blizko(v, a, 0.02) or blizko(v, b, 0.02)
            seredin = blizko(v, mid, 0.05)
            if not (konec or seredin):
                propusk.append((path.name, pole,
                                f'значение {val} вне связи с {a_s}–{b_s}'))
                continue
            razbros = max(abs(a), abs(b)) / max(min(abs(a), abs(b)), 1e-300)
            if razbros >= 30:
                propusk.append((path.name, pole, f'разброс ×{razbros:.0f}'))
                continue
            key = next(k for k in NAIHUDSHIE_NAPRAVLENIYA if k.endswith('.' + pole))
            napr = NAIHUDSHIE_NAPRAVLENIYA[key]
            if napr == 'мин':
                worst, nazvanie = min(a, b), 'минимум'
            elif napr == 'макс':
                worst, nazvanie = max(a, b), 'максимум'
            else:  # КТР — максимум по модулю, знак сохраняется
                worst = a if abs(a) >= abs(b) else b
                nazvanie = 'максимум по модулю'
            # (6) температурные поля: только пометка «уже наихудшее»
            # (конверт-диапазоны неразличимы механически)
            if pole in TEMP_POLYA and not blizko(v, worst, 0.02):
                propusk.append((path.name, pole,
                                f'температура: {val} — не наихудший конец '
                                f'{a_s}–{b_s} (конверт?)'))
                continue
            nov_cmt = (f'{cmt.rstrip(".")} — наихудшее ({nazvanie}) диапазона '
                       f'{a_s}–{b_s}: {fmt(worst)} — правило наихудших '
                       f'значений 2026-12-20')
            if blizko(v, worst, 0.02):
                pomety.append((path.name, pole, val))
                novaya = f'{mm.group(1)}{pole}: {val}   # {nov_cmt}'
            else:
                izmen.append((path.name, pole, val, fmt(worst), cmt[:60]))
                novaya = f'{mm.group(1)}{pole}: {fmt(worst)}   # {nov_cmt}'
            staraya = ln
            novy = novy.replace(staraya + '\n', novaya + '\n', 1)
        if rezhim == '--apply' and novy != text:
            path.write_text(novy, encoding='utf-8')
    print(f'Заменить: {len(izmen)}; пометить (уже наихудшее): {len(pomety)}; '
          f'пропуски: {len(propusk)}')
    for it in izmen:
        print(f'  CHANGE {it[0]} [{it[1]}]: {it[2]} → {it[3]} | {it[4]}')
    for it in pomety:
        print(f'  MARK   {it[0]} [{it[1]}]: {it[2]} — уже наихудшее')
    for it in propusk[:80]:
        print(f'  SKIP   {it[0]} [{it[1]}]: {it[2]}')
    if rezhim == '--apply':
        print('ПРИМЕНЕНО')


if __name__ == '__main__':
    main()
