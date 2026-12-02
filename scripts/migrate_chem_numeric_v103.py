#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Миграция карточек материалов v10.2 → v10.3: химическая_стойкость — ЧИСЛА.

Директива пользователя (2026-12-02): «значения полей в химической стойкости
в шаблоне материала должны быть числами».

Конвертация ДЕТЕРМИНИРОВАНА (однозначный маппинг, обратимость по комментариям
в шаблон_материала.md):
    высокая    → 4
    средняя    → 3
    низкая     → 1
    нестойкий  → 0
    не_определён → null (поле оставляется со значением null = «нет данных»)
Плюс: версия_схемы 10.1 → 10.3, метаданные.обновлено → дата миграции,
исправление опечатки «не_определён`» (2 вхождения).

Скорость_коррозии_мм_год уже числовая/null — не трогается.
Идемпотентен: повторный запуск не меняет файлы (текстовых значений больше нет).

Использование:
  python3 scripts/migrate_chem_numeric_v103.py [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KOREN = Path(__file__).resolve().parent.parent
DATA = '2026-12-02'

# 9 сред из шаблона v10.1 (ключи уникальны для блока химической_стойкости)
SREDY = (
    'вода_и_влажность', 'кислоты', 'щёлочи', 'солевой_туман',
    'растворители_и_топливо', 'высокотемпературное_окисление',
    'уф_излучение', 'радиация', 'биоповреждения',
)

# Маппинг текст → число (v10.2 → v10.3)
MAP = {
    'высокая': '4',
    'средняя': '3',
    'низкая': '1',
    'нестойкий': '0',
    'не_определён': 'null',
}

# ^(\s*)(среда): (значение)`?[\s]*$ — глобально по файлу: ключи этих 9 сред
# встречаются только внутри блоков химической_стойкости (4-пробельный отступ
# внутри варианта), что подтверждено сканом базы (2657 вхождений).
RE_ZNACH = re.compile(
    r'^(\s+)(' + '|'.join(SREDY) + r'):\s*'
    r'(высокая|средняя|низкая|нестойкий|не_определён)`?\s*$',
    re.M,
)
RE_VERSIYA = re.compile(r'^(\s+версия_схемы:) 10\.1\s*$', re.M)
RE_OBNOVLENO = re.compile(r'^(\s+обновлено:) \d{4}-\d{2}-\d{2}\s*$', re.M)


def migrate_file(path: Path, dry: bool) -> tuple[bool, int, int]:
    """Вернуть (изменён, замен значений, была_версия_10_1)."""
    text = path.read_text(encoding='utf-8')
    n_zamen = 0

    def _repl(m: re.Match) -> str:
        nonlocal n_zamen
        n_zamen += 1
        return f'{m.group(1)}{m.group(2)}: {MAP[m.group(3)]}'

    new_text = RE_ZNACH.sub(_repl, text)
    versiya_10_1 = bool(RE_VERSIYA.search(new_text))
    if versiya_10_1:
        new_text = RE_VERSIYA.sub(r'\g<1> 10.3', new_text, count=1)
    if n_zamen:
        new_text = RE_OBNOVLENO.sub(rf'\g<1> {DATA}', new_text, count=1)

    changed = new_text != text
    if changed and not dry:
        path.write_text(new_text, encoding='utf-8')
    return changed, n_zamen, versiya_10_1


def main() -> int:
    parser = argparse.ArgumentParser(description='v10.2→v10.3: химстойкость текст → числа')
    parser.add_argument('--dry-run', action='store_true', help='не записывать, только отчёт')
    args = parser.parse_args()

    print('=== Миграция v10.2 → v10.3: химическая_стойкость — ЧИСЛА ===')
    print(f'Режим: {"DRY-RUN" if args.dry_run else "APPLY"}')
    print()

    zona = KOREN / 'реальные данные' / 'материалы'
    files = sorted(f for f in zona.glob('*.md') if not f.name.startswith('_'))
    total_files = 0
    total_zamen = 0
    for f in files:
        changed, n, v101 = migrate_file(f, args.dry_run)
        if changed:
            total_files += 1
            total_zamen += n
            print(f'  ✅ {f.name}: {n} значений → числа'
                  f'{", версия_схемы 10.1→10.3" if v101 else ""}')

    print()
    print(f'Итого: {total_files} карточек, {total_zamen} текстовых значений '
          f'конвертировано в числа (высокая→4, средняя→3, низкая→1, '
          f'нестойкий→0, не_определён→null)')
    if args.dry_run:
        print('(dry-run — записи не произведены)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
