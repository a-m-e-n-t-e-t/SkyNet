# 2026-12-26 (С6, Трекер 11 §3/§4 — высок. Т05/средн. Т06, issue №3375): ВНЕСЁН чек строковых артефактов сериализации в значениях front matter — строки «None»/«null»/«True»/«False»/«nan» вместо YAML null/true (инцидент: копии партий BZ/937f7452f — 137 полей в 57 файлах; PyYAML парсит голое «None» как строку — Т06 ловил «'None' не число», массы/габариты несли мусор). Миграция базы — scripts/migraciya_strochnyh_artefaktov_20261226.py тем же коммитом; после миграции по всей базе 0 артефактов. CLI не менялся.
# 2026-12-24 (партия AH — YAML-свёртка прототипа в технологиях, issue №3375): ВНЕСЕНА валидация блока классификации технологий — «область_применения — непустой список» и «прототип — null или id-строка (не YAML-свёртка „null - …“)». Инцидент: в 94 из 148 карточках строка «прототип: null» вклинилась между ключом «область_применения:» и его списком — YAML свернул всё в строковый скаляр (область = None — потеря данных; прототип = мусор «null - …»); проверка присутствия «прототип» дефект пропускала — слепое пятно. Миграция базы — scripts/migraciya_prototip_tekhnologiy_20261224.py тем же коммитом (94 файла, перенос строки за список); после миграции по всей зоне 0 дефектов. CLI не менялся.
# 2026-12-24 (партия AG — слепое пятно CI, issue №3375): ВНЕСЁН инвариант суммы долей в блоке материалы_частей — сумма доля_массы ≈ 1.0 (допуск 0.02, R6; доли — ОТНОСИТЕЛЬНО самой карточки: изделие — к изделию, часть — к части; эталон — 3d_sic-mikropillarnyi_tritii-betavoltaik_часть_case.md, единственный материал части — доля 1.0). Инцидент: партии Y/Z/AA/AB переноса устройств записали в 41 карточку частей доли уровня родителя — суммы 0.15–0.7; сумма проверялась только dependency_map.py (file-dependencies.yml, НЕ блокиратор) — preflight проходил с невалидными долями. Миграция базы — scripts/migraciya_doli_chastey_20261224.py тем же коммитом (44 файла: 41 renormalization + 5 выравнивание доля_массы_родителя по BOM родителя); после миграции по всей базе 0 нарушений. CLI не менялся.
# 2026-12-18 (ревизия автоматики — правило 8 «требования к ии/правила_коммитов.md», запись 3 «нерешенные проблемы.md»): шапка укомпакована — датированные протоколы пересмотров старше последних 3 удалены (полная история — git log этого файла и реестр проблемы/протоколы_пересмотров.md, правило 11); ниже — последние записи. Логика кода не менялась.
# 2026-12-22 (улучшение №25 «проблемы/реестр_улучшений.md», часть У0 — «единицы измерения», issue №3375): ВНЕСЁН блок 1.6 check_card — единицы ГОСТ 8.417: °С→°C (кириллическая C после знака градуса), кг/м3→кг/м³, г/см3→г/см³ (надстрочная ³); проверка --fix исправляет автоматически, без --fix — ошибка «единица «…»» (категория J линта — lint_backlog.py, тем же коммитом); миграция базы тем же коммитом — 21 вхождение в 10 файлах (аудит 2026-12-12 анализа: ~10 — база выросла); МПа/мПа·с корректны и НЕ триггерятся; CLI не менялся.
# 2026-12-21 (запись владельца из «проблемы/нерешенные проблемы.md» — «мне кажется максимальные и минимальные рабочие температуры материалов перепутались из за подбора наихудшего», issue №3375): ВНЕСЁН инвариант рабочих температур в _fizicheskii_audit — Tmin ≥ Tmax — ошибка (перестановка значений/единиц: границы конверта рабочего диапазона приняты за разброс предела; наихудшее Tmax — минимум, Tmin — максимум — konstanty.py NAIHUDSHIE_NAPRAVLENIYA); аудит сессии 2026-12-21: инверсий в базе 0, единственная несогласованность (9002-88-4 PE-мембрана Tmax 135 > Tpl 130) выправлена правкой карточки (Tmax 130 — согласовано с Tpl); легитимные Tmax > Tpl у жидкостей/PCM (работа в расплаве) инвариантом не задеты. CLI не менялся.
# 2026-12-17 (волна С0 — замыкание после партии 4 «вещества без CAS», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (разделы 1.2 и 1.5 — извлечение CAS единым хелпером _cas_fm и очередь веществ без CAS — fond_bazy.py) — анализ: конвейеры и CLI этого скрипта от очереди веществ без CAS не зависят — правки не требуются.
# 2026-12-17 (звено 2 «алгоритмы ↔ скрипты», волна С0 — замыкание после партии 2 «аудит дублей-заглушек», issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (аудит дублей-заглушек фонда Б2 — fond_bazy.py sobrat_dubli_zaglushek; ALIASES — baza.py; конвенция раздела 2.2 п. 3) — анализ: конвейеры и CLI этого скрипта от аудита дублей-заглушек не зависят — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — равные даты после fix CI, issue №3375): пересмотрен против правки алгоритмы/00_единый_алгоритм.md (конвенция ссылок «§»→«раздел N.N» — стиль, содержание не затронуто) — анализ: конвейеры и CLI этого скрипта от стиля ссылок не зависят — правки не требуются.
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Проверка карточек базы знаний SkyNet на соответствие шаблонам + автоисправление.

Использование:
  python3 scripts/check_cards.py [КОРЕНЬ]         # только проверка (CI): exit 1 при любых проблемах
  python3 scripts/check_cards.py --fix [КОРЕНЬ]   # исправить формат, затем сверка: exit 1 только
                                                  # при неисправимых ошибках

КОРЕНЬ по умолчанию — родитель папки scripts/ (клон базы знаний).

Карточка — файл *.md базы знаний, не начинающийся с «_» (кроме _index.md —
реализации моделей, результаты/модели/…/_index.md).
Зона размещения определяет шаблон и ожидаемый тип (шаблоны/README, «Состав 21»):
  реальные данные/материалы/                 → шаблон_материала.md            (тип: материал)
  реальные данные/изделия/ (плоские файлы)  → шаблон_изделия.md              (тип: изделие|часть|сборка)
  реальные данные/технологии/                → шаблон_технологии.md           (тип: технология)
  реальные данные/стандарты/                 → шаблон_стандарта.md            (тип: стандарт)
  реальные данные/исследовательские_группы/  → шаблон_исследовательской_группы.md
  фантастические данные/модели/              → шаблон_модели.md               (тип: модель_SkyNet)
  фантастические данные/произведения/        → шаблон_произведения.md         (тип: произведение)
  фантастические данные/материалы/           → шаблон_фантастического_материала.md
  работа и и/материалы/, /технологии/        → шаблон_ии_улучшения.md         (id: <предок>__ii)
  работа и и/изделия/ (плоские файлы)        → шаблон_ии_улучшения.md
  результаты/модели/<м>/<тип>/<имя>/_index.md → шаблон_реализации_модели.md   (глубина 4)

Имена файлов зон изделий (уплощение 2026-12-04, §15a.1):
  изделие — <имя>.md; часть/сборка — <изделие>_часть_<имя>.md;
  обёртка — <оригинал>__ии.md; копия части обёртки — <изделие>__ии_часть_<имя>__ии.md.

Автоисправления (--fix) — детерминированные, только формат, смысл не меняется:
  • UTF-8 BOM удаляется; CRLF/CR → LF; пробелы в конце строк; ровно один перевод строки в EOF;
  • пустые строки перед первым «---» удаляются (front matter снова распознаётся GitHub);
  • даты ДД.ММ.ГГГГ / ГГГГ.ММ.ДД / ДД/ММ/ГГГГ → ГГГГ-ММ-ДД (создано/обновлено/проверено/дата);
  • отсутствующее метаданные.обновлено заполняется значением создано (карточка не обновлялась).

Ошибки (автоисправить нельзя — нужен человек, exit 1):
  • структура: строка 1 ≠ «---»; «---» не ровно 2; «---» в Markdown-теле; YAML не парсится;
  • обязательные поля: id; тип по зоне; метаданные.{версия_схемы, источник, создано, обновлено};
    материалы v10.3: cas (номер CAS N-N-N или null с причиной);
  • незаменённые плейсхолдеры «<…>» в значениях front matter; маркеры TBD/FIXME/XXX (§24.2);
  • строковые артефакты сериализации — строки «None»/«null»/«True»/«False»/«nan» в значениях
    front matter (YAML null/bool — null/true, не строка: PyYAML парсит голое «None» как строку);
  • даты не в формате ГГГГ-ММ-ДД; enum-поля вне допустимых значений;
  • v6: конструкция {min, max, nominal}; v10.1: структурные_варианты; v11: основные (технология/
    реализация), обозначение (стандарт), специализация (группа); §12.7: предок/улучшения/real_check;
  • v10.4 (директива 2026-12-06, одна субстанция — одна карточка): названия — список непустых
    строк; одно имя (стем или элемент «названия») в 2+ карточках материалов с РАЗНЫМ cas —
    дубль по имени; один и тот же cas в 2+ карточках — долг Трекера 1, не ошибка линтера;
  • моно↔поли (раздел 3.1 единого алгоритма, этап 2): пара ВЗАИМНАЯ — при моно- или
    поликристаллическом варианте (существует: да) обязателен и второй:
    существует: да или справочный нет;
  • тело: без заголовка «# …», без блок-цитаты («Единый источник данных» / «Материал из канона»),
    без «Чек-листа» (для карточек, у которых он есть в шаблоне).
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
# Единый источник констант и утилит скана (унификация: раньше enum'ы, зоны и
# загрузчик были копиями в нескольких скриптах):
#   konstanty.py — карта зон базы, enum'ы полей (синхронизированы с шаблонами);
#   baza.py — load_fm_dupes (дубли YAML-ключей), find_minmaxnominal (v6).
# Имена ре-экспортируются: getattr(check_cards, "KLASSY_MATERIALOV", …)
# используется Трекером 6 §6 (enum-синхронизация шаблоны ↔ линтер).
from konstanty import (  # noqa: F401 — ре-экспорт для потребителей cc.*
    BEZ_CHEK_LISTA,
    FIZICHESKIE_PREDIELY,
    ISPOLZOVANIE_IZDELI,
    KATEGORII_IZDELI,
    KATEGORII_MODELEI,
    KATEGORII_PROIZVEDENII,
    KATEGORII_STANDARTOV,
    KATEGORII_TEHNOLOGII,
    KLASSY_MATERIALOV,
    LORENTS_ELEKTRONNYI,
    NAPRAVLENIYA_ULUCHSHENIYA,
    OTBRASYVAEMOST,
    PARAMETRY_MATERIALA,
    POLNOTA_SOSTAVA,
    OXVATY_POLNOTY_SOSTAVA,
    PRICHINA_NEZAPOLNENIYA,
    PODSISTEMY,
    SINGONII,
    SREDY_DETAILNO,
    SREDY_HIMSTOIKOSTI,
    TIPY_MODELEI,
    AGREGATNYE_SOSTOYANIYA,
    POLYA_NEPRIMENIMYE_ZHIDKOST_GAZ,
    SOSTOYANIE_PO_VARIANTU,
    VARIANTY_STRUKTUR,
    WIEDEMANN_POROG_METALLA,
    WIEDEMANN_T_K,
    ZONY_IZDELI,
    ZONY_PLANO,
)
from baza import Baza, find_minmaxnominal, load_fm_dupes, ref_to_stem  # noqa: F401 — ре-экспорт; Baza — единый скан (запись 2.4/3.1)


RE_ISO = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_DATE_FIELD = re.compile(
    r"^(\s*(?:создано|обновлено|проверено|дата)\s*:\s*)(\S[^#]*?)(\s*(?:#.*)?)$")
RE_TODO = re.compile(r"\b(TBD|FIXME|XXX)\b")
# v10.3 (шаблон изменён 2026-12-03): cas — номер CAS формата N-N-N или
# null с причиной в комментарии (аудит зоны 2026-12-03: 94 номера /
# 156 null с причиной — 0 проблем)
RE_CAS = re.compile(r"^\d{2,7}-\d{2}-\d$")
RE_STEM = re.compile(r"^[a-z0-9][a-z0-9_\-]*$")

# 2026-12-10 (интеграция анализа Алисы, п. 16 «валидация идентификаторов
# и форматов линтером», анализ/2026-12-10_анализ_полного_прочтения.md):
# (а) даты-семантика — не в будущем и не раньше рождения базы
# (репозиторий создан 2026-11; пол — 2026-10-01, аудит всех зон —
# 0 нарушений); (б) контрольная сумма CAS (check digit CAS — легко
# опечататься/выдумать; аудит: 92 номера — 0 нарушений); (в) формат
# «альтернативы» — CAS-номер или стем файла (аудит: 0 нарушений).
DATA_MIN = (2026, 10, 1)

# 2026-12-22 (улучшение №25, У0 унификации — «единицы измерения», ГОСТ 8.417):
# (плохая запись, правильная запись, пояснение). МПа — уже корректно;
# «мПа·с» — корректная единица вязкости, паттернами не задета.
EDINITSY_GOST: tuple[tuple[str, str, str], ...] = (
    ("°С", "°C", "кириллическая C после знака градуса — латинская C (ГОСТ 8.417)"),
    ("кг/м3", "кг/м³", "кубический метр — надстрочная ³ (ГОСТ 8.417)"),
    ("г/см3", "г/см³", "кубический сантиметр — надстрочная ³ (ГОСТ 8.417)"),
)


def _kontrolnaya_summa_cas(cas: str) -> bool:
    """Check digit CAS: сумма произведений цифр (справа налево, без
    контрольной) на 1,2,3… ≡ последняя цифра (mod 10)."""
    digits = re.sub(r"\D", "", cas)
    if not digits or not digits.isdigit():
        return False
    total = sum(int(ch) * i for i, ch in enumerate(reversed(digits[:-1]), 1))
    return total % 10 == int(digits[-1])


def _data_v_diapazone(value: str) -> str | None:
    """'' если дата в допустимом диапазоне, иначе текст причины."""
    try:
        import datetime as _dt
        d = _dt.date.fromisoformat(str(value).strip())
    except ValueError:
        return "несуществующая дата (календарь)"
    if d > _dt.date.today():
        return "дата в будущем"
    if d < _dt.date(*DATA_MIN):
        return f"дата раньше рождения базы ({DATA_MIN[0]}-10-01)"
    return ""


def ne_zapolnyaetsya_po_prichine(val) -> bool:
    """Значение поля — осознанное незаполнение: строка-причина
    «не заполняется по причине: <причина>».

    Директива пользователя 2026-12-02: поле, которое не заполняется,
    несёт причину СВОИМ ЗНАЧЕНИЕМ; принимается наравне с null там,
    где null разрешён (v10.3: химическая_стойкость). Отслеживает
    Трекер 1 (раздел «Заполненность значений полей»)."""
    return (isinstance(val, str)
            and val.strip().startswith(PRICHINA_NEZAPOLNENIYA))


def _chislo_bez_bool(val) -> bool:
    """Значение — число (int/float), но не bool (bool — подкласс int)."""
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def _fizicheskii_audit(variant: dict, tag: str, errors: list[str]) -> None:
    """Физический аудит числовых свойств варианта материала — улучшение 1
    «проблемы/реестр_улучшений.md» (2026-12-20, анализ/2026-12-10_анализ_ии_улучшений.md
    Q1.4=А2-1): значения вне справочника пределов — ошибка; ловит перепутанные
    единицы и порядок величины (г/см³↔кг/м³, К↔°C, МПа↔ГПа), не разброс марок.
    Wiedemann–Franz: металл (σ ≥ 10⁶ См/м) не может иметь теплопроводность ниже
    электронного предела σ·L·T. Справочник — konstanty.py: FIZICHESKIE_PREDIELY;
    категоризация — lint_backlog.py, категория C (физика)."""
    for blok in ("механические", "термические", "электрические_магнитные"):
        pod = variant.get(blok)
        if not isinstance(pod, dict):
            continue
        for pole, zn in pod.items():
            kluch = f"{blok}.{pole}"
            if kluch not in FIZICHESKIE_PREDIELY or not _chislo_bez_bool(zn):
                continue
            mn, mkh = FIZICHESKIE_PREDIELY[kluch]
            if not (mn <= float(zn) <= mkh):
                errors.append(
                    f"{tag}: {blok}.{pole} = {zn!r} вне физических пределов "
                    f"[{mn}…{mkh}] (справочник konstanty.py: FIZICHESKIE_PREDIELY; "
                    "сверить единицы и источник)")
    term = variant.get("термические")
    elmag = variant.get("электрические_магнитные")
    sigma = (elmag.get("электропроводность_S_м")
             if isinstance(elmag, dict) else None)
    lam = (term.get("теплопроводность_вт_м_к")
           if isinstance(term, dict) else None)
    if _chislo_bez_bool(sigma) and _chislo_bez_bool(lam) \
            and float(sigma) >= WIEDEMANN_POROG_METALLA:
        nizh = float(sigma) * LORENTS_ELEKTRONNYI * WIEDEMANN_T_K
        if float(lam) < nizh:
            errors.append(
                f"{tag}: Wiedemann–Franz: теплопроводность {lam!r} ниже электронного "
                f"предела ≈{nizh:.3g} (σ·L·{WIEDEMANN_T_K:.0f} K) — проверить единицы "
                "σ/λ или источник значений")
    # инвариант рабочих температур (запись владельца 2026-12-21 из «проблемы/
    # нерешенные проблемы.md»: «мне кажется максимальные и минимальные рабочие
    # температуры материалов перепутались из за подбора наихудшего»):
    # наихудшее Tmax — МИНИМУМ, Tmin — МАКСИМУМ (konstanty.py
    # NAIHUDSHIE_NAPRAVLENIYA, правило наихудших значений) — инверсия
    # Tmin ≥ Tmax означает перестановку значений или единиц (границы конверта
    # рабочего диапазона приняты за разброс предела); легитимные исключения
    # (Tmax > Tpl у жидкостей/PCM — работа в расплаве) инвариантом не задеты
    tmin = (term.get("минимальная_рабочая_температура_C")
            if isinstance(term, dict) else None)
    tmax = (term.get("максимальная_рабочая_температура_C")
            if isinstance(term, dict) else None)
    if _chislo_bez_bool(tmin) and _chislo_bez_bool(tmax) \
            and float(tmin) >= float(tmax):
        errors.append(
            f"{tag}: термические: минимальная рабочая {tmin!r} ≥ "
            f"максимальной {tmax!r} — рабочие температуры перепутаны "
            "(наихудшее Tmax — минимум, Tmin — максимум; конверт рабочего "
            "диапазона — не разброс предела — правило наихудших значений)")


# ─────────────────────────── обход базы знаний ───────────────────────────

def collect_cards(root: pathlib.Path) -> list[dict]:
    """Собирает карточки по зонам; возвращает список записей {path, kind, тип, шаблон}.

    ЕДИНЫЙ скан базы — baza.Baza (записи 2.4/3.1 «нерешенные проблемы.md»,
    2026-12-29): прежде собственный обход давал 4341 карточку против 4368
    у Baza — реализации глубины ≠ 4 (22 корневые «доработанная ии
    реализация» + 5 карточек частей) выпадали из проверки; теперь
    множество файлов совпадает с трекерами (cheklist/cascade/export_grafa
    работают через Baza), разъезд счётчиков устранён.

    Зоны изделий с 2026-12-04 ПЛОСКИЕ (миграция migrate_ploskie_izdeliya.py):
    изделия — <имя>.md, части/сборки (уровни 2–4) — <изделие>_часть_<имя>.md,
    обёртки §12.7 — <оригинал>__ии.md и <изделие>__ии_часть_<имя>__ии.md —
    всё в корне зоны одним списком; вложенных каталогов нет, обход как у
    прочих плоских зон (ZONY_PLANO). Различие форматов карточек (полный v11
    с блоком метаданные против плоского v9 частей/сборок/компонентов) —
    не по глубине пути, а по front matter: см. check_card, флаг «часть».
    """
    b = Baza(root)
    # зона → (kind, тип, шаблон); реализации — не в ZONY_PLANO (особый
    # рекурсивный обход Baza: все _index.md любой глубины, глубина 4 —
    # не фильтр: «доработанная ии реализация»/_index.md (глубина 3) и
    # её части (глубина 5) — те же карточки шаблона реализации)
    zona_meta: dict[str, tuple[str, str, str]] = {
        rel: (kind, tip, shablon) for rel, kind, tip, shablon in ZONY_PLANO}
    zona_meta["результаты/модели"] = ("реализация", "реализация_модели",
                                      "шаблон_реализации_модели.md")

    def metazona(p: pathlib.Path, zone: str) -> tuple[str, str, str]:
        kind, tip, shablon = zona_meta[zone]
        # 2026-12-17 (аудит реальности, запись владельца «нерешенные
        # проблемы.md», issue №3375): в зоне «работа и и/изделия» два
        # класса карточек — дельты §12.7 (файлы <оригинал>__ии.md и
        # <изделие>__ии_часть_<имя>__ии.md — kind «обёртка») и ПОЛНЫЕ
        # ИИ-сборки «по собственному замыслу» без предка (SkyNet-
        # LegActuator, SkyNet-PowerBackpack, halve, tsa — перемещены
        # из «реальные данные/изделия» — kind «изделие», шаблон
        # изделия; части/сборки — плоский формат v9 по front matter,
        # как в «реальные данные/изделия»). Различие — по имени файла.
        if zone == "работа и и/изделия" and not (
                p.name.endswith("__ии.md")
                or re.match(r"^.+__ии_часть_.+__ии\.md$", p.name)):
            return "изделие", tip, "шаблон_изделия.md"
        return kind, tip, shablon

    cards: list[dict] = []
    for c in b.cards:
        if c["zone"] not in zona_meta:
            continue            # зона вне карт карточек (не встречается)
        kind, tip, shablon = metazona(c["path"], c["zone"])
        cards.append({"path": c["path"], "kind": kind, "тип": tip,
                      "шаблон": shablon})
    # повреждённые (Baza не смог прочитать/разобрать) не выпадают из
    # проверки: check_card даёт детальный диагноз структуры и формата
    for rel, _prichina in b.broken:
        zone = "/".join(pathlib.Path(rel).parts[:2])
        if zone not in zona_meta:
            continue
        kind, tip, shablon = metazona(root / rel, zone)
        cards.append({"path": root / rel, "kind": kind, "тип": tip,
                      "шаблон": shablon})
    return cards


# ─────────────────────────── автоисправления формата ───────────────────────────

def normalize_date(value: str) -> str | None:
    """ДД.ММ.ГГГГ / ГГГГ.ММ.ДД / ДД/ММ/ГГГГ → ГГГГ-ММ-ДД; None, если не дата и не чинится."""
    v = value.strip().strip("'\"")
    for pat, groups in ((r"^(\d{4})[./](\d{1,2})[./](\d{1,2})$", (1, 2, 3)),
                        (r"^(\d{1,2})[./](\d{1,2})[./](\d{4})$", (3, 2, 1)),
                        (r"^(\d{1,2})/(\d{1,2})/(\d{4})$", (3, 1, 2))):
        m = re.match(pat, v)
        if m:
            y, mo, d = (int(m.group(g)) for g in groups)
            if 1 <= mo <= 12 and 1 <= d <= 31:
                return f"{y:04d}-{mo:02d}-{d:02d}"
    return None


def format_fixes(text: str) -> tuple[str, list[str]]:
    """Канонизация формата файла (в памяти). Возвращает (текст, [описания исправлений])."""
    fixes: list[str] = []
    lines = text.split("\n")

    if text.startswith("\ufeff"):
        fixes.append("удалён UTF-8 BOM")
        lines[0] = lines[0].lstrip("\ufeff")

    if "\r" in text:
        fixes.append("переводы строк CRLF/CR → LF")

    while lines and not lines[0].strip():
        lines.pop(0)
        if "пустые строки перед «---»" not in " ".join(fixes):
            fixes.append("удалены пустые строки перед первым «---» (front matter распознаётся GitHub)")

    n_sp = sum(1 for ln in lines if ln != ln.rstrip())
    if n_sp:
        fixes.append(f"пробелы в конце строк убраны ({n_sp} стр.)")
    lines = [ln.rstrip() for ln in lines]

    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return text, fixes
    text = "\n".join(lines) + "\n"
    if not text.endswith("\n"):
        pass  # недостижимо: join+'\n' всегда даёт EOF-newline
    return text, fixes


def frontmatter_date_fixes(lines: list[str], close_i: int):
    """Нормализация дат полей создано/обновлено/проверено/дата внутри front matter (построчно)."""
    fixes: list[str] = []
    for i in range(1, close_i):
        m = RE_DATE_FIELD.match(lines[i])
        if not m:
            continue
        iso = normalize_date(m.group(2))
        if iso and iso != m.group(2).strip().strip("'\""):
            lines[i] = f"{m.group(1)}{iso}{m.group(3)}"
            fixes.append(f"дата «{m.group(2).strip()}» → {iso} (строка {i + 1})")
    return fixes


def insert_updated(lines: list[str], close_i: int, sozdano: str):
    """метаданные.обновлено отсутствует → вставка после «создано:» (значение создано)."""
    for i in range(1, close_i):
        m = re.match(r"^(\s*)создано\s*:\s*(.+?)\s*(?:#.*)?$", lines[i])
        if m:
            indent, val = m.group(1), m.group(2)
            lines.insert(i + 1, f"{indent}обновлено: {val}")
            return f"метаданные.обновлено ← создано ({val.strip()})"
    return None


# ─────────────────────────── проверки ───────────────────────────

def find_placeholders(node, prefix=""):
    """Незаменённые плейсхолдеры «<…>» в значениях front matter (§24.2)."""
    found: list[str] = []
    if isinstance(node, dict):
        for k, v in node.items():
            p = f"{prefix}.{k}" if prefix else str(k)
            found += find_placeholders(v, p)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            found += find_placeholders(item, f"{prefix}[{i}]")
    elif isinstance(node, str) and re.search(r"<[^<>\n]+>", node):
        found.append(f"{prefix} = {node[:40]!r}")
    return found


ARTIFAKTY_STROK = frozenset(
    ("None", "null", "True", "False", "nan", "NaN", "inf", "-inf"))


def find_strochnye_artefakty(node, prefix=""):
    """Строковые артефакты сериализации (строки 'None'/'null'/'True'/'False'
    и пр.) в значениях front matter — YAML null/bool записывается null/true,
    не строкой (инцидент 2026-12-26: 137 полей — копии BZ и карточки 937f7452f;
    PyYAML парсит голое «None» как строку, Т06 ловил «'None' не число»)."""
    found: list[str] = []
    if isinstance(node, dict):
        for k, v in node.items():
            p = f"{prefix}.{k}" if prefix else str(k)
            found += find_strochnye_artefakty(v, p)
    elif isinstance(node, list):
        for i, item in enumerate(node):
            found += find_strochnye_artefakty(item, f"{prefix}[{i}]")
    elif isinstance(node, str) and node.strip() in ARTIFAKTY_STROK:
        found.append(f"{prefix} = {node!r}")
    return found


def check_card(card: dict, fix: bool, errors: list[str], fixes: list[str]) -> bool:
    """Полный цикл одной карточки: формат → даты → семантика. True = файл изменён."""
    path: pathlib.Path = card["path"]
    rel = path.relative_to(card["_root"])
    tag = f"{rel} ({card['шаблон']})"
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    changed = False

    # 1. формат (BOM, CRLF, пустые строки, хвостовые пробелы, EOF) — в памяти всегда,
    #    запись — только в fix-режиме; заметки едины для обоих режимов
    text, fmt_fixes = format_fixes(raw_text)
    if fmt_fixes:
        fixes.extend(f"{rel}: {f}" for f in fmt_fixes)

    # 1.6 единицы измерения ГОСТ 8.417 (У0 унификации, улучшение №25, 2026-12-22):
    #     кириллическая C после знака градуса и степень «3» без надстрочной —
    #     механическая замена в fix-режиме, ошибка в check-режиме; МПа и мПа·с
    #     (вязкость) корректны — паттернами не задеты
    for ploh, horosho, pochsni in EDINITSY_GOST:
        if ploh in text:
            if fix:
                text = text.replace(ploh, horosho)
                changed = True
                fixes.append(f"{rel}: единица «{ploh}» → «{horosho}» — {pochsni}")
            else:
                errors.append(f"{tag}: единица «{ploh}» — правильно «{horosho}» — {pochsni}")

    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]

    # 1.5 запись нормализованного формата — ДО структурных проверок с ранним
    #     выходом: файл с битой структурой («---» ≠ 2) всё равно получает
    #     канонический формат (BOM/CRLF/пробелы), иначе автоисправление
    #     «висит» в отчёте (✓), а файл не записывается (445 карточек —
    #     см. линт-долг, категория A: ранний выход отменял запись)
    new_text = "\n".join(lines) + "\n"
    if fix and new_text != raw_text:
        path.write_text(new_text, encoding="utf-8", newline="\n")

    # 2. структура «---»
    sep_idx = [i for i, ln in enumerate(lines) if ln.strip() == "---"]
    if not lines or lines[0].strip() != "---":
        errors.append(f"{tag}: строка 1 не «---» — GitHub не распознает front matter "
                      "(см. «Правила структуры файла», п. 1)")
        return changed
    if len(sep_idx) != 2:
        hint = (" — возможно, «---» использован в Markdown-теле: разделы разделяются "
                "только заголовками «##»" if len(sep_idx) > 2 else "")
        errors.append(f"{tag}: разделителей «---» {len(sep_idx)} (ожидается ровно 2){hint}")
        return changed
    open_i, close_i = sep_idx
    body = lines[close_i + 1:]

    if any(ln.strip() == "---" for ln in body):
        errors.append(f"{tag}: в Markdown-теле есть «---» — разделы разделяются только "
                      "заголовками «##» (иначе рендер «склеивает» разделы)")

    # 3. даты → ISO (в памяти всегда — семантика проверяет уже исправленные значения;
    #    непонятные даты остаются и ловятся проверкой формата ниже)
    date_fixes = frontmatter_date_fixes(lines, close_i)
    fixes.extend(f"{rel}: {d}" for d in date_fixes)

    # 4. YAML front matter (+ дубли ключей: парсер молча берёт последний —
    #    значения первых теряются, это ошибка данных, а не формат)
    try:
        data, dup_keys = load_fm_dupes("\n".join(lines[1:close_i]))
    except yaml.YAMLError as exc:
        errors.append(f"{tag}: YAML front matter не парсится: {str(exc).splitlines()[0]}")
        return changed
    if not isinstance(data, dict):
        errors.append(f"{tag}: front matter — не словарь")
        return changed
    if dup_keys:
        po = {}
        for k in dup_keys:
            po[k] = po.get(k, 0) + 1
        spisok = ", ".join(f"«{k}» × {n}" for k, n in sorted(po.items()))
        errors.append(f"{tag}: дубликат YAML-ключа — {spisok} (парсер молча берёт "
                      "последнее вхождение, значения остальных теряются; "
                      "одноимённые блоки слить в один список/блок)")

    # 5. обновлено ← создано (в памяти всегда; если создано тоже нет — ошибка ниже)
    meta = data.get("метаданные")
    if isinstance(meta, dict) and "создано" in meta and "обновлено" not in meta:
        ins = insert_updated(lines, close_i, str(meta["создано"]))
        if ins:
            fixes.append(f"{rel}: {ins}")
            # вставка внутри front matter сдвинула закрывающий «---» на строку вниз
            try:
                data, _dup = load_fm_dupes("\n".join(lines[1:close_i + 1]))
                meta = data.get("метаданные")
            except yaml.YAMLError:
                pass  # вставка не могла сломать YAML (простая строка «ключ: значение»)

    # 5.5 повторная запись: даты и «обновлено» могли дополнительно изменить строки
    #     (первая запись — шаг 1.5, до структурных выходов)
    new_text = "\n".join(lines) + "\n"
    if fix and new_text != raw_text:
        path.write_text(new_text, encoding="utf-8", newline="\n")
    changed = new_text != raw_text

    # ── далее — семантические проверки по распарсенным данным ──
    kind = card["kind"]

    cid = data.get("id")
    # для сквозных проверок (уникальность id, ссылки обёрток §12.7, F62 вариант_id)
    card["id"] = str(cid) if cid else ""
    card["предок"] = str(data.get("предок") or "")
    card["предок_путь"] = str(data.get("предок_путь") or "")
    # карточка плоского формата v9 в зоне изделий (до уплощения 2026-12-04
    # определялась глубиной пути; теперь — по front matter): части/сборки BOM
    # (уровни 2–4) и компоненты (материал-подобные карточки, §12.6) — без
    # обязательного блока метаданные/блок-цитаты/чек-листа; обёртки §12.7
    # (работа и и/изделия) — только их копии частей с типом «часть»
    card["часть"] = kind in ("изделие", "обёртка") and (
        str(data.get("тип")) in ("часть", "сборка")
        or str(data.get("подсистема")) == "компоненты")
    # F62: варианты материала (для проверки ссылок оптимальная_структура.вариант_id)
    if kind == "материал" and isinstance(data.get("структурные_варианты"), list):
        card["варианты"] = {str(v.get("id")) for v in data["структурные_варианты"]
                            if isinstance(v, dict) and v.get("id")}
    # F62: ссылки BOM «материал + вариант_id» (резолвятся в cross_check_errors)
    # + v11.1: ссылки «часть» для сквозной проверки «материалы — только у
    # неделимых частей» (cross_check_errors)
    if data.get("материалы_частей") and isinstance(data["материалы_частей"], list):
        # ── (партия AG 2026-12-24 — слепое пятно CI) сумма долей массы
        # «материалы_частей» ≈ 1.0 (допуск 0.02; R6 — доля в записи материала
        # ОТНОСИТЕЛЬНО самой карточки: часть case betavoltaik — единственный
        # материал, доля 1.0); инцидент партий Y–AB переноса: доли уровня
        # родителя скопированы в карточки частей — суммы 0.15–0.7; раньше
        # сумму проверял только dependency_map.py (file-dependencies.yml,
        # НЕ блокиратор) ──
        dolee_ag = [float(x["доля_массы"]) for x in data["материалы_частей"]
                    if isinstance(x, dict)
                    and isinstance(x.get("доля_массы"), (int, float))]
        if dolee_ag and abs(sum(dolee_ag) - 1.0) > 0.02:
            errors.append(f"{tag}: сумма долей массы материалы_частей = "
                          f"{sum(dolee_ag):.3f} (ожидается 1.0, допуск 0.02; "
                          "доли — относительно самой карточки, R6)")
        refs = []
        mf_chasti = []
        for x in data["материалы_частей"]:
            if not isinstance(x, dict):
                continue
            opt = x.get("оптимальная_структура")
            if isinstance(opt, dict) and opt.get("вариант_id") and x.get("материал"):
                refs.append((str(x["материал"]), str(opt["вариант_id"])))
            if x.get("часть"):
                mf_chasti.append(str(x["часть"]))
        if refs:
            card["_f62"] = refs
        if mf_chasti:
            card["_mf_chasti"] = mf_chasti
    if not cid or not str(cid).strip():
        errors.append(f"{tag}: нет поля id")
    elif re.search(r"[\s<>]", str(cid)):
        errors.append(f"{tag}: id содержит пробелы/угловые скобки: {cid!r}")

    if str(data.get("тип")) != card["тип"]:
        # карточка части/сборки в зоне изделий (уровни 2–4, до уплощения —
        # вложенные): допустимые типы — часть | сборка | изделие
        if card.get("часть") and str(data.get("тип")) in ("часть", "сборка", "изделие"):
            pass  # легальная карточка части/сборки/компонента в зоне изделий
        else:
            errors.append(f"{tag}: тип = {data.get('тип')!r}, ожидается «{card['тип']}» "
                          "(тип фиксирован зоной размещения)")

    # v6: {min, max, nominal}
    for bad in find_minmaxnominal(data):
        errors.append(f"{tag}: поле «{bad}» — конструкция {{min, max, nominal}} "
                      "(v6: одно свойство — одно значение)")

    # плейсхолдеры в значениях + TODO-маркеры
    for ph in find_placeholders(data):
        errors.append(f"{tag}: незаменённый плейсхолдер «<…>» — {ph} (§24.2)")
    todo_hits = RE_TODO.findall(text)
    if todo_hits:
        errors.append(f"{tag}: TODO-маркеры {'/'.join(sorted(set(todo_hits)))} запрещены (§24.2)")

    # строковые артефакты сериализации (инцидент 2026-12-26): 'None'/'null'/
    # 'True'/'False' строкой вместо YAML null/true — правка значений не
    # автоисправляется (сеанс решает, каноническое состояние — null)
    for sa in find_strochnye_artefakty(data):
        errors.append(f"{tag}: строковый артефакт сериализации — {sa} "
                      "(YAML null/bool пишется null/true, не строкой)")

    # метаданные — единый блок (v10/v11); части/сборки/компоненты — плоский
    # формат v9 (без блока; до уплощения 2026-12-04 — вложенные по пути)
    if not isinstance(meta, dict) and not card.get("часть"):
        errors.append(f"{tag}: нет единого блока «метаданные» (v10/v11)")
    elif isinstance(meta, dict):
        if not card.get("часть"):
            for field in ("версия_схемы", "источник", "создано", "обновлено"):
                if field not in meta:
                    errors.append(f"{tag}: в блоке метаданные нет поля «{field}» (v10/v11)")
            for field in ("создано", "обновлено"):
                if field in meta and not RE_ISO.match(str(meta[field]).strip()):
                    errors.append(f"{tag}: метаданные.{field} = {meta[field]!r} — дата должна быть "
                                  "в формате ГГГГ-ММ-ДД")
                elif field in meta:
                    prich = _data_v_diapazone(meta[field])
                    if prich:
                        errors.append(f"{tag}: метаданные.{field} = {meta[field]!r} — "
                                      f"{prich} (аудит-2026-12-10)")

    # тело карточки
    body_text = "\n".join(body)
    first_body = next((ln for ln in body if ln.strip()), "")
    if not (first_body.strip().startswith("<!--") or first_body.strip().startswith("# ")):
        errors.append(f"{tag}: после закрывающего «---» нет заголовка «# …» / HTML-комментария")
    quote = "Материал из канона" if kind == "фант_материал" else "Единый источник данных"
    if quote not in body_text and not card.get("часть"):
        errors.append(f"{tag}: нет блок-цитаты «{quote}»")
    if kind not in BEZ_CHEK_LISTA and "Чек-лист" not in body_text and not card.get("часть"):
        errors.append(f"{tag}: нет раздела «Чек-лист» (есть в шаблоне)")

    # ── типоспецифичные правила (v10.1 / v11 / §12.7) ──
    if kind == "материал":
        # v10.3 (директива шаблона 2026-12-03): cas обязателен — номер CAS
        # (формат N-N-N) или null с причиной; id = material_<cas|имя>
        if "cas" not in data:
            errors.append(f"{tag}: у материала нет поля «cas» (v10.3 — номер "
                          "CAS или null с причиной)")
        else:
            cas_v = data.get("cas")
            if cas_v is not None \
                    and not RE_CAS.match(str(cas_v).strip().strip("'\"")):
                errors.append(f"{tag}: cas = {cas_v!r} — не формат CAS "
                              "N-N-N (v10.3)")
            elif cas_v is not None and not _kontrolnaya_summa_cas(
                    str(cas_v).strip().strip("'\"")):
                # выдуманный/опечатанный номер — phantom-значение (§22):
                # контрольная сумма не сходится
                errors.append(f"{tag}: cas = {cas_v!r} — контрольная сумма "
                              "CAS не сходится (check digit; выдуманный или "
                              "опечатанный номер — проверить источник, "
                              "аудит-2026-12-10)")
        # 2026-12-10 (интеграция анализа Алисы, п. 16): альтернативы —
        # каждая запись CAS-номер (N-N-N) или стем файла (id-подобная
        # строка); семантика поля (сущности базы, не заменители-текст) —
        # алгоритм 13 / ai_improvements.py, здесь только формат
        alts_v = data.get("альтернативы")
        if alts_v is not None:
            spisok = alts_v if isinstance(alts_v, list) else [alts_v]
            for e in spisok:
                s = str(e).strip().strip("'\"")
                if not s:
                    errors.append(f"{tag}: альтернативы — пустая запись "
                                  "(список непустых строк, аудит-2026-12-10)")
                elif not (RE_CAS.match(s) or RE_STEM.match(s)):
                    errors.append(f"{tag}: альтернативы = {s!r} — CAS-номер "
                                  "(N-N-N) или стем файла латиницей, не "
                                  "свободный текст (аудит-2026-12-10)")
        # v10.4 (запрос пользователя 2026-12-06): cas и названия — в card для
        # сквозной проверки «дубль по имени» (cross_check_errors); cas — только
        # валидный номер (null/причина = «»): карточки без номера в группы
        # дублей по субстанции не свазываются, одно имя на 2+ карточках без
        # номера — ошибка (одно имя — одна карточка, синонимы — «названия»)
        cas_s = str(data.get("cas")).strip().strip("'\"") \
            if data.get("cas") is not None else ""
        card["cas"] = cas_s if RE_CAS.match(cas_s) else ""
        # v10.4 (запрос пользователя 2026-12-06): названия — опц. пополняемый
        # список имён-синонимов ТОГО ЖЕ вещества (НЕ заменители — это
        # «альтернативы»): список непустых строк; структурная проверка здесь,
        # дубли — cross_check_errors
        nazv = data.get("названия")
        card["названия"] = []
        if nazv is not None:
            if not isinstance(nazv, list) or not nazv \
                    or not all(isinstance(e, str) and e.strip() for e in nazv):
                errors.append(f"{tag}: названия = {str(nazv)[:60]!r} — "
                              "пополняемый список имён-синонимов "
                              "(непустые строки), не одно значение")
            else:
                card["названия"] = [e.strip() for e in nazv]
        if str(data.get("класс")) not in KLASSY_MATERIALOV:
            errors.append(f"{tag}: класс = {data.get('класс')!r} вне enum "
                          f"({'|'.join(KLASSY_MATERIALOV)})")
        sv = data.get("структурные_варианты")
        if not (isinstance(sv, list) and sv and all(isinstance(v, dict) for v in sv)):
            errors.append(f"{tag}: структурные_варианты — непустой список вариантов (v10.1, F5)")
        else:
            for key in ("id", "вариант", "основной", "существует"):
                if key not in sv[0]:
                    errors.append(f"{tag}: в варианте структурных_вариантов нет поля «{key}» (v10.1)")
            osn = [v for v in sv if str(v.get("основной")) == "да"]
            if len(osn) != 1:
                errors.append(f"{tag}: основных вариантов (основной: да) должно быть ровно 1, "
                              f"найдено {len(osn)}")
            bad_variants = {str(v.get("вариант")) for v in sv
                             if str(v.get("вариант")) not in VARIANTY_STRUKTUR}
            for bv in sorted(bad_variants):
                # все невалидные значения (не только первое — без «лукового
                # подавления»: fix первого не должен вскрывать следующий)
                errors.append(f"{tag}: вариант {bv!r} вне enum (14 значений, v10.1)")
            for v in sv:
                # 2026-12-29 (записи 3–4 «нерешенных проблем»: агрегатные
                # состояния вариантов + опциональность полей по состоянию):
                # агрегатное_состояние — enum + согласованность с «вариант»;
                # для жидкого/газообразного числа в неприменимых полях механики
                # и непустая кристаллография — ошибка
                sost = v.get("агрегатное_состояние")
                varnt = str(v.get("вариант"))
                if sost is not None:
                    if str(sost) not in AGREGATNYE_SOSTOYANIYA:
                        errors.append(f"{tag}: агрегатное_состояние {sost!r} вне "
                                      f"enum (3 значения: {'|'.join(AGREGATNYE_SOSTOYANIYA)})")
                    ozh = SOSTOYANIE_PO_VARIANTU.get(varnt)
                    if ozh and str(sost) != ozh:
                        errors.append(f"{tag}: агрегатное_состояние {sost!r} "
                                      f"не согласовано с вариантом {varnt!r} "
                                      f"(ожидалось {ozh!r})")
                if varnt in ("жидкость", "газ") or str(sost) in ("жидкое", "газообразное"):
                    sost_ispr = str(sost) if sost is not None else varnt
                    mekh = v.get("механические")
                    if isinstance(mekh, dict):
                        for pole in POLYA_NEPRIMENIMYE_ZHIDKOST_GAZ:
                            zn = mekh.get(pole)
                            if isinstance(zn, (int, float)) and not isinstance(zn, bool):
                                errors.append(f"{tag}: вариант {v.get('id')!r} ({sost_ispr}): "
                                              f"механические.{pole} = {zn!r} — поле "
                                              "неприменимо для жидкого/газообразного "
                                              "агрегатного состояния (правило физических "
                                              "причин, класс агрегатного состояния; "
                                              "значение-причина в поле)")
                    kgd = v.get("кристаллография")
                    if isinstance(kgd, dict) and kgd:
                        errors.append(f"{tag}: вариант {v.get('id')!r} ({sost_ispr}): "
                                      "кристаллография непуста — для жидкого/газообразного "
                                      "блок опускается (шаблон v10.3)")
                _fizicheskii_audit(v, tag, errors)
                kg = v.get("кристаллография")
                if isinstance(kg, dict) and kg.get("сингония") is not None:
                    sg = str(kg.get("сингония"))
                    if sg not in SINGONII:
                        errors.append(f"{tag}: сингония = {sg!r} вне enum (10 значений, v10.2: "
                                      f"{'|'.join(SINGONII)})")
                eco = v.get("экономика")
                if eco is not None and not isinstance(eco, dict):
                    errors.append(f"{tag}: экономика варианта {v.get('id')!r} — блок "
                                  "(цена_usd_kg/форма_поставки/условия_цены), "
                                  f"а не значение: {str(eco)[:60]!r}")
                # v10.3 (директива пользователя 2026-12-02): химическая_стойкость —
                # значения полей ТОЛЬКО ЧИСЛА 0–5; текстовые оценки («высокая» и
                # т.п., v10.1–v10.2) — ошибка. null/отсутствие = не_определён.
                chem = v.get("химическая_стойкость")
                if chem is not None:
                    vid_var = v.get("id")
                    if not isinstance(chem, dict):
                        errors.append(f"{tag}: химическая_стойкость варианта "
                                      f"{vid_var!r} — блок 9 сред + (опц.) "
                                      "среды_детально, а не значение: "
                                      f"{str(chem)[:60]!r}")
                    else:
                        for sreda, val in chem.items():
                            if sreda == "скорость_коррозии_мм_год":
                                if val is not None \
                                        and not ne_zapolnyaetsya_po_prichine(val) \
                                        and (isinstance(val, bool)
                                             or not isinstance(val, (int, float))):
                                    errors.append(
                                        f"{tag}: химическая_стойкость."
                                        f"скорость_коррозии_мм_год = {val!r} — "
                                        "число, null или значение-причина "
                                        f"«{PRICHINA_NEZAPOLNENIYA} …» "
                                        "(v10.3; директива 2026-12-02)")
                                continue
                            if sreda == "среды_детально":
                                if isinstance(val, dict):
                                    for sreda_d, entry in val.items():
                                        if sreda_d not in SREDY_DETAILNO:
                                            errors.append(
                                                f"{tag}: среды_детально.{sreda_d!r} "
                                                "не входит в канонический энум "
                                                "SREDY_DETAILNO (v10.3 — сначала "
                                                "расширьте энум в konstanty.py)")
                                        if not isinstance(entry, dict):
                                            errors.append(
                                                f"{tag}: среды_детально.{sreda_d} — "
                                                "блок (оценка/…), а не значение")
                                            continue
                                        o = entry.get("оценка")
                                        if isinstance(o, bool) or not isinstance(o, int) \
                                                or not 0 <= o <= 5:
                                            errors.append(
                                                f"{tag}: среды_детально.{sreda_d}."
                                                f"оценка = {o!r} — ЧИСЛО 0–5 "
                                                "(v10.3, директива: текст "
                                                "запрещён)")
                                        for fld_n in ("концентрация_pct",
                                                      "температура_C",
                                                      "изменение_массы_pct",
                                                      "сохранение_прочности_pct"):
                                            val_n = entry.get(fld_n)
                                            if val_n is not None \
                                                    and not ne_zapolnyaetsya_po_prichine(val_n) \
                                                    and (
                                                    isinstance(val_n, bool)
                                                    or not isinstance(val_n, (int, float))):
                                                errors.append(
                                                    f"{tag}: среды_детально."
                                                    f"{sreda_d}.{fld_n} = {val_n!r}"
                                                    " — число, null или "
                                                    "значение-причина "
                                                    f"«{PRICHINA_NEZAPOLNENIYA} …» "
                                                    "(v10.3; директива 2026-12-02)")
                                continue
                            if sreda not in SREDY_HIMSTOIKOSTI:
                                errors.append(
                                    f"{tag}: химическая_стойкость.{sreda!r} — "
                                    "неизвестная среда (enum 9: вода_и_влажность|"
                                    "кислоты|щёлочи|солевой_туман|"
                                    "растворители_и_топливо|"
                                    "высокотемпературное_окисление|уф_излучение|"
                                    "радиация|биоповреждения)")
                                continue
                            if val is None \
                                    or ne_zapolnyaetsya_po_prichine(val):
                                continue  # null = не_определён, причина —
                                          # осознанное незаполнение (директива
                                          # 2026-12-02) — допустимо
                            if isinstance(val, bool) or not isinstance(val, int):
                                errors.append(
                                    f"{tag}: химическая_стойкость.{sreda} = "
                                    f"{val!r} — ДОЛЖНО БЫТЬ ЧИСЛОМ 0–5 (v10.3, "
                                    "директива пользователя: текстовые оценки "
                                    "запрещены; миграция: высокая→4, средняя→3, "
                                    "низкая→1, нестойкий→0, не_определён→null); "
                                    "незаполняемое поле — значение-причина "
                                    f"«{PRICHINA_NEZAPOLNENIYA} …» "
                                    "(директива 2026-12-02)")
                            elif not 0 <= val <= 5:
                                errors.append(
                                    f"{tag}: химическая_стойкость.{sreda} = {val} "
                                    "вне диапазона 0–5 (v10.3)")
            if len({str(v.get("id")) for v in sv}) != len(sv):
                errors.append(f"{tag}: id вариантов структурных_вариантов не уникальны")
            # моно↔поли (раздел 3.1 единого алгоритма, этап 2): пара ВЗАИМНАЯ — при любом из вариантов
            # (моно или поли, существует: да) обязателен явный ответ и о втором
            poly_da = [v for v in sv if str(v.get("вариант")) == "поликристаллический"
                       and str(v.get("существует")) == "да"]
            mono_da = [v for v in sv if str(v.get("вариант")) == "монокристаллический"
                       and str(v.get("существует")) == "да"]
            mono_otvet = [v for v in sv if str(v.get("вариант")) == "монокристаллический"
                          and str(v.get("существует")) in ("да", "нет")]
            poly_otvet = [v for v in sv if str(v.get("вариант")) == "поликристаллический"
                          and str(v.get("существует")) in ("да", "нет")]
            if poly_da and not mono_otvet:
                errors.append(f"{tag}: поликристаллический вариант без монокристаллического — "
                              f"добавьте вариант «монокристаллический»: существует: да (монокристалл "
                              f"существует) или справочный существует: нет (монокристалла нет) "
                              f"(раздел 3.1, этап 2)")
            if mono_da and not poly_otvet:
                errors.append(f"{tag}: монокристаллический вариант без поликристаллического — "
                              f"добавьте вариант «поликристаллический»: существует: да (порошок, "
                              f"спечённая керамика, осаждённая плёнка) или справочный "
                              f"существует: нет (поликристалла нет) (раздел 3.1, этап 2)")
        if isinstance(meta, dict) and str(meta.get("реальность")) not in ("", "реальный") \
                and "реальность" in meta:
            errors.append(f"{tag}: метаданные.реальность = {meta.get('реальность')!r} — "
                          "в реальные данные/ только реальный")

    if kind == "фант_материал":
        if str(data.get("класс")) != "фантастический_материал":
            errors.append(f"{tag}: класс = фантастический_материал (§12.3a)")
        if not data.get("канон_факты"):
            errors.append(f"{tag}: нет блока канон_фактов (§12.3a)")
        if str(data.get("химический_состав")) != "не_определён":
            errors.append(f"{tag}: химический_состав = не_определён (реальный состав запрещён)")
        if isinstance(meta, dict) and str(meta.get("реальность")) != "канон":
            errors.append(f"{tag}: метаданные.реальность = канон")

    if kind == "изделие":
        if str(data.get("категория")) not in KATEGORII_IZDELI:
            errors.append(f"{tag}: категория = {data.get('категория')!r} вне enum "
                          f"({'|'.join(KATEGORII_IZDELI)})")

        # ── (директива владельца 2026-12-18, запись 2 «проблемы/
        # нерешенные проблемы.md») поле «использование» — роль изделия
        # в реализациях моделей: опорный_прототип_реализации (числится в
        # опорные_прототипы модели — обратная связь) |
        # используется_в_реализации (входит в используемые_изделия ≥1
        # реализации) | не_используется_в_реализации. Обязательно для
        # верхнего уровня (тип: изделие) зоны «реальные данные/изделия»;
        # части/сборки поле не несут; полные ИИ-сборки «работа и и/изделия» —
        # опц. Сверка значения с фактом — cross_check_errors ──
        # ── (запись 2 «проблемы/нерешенные проблемы.md», 2026-12-22)
        # поле «альтернативы» изделий — перечень аналогов-изделий:
        # значения — ТОЛЬКО стемы карточек изделий (CAS-номера —
        # принадлежность материалов, изделиям не присваиваются);
        # формат — здесь, семантика — алгоритм 3.2 этап 1 п. 6
        # (полный подбор; заглушки — правила коммитов 5.1 п. 1 «изделия») ──
        alts_v = data.get("альтернативы")
        if alts_v is not None:
            spisok = alts_v if isinstance(alts_v, list) else [alts_v]
            for e in spisok:
                s = str(e).strip().strip("'\"")
                if not s:
                    errors.append(f"{tag}: альтернативы — пустая запись "
                                  "(список непустых стемов, запись 2 2026-12-22)")
                elif not RE_STEM.match(s):
                    errors.append(f"{tag}: альтернативы = {s!r} — стем файла "
                                  "изделия латиницей (не id с префиксом, не "
                                  "CAS, не свободный текст; запись 2 2026-12-22)")

        if str(data.get("тип")) == "изделие":
            # тип=изделие — верхний уровень И компоненты (§12.6; материал-
            # подобные карточки тоже входят в используемые_изделия
            # реализаций); части/сборки (тип: часть|сборка) поле не несут
            zona_real = str(card["path"].relative_to(card["_root"])
                            ).startswith("реальные данные")
            isp = data.get("использование")
            if zona_real and isp is None:
                errors.append(f"{tag}: нет поля «использование» (директива "
                              "2026-12-18, запись 2 «нерешенные проблемы.md»: "
                              "изделия (тип: изделие, вкл. компоненты) зоны "
                              "«реальные данные/изделия» несут поле — опорный "
                              "прототип / используется / не используется)")
            if isp is not None:
                if str(isp) not in ISPOLZOVANIE_IZDELI:
                    errors.append(f"{tag}: использование = {isp!r} вне enum "
                                  f"({'|'.join(ISPOLZOVANIE_IZDELI)})")
                card["_ispolz"] = str(isp)

        # ── v11.1 (запрос пользователя 2026-12-04): правило неделимости ──
        # лист дерева (дочерних_частей нет) = «неделимый»; «промежуточный» —
        # только узлы с дочерними частями. Материалы привязаны только к
        # неделимым частям; состав сборок наследуется (наследуемые_материалы)
        docher = data.get("дочерние_части")
        uroven = str(data.get("уровень_иерархии"))
        # для сквозной проверки (cross_check_errors): у каких узлов есть дети
        card["_docher"] = docher or []
        if str(data.get("тип")) in ("изделие", "часть", "сборка") \
                and not docher and uroven != "неделимый":
            errors.append(f"{tag}: лист без дочерних_частей с меткой «{uroven}»"
                          " — лист дерева помечается «неделимый» (v11.1; "
                          "материалы — только у неделимых частей)")

        # значимые_параметры — машиночитаемый контекст части для подбора
        # альтернатив (алгоритм 13): ТОЛЬКО в собственной записи материала
        # неделимой части (часть = собственный id); имена — канон
        # PARAMETRY_MATERIALA; значения — направление улучшения
        for zapis in (data.get("материалы_частей") or []):
            if not isinstance(zapis, dict):
                continue
            zp = zapis.get("значимые_параметры")
            if zp is None:
                continue
            if str(zapis.get("часть")) != str(cid):
                errors.append(
                    f"{tag}: значимые_параметры — только в собственной записи "
                    f"материала неделимой части (часть = {cid!r}; запись о "
                    f"{zapis.get('часть')!r}, v11.1; единый источник — карточка "
                    "самой части)")
                continue
            if not isinstance(zp, dict):
                errors.append(f"{tag}: значимые_параметры — блок "
                              "{параметр: увеличение|уменьшение}, а не значение: "
                              f"{str(zp)[:60]!r} (v11.1)")
                continue
            for param, napr in zp.items():
                if param not in PARAMETRY_MATERIALA:
                    errors.append(
                        f"{tag}: значимые_параметры.{param!r} не входит в "
                        "канонический энум PARAMETRY_MATERIALA (v11.1 — "
                        "сначала расширьте энум в konstanty.py)")
                if str(napr) not in NAPRAVLENIYA_ULUCHSHENIYA:
                    errors.append(
                        f"{tag}: значимые_параметры.{param} = {napr!r} — "
                        "направление улучшения (увеличение|уменьшение, v11.1)")

        # отбрасывание_при_интеграции — можно ли отбросить часть при
        # интеграции изделий в одно (типовой случай — корпус)
        otbr = data.get("отбрасывание_при_интеграции")
        if otbr is not None:
            if docher:
                errors.append(f"{tag}: отбрасывание_при_интеграции — только у "
                              "карточек без дочерних_частей (неделимых, v11.1)")
            elif not isinstance(otbr, dict):
                errors.append(f"{tag}: отбрасывание_при_интеграции — блок "
                              "(отбрасываема/причина), а не значение: "
                              f"{str(otbr)[:60]!r} (v11.1)")
            else:
                if str(otbr.get("отбрасываема")) not in OTBRASYVAEMOST:
                    errors.append(f"{tag}: отбрасывание_при_интеграции."
                                  f"отбрасываема = {otbr.get('отбрасываема')!r}"
                                  " вне enum (да|нет|при_условии, v11.1)")
                if str(otbr.get("отбрасываема")) in ("да", "при_условии") \
                        and not str(otbr.get("причина") or "").strip():
                    errors.append(f"{tag}: отбрасывание_при_интеграции без "
                                  "причины — для да/при_условии обязательна "
                                  "физика и условие (v11.1)")

        # полнота_состава — сверка перечня материалов и технологий с внешним
        # источником, от полного перечня источника (требования к ии/
        # правила_полноты_состава.md; доп. 2026-12-06 — охват); верхний уровень
        psost = data.get("полнота_состава")
        if psost is not None:
            if str(data.get("тип")) != "изделие":
                errors.append(f"{tag}: полнота_состава — поле карточки изделия "
                              "верхнего уровня, не части (v11.1)")
            elif not isinstance(psost, dict):
                errors.append(f"{tag}: полнота_состава — блок "
                              "(статус/источник/проверено), а не значение: "
                              f"{str(psost)[:60]!r} (v11.1)")
            else:
                if str(psost.get("статус")) not in POLNOTA_SOSTAVA:
                    errors.append(f"{tag}: полнота_состава.статус = "
                                  f"{psost.get('статус')!r} вне enum "
                                  "(проверено|не_проверено, v11.1)")
                oxvat = psost.get("охват")
                if oxvat is not None and str(oxvat) not in OXVATY_POLNOTY_SOSTAVA:
                    errors.append(f"{tag}: полнота_состава.охват = "
                                  f"{oxvat!r} вне enum (материалы_и_"
                                  "технологии|материалы, доп. 2026-12-06); "
                                  "охват — опц.: сверки по редакции до "
                                  "2026-12-06 — без поля (= «материалы»)")
                if str(psost.get("статус")) == "проверено":
                    if not str(psost.get("источник") or "").strip():
                        errors.append(f"{tag}: полнота_состава.статус = "
                                      "проверено без источника (URL teardown/"
                                      "BOM обязателен — требования к ии/"
                                      "правила_полноты_состава.md, v11.1)")
                    if not RE_ISO.match(str(psost.get("проверено") or "")):
                        errors.append(f"{tag}: полнота_состава.проверено = "
                                      f"{psost.get('проверено')!r} — дата "
                                      "сверки в формате ГГГГ-ММ-ДД (v11.1)")

    if kind == "технология":
        if str(data.get("категория")) not in KATEGORII_TEHNOLOGII:
            errors.append(f"{tag}: категория = {data.get('категория')!r} вне enum "
                          f"({'|'.join(KATEGORII_TEHNOLOGII)})")
        # ── (партия AH 2026-12-24 — YAML-свёртка прототипа) блок
        # классификации: область_применения — НЕПУСТОЙ список; прототип —
        # null или id-строка; мусор «null - …» (строка-свёртка списка
        # область_применения) — ошибка. Инцидент: «прототип: null» между
        # ключом и списком — YAML свернул оба поля в скаляр, область
        # применения потеряна, проверка присутствия молчала ──
        obl = data.get("область_применения")
        if not (isinstance(obl, list) and obl):
            errors.append(f"{tag}: область_применения — непустой список "
                          f"(сейчас: {str(obl)[:50]!r}; YAML-свёртка? партия AH "
                          "2026-12-24)")
        prot_v = data.get("прототип")
        if prot_v is not None and (
                not isinstance(prot_v, str) or not prot_v.strip()
                or prot_v.strip().startswith("null")
                or " - " in prot_v):
            errors.append(f"{tag}: прототип = {str(prot_v)[:60]!r} — null или "
                          "id технологии-прототипа, не YAML-свёртка списка "
                          "(партия AH 2026-12-24)")
        osn = data.get("основные")
        if not isinstance(osn, dict):
            errors.append(f"{tag}: нет блока основных параметров режима")
        else:
            for field in ("температура_режима_C", "давление_Pa", "время_цикла_s",
                          "кпд_pct", "производительность_шт_ч",
                          "потребление_энергии_kWh", "потребление_воды_L"):
                if field not in osn:
                    errors.append(f"{tag}: в основных нет поля «{field}» (v11)")
        if "прототип" not in data:
            errors.append(f"{tag}: нет поля «прототип» (v11 — для наследуемых)")

    if kind == "модель":
        if "класс" in data:
            errors.append(f"{tag}: поле «класс» удалено (дубль тип_модели, v3)")
        if str(data.get("тип_модели")) not in TIPY_MODELEI:
            errors.append(f"{tag}: тип_модели = {data.get('тип_модели')!r} вне enum §11.0")
        if str(data.get("категория")) not in KATEGORII_MODELEI:
            errors.append(f"{tag}: категория = {data.get('категория')!r} вне enum (11 значений)")
        # ── ДВА поля подсистем (директива 2026-12-10): (а) критически
        # необходимые — логический минимум, непустое; (б) expected —
        # найденные в источниках; инвариант (а) ⊆ (б) — попытка найти
        # источники (не убирать критические) ──
        krit = data.get("критически_необходимые_подсистемы")
        if not (isinstance(krit, list) and krit):
            errors.append(f"{tag}: критически_необходимые_подсистемы — "
                          "непустой список (логический минимум типа, "
                          "директива 2026-12-10)")
        else:
            ne_v_enum = [str(k) for k in krit if str(k) not in PODSISTEMY]
            if ne_v_enum:
                errors.append(f"{tag}: критически_необходимые_подсистемы "
                              f"вне справочника §11.0: {', '.join(ne_v_enum)}")
            ozh = data.get("expected_subsystems") or []
            vne_expected = [str(k) for k in krit
                            if str(k) not in [str(o) for o in ozh]]
            if vne_expected:
                errors.append(f"{tag}: инвариант (директива 2026-12-10): "
                              "критически необходимые подсистемы должны "
                              "включаться в expected_subsystems (не "
                              f"включены: {', '.join(vne_expected)}; попытка "
                              "найти источники — все произведения + "
                              "иерархия 2.3.1)")

        # ── (директива владельца 2026-12-18, запись 2 «проблемы/
        # нерешенные проблемы.md») опорные_прототипы — непустой список
        # реальных изделий-прототипов реализации модели («каждая модель
        # должна иметь один или более прототипов реализации — например,
        # для гуманоидных моделей это человекообразные роботы, для хк-танка —
        # реальные танки»). Резолв ссылок и двусторонний инвариант (изделие
        # с использованием «опорный_прототип_реализации» числится у ≥1
        # модели) — cross_check_errors ──
        opornye = data.get("опорные_прототипы")
        if not (isinstance(opornye, list) and opornye):
            errors.append(f"{tag}: опорные_прототипы — непустой список "
                          "(директива 2026-12-18, запись 2: каждая модель "
                          "должна иметь один или более прототипов "
                          "реализации; подбор по типу_модели — семантика "
                          "ИИ-сессии, долг поиска платформы — честной "
                          "пометкой в комментарии поля)")
        else:
            card["_opornye"] = [str(x) for x in opornye]

    if kind == "реализация":
        # (директива 2026-12-18, запись 2) используемые изделия — для
        # кросс-сверки поля «использование» изделий (используется_в_
        # реализации ↔ входит в используемые_изделия ≥1 реализации)
        card["_isp_izdelia"] = [str(x) for x in (data.get("используемые_изделия") or [])]
        if str((meta or {}).get("вариант")) not in ("промышленный", "ии-улучшенный"):
            errors.append(f"{tag}: метаданные.вариант = промышленный | ии-улучшенный")
        osn = data.get("основные")
        if not isinstance(osn, dict):
            errors.append(f"{tag}: нет блока основных")
        else:
            for field in ("масса_kg", "выработка_энергии_W", "выработка_тепла_W"):
                if field not in osn:
                    errors.append(f"{tag}: в основных нет поля «{field}»")

    if kind == "стандарт":
        for field in ("обозначение", "название", "статус_действия"):
            if field not in data:
                errors.append(f"{tag}: нет поля «{field}» (v11)")
        if str(data.get("категория")) not in KATEGORII_STANDARTOV:
            errors.append(f"{tag}: категория = {data.get('категория')!r} вне enum "
                          f"({'|'.join(KATEGORII_STANDARTOV)})")
        if isinstance(meta, dict) and "реальность" in meta \
                and str(meta.get("реальность")) != "реальный":
            errors.append(f"{tag}: метаданные.реальность = реальный")

    if kind == "группа":
        spec = data.get("специализация")
        if not (isinstance(spec, list) and spec):
            errors.append(f"{tag}: специализация — непустой список направлений (v11)")
        if "изделий_в_группе_счёт" in data:
            errors.append(f"{tag}: счётчик изделий_в_группе_счёт удалён (v11 — вычисляемые "
                          "значения — в списках/CI)")
        if isinstance(meta, dict) and "реальность" in meta \
                and str(meta.get("реальность")) != "реальный":
            errors.append(f"{tag}: метаданные.реальность = реальный")

    if kind == "произведение":
        if str(data.get("категория")) not in KATEGORII_PROIZVEDENII:
            errors.append(f"{tag}: категория = {data.get('категория')!r} вне enum "
                          f"({'|'.join(KATEGORII_PROIZVEDENII)})")
        if not data.get("название"):
            errors.append(f"{tag}: нет поля «название»")
        if not re.match(r"^\d{4}$", str(data.get("год") or "")):
            errors.append(f"{tag}: год = ГГГГ (4 цифры)")
        if not re.match(r"^work_\d+\.md$", path.name):
            errors.append(f"{tag}: имя файла должно быть work_NNN.md (§15a.1)")

    if kind == "обёртка":
        if not str(cid or "").endswith("__ii"):
            errors.append(f"{tag}: id должен заканчиваться на «__ii» (id предка + __ii, §12.7)")
        # зоны изделий плоские с 2026-12-04: обёртка ВСЕГДА файл — единое
        # правило с материалами/технологиями (до уплощения изделиям
        # разрешалась папка <оригинал>__ии/_index.md — случай упразднён);
        # копии частей обёртки — <изделие>__ии_часть_<имя>__ии.md
        if not (path.name.endswith("__ии.md")
                or re.match(r"^.+__ии_часть_.+__ии\.md$", path.name)):
            errors.append(f"{tag}: файл должен называться «<оригинал>__ии.md» "
                          "(части обёртки — «<изделие>__ии_часть_<имя>__ии.md»), "
                          "§15a.1")
        if not data.get("предок"):
            errors.append(f"{tag}: нет поля «предок» (§12.7)")
        if not data.get("предок_путь"):
            errors.append(f"{tag}: нет поля «предок_путь» (§12.7)")
        uluch = data.get("улучшения")
        if not (isinstance(uluch, list) and uluch and isinstance(uluch[0], dict)):
            errors.append(f"{tag}: улучшения — список ≥1 записи (§12.7)")
        elif any(k not in uluch[0] for k in ("тип", "что", "причина", "источник")):
            errors.append(f"{tag}: в записи улучшений нет тип/что/причина/источник (§12.7)")
        rc = data.get("real_check")
        if not (isinstance(rc, dict) and "статус" in rc and "метод" in rc):
            errors.append(f"{tag}: real_check (статус/метод) обязателен (§12.7)")
        m = meta if isinstance(meta, dict) else {}
        if str(m.get("версия")) != "ии-улучшенная":
            errors.append(f"{tag}: метаданные.версия = ии-улучшенная")
        if str(m.get("статус_реальности")) != "ии-улучшенная":
            errors.append(f"{tag}: метаданные.статус_реальности = ии-улучшенная")
        if str(m.get("ии_перепроектирован")) != "да":
            errors.append(f"{tag}: метаданные.ии_перепроектирован = да")

    return changed


# ─────────────────────────── main ───────────────────────────

PREFIX_KOPII = "результаты/модели/"   # зона штатных копий реализаций (Трекер 0)


def cross_check_errors(cards: list[dict], root: pathlib.Path) -> list[str]:
    """Сквозные проверки всей базы (после check_card каждой карточки):

    • id — уникальный (шаблоны «Состав 21»). Исключение — штатные копии
      реализаций: карточка изделия копируется в
      результаты/модели/<модель>/<тип> реализация/<имя>/_index.md с сохранением
      id (заявленный дизайн ведомости реализаций, см. Трекер 0 в
      issue_trackers.py — «Копии реализаций моделей (штатный механизм, не
      ошибка)»: ошибка — только несколько оригиналов с одним id;
    • §12.7: предок и предок_путь обёртки существуют в базе;
    • F62: оптимальная_структура.вариант_id из материалы_частей указывает
      на существующий вариант указанного материала (иначе ссылка гниёт
      молча — при переименовании варианта в карточке материала);
    • v10.4 (запрос пользователя 2026-12-06): дубликаты материалов — одно
      нормализованное имя (стем файла или элемент «названия») в 2+ карточках
      с РАЗНЫМ cas — ошибка; один и тот же cas в 2+ карточках — дубль по
      субстанции, НЕ ошибка линтера (долг слияния — раздел «Дубли по CAS»
      Трекера 1 в issue_trackers.py: партиями, как причины-«нет данных»).
    """
    errors: list[str] = []

    # id — уникальный (кроме штатных копий реализаций — см. docstring)
    ids: dict[str, list[str]] = {}
    for card in cards:
        cid = card.get("id")
        if cid:
            ids.setdefault(cid, []).append(str(card["path"].relative_to(root)))
    for cid, rels in ids.items():
        if len(rels) < 2:
            continue
        orig = [r for r in rels if not r.startswith(PREFIX_KOPII)]
        kopi = [r for r in rels if r.startswith(PREFIX_KOPII)]
        if kopi and len(orig) <= 1:
            continue  # штатные копии реализаций с единственным оригиналом (Трекер 0)
        spisok = " и ".join(rels[:2]) + (f" (+{len(rels) - 2})" if len(rels) > 2 else "")
        errors.append(f"id «{cid}» не уникален: {spisok} "
                      "(id уникален в пределах базы знаний; копии реализаций — "
                      "штатный механизм, см. Трекер 0)")

    # v10.4 (запрос пользователя 2026-12-06): дубликаты материалов — одно
    # нормализованное имя (стем файла или элемент «названия») в 2+ карточках
    # с РАЗНЫМ cas — ошибка (одно имя — одна карточка; синонимы — «названия»,
    # ссылка-синоним — ALIASES в sync_materials.py). Один и тот же cas в 2+
    # карточках — дубль по субстанции (оксид алюминия/глинозём/корунд/сапфир —
    # CAS 1344-28-1): НЕ ошибка линтера — долг слияния партиями, раздел
    # «Дубли по CAS» Трекера 1 (issue_trackers.py), иначе CI падает на
    # существующих карточках
    # ── (директива владельца 2026-12-18, запись 2 «проблемы/нерешенные
    # проблемы.md») инварианты поля «использование» изделий и поля
    # «опорные_прототипы» моделей — сверка значения с фактом:
    # (а) «используется_в_реализации» ↔ id входит в используемые_изделия
    #     хотя бы одной реализации;
    # (б) «не_используется_в_реализации» ↔ id НЕ входит ни в одну реализацию;
    # (в) «опорный_прототип_реализации» ↔ id числится в опорные_прототипы
    #     хотя бы одной модели;
    # (г) каждый id опорных_прототипов модели резолвится в изделие верхнего
    #     уровня (тип: изделие, не часть/сборка).
    used: set[str] = set()
    for card in cards:
        if card.get("kind") == "реализация":
            for x in card.get("_isp_izdelia") or []:
                used.add(ref_to_stem(x))
    # стемы карточек изделий (тип: изделие): id-стем + стем файла — как в
    # check_requirements.py (ZONY_NOSITELEI): ссылка и карточка совпадают
    # по стему независимо от префикса id (izdelie_)
    opornye_map: dict[str, list[str]] = {}
    for card in cards:
        if card.get("kind") == "модель":
            for iid in card.get("_opornye") or []:
                opornye_map.setdefault(ref_to_stem(iid),
                                       []).append(str(card.get("id")))
    stems_izdeli: set[str] = set()
    for card in cards:
        if card.get("kind") == "изделие":
            for st in (ref_to_stem(card.get("id") or ""),
                       card["path"].stem):
                if st:
                    stems_izdeli.add(st)
    for card in cards:
        isp = card.get("_ispolz")
        if not isp:
            continue
        card_stems = {ref_to_stem(card.get("id") or ""), card["path"].stem}
        relp = str(card["path"].relative_to(root))
        if not relp.startswith("реальные данные"):
            continue  # ИИ-сборки «работа и и» — поле опц., сверка не требуется
        v_used = bool(card_stems & used)
        if isp == "используется_в_реализации" and not v_used:
            errors.append(f"{relp}: использование = используется_в_реализации, "
                          "но изделие не входит в используемые_изделия ни "
                          "одной реализации (сверьте с фактом — директива "
                          "2026-12-18, запись 2)")
        if isp == "не_используется_в_реализации" and v_used:
            errors.append(f"{relp}: использование = не_используется_в_"
                          "реализации, но изделие входит в используемые_"
                          "изделия реализаций (соизмените поле — директива "
                          "2026-12-18, запись 2)")
        if isp == "опорный_прототип_реализации" \
                and not (card_stems & set(opornye_map)):
            errors.append(f"{relp}: использование = опорный_прототип_"
                          "реализации, но изделие не числится в "
                          "опорные_прототипы ни одной модели (добавьте id в "
                          "поле опорные_прототипы модели по её типу_модели)")
    for card in cards:
        if card.get("kind") != "модель":
            continue
        mid = str(card.get("id"))
        for iid in card.get("_opornye") or []:
            if ref_to_stem(iid) not in stems_izdeli:
                errors.append(f"модель {mid}: опорные_прототипы: «{iid}» "
                              "не резолвится в изделие (тип: изделие) базы")

    def _norm_imya(s: str) -> str:
        return re.sub(r"[^0-9a-zа-я]+", "", str(s).lower().replace("ё", "е"))

    imena: dict[str, dict[str, str]] = {}   # имя → {стем: cas}
    for card in cards:
        if card.get("kind") != "материал":
            continue
        stem = card["path"].stem
        cas = str(card.get("cas") or "")
        for nm in [stem] + list(card.get("названия") or []):
            key = _norm_imya(nm)
            if key:
                imena.setdefault(key, {})[stem] = cas
    for key, po_stemam in imena.items():
        if len(po_stemam) < 2:
            continue
        casy = set(po_stemam.values())
        if len(casy) == 1 and "" not in casy:
            continue  # одна субстанция — дубль по CAS: долг Трекера 1, не линтера
        spisok = ", ".join(po_stemam)
        errors.append(f"имя «{key}» в {len(po_stemam)} карточках материалов "
                      f"({spisok}) — дубль по имени: одно имя — одна карточка, "
                      "синонимы — поле «названия» карточки (директива "
                      "2026-12-06); совпадает и cas — слить карточки "
                      "(Трекер 1, «Дубли по CAS»)")

    # §12.7: предок существует
    for card in cards:
        if card.get("kind") != "обёртка":
            continue
        rel = str(card["path"].relative_to(root))
        predok = card.get("предок")
        if predok and predok not in ids:
            errors.append(f"{rel}: предок «{predok}» не найден среди карточек базы (§12.7)")
        pput = card.get("предок_путь")
        if pput:
            f = root / (pput if pput.endswith(".md") else pput + ".md")
            # зоны плоские с 2026-12-04: предок обёртки — всегда файл
            # <имя>.md (изделия — реальные данные/изделия/<имя>.md, до
            # уплощения предку-изделию разрешалась папка <имя>/_index.md)
            if not f.is_file():
                errors.append(f"{rel}: предок_путь «{pput}» — файл не существует (§12.7)")

    # F62: вариант_id резолвится в варианты материала
    def _stem(ref: str) -> str:
        s = re.sub(r"^(material|tekhnologia|standart)_", "", str(ref or ""))
        return s.replace("-", "_").lower()

    po_stemu: dict[str, set[str]] = {}
    for card in cards:
        if card.get("kind") == "материал" and card.get("варианты"):
            po_stemu[card["path"].stem] = card["варианты"]
            cid = card.get("id") or ""
            if cid:
                po_stemu[_stem(cid)] = card["варианты"]
    for card in cards:
        for mat_ref, vid in card.get("_f62") or []:
            vary = po_stemu.get(_stem(mat_ref))
            if vary is None:
                continue  # висячий материал — зона Трекера 3, не дубль ошибки
            if vid not in vary:
                rel = str(card["path"].relative_to(root))
                errors.append(f"{rel}: оптимальная_структура.вариант_id «{vid}» "
                              f"не найден в вариантах материала «{mat_ref}» "
                              f"(доступны: {', '.join(sorted(vary)[:5])}…) (F62)")

    # v11.1 (запрос пользователя 2026-12-04): материалы_частей — записи
    # ТОЛЬКО о НЕДЕЛИМЫХ частях (листьях дерева). Запись о промежуточном
    # узле (сборе) — упрощённая «узел → один материал», противоречащая
    # собственному BOM узла; состав узла наследуется от его неделимых
    # потомков (наследуемые_материалы, F29)
    docher: set[str] = set()
    for card in cards:
        if card.get("_docher"):
            cid = str(card.get("id") or "")
            if cid:
                docher.add(cid)
    for card in cards:
        for chast in card.get("_mf_chasti") or []:
            if chast in docher:
                rel = str(card["path"].relative_to(root))
                errors.append(f"{rel}: материалы_частей → не-неделимая часть "
                              f"«{chast}» (запись о промежуточном узле с "
                              "дочерними_частями; состав узла наследуется от его "
                              "неделимых потомков — наследуемые_материалы, v11.1)")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description="Проверка карточек базы знаний на соответствие "
                                             "шаблонам (+ автоисправление формата)")
    ap.add_argument("root", nargs="?", default=str(pathlib.Path(__file__).resolve().parent.parent),
                    help="корень базы знаний (по умолчанию — родитель scripts/)")
    ap.add_argument("--fix", action="store_true",
                    help="применить безопасные автоисправления формата")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемый отчёт JSON в stdout (ключи "
                         "snake_case — конвенция У2), без текстовой сводки "
                         "(запись 3.8 «нерешенные проблемы», 2026-12-31)")
    args = ap.parse_args()

    root = pathlib.Path(args.root).resolve()
    cards = collect_cards(root)
    for c in cards:
        c["_root"] = root

    import json as _json  # noqa: PLC0415 — только CLI-режиму --json нужен
    if args.json:
        # машиночитаемый режим: весь stdout — один JSON-документ;
        # код возврата и порог «0 ошибок» не меняются (запись 3.8)
        if not cards:
            print(_json.dumps({"root": str(root), "cards_total": 0,
                               "errors_total": 0, "errors": [],
                               "fixes_total": 0, "fixes": [],
                               "fix_mode": bool(args.fix)},
                              ensure_ascii=False, indent=1))
            return 0
    else:
        print(f"=== КАРТОЧКИ: {len(cards)} ===")
        if not cards:
            print("  Карточек базы знаний не найдено — проверять нечего.")
            print("  (шаблоны проверяет validate_templates.py, списки — generate_lists.py --check)")
            return 0

    errors: list[str] = []
    fixes: list[str] = []
    for card in cards:
        try:
            check_card(card, args.fix, errors, fixes)
        except OSError as exc:
            errors.append(f"{card['path']}: не прочитан: {exc}")

    # сквозные проверки (уникальность id, §12.7: предок существует)
    errors.extend(cross_check_errors(cards, root))

    if args.json:
        print(_json.dumps(
            {"root": str(root), "cards_total": len(cards),
             "errors_total": len(errors), "errors": errors,
             "fixes_total": len(fixes), "fixes": fixes,
             "fix_mode": bool(args.fix)},
            ensure_ascii=False, indent=1))
    elif fixes:
        print(f"=== {'АВТОИСПРАВЛЕНО' if args.fix else 'ИСПРАВИМО (запустите с --fix)'}: "
              f"{len(fixes)} ===")
        for f in fixes:
            print(f"  {'✓' if args.fix else '~'} {f}")
    else:
        print("=== ФОРМАТ: нареканий нет ===")

    if not args.json:
        print(f"=== ОШИБКИ: {len(errors)} ===" if errors else "=== ОШИБКИ: 0 (все карточки "
              "соответствуют шаблонам) ===")
        for e in errors:
            print(f"  ! {e}")

    if errors:
        return 1
    if fixes and not args.fix:
        return 1  # в режиме проверки наличие исправимого = проблема
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (R11, волна С0 — директива полного подбора, issue №3375): пересмотрен против шаблоны/шаблон_материала.md (правка — конвенция заполнения поля «альтернативы»: аналоги без карточек указываются стемами, заглушки §15a.2; стандарты не отсекают ИИ-альтернативы; поля и версия_схемы не менялись) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): пересмотрен против правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)) — анализ: правка алгоритма — раздел 4.0 (описание С0 без разделов тела) и konstanty.py STADIYA_SOIZMENENY: конвейеры карточек, структура шаблонов и обязательные поля не менялись (перераспределение очередей между стадиями — логика master_cycle.py, не шаблоны и не карточки) — правки не требуются.

# 2026-12-31 (запись 3.8 «проблемы/нерешенные проблемы.md»; раунд 73, issue №3375): CLI --json — машиночитаемый отчёт (cards_total/errors/fixes; snake_case — конвенция У2); текстовый вывод по умолчанию и коды возврата (0/1) не менялись.
