---
id: izdelie_copv
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_питания
подтип: прочее
стандарты:
- ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_copv_lainer_6061
- часть_copv_uglevolokonnaya_namotka
- часть_copv_gorlovina_shutcer
материалы_частей:
- часть: часть_copv_lainer_6061
  материал: al_6061-t6
  форма: кованая обечайка с горловиной
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_copv_uglevolokonnaya_namotka
  материал: carbon_fiber_composite
  форма: намотка по программе
  доля_массы: 0.65
  оптимальная_структура:
    вариант_id: carbon_fiber_composite-композиц
    обоснование_выбора: основной вариант материала carbon_fiber_composite
    источник_обоснования: web_search
- часть: часть_copv_gorlovina_shutcer
  материал: ss_316l
  форма: точёный фитинг
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 500
    w: 500
    h: 692
  выработка_энергии_W: 0
  выработка_тепла_W: 1
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: проверено
  источник: 'https://astforgetech.com/composite-overwrapped-pressure-vessels-copv-ultimate-guide'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_copv_lainer_6061
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: лайнер
- часть: часть_copv_uglevolokonnaya_namotka
  технология: autoclave_composite_curing
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: carbon_fiber_composite
    роль: несущая обмотка
- часть: часть_copv_gorlovina_shutcer
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: штуцер
  - материал: epoksid_epon_828_teta
    роль: защитное покрытие
наследуемые_материалы:
- материал: al_6061-t6
  форма: кованая обечайка с горловиной
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_copv_lainer_6061
- материал: carbon_fiber_composite
  форма: намотка по программе
  суммарная_доля_массы: 0.65
  источники_частей:
  - часть_copv_uglevolokonnaya_namotka
- материал: ss_316l
  форма: точёный фитинг
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_copv_gorlovina_shutcer
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 100
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 5.0
    - 200.0
    единица: kg
  - имя: рабочее_давление
    диапазон:
    - 350
    - 700
    единица: bar
  - имя: объём_газа
    диапазон:
    - 10.0
    - 200.0
    единица: L
  пределы:
    max_единиц_в_системе: 100
    min_массы: 5.0
    max_массы: 200.0
    min_давления: 350
    max_давления: 700
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на mounting+valves+regulator); типовой COPV: Type IV 350 bar H2 tank
    (450 mm dia × 600 mm, 80 L, 35 kg, gravimetric 5.5 wt% H2)'
  ограничивающие_части:
  - часть_copv_core (Toray T1000/T700 carbon fiber + epoxy matrix — критическая зависимость
    от поставщика, аэрокосмический grade)
  - часть_copv_housing (6061-T6 aluminum liner ASTM B209 + anodizing MIL-A-8625 —
    стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.sciencedirect.com/science/article/pii/S2666682020300451; https://astforgetech.com/composite-overwrapped-pressure-vessels-copv-ultimate-guide/;
      https://steelheadcomposites.com/aerospace-defense/pressure-vessels/type-iii/
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-06'
---

# Изделие: COPV Type III — композитный баллон высокого давления (алюминиевый лайнер + намотка углеволокна)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

COPV Type III — композитный баллон высокого давления (алюминиевый лайнер + намотка углеволокна). Реальная конструкция подтверждена: COPV Type III — металлический лайнер (обычно кованая 6061-обечайка) как барьер проницаемости + намотка волокном (filament winding — ScienceDirect); лайнер частично воспринимает нагрузку (Type III), в Type IV полимерный лайнер нагрузку не несёт; алюминиевые кованые лайнеры 6061 — типовое исполнение (astforgetech; Steelhead aerospace).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_copv_lainer_6061` — лайнер;
- `часть_copv_uglevolokonnaya_namotka` — композитная_обмотка;
- `часть_copv_gorlovina_shutcer` — фитинг;

## Используемые материалы

- `al_6061-t6` (форма: кованая обечайка с горловиной) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `carbon_fiber_composite` (форма: намотка по программе) → [`carbon_fiber_composite`](../материалы/carbon_fiber_composite.md)
- `ss_316l` (форма: точёный фитинг) → [`ss_316l`](../материалы/ss_316l.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: copv_gorlovina_shutcer
- [`autoclave_composite_curing`](../технологии/autoclave_composite_curing.md) — части: copv_uglevolokonnaya_namotka
- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: copv_lainer_6061

## Принцип работы

COPV Type III — композитный баллон высокого давления (алюминиевый лайнер + намотка углеволокна): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции Type 3 COPV (ScienceDirect Alam 2020; astforgetech: 6061 forged liner): доминирует композитная намотка).

## Варианты реализации

- COPV-баллоны разных объёмов/давлений (Type III/IV).
- Материалы лейнера (Al/полимер) и обмотки.

## Источники

- Сверка полноты состава (2026-12-06): AST Forgetech (COPV Ultimate Guide: Type 3 — «thin and lightweight 6061 aluminum liner, fully overwrapped with carbon», кованые 6061-лайнеры) + Steelhead Composites (Type III aerospace: aluminum-lined composite overwrapped pressure vessels) + IACMI (Type 3: металлический лайнер — оправа при намотке и барьер диффузии + композитная обмотка) — все 3 части BOM (лайнер: Al 6061-T6 кованая обечайка; углеволоконная намотка: CFRP; горловина/шатцер: SS 316L — босс/фитинг горловины) подтверждены, упущенных материалов нет: https://astforgetech.com/composite-overwrapped-pressure-vessels-copv-ultimate-guide
- ScienceDirect — filament wound COPV design (liner, Alam 2020) — https://www.sciencedirect.com/science/article/pii/S2666682020300451
- Astforgetech — COPV guide (Type 3 = 6061 forged liners) — https://astforgetech.com/composite-overwrapped-pressure-vessels-copv-ultimate-guide/
- Steelhead Composites — Type III aerospace COPV — https://steelheadcomposites.com/aerospace-defense/pressure-vessels/type-iii/

## Декомпозиция

```mermaid
graph TD
    izdelie_copv["izdelie_copv"]
    n1["часть_copv_lainer_6061"]
    izdelie_copv --> n1
    n2["часть_copv_uglevolokonnaya_namotka"]
    izdelie_copv --> n2
    n3["часть_copv_gorlovina_shutcer"]
    izdelie_copv --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->
