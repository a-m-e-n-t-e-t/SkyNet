# -*- coding: utf-8 -*-
"""Smoke-тесты живых скриптов — первая ступень улучшения №9
«проблемы/реестр_улучшений.md» (тесты + эталонный набор карточек;
регресс сборщика испортит реестр — 13 сборщиков правятся постоянно).

Четыре pytest (как в реестре):
  1. validate_templates 0 ошибок (живая база);
  2. generate_lists --check актуально (живая база — контракт CI:
     в main списки всегда актуальны, их пересоздаёт воркфлоу после
     пуша; локально после контентных правок карточек тест честно
     красный до регенерации — диагностика, не блокиратор партии);
  3. check_cards на карточке-фикстуре: валидная мини-карточка —
     0 ошибок; повреждённая (нет id) — ловится (код 1);
  4. sync_materials --check пусто (живая база).

Запуск: python3 -m pytest tests/ -q (из корня репозитория);
CI — джоба smoke-тестов ci.yml. Скрипты вызываются subprocess-ами —
как их вызывают воркфлоу (контракт CLI), импорт-поломки ловятся тоже.
"""

import subprocess
import sys
import pathlib
import textwrap

KOREN = pathlib.Path(__file__).resolve().parent.parent


def _prog(imja: str, *args: str, root: pathlib.Path | None = None) -> subprocess.CompletedProcess:
    """Прогон живого скрипта как воркфлоу: python3 scripts/<имя> [args]."""
    komanda = [sys.executable, str(KOREN / "scripts" / imja)]
    if root is not None:
        komanda.append(str(root))
    return subprocess.run(komanda + list(args), cwd=KOREN,
                          capture_output=True, text=True, timeout=600, check=False)  # PLW1510: статус проверяется assert'ом ниже


VALIDNAIA_KARTOCHKA = textwrap.dedent("""\
    ---
    id: material_testovaya_fikstura
    cas: null   # тестовая фикстура smoke-теста: номер не нужен
    названия: ['тестовый материал фикстуры']
    тип: материал
    класс: металл
    структурные_варианты:
    - id: test-monokristallicheskyi
      вариант: монокристаллический
      основной: да
      существует: да
    - id: test-polikristallicheskyi
      вариант: поликристаллический
      основной: нет
      существует: нет
      описание: 'справочная половина пары моно↔поли (раздел 3.1, этап 2): в тестовой фикстуре не производится'
    метаданные:
      версия_схемы: 10.3
      версия_данных: 'реальная'
      реальность: реальный
      источник:
        тип: 'тест'
        разбор: 'фикстура smoke-теста №9'
      создано: '2026-12-21'
      обновлено: '2026-12-21'
    ---

    # Тестовый материал фикстуры

    > **Единый источник данных.** Фикстура smoke-теста живого слоя
    > (улучшение №9 реестра улучшений).

    ## Чек-лист

    - [x] фикстура smoke-теста.
    """)

POVRZHDENNAA_KARTOCHKA = VALIDNAIA_KARTOCHKA.replace(
    "id: material_testovaya_fikstura\n", "")


def _tmp_baza(tmp_path: pathlib.Path, telo: str) -> pathlib.Path:
    """Мини-база: одна карточка материала в зоне «реальные данные/материалы»."""
    zona = tmp_path / "реальные данные" / "материалы"
    zona.mkdir(parents=True)
    (zona / "testovaya_fikstura.md").write_text(telo, encoding="utf-8")
    return tmp_path


def test_validate_templates_nul_oshibok():
    """1. Шаблоны зон валидны (живая база, джоба CI «Валидация шаблонов»)."""
    r = _prog("validate_templates.py")
    assert r.returncode == 0, f"validate_templates упал:\n{r.stdout}\n{r.stderr}"


def test_generate_lists_check_aktualno():
    """2. Сводные списки актуальны (контракт main: воркфлоу регенерирует
    после пуша; локально после контентных правок — честный красный)."""
    r = _prog("generate_lists.py", "--check")
    assert r.returncode == 0, f"generate_lists --check: списки не актуальны:\n{r.stdout[-800:]}"


def test_check_cards_na_fiksture(tmp_path):
    """3. Золотой минимум check_cards: валидная карточка проходит (0),
    повреждённая — ловится (1): регресс валидатора виден сразу."""
    r_ok = _prog("check_cards.py", root=_tmp_baza(tmp_path / "ok", VALIDNAIA_KARTOCHKA))
    assert r_ok.returncode == 0, f"валидная фикстура отвергнута (ложное срабатывание):\n{r_ok.stdout[-800:]}"
    r_bad = _prog("check_cards.py", root=_tmp_baza(tmp_path / "bad", POVRZHDENNAA_KARTOCHKA))
    assert r_bad.returncode != 0, "повреждённая фикстура (нет id) НЕ поймана — регресс check_cards"


def test_sync_materials_check_pusto():
    """4. Заглушек-пробелов нет (живая база; джоба lists конвейера карточек)."""
    r = _prog("sync_materials.py", "--check")
    assert r.returncode == 0, f"sync_materials --check: пробелы есть:\n{r.stdout[-800:]}"
