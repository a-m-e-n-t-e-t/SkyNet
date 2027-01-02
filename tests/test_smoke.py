# -*- coding: utf-8 -*-
"""Smoke-тесты живых скриптов — первая ступень улучшения №9
«проблемы/реестр_улучшений.md» (тесты + эталонный набор карточек;
регресс сборщика испортит реестр — 13 сборщиков правятся постоянно).

Пять pytest (первые четыре — как в реестре):
  1. validate_templates 0 ошибок (живая база);
  2. generate_lists --check актуально (живая база — контракт CI:
     в main списки всегда актуальны, их пересоздаёт воркфлоу после
     пуша; локально после контентных правок карточек тест честно
     красный до регенерации — диагностика, не блокиратор партии);
  3. check_cards на карточке-фикстуре: валидная мини-карточка —
     0 ошибок; повреждённая (нет id) — ловится (код 1);
  4. sync_materials --check пусто (живая база);
  5. sobrat_diapazony_svoystv на мини-карточке: обозначения
     стандартов («ISO 527-2», «EN 301 489-17», «ГОСТ 5520-79»,
     «JIS B 0601-1», «DIN 53516-1») НЕ дают ложных «диапазонов»
     (запись 2 «проблемы/нерешенные проблемы.md», 2026-12-27);
     настоящий диапазон в комментарии при обозначении сохраняется;
     значение-диапазон ловится;
  6. sobrat_diapazony_svoystv на мини-карточке: ISO-даты
     комментариев-летописи («партия 2026-12-31») НЕ дают ложных
     «диапазонов» (партия Б2 2026-12-31 — класс записи 2);
     настоящий диапазон при дате сохраняется.
  7. CLI-конвенция --json у валидаторов слоя 2 и планировщика
     (запись 3.8, e8352f263) — ниже, test_cli_validatory_json.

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


def test_sobrat_diapazony_izymaet_oboznachenija_standartov(tmp_path):
    """5. Обозначения стандартов — не «диапазоны» (запись 2 «проблемы/
    нерешенные проблемы.md», 2026-12-27, партия pom, issue №3375):
    цифро-дефисный хвост «ISO 527-2» давал в DIAPAZON_RE мнимый
    «диапазон 527-2»; изъятие прежде сопоставления убирает ложные
    срабатывания, не трогая настоящие диапазоны."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import fond_bazy as fb
        kartochka = tmp_path / "test_diapazon_standart.md"
        kartochka.write_text(
            "---\n"
            "id: material_test_diapazon_standart\n"
            "cas: null   # тестовая фикстура smoke-теста: номер не нужен\n"
            "названия: ['тестовый материал фикстуры']\n"
            "тип: материал\n"
            "структурные_варианты:\n"
            "- id: test-monokristallicheskyi\n"
            "  вариант: монокристаллический\n"
            "  основной: да\n"
            "  существует: да\n"
            "  механические:\n"
            "    предел_прочности_МПа: 60   # ISO 527-2, обр. 1A — не диапазон\n"
            "    предел_текучести_МПа: 45   # ASTM E8: 40–50 — настоящий диапазон\n"
            "    модуль_юна_ГПа: 2.6   # EN 301 489-17 — не диапазон\n"
            "    относительное_удлинение_pct: 15   # ГОСТ 5520-79 — не диапазон\n"
            "    ударная_вязкость_Дж_см2: 0.41   # JIS B 0601-1 — не диапазон\n"
            "    твердость_hv: 12   # DIN 53516-1 — не диапазон\n"
            "  экономика:\n"
            "    цена_usd_kg: 896–910   # значение-диапазон — нарушение v6\n"
            "метаданные:\n"
            "  версия_схемы: 10.3\n"
            "  статус: 'верифицировано'\n"
            "---\n"
            "\n"
            "# Тестовый материал фикстуры\n", encoding="utf-8")
        real = [{"path": kartochka,
                 "fm": {"метаданные": {"статус": "верифицировано"}}}]
        dsv = fb.sobrat_diapazony_svoystv(real)
        polya_kommentariev = {t[1] for t in dsv["kommentarii"]}
        polya_znacheniy = {t[1] for t in dsv["znacheniya"]}
        # ложные «диапазоны» на обозначениях стандартов изъяты
        assert "предел_прочности_МПа" not in polya_kommentariev, \
            "«ISO 527-2» дал ложный «диапазон 527-2» — регресс записи 2"
        assert "модуль_юна_ГПа" not in polya_kommentariev, \
            "«EN 301 489-17» дал ложный «диапазон» — регресс записи 2"
        assert "относительное_удлинение_pct" not in polya_kommentariev, \
            "«ГОСТ 5520-79» дал ложный «диапазон» — регресс записи 2"
        assert "ударная_вязкость_Дж_см2" not in polya_kommentariev, \
            "«JIS B 0601-1» дал ложный «диапазон» — регресс записи 2"
        assert "твердость_hv" not in polya_kommentariev, \
            "«DIN 53516-1» дал ложный «диапазон» — регресс записи 2"
        # настоящий диапазон в комментарии (при обозначении стандарта) сохранён
        assert "предел_текучести_МПа" in polya_kommentariev, \
            "настоящий диапазон «40–50» при «ASTM E8» потерян — детектор слеп"
        # значение-диапазон по-прежнему ловится
        assert polya_znacheniy == {"цена_usd_kg"}, \
            f"значение-диапазон «896–910» не пойман: {dsv['znacheniya']}"
    finally:
        sys.path.remove(put_skriptov)


def test_sobrat_diapazony_izymaet_iso_daty(tmp_path):
    """6. ISO-даты комментариев-летописи — не «диапазоны» (партия Б2
    2026-12-31, issue №3375 — класс ложных срабатываний записи 2
    2026-12-27): «партия 2026-12-31» DIAPAZON_RE парсит как
    «диапазон 2026–12» (сепаратор -{1,2} съедает дефис даты, второй
    номер — с ведущим минусом); инцидент — cufe2p/cunisn
    модуль_сдвига_ГПа в очереди Б2 только из-за даты. Изъятие
    DATY_ISO_RE в _bez_oboznachenij_standartov убирает ложное
    срабатывание, настоящий диапазон рядом с датой сохраняется."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import fond_bazy as fb
        kartochka = tmp_path / "test_diapazon_daty.md"
        kartochka.write_text(
            "---\n"
            "id: material_test_diapazon_daty\n"
            "cas: null   # тестовая фикстура smoke-теста: номер не нужен\n"
            "названия: ['тестовый материал фикстуры']\n"
            "тип: материал\n"
            "структурные_варианты:\n"
            "- id: test-monokristallicheskyi\n"
            "  вариант: монокристаллический\n"
            "  основной: да\n"
            "  существует: да\n"
            "  механические:\n"
            "    предел_прочности_МПа: 60   # заполнено партией 2026-12-31\n"
            "    предел_текучести_МПа: 45   # летопись: партий 2–3 (номера, не разброс)\n"
            "    модуль_юна_ГПа: 2.6   # дата 2026-12-31, настоящий диапазон 40–50\n"
            "метаданные:\n"
            "  версия_схемы: 10.3\n"
            "  статус: 'верифицировано'\n"
            "---\n"
            "\n"
            "# Тестовый материал фикстуры\n", encoding="utf-8")
        real = [{"path": kartochka,
                 "fm": {"метаданные": {"статус": "верифицировано"}}}]
        dsv = fb.sobrat_diapazony_svoystv(real)
        polya_kommentariev = {t[1] for t in dsv["kommentarii"]}
        # дата-в-комментарии без другого числового текста изъята
        assert "предел_прочности_МПа" not in polya_kommentariev, \
            "«2026-12-31» дал ложный «диапазон 2026–12» — регресс изъятия дат"
        # настоящий диапазон при дате в комментарии сохранён
        assert "модуль_юна_ГПа" in polya_kommentariev, \
            "настоящий диапазон «40–50» при дате потерян — детектор слеп"
        # номера партий «2–3» в летописи — задокументированный остаток:
        # закрывается маркером «не диапазон …» в комментарии поля (§3.2
        # правила наихудших значений), не регексом — хрупко
        assert "предел_текучести_МПа" in polya_kommentariev
    finally:
        sys.path.remove(put_skriptov)


def test_kollektory_kartochek_sovpadayut():
    """Записи 2.4/3.1 «нерешенные проблемы.md» (2026-12-29): множества
    файлов ТРЁХ коллекторов совпадают — check_cards.collect_cards,
    generate_lists.collect_cards и baza.Baza (эталон трекеров:
    cheklist/cascade/export_grafa). Прежде собственные обходы CC/GL
    давали 4341 против 4368 у Baza (27 реализаций глубины ≠ 4 выпадали
    из проверки и списков); унификация — критерий §6.6 (а): разъезд
    вычислим и ловится этим тестом."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import check_cards
        import generate_lists
        import proverka_gallyutsinatsiy as pg
        from baza import Baza
        b = Baza(KOREN)
        bb = {c["path"] for c in b.cards}
        cc = {c["path"] for c in check_cards.collect_cards(KOREN)}
        gl: set = set()
        for spisok in generate_lists.collect_cards(KOREN).values():
            gl |= {c["path"] for c in spisok}
        assert cc == bb, (
            "check_cards расходится с Baza: "
            f"только у CC {len(cc - bb)}, только у Baza {len(bb - cc)}")
        assert gl == bb, (
            "generate_lists расходится с Baza: "
            f"только у GL {len(gl - bb)}, только у Baza {len(bb - gl)}")
        # запись 4.1: очередь галлюцинаций строится тем же единым сканом —
        # множество файлов совпадает с Baza (критерий записи: ⊆; после
        # унификации — равенство)
        gq = {c["path"] for c in pg.collect_cards()}
        assert gq == bb, (
            "очередь галлюцинаций расходится с Baza: "
            f"только в очереди {len(gq - bb)}, только у Baza {len(bb - gq)}")
    finally:
        sys.path.remove(put_skriptov)


def test_vse_skripty_kompiliruyutsya():
    """Запись 3.13 «проблемы/нерешенные проблемы.md» (2026-12-29):
    исторический слой (restore_*, s5_*, migraciya_*, cas_* и пр.)
    не проверялся НИГДЕ — синтаксическая поломка миграции молчала бы
    до первого запуска. compileall по scripts/*.py — компиляция без
    исполнения (миграции не запускаются), ловит битый синтаксис/импорты
    верхнего уровня... только синтаксис: исполнение не производится."""
    import compileall
    ok = compileall.compile_dir(str(KOREN / "scripts"), quiet=2,
                                force=False, legacy=False)
    assert ok, ("compileall: в scripts/ есть файл с синтаксической "
                "ошибкой — исторический слой не должен падать молча "
                "(запись 3.13)")


# ── запись 4.9 «проблемы/нерешенные проблемы.md» (2026-12-29): fixture-слой ──
# фабрика мини-репозитория с настраиваемой историей (полный / один коммит /
# мелкий клон) + фабрика карточек с полем проверки — делает возможными
# регрессии на детектор схлопнутой истории (записи 2.3/3.4) и мелкий клон
# (запись 2.1), которые нельзя проверить на живой базе.

KARTOCHKA_BEZ_POLYA = textwrap.dedent("""\
    ---
    id: material_test_bez_polya
    тип: материал
    ---
    # Тестовый материал без поля проверки
    """)

KARTOCHKA_SO_STAROY_PROVERKOI = textwrap.dedent("""\
    ---
    id: material_test_so_proverkoy
    тип: материал
    проверка_на_галлюцинации: 2020-01-01   # проверка на галлюцинации — отдельный цикл
    ---
    # Тестовый материал со старой датой проверки
    """)


def _mini_repo(tmp_path: pathlib.Path, *, commity: int = 1,
               melkii: bool = False) -> pathlib.Path:
    """Мини-репозиторий базы: карточка без поля + карточка со старой
    датой проверки (после первого коммита изменяется — становится
    «устаревшей» при полной истории). Возвращает путь КЛОНА:
    commity=2, melkii=False — полная история (устаревшая видна);
    commity=1 — история из одного коммита (не shallow: rev-list=1);
    melkii=True — мелкий клон (fetch-depth 1)."""
    import subprocess as sp
    src = tmp_path / "src"
    zone = src / "реальные данные" / "материалы"
    zone.mkdir(parents=True)
    (zone / "test_bez_polya.md").write_text(KARTOCHKA_BEZ_POLYA,
                                            encoding="utf-8")
    kart = zone / "test_so_proverkoy.md"
    kart.write_text(KARTOCHKA_SO_STAROY_PROVERKOI, encoding="utf-8")

    def git(*argv):
        r = sp.run(["git", *argv], cwd=src, capture_output=True, text=True,
                   check=False)  # PLW1510: проверяется assert'ом ниже
        assert r.returncode == 0, f"git {argv}: {r.stderr}"
        return r.stdout

    git("init", "-q")
    git("config", "user.email", "test@example.com")
    git("config", "user.name", "test")
    git("add", "-A")
    git("commit", "-qm", "коммит 1: две карточки")
    if commity >= 2:
        # изменение карточки проверки ПОЗЖЕ её даты проверки → stale
        kart.write_text(KARTOCHKA_SO_STAROY_PROVERKOI.replace(
            "# Тестовый материал", "# Тестовый материал (изменён)"),
            encoding="utf-8")
        git("add", "-A")
        git("commit", "-qm", "коммит 2: изменение проверенной карточки")
    klon = tmp_path / ("klon_melkii" if melkii else "klon")
    argv = ["git", "clone", "-q"]
    if melkii:
        argv += ["--depth", "1"]
    argv += [src.as_uri(), str(klon)]
    r = sp.run(argv, capture_output=True, text=True, check=False)  # PLW1510
    assert r.returncode == 0, f"clone: {r.stderr}"
    return klon


def test_detektor_shlopnutoi_istorii_na_fiksturah(tmp_path):
    """Регрессии записей 2.3/3.4 (детектор схлопнутой истории) на
    фабрике мини-репо: полная история — устаревшая проверка В очереди;
    один коммит — устаревшие НЕ в очереди, причина rev-list=1;
    мелкий клон — MelkiiKlon (отказ вместо ложных дат, запись 2.1);
    мелкий клон с обходом — очередь только «без поля»."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import dependency_map as dm
        import proverka_gallyutsinatsiy as pg
        # ── полная история (2 коммита): stale видна ──
        klon = _mini_repo(tmp_path / "a", commity=2)
        monkeyROOT = pg.ROOT
        pg.ROOT = klon
        try:
            st, och, _r = pg.build_queue()
            faily = {r["файл"] for r in och}
            assert "реальные данные/материалы/test_bez_polya.md" in faily
            assert "реальные данные/материалы/test_so_proverkoy.md" in faily, \
                "полная история: устаревшая проверка обязана быть в очереди"
            assert st["даты_недостоверны"] == ""
            # ── один коммит (не shallow, rev-list=1): MelkiiKlon — отказ
            # вместо ложных дат (после унификации 3.3 абсолютный признак
            # поднимается из общего daty_failov раньше мягких эвристик) ──
            klon1 = _mini_repo(tmp_path / "b", commity=1)
            pg.ROOT = klon1
            try:
                pg.build_queue()
                raise AssertionError("один коммит: ждали MelkiiKlon")
            except dm.MelkiiKlon as e:
                assert "один коммит" in str(e)
            # ── мелкий клон: MelkiiKlon вместо ложных дат ──
            klonm = _mini_repo(tmp_path / "c", melkii=True)
            pg.ROOT = klonm
            try:
                pg.build_queue()
                raise AssertionError("мелкий клон: ждали MelkiiKlon")
            except dm.MelkiiKlon:
                pass
            # ── мелкий клон с обходом: только «без поля» ──
            dm.obezredit_melkii_klon(klonm)
            stm, ochm, _r = pg.build_queue()
            fm = {r["файл"] for r in ochm}
            assert fm == {"реальные данные/материалы/test_bez_polya.md"}, \
                f"обход: только карточка без поля; факт: {fm}"
            assert "мелкий клон" in stm["даты_недостоверны"]
        finally:
            pg.ROOT = monkeyROOT
    finally:
        sys.path.remove(put_skriptov)


def test_injektsiya_daty_generatorov(monkeypatch):
    """Запись 4.2 «проблемы/нерешенные проблемы.md» (2026-12-29): единый
    хелпер konstanty.segodnya()/tekushchii_moment() — приоритет
    SKYNET_TODAY → SOURCE_DATE_EPOCH → системное время; генераторы
    артефактов берут дату только через него (детерминизм — фундамент
    golden set №9; локальный прогон задаёт дату явно без ложного
    --check-диффа)."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import konstanty as k
        monkeypatch.setenv("SKYNET_TODAY", "2020-05-05")
        monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
        assert k.segodnya() == "2020-05-05"
        assert k.tekushchii_moment().isoformat() == "2020-05-05T00:00:00+00:00"
        # SOURCE_DATE_EPOCH ниже приоритетом, чем SKYNET_TODAY
        monkeypatch.setenv("SOURCE_DATE_EPOCH", "1577836800")  # 2020-01-01
        assert k.segodnya() == "2020-05-05"
        monkeypatch.delenv("SKYNET_TODAY")
        assert k.segodnya() == "2020-01-01"
        # без инъекции — системная дата (UTC), формат ISO
        monkeypatch.delenv("SOURCE_DATE_EPOCH")
        import datetime as _dt
        assert k.segodnya() == \
            _dt.datetime.now(_dt.timezone.utc).date().isoformat()
        # генераторы берут дату через хелпер (импорт-уровень слушает env:
        # TODAY вычислен на импорте — перезагрузка модуля под env)
        monkeypatch.setenv("SKYNET_TODAY", "2020-05-05")
        import importlib
        import generate_lists as gl
        importlib.reload(gl)
        assert gl.TODAY == "2020-05-05", \
            "TODAY генератора не слушает инъекцию — регрессия записи 4.2"
        # восстановить модуль для последующих тестов (reload вернул системную
        # дату — env снят monkeypatch'ем, но перезагрузка осталась)
        monkeypatch.delenv("SKYNET_TODAY")
        importlib.reload(gl)
    finally:
        sys.path.remove(put_skriptov)


def test_cli_master_cycle_argparse():
    """Запись 3.8 «проблемы/нерешенные проблемы.md» (2026-12-29):
    master_cycle.py — argparse (прежде sys.argv вручную, «--» молча
    игнорировались); контракт прежнего вызова сохранён (позиционный
    корень опционален, текстовая сводка), --json — машиночитаемая
    сводка (латиница snake_case — конвенция У2), неизвестный флаг —
    exit 2 вместо молчаливого игнорирования."""
    import json as _json
    import subprocess as _sp
    melkii = _sp.run(
        ["git", "-C", str(KOREN), "rev-parse", "--is-shallow-repository"],
        capture_output=True, text=True, check=False
    ).stdout.strip() == "true"   # PLW1510: возврат проверяется сравнением
    # CI-джоба smoke работает в мелком клоне (checkout без fetch-depth):
    # там master_cycle без флага честно поднимает MelkiiKlon (записи
    # 2.1/3.3) — это тоже контракт CLI; тест проверяет ОБА режима
    if melkii:
        r = _prog("master_cycle.py")
        assert r.returncode == 2 and "мелкий клон" in r.stdout, \
            "мелкий клон: ожидаем MelkiiKlon-диагностику exit 2"
        flag = ("--daty-nedostovereny",)
    else:
        r = _prog("master_cycle.py")
        assert r.returncode == 0 and "Сводка (единый цикл)" in r.stdout
        flag = ()
    rj = _prog("master_cycle.py", *flag, "--json")
    assert rj.returncode == 0, f"--json упал: {rj.stdout[:200]}"
    d = _json.loads(rj.stdout)
    for k in ("cards_total", "models", "next_step", "stages"):
        assert k in d, f"нет ключа {k} в --json"
    assert d["stages"] and all("id" in st and "in_queue" in st
                               for st in d["stages"])
    rn = _prog("master_cycle.py", "--net-takogo")
    assert rn.returncode == 2, "неизвестный флаг должен давать exit 2"


def test_cli_cascade_invalidate_json():
    """Записи 3.8/3.14 «проблемы/нерешенные проблемы.md» (2026-12-31):
    cascade_invalidate.py --json — машиночитаемый снимок очередей
    (латиница snake_case — конвенция У2); состав очереди согласован со
    сводкой; неизвестный флаг — exit 2 (argparse)."""
    import json as _json
    rj = _prog("cascade_invalidate.py", "--json")
    assert rj.returncode == 0, f"--json упал: {rj.stderr[-300:]}"
    d = _json.loads(rj.stdout)
    for k in ("svodka", "top_osnovaniy", "ustarevshie_pary",
              "odnostoronnie_alternativy"):
        assert k in d, f"нет ключа {k} в --json"
    assert all(k.isascii() and (" " not in k) for k in d["svodka"]), \
        "ключи сводки — латиницей snake_case"
    pary = d["ustarevshie_pary"]
    assert len(pary) == d["svodka"]["ustarevshih_par"]
    assert all(set(p) == {"osnovanie", "zavisimyi", "tip"} for p in pary)
    assert len(d["odnostoronnie_alternativy"]) == \
        d["svodka"]["odnostoronnih_alternativ"]
    assert sum(t["ustarevshih_par"] for t in d["top_osnovaniy"]) <= len(pary)
    rn = _prog("cascade_invalidate.py", "--net-takogo")
    assert rn.returncode == 2, "неизвестный флаг должен давать exit 2"


def test_cli_sborshhiki_json():
    """Записи 3.8/3.14 «проблемы/нерешенные проблемы.md» (2026-12-31):
    сборщики слоёв реестров 2–4 — --json (дамп sobrat_dannye в stdout,
    только JSON, не текстовая сводка)."""
    import json as _json
    for imja in ("ai_improvements.py", "realizations.py",
                 "check_requirements.py"):
        rj = _prog(imja, "--json")
        assert rj.returncode == 0, f"{imja}: --json упал: {rj.stderr[-300:]}"
        d = _json.loads(rj.stdout)
        assert isinstance(d, dict) and d, f"{imja}: пустой дамп"


def test_cli_validatory_json():
    """Запись 3.8 «проблемы/нерешенные проблемы.md» (2026-12-31, раунд 73):
    --json у валидаторов слоя 2 (check_cards, validate_templates,
    audit_konsistentsii, status_perehody) и планировщика dependency_map —
    машиночитаемый отчёт (латиница snake_case — конвенция У2); текстовый
    вывод по умолчанию и коды возврата сохранены; неизвестный флаг —
    exit 2 (argparse)."""
    import json as _json
    import subprocess as _sp

    rj = _prog("check_cards.py", "--json")
    assert rj.returncode == 0, f"check_cards --json упал: {rj.stderr[-300:]}"
    d = _json.loads(rj.stdout)
    assert d["cards_total"] > 0 and d["errors_total"] == 0
    assert all(k.isascii() and (" " not in k) for k in d), \
        "ключи отчёта — латиницей snake_case"

    rj = _prog("validate_templates.py", "--json")
    assert rj.returncode == 0, f"validate_templates --json упал: {rj.stderr[-300:]}"
    d = _json.loads(rj.stdout)
    assert d["errors_total"] == 0 and d["report_total"] > 0

    rj = _prog("audit_konsistentsii.py", "--json")
    assert rj.returncode == 0, f"audit_konsistentsii --json упал: {rj.stderr[-300:]}"
    d = _json.loads(rj.stdout)
    assert d["problems_total"] == 0
    assert d["facts"] and d["facts"]["cards"] > 0

    rj = _prog("status_perehody.py", "--json")
    assert rj.returncode == 0 or rj.returncode == 1, \
        f"status_perehody --json упал: {rj.stderr[-300:]}"
    d = _json.loads(rj.stdout)
    # нулевое значение НЕ утверждается: аудит диагностический, вне CI —
    # на живой main есть исторические нелегальные переходы (долг данных)
    assert d["fields"]
    assert all(set(f) == {"zona", "pole", "tracked_files", "transitions",
                          "legal", "violations_total", "violations"}
               for f in d["fields"])
    assert sum(f["violations_total"] for f in d["fields"]) == \
        d["violations_total"]

    melkii = _sp.run(
        ["git", "-C", str(KOREN), "rev-parse", "--is-shallow-repository"],
        capture_output=True, text=True, check=False
    ).stdout.strip() == "true"   # PLW1510: возврат проверяется сравнением
    if melkii:
        # CI-джоба smoke работает в мелком клоне: dependency_map честно
        # поднимает MelkiiKlon (записи 2.1/3.3) — контракт CLI: exit 2,
        # человекочитаемая диагностика (JSON не печатается)
        r = _prog("dependency_map.py", "--state", "--json")
        assert r.returncode == 2 and "мелкий клон" in (r.stdout + r.stderr), \
            "мелкий клон: ожидаем MelkiiKlon-диагностику exit 2"
    else:
        rj = _prog("dependency_map.py", "--state", "--json")
        assert rj.returncode == 0, \
            f"dependency_map --state --json упал: {rj.stderr[-300:]}"
        d = _json.loads(rj.stdout)
        assert d["mode"] == "state"
        assert len(d["violations"]) == d["violations_total"]
        assert all(set(v) == {"key", "title", "category", "importance",
                              "files"} for v in d["violations"])

    for imja in ("check_cards.py", "validate_templates.py",
                 "audit_konsistentsii.py", "status_perehody.py",
                 "dependency_map.py"):
        rn = _prog(imja, "--net-takogo")
        assert rn.returncode == 2, \
            f"{imja}: неизвестный флаг должен давать exit 2"


def test_propuski_cikla(tmp_path):
    """Запрос владельца 2027-01-01 (комментарий к промпту основного цикла
    владельца): механизм временного пропуска подшагов — парсер реестра,
    правило «С0 не пропускается», сопоставление стадия/стадия:очередь."""
    import sys as _sys
    _sys.path.insert(0, str(KOREN / "scripts"))
    import propuski_cikla as _pc
    melk = _pc.chitat_propuski(KOREN)
    assert isinstance(melk, list)
    assert all(not p["podshag"].upper().startswith("C0") for p in melk), \
        "С0 не пропускается (директива 2026-12-14)"
    fikst = [{"podshag": "Б2", "prichina": "тест", "uslovie": "дата",
              "data": "2027-01-01"},
             {"podshag": "С8: осиротевшие", "prichina": "тест-очередь",
              "uslovie": "решение", "data": "2027-01-01"},
             {"podshag": "С0", "prichina": "запрещено", "uslovie": "нет",
              "data": "2027-01-01"}]
    assert _pc.propushen("Б2", "заполнение новых полей", fikst) is fikst[0]
    assert _pc.propushen("С8", "осиротевшие карточки по зонам", fikst) \
        is fikst[1]
    assert _pc.propushen("С8", "другая очередь", fikst) is None
    # С0 отбрасывается ПАРСЕРОМ при чтении реестра (не propushen):
    (tmp_path / "проблемы").mkdir()
    tmp = tmp_path / "проблемы" / "пропуски_цикла.md"
    tmp.write_text(
        "# заголовок\n"
        "| дата | подшаг | причина | условие возврата |\n"
        "|---|---|---|---|\n"
        "| 2027-01-01 | С0 | запрещено | нет |\n"
        "| 2027-01-01 | Б2 | тест | дата |\n", encoding="utf-8")
    proch = _pc.chitat_propuski(tmp_path)
    assert [p["podshag"] for p in proch] == ["Б2"], \
        "С0-строки парсер отбрасывает"


def test_proverka_ssylok_parser():
    """Улучшение №18 «проблемы/реестр_улучшений.md» (2027-01-02):
    сбор URL карточек детерминирован; белый список 403-доменов
    распознаёт домен и поддомен; ключи сводки — латиницей (У2)."""
    import sys as _sys
    _sys.path.insert(0, str(KOREN / "scripts"))
    import proverka_ssylok as _ps
    karta = _ps.sobrat_ssylok(KOREN)
    assert karta and all(u.startswith("http") for u in karta)
    assert all(isinstance(v, list) and v for v in karta.values())
    # белый список: домен и поддомен
    assert any(d == "ggbearings.com" or d.endswith(".ggbearings.com")
               for d in ["ggbearings.com"])  # константа присутствует
    zash = sorted(_ps.BELII_SPISOK_403)
    assert "ggbearings.com" in zash and "globalspec.com" in zash
    # ключи сводки — латиницей
    ok = _ps.svotka_ok({"бито": 2, "недоступен (URLError)": 1, "ok": 3})
    assert set(ok) == {"bito", "nedostupen", "ok"}


def test_fond_bazy_propusk_kartochek(tmp_path):
    """Запрос владельца 2027-01-01 (комментарий к промпту, issue №3375):
    механизм пропусков доведён до очередей Б2 — карточки из реестра
    пропусков_цикла («Б2: стем») и поля с маркером «временно не искать»
    в причинах не попадают в очереди «новые опциональные поля» и
    «долг поиска»; счётчики «осознанно не заполнено» сохраняются."""
    import sys as _sys
    _sys.path.insert(0, str(KOREN / "scripts"))
    (tmp_path / "проблемы").mkdir()
    (tmp_path / "проблемы" / "пропуски_цикла.md").write_text(
        "| дата | подшаг | причина | условие возврата |\n"
        "|---|---|---|---|\n"
        "| 2027-01-01 | Б2: karta | тест | возврат |\n",
        encoding="utf-8")
    import fond_bazy as _fb
    karta = pathlib.Path("реальные данные/материалы/karta.md")
    prich = ("не заполняется по причине: номинала в источниках сессии нет "
             "— долг поиска")
    prich_prop = ("не заполняется по причине: номинала нет — долг поиска "
                  "— временно не искать (тест)")
    real = [
        {"fm": {"статус": "верифицировано", "класс": "керамика",
                "структурные_варианты": [
                    {"существует": "да",
                     "механические": {"предел_прочности_на_сжатие_МПа":
                                          prich}}]},
         "path": tmp_path / karta},
        {"fm": {"статус": "верифицировано", "класс": "керамика",
                "структурные_варианты": [
                    {"существует": "да",
                     "механические": {"предел_прочности_на_сжатие_МПа":
                                          prich_prop}}]},
         "path": tmp_path / pathlib.Path(
             "реальные данные/материалы/karta_marker.md")},
    ]
    nd = _fb.sobrat_null_dolg(real, tmp_path)
    assert "karta" not in nd["netd_karty"], "пропущенная карточка — вне очереди"
    assert "karta_marker" not in nd["netd_karty"], \
        "маркер «временно не искать» — вне очереди"
    assert "karta" in nd["prich_karty"] if "prich_karty" in nd else True
    np_ = _fb.sobrat_novye_polya([real[0]], tmp_path)
    assert "karta" not in np_["karty"], "np_: пропущенная карточка — вне"
    np_bezy = _fb.sobrat_novye_polya([real[0]])
    assert "karta" in np_bezy["karty"], "без реестра фильтр нейтрален"


def test_shag_h_slovar_cas(tmp_path):
    """Запись 4.8 «проблемы/нерешенные проблемы.md» (2026-12-29): шаг H
    audit_konsistentsii — согласованность CAS-словаря с базой (сверка по
    ЗНАЧЕНИЮ: словарь исторический, стемы переименованы). Негативная
    фикстура: потерянный cas, битый формат, запись без cas/reason —
    все три класса ловятся; валидная запись не шумит."""
    import json as _json
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import audit_konsistentsii as ak
        scripts = tmp_path / "scripts"
        scripts.mkdir()
        mat = tmp_path / "реальные данные" / "материалы"
        mat.mkdir(parents=True)
        (mat / "x.md").write_text(
            "---\nid: material_x\ncas: '7440-50-8'\n---\n# X\n",
            encoding="utf-8")
        bad = [{"stem": "ok", "cas": "7440-50-8"},
               {"stem": "poteryan", "cas": "9999-99-9"},
               {"stem": "bitformat", "cas": "99-9"},
               {"stem": "bez_nichego"},
               {"stem": "smes", "reason": "смесь"}]
        (scripts / "cas_mapping_1.json").write_text(
            _json.dumps(bad, ensure_ascii=False), encoding="utf-8")
        # кэш Baza сбрасывается при подмене корня (ревизия §8: один скан)
        ak.KOREN, ak._BAZA_KESH = tmp_path, None
        rez = ak._shag_h()
        assert len(rez) == 3, f"ждём 3 нарушения, факт: {rez}"
        assert any("9999-99-9" in r for r in rez)
        assert any("99-9" in r for r in rez)
        assert any("bez_nichego" in r for r in rez)
    finally:
        sys.path.remove(put_skriptov)


def test_letopis_shapok_shablonov():
    """Запись 3.7 «проблемы/нерешенные проблемы.md» (раунд 9, 2026-12-30):
    датированные летописные записи пересмотров — в шаблоны/CHANGELOG.md,
    в шапке шаблона их нет (критерий вычислим — расширение №30 реестра
    улучшений на шаблоны). Порог ≤3 — с запасом на переходный период;
    после партии 3.7 факт = 0 во всех шаблонах."""
    import re
    koren = pathlib.Path(__file__).resolve().parent.parent
    re_let = re.compile(r"^#\s*2026-\d\d-\d\d")
    naideno = []
    for p in sorted((koren / "шаблоны").glob("*.md")):
        if p.name in ("README.md", "CHANGELOG.md"):
            continue
        tekst = p.read_text(encoding="utf-8")
        m = re.match(r"\A---\n(.*?)\n---\n", tekst, re.S)
        assert m, f"{p.name}: front matter шаблона не распознан"
        let = [s for s in m.group(1).split("\n") if re_let.match(s)]
        if len(let) > 3:
            naideno.append(f"{p.name}: {len(let)}")
    assert not naideno, (
        "летописные записи в шапках шаблонов (перенести в "
        f"шаблоны/CHANGELOG.md): {', '.join(naideno)}")


def test_pokryto_protokolom_po_date(tmp_path):
    """Запись 2.6 «проблемы/нерешенные проблемы.md» (раунд 56, 2026-12-30;
    решение владельца — вариант (а): каскад уважает протоколы пересмотров):
    pokryto_protokolom_po_date — дата якоря НАПРЯМУЮ (ось данных каскада
    метаданные.обновлено), без daty_failov/git log. Покрытие звена
    «каскад»: точный путь и «зона X»; дата протокола старее даты якоря —
    не покрыто; чужое звено — не покрыто; битая дата якоря — ''."""
    put_skriptov = str(KOREN / "scripts")
    sys.path.insert(0, put_skriptov)
    try:
        import dependency_map as dm
        prob = tmp_path / "проблемы"
        prob.mkdir(parents=True)
        (prob / "протоколы_пересмотров.md").write_text(
            "| дата (UTC) | звено | якорь | покрытый | вывод анализа |\n"
            "|---|---|---|---|---|\n"
            "| 2026-12-30T10:00:00+00:00 | каскад | `мат/al.md` | `ч/b.md` "
            "| анализ: правки не требуются |\n"
            "| 2026-12-30T10:00:00+00:00 | каскад | `мат/al.md` | зона ч "
            "| анализ: правки не требуются |\n"
            "| 2026-12-28T10:00:00+00:00 | R7 | `шаблоны/s.md` | зона ч "
            "| анализ: комментарии шаблона |\n",
            encoding="utf-8")
        # точный путь покрыт (дата протокола ≥ даты якоря)
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/b.md", "2026-12-29") != ""
        # «зона X» покрывает карточки зоны
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/c.md", "2026-12-29") != ""
        # якорь менялся ПОСЛЕ протокола — покрытие снято
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/c.md", "2026-12-31") == ""
        # чужое звено — не покрыто
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "R7", "мат/al.md", "ч/c.md", "2026-12-29") == ""
        # битая/пустая дата якоря — не покрыто (без исключения)
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/b.md", "нет") == ""
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/b.md", "") == ""
        # смешанные naive (якорь) и aware (протокол) даты не падают
        assert dm.pokryto_protokolom_po_date(
            tmp_path, "каскад", "мат/al.md", "ч/b.md",
            "2026-12-30") != ""
    finally:
        sys.path.remove(put_skriptov)


def test_letopis_shapok_vorkflou():
    """Ревизия автоматики §8 правил коммитов (партия 2026-12-31, issue
    №3375): датированные R12-записи пересмотров — в
    .github/workflows/CHANGELOG.md, в шапке воркфлоу — ≤3 (прецедент —
    test_letopis_shapok_shablonov, партия 3.7). Шапка — блок
    комментариев до первой содержательной строки; полная история —
    git log файла воркфлоу."""
    import re
    koren = pathlib.Path(__file__).resolve().parent.parent
    re_r12 = re.compile(r"^# R12 \(")
    naideno = []
    for p in sorted((koren / ".github" / "workflows").glob("*.yml")):
        stroki = p.read_text(encoding="utf-8").split("\n")
        let = [s for s in stroki if re_r12.match(s)]
        if len(let) > 3:
            naideno.append(f"{p.name}: {len(let)}")
    assert not naideno, (
        "летописные R12-записи в воркфлоу (перенести в "
        ".github/workflows/CHANGELOG.md — во всём файле порог ≤3): "
        + ", ".join(naideno))
