---
id: izdelie_mikroreaktor_deleniya
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: микро_реактор_деления
стандарты:
- IAEA SSR-4
- 10 CFR 50
исследовательская_группа: westinghouse_oklo
родитель: null
дочерние_части:
- часть_mikroreaktor_deleniya_fuel
- часть_mikroreaktor_deleniya_moderator
- часть_mikroreaktor_deleniya_heat_exchanger
- часть_mikroreaktor_deleniya_control_rods
- часть_mikroreaktor_deleniya_shielding
- часть_mikroreaktor_deleniya_vessel
- часть_mikroreaktor_deleniya_coolant
материалы_частей:
- часть: часть_mikroreaktor_deleniya_fuel
  материал: karbon
  доля_массы: 0.0053
  оптимальная_структура:
    вариант_id: t300-pan-volokno
    обоснование_выбора: основной вариант материала karbon
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_moderator
  материал: 7782-42-5
  доля_массы: 0.025
  оптимальная_структура:
    вариант_id: graphite-iso-molded
    обоснование_выбора: основной вариант материала graphite
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_heat_exchanger
  материал: ss_316l
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_control_rods
  материал: 12069-32-8
  доля_массы: 0.012
  оптимальная_структура:
    вариант_id: b4c-поликрис
    обоснование_выбора: основной вариант материала b4c
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_shielding
  материал: concrete_barite
  доля_массы: 0.6277
  оптимальная_структура:
    вариант_id: concrete_barite-композиц
    обоснование_выбора: основной вариант материала concrete_barite
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_vessel
  материал: ss_316l
  доля_массы: 0.22
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_mikroreaktor_deleniya_coolant
  материал: 7440-23-5
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: sodium-поликрис
    обоснование_выбора: основной вариант материала sodium
    источник_обоснования: web_search
технологии_частей:
- часть: часть_mikroreaktor_deleniya_fuel
  технология: vakuumnoe_spekanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1344-57-6
    роль: обрабатываемый
- часть: часть_mikroreaktor_deleniya_moderator
  технология: otzhig
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7782-42-5
    роль: обрабатываемый
- часть: часть_mikroreaktor_deleniya_heat_exchanger
  технология: diffuzionnaya_svarka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: inconel_625
    роль: обрабатываемый
- часть: часть_mikroreaktor_deleniya_shielding
  технология: betonirovanie_baritovyh_moduley
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: concrete_barite
    роль: обрабатываемый
- часть: часть_mikroreaktor_deleniya_vessel
  технология: ebw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: обрабатываемый
- часть: часть_mikroreaktor_deleniya_coolant
  технология: izgotovlenie_natrievyh_heat_trub
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-23-5
    роль: обрабатываемый
наследуемые_материалы:
- материал: karbon
  суммарная_доля_массы: 0.0053
  источники_частей:
  - часть_mikroreaktor_deleniya_fuel
- материал: 7782-42-5
  суммарная_доля_массы: 0.025
  источники_частей:
  - часть_mikroreaktor_deleniya_moderator
- материал: ss_316l
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_mikroreaktor_deleniya_heat_exchanger
  - часть_mikroreaktor_deleniya_vessel
- материал: 12069-32-8
  суммарная_доля_массы: 0.012
  источники_частей:
  - часть_mikroreaktor_deleniya_control_rods
- материал: concrete_barite
  суммарная_доля_массы: 0.6277
  источники_частей:
  - часть_mikroreaktor_deleniya_shielding
- материал: 7440-23-5
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_mikroreaktor_deleniya_coolant
scaling_type: количественный
соединители: []
основные:
  масса_kg: 10000
  габариты_mm:
    l: 5000
    w: 2000
    h: 2500
  выработка_энергии_W: 5000000
  выработка_тепла_W: 15000000
наследуемые: {}
дополнительные:
  примечание_масса_kg: '10000 — номинал; диапазон 1000–50000 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '5000000 — номинал; диапазон 1000000–50000000 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '15000000 — номинал; диапазон 2000000–100000000 (v6: одно значение — одно свойство)'
  T_жизни_лет: 20
  мощность_MWe: 5
  источник: Westinghouse eVinci / Oklo Aurora
метаданные:
  версия_схемы: 11.0
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'user_input'
    url: 'https://www.nrc.gov/docs/ML2305/ML23053A351.pdf'
    дата: '2026-11-07'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---
# Изделие: Микрореактор деления

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter (поля `основные`, `дополнительные`, `материалы_частей` с вложенной `оптимальная_структура`, `технологии_частей`, `дочерние_части`, `масштабируемость`). Тело — повествование, ссылки и mermaid-граф; повторять значения запрещено (F26).

## Описание

Микрореактор деления eVinci-класса (5 МВт э / 15 МВт т, HALEU TRISO + натриевые тепловые трубы)

Полное наименование (как в CSV): `Микрореактор деления (Kilopower / KRUSTY)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| выработка энергии | 5000000 | W | eVinci — 5 MWe microreactor (NRC ML23053A351; IAEA ARIS eVinci, 2024) |
| выработка тепла | 15000000 | W | eVinci — 15 MWt core, 19.75 % HALEU TRISO (IAEA ARIS; NRC ML23053A351) |
| категория | энергетика | — | canon |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_mikroreaktor_deleniya_fuel` — U-235_топливо;
- `часть_mikroreaktor_deleniya_moderator` — замедлитель;
- `часть_mikroreaktor_deleniya_heat_exchanger` — теплообменник;
- `часть_mikroreaktor_deleniya_control_rods` — стержни_управления;
- `часть_mikroreaktor_deleniya_shielding` — экранирование;
- `часть_mikroreaktor_deleniya_vessel` — корпус_реактора;
- `часть_mikroreaktor_deleniya_coolant` — охладитель.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `karbon` → [`karbon`](../../../материалы/karbon.md)
- `graphite` → [`graphite`](../../../материалы/7782-42-5.md)
- `ss_316l` → [`ss_316l`](../../../материалы/ss_316l.md)
- `b4c` → [`b4c`](../../../материалы/12069-32-8.md)
- `concrete_barite` → [`concrete_barite`](../../../материалы/concrete_barite.md)
- `sodium` → [`sodium`](../../../материалы/7440-23-5.md)

## Принцип работы

Гетерогенная активная зона: TRISO-пебблы HALEU (19.75 % U-235) в монолитной графитовой кладке IG-110, тепло отводится натриевыми тепловыми трубами к печатному теплообменнику (PCHE) и преобразуется в электричество замкнутым циклом Брайтона (sCO₂/гелий). Вся тепловая мощность деления 15 МВт(т) депонируется в топливе; 5 МВт(э) — после преобразования с КПД ~33 % (NRC ML23053A351, IAEA ARIS). Управление реактивностью — B₄C стержни с падающей гравитацией SCRAM; защита — баритобетонные модули; корпус SS 316L герметизирует инертную атмосферу (без насосов, полностью пассивный теплоотвод — 8+ лет кампании без перегрузки).

## Варианты реализации

- Микрореакторы деления разных мощностей (кВт-МВт).
- Тепловые трубные и газоохлаждаемые конструкции.

## Источники

- NRC ML23053A351, «eVinci Microreactor Overview» (Westinghouse, 2023): 5 MWe/15 MWt, тепловые трубы, TRISO: https://www.nrc.gov/docs/ML2305/ML23053A351.pdf (проверено 2026-11-07)
- IAEA ARIS, «eVinci» (2024): 5 MWe/15 MWth, HALEU 19.75 %, closed Brayton cycle: https://aris.iaea.org (проверено 2026-11-07)
- Westinghouse eVinci Microreactor (официальная страница): https://westinghousenuclear.com/innovation/evinci-microreactor (проверено 2026-11-07)
- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_mikroreaktor_deleniya["izdelie_mikroreaktor_deleniya"]
    n1["часть_mikroreaktor_deleniya_fuel"]
    izdelie_mikroreaktor_deleniya --> n1
    n2["часть_mikroreaktor_deleniya_moderator"]
    izdelie_mikroreaktor_deleniya --> n2
    n3["часть_mikroreaktor_deleniya_heat_exchanger"]
    izdelie_mikroreaktor_deleniya --> n3
    n4["часть_mikroreaktor_deleniya_control_rods"]
    izdelie_mikroreaktor_deleniya --> n4
    n5["часть_mikroreaktor_deleniya_shielding"]
    izdelie_mikroreaktor_deleniya --> n5
    n6["часть_mikroreaktor_deleniya_vessel"]
    izdelie_mikroreaktor_deleniya --> n6
    n7["часть_mikroreaktor_deleniya_coolant"]
    izdelie_mikroreaktor_deleniya --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Для ии-улучшенной: предок + улучшения + real_check (§12.7).
