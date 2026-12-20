#!/usr/bin/env python3
"""Предпросмотр и применение восстановления наихудших значений
(v6-канон: «X — номинал; диапазон A–B …»). Режим: --preview | --apply.
Строгий паттерн: комментарий начинается «<число> — номинал; диапазон
<число>–<число>», значение поля == число-номинал. Направление —
konstanty.NAIHUDSHIE_NAPRAVLENIYA. Результат: значение = наихудшее,
комментарий дополняется маркером «наихудшее (… ) — правило наихудших
значений 2026-12-20» (сборщик поле с маркером в очередь не возвращает).
"""
import re, sys, pathlib

ROOT = pathlib.Path('/home/z/my-project/skynet')
sys.path.insert(0, str(ROOT / 'scripts'))
from konstanty import NAIHUDSHIE_NAPRAVLENIYA  # noqa

ZONA = ROOT / 'реальные данные' / 'материалы'

# строгое каноническое начало комментария v6-миграции
RE_V6 = re.compile(
    r"^(-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)\s*[—-]\s*номинал;\s*"
    r"диапазон\s+(-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)"
    r"\s*[–—…-]\s*"
    r"(-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?)(.*)$", re.S)

NUM = r"-?\d[\d]*(?:[.,]\d+)?(?:[eE][+-]?\d+)?"

def fl(s):
    return float(s.replace(' ', '').replace(',', '.'))

def fmt(x):
    """Число в строку: целые без .0; научная нотация — с ТОЧКОЙ в
    мантиссе (PyYAML YAML 1.1: «1e-10» без точки — строка, не float)."""
    if x == int(x):
        return str(int(x))
    s = repr(x)
    if 'e' in s or 'E' in s:
        mant, ex = s.replace('E', 'e').split('e')
        if '.' not in mant:
            mant += '.0'
        return f'{mant}e{ex}'
    return s

def napravlenie(pole):
    key = next((k for k in NAIHUDSHIE_NAPRAVLENIYA if k.endswith('.' + pole)), None)
    return NAIHUDSHIE_NAPRAVLENIYA[key] if key else None

def main():
    rezhim = sys.argv[1] if len(sys.argv) > 1 else '--preview'
    izmen, uzhe_naih, propusk = [], [], []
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
            # отделить комментарий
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
            rv = RE_V6.match(cmt)
            if not rv:
                continue
            nominal_s, a_s, b_s, hvost = rv.group(1), rv.group(2), rv.group(3), rv.group(4)
            try:
                nominal, a, b = fl(nominal_s), fl(a_s), fl(b_s)
            except ValueError:
                propusk.append((path.name, pole, cmt[:70])); continue
            if abs(fl(val) - nominal) > 1e-9:
                propusk.append((path.name, pole, f'значение {val} ≠ номинал {nominal_s}')); continue
            napr = napravlenie(pole)
            if not napr:
                propusk.append((path.name, pole, 'нет направления')); continue
            if napr == 'мин':
                worst = min(a, b); nazvanie = 'минимум'
            elif napr == 'макс':
                worst = max(a, b); nazvanie = 'максимум'
            else:  # макс_модуль
                worst = a if abs(a) >= abs(b) else b
                nazvanie = 'максимум по модулю'
            diap = f'{a_s}–{b_s}'
            razbros = max(abs(a), abs(b)) / max(min(abs(a), abs(b)), 1e-300)
            if razbros >= 30:
                propusk.append((path.name, pole, f'разброс ×{razbros:.0f} — '
                    'перепутанные состояния/единицы, не паспортный '
                    f'разброс ({diap}) — остаётся в очереди, веб-поиск '
                    'диапазона'))
                continue
            if abs(worst - fl(val)) > 1e-9:
                nov_cmt = (f'{fmt(worst)} — наихудшее ({nazvanie}) диапазона '
                           f'{diap} (исходный номинал {nominal_s}) — правило '
                           f'наихудших значений 2026-12-20{hvost}')
                izmen.append((path.name, pole, val, fmt(worst), cmt[:60], nov_cmt[:80]))
            else:
                nov_cmt = (f'{val} — наихудшее ({nazvanie}) диапазона {diap} '
                           f'совпадает с номиналом — правило наихудших значений '
                           f'2026-12-20{hvost}')
                uzhe_naih.append((path.name, pole, val, nov_cmt[:80]))
            # применить правку строки
            staraya = ln
            novaya = f'{mm.group(1)}{pole}: {fmt(worst)}   # {nov_cmt}'
            novy = novy.replace(staraya + '\n', novaya + '\n', 1)
        if rezhim == '--apply' and novy != text:
            path.write_text(novy, encoding='utf-8')
    print(f'Изменить значение: {len(izmen)}; уже наихудшее (маркер): {len(uzhe_naih)}; пропуски: {len(propusk)}')
    for it in izmen[:200]:
        print(f'  CHANGE {it[0]} [{it[1]}]: {it[2]} → {it[3]} | {it[4]}')
    for it in uzhe_naih[:60]:
        print(f'  MARK   {it[0]} [{it[1]}]: {it[2]} | {it[3][:70]}')
    for it in propusk[:40]:
        print(f'  SKIP   {it[0]} [{it[1]}]: {it[2]}')
    if rezhim == '--apply':
        print('ПРИМЕНЕНО')

if __name__ == '__main__':
    main()
