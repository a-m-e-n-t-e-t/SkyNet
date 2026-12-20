#!/usr/bin/env python3
"""Предпросмотр/применение восстановления наихудших значений — класс
«середина/среднее» (значение поля = середина ЕДИНСТВЕННОГО диапазона в
комментарии). Строгие условия:
  1) значение — одиночное число, без маркера «наихудшее»;
  2) комментарий содержит РОВНО ОДИН диапазон A–B;
  3) комментарий несёт «середин»/«средн»;
  4) |value − mid(A,B)| ≤ 5 % (единицы согласованы или близки);
  5) разброс < ×30.
Режим: --preview | --apply.
"""
import re, sys, pathlib

ROOT = pathlib.Path('/home/z/my-project/skynet')
sys.path.insert(0, str(ROOT / 'scripts'))
from konstanty import NAIHUDSHIE_NAPRAVLENIYA  # noqa

ZONA = ROOT / 'реальные данные' / 'материалы'
RE_DIAP = re.compile(
    r"(?<![\w.\-])(-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?\s*"
    r"(?:[–—…]|-{1,2}|\.\.)\s*"
    r"-?\d[\d ]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)(?![\w.\-])")
RE_SRED = re.compile(r"\bсередин|\bсредн", re.I)
NUM = r"-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?"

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

def main():
    rezhim = sys.argv[1] if len(sys.argv) > 1 else '--preview'
    izmen, propusk = [], []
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
                    if ch == q: q = None
                elif ch in ('"', "'"): q = ch
                elif ch == '#':
                    cpos = j; break
            if cpos < 0:
                continue
            val = rest[:cpos].strip()
            cmt = rest[cpos+1:].strip()
            if 'наихудш' in cmt.lower() or val.startswith('не заполняется'):
                continue
            try:
                v = fl(val)
            except ValueError:
                continue
            diapy = list(RE_DIAP.finditer(cmt))
            if len(diapy) != 1 or not RE_SRED.search(cmt):
                continue
            g = diapy[0].group(1).strip()
            # разделить диапазон по разделителю (без f-строки: {1,2} в f-string интерполируется кортежем)
            dm = re.match("^(" + NUM + r")\s*(?:[–—…]|-{1,2}|\.\.)\s*(" + NUM + r")$", g)
            if not dm:
                propusk.append((path.name, pole, f'не разобран диапазон {g!r}')); continue
            a_s, b_s = dm.group(1), dm.group(2)
            try:
                a, b = fl(a_s), fl(b_s)
            except ValueError:
                propusk.append((path.name, pole, 'флот-ошибка')); continue
            mid = (a + b) / 2
            if abs(v - mid) > 0.05 * max(abs(mid), abs(v)):
                propusk.append((path.name, pole, f'значение {val} ≠ середина {fmt(mid)}')); continue
            razbros = max(abs(a), abs(b)) / max(min(abs(a), abs(b)), 1e-300)
            if razbros >= 30:
                propusk.append((path.name, pole, f'разброс ×{razbros:.0f}')); continue
            key = next(k for k in NAIHUDSHIE_NAPRAVLENIYA if k.endswith('.' + pole))
            napr = NAIHUDSHIE_NAPRAVLENIYA[key]
            if napr == 'мин':
                worst, nazvanie = min(a, b), 'минимум'
            elif napr == 'макс':
                worst, nazvanie = max(a, b), 'максимум'
            else:
                worst = a if abs(a) >= abs(b) else b
                nazvanie = 'максимум по модулю'
            nov_cmt = (f'{cmt.rstrip(".")} — наихудшее ({nazvanie}) диапазона '
                       f'{a_s}–{b_s}: {fmt(worst)} — правило наихудших значений 2026-12-20')
            izmen.append((path.name, pole, val, fmt(worst), cmt[:70], nov_cmt[:90]))
            staraya = ln
            novaya = f'{mm.group(1)}{pole}: {fmt(worst)}   # {nov_cmt}'
            novy = novy.replace(staraya + '\n', novaya + '\n', 1)
        if rezhim == '--apply' and novy != text:
            path.write_text(novy, encoding='utf-8')
    print(f'Изменить: {len(izmen)}; пропуски: {len(propusk)}')
    for it in izmen[:100]:
        print(f'  CHANGE {it[0]} [{it[1]}]: {it[2]} → {it[3]} | {it[4]}')
    for it in propusk[:50]:
        print(f'  SKIP   {it[0]} [{it[1]}]: {it[2]}')
    if rezhim == '--apply':
        print('ПРИМЕНЕНО')

if __name__ == '__main__':
    main()
