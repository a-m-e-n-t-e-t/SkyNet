---
id: izdelie_SkyNet-PowerBackpack
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_питания
подтип: батарейный_блок
стандарты:
- UN 38.3 (транспорт литий-ионных батарей)
- IEC 62133-2 (безопасность Li-ion)
- IEEE 1625 (многоэлементные сборки)
исследовательская_группа: boston_dynamics
родитель: null
дочерние_части:
- часть_SkyNet-PowerBackpack_cells
- часть_SkyNet-PowerBackpack_bms
- часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem
- часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama
материалы_частей:
- часть: часть_SkyNet-PowerBackpack_cells
  материал: nmc_graphite
  форма: цилиндрические/призматические элементы
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: nmc_graphite-композиц
    обоснование_выбора: основной вариант материала nmc_graphite
    источник_обоснования: web_search
- часть: часть_SkyNet-PowerBackpack_bms
  материал: fr4
  форма: платы BMS
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem
  материал: al_6061-t6
  форма: экструзия/фрезеровка
  доля_массы: 0.23
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama
  материал: al_6061-t6
  форма: профильная рама
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: nmc_graphite
  форма: цилиндрические/призматические элементы
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_SkyNet-PowerBackpack_cells
- материал: fr4
  форма: платы BMS
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_SkyNet-PowerBackpack_bms
- материал: al_6061-t6
  форма: экструзия/фрезеровка
  суммарная_доля_массы: 0.23
  источники_частей:
  - часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem
- материал: al_6061-t6
  форма: профильная рама
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama
технологии_частей:
- часть: часть_SkyNet-PowerBackpack_cells
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: nmc_graphite
    роль: ячейки
  - материал: 7440-50-8
    роль: шины и держатели
- часть: часть_SkyNet-PowerBackpack_bms
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы
  - материал: 7440-21-3
    роль: контроллеры и АЦП
  - материал: 7440-50-8
    роль: токовые шунты и шины
- часть: часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус
  - материал: silikon_40_50_shore_a
    роль: термопрокладки
  - материал: copper_alloy
    роль: силовой разъём
- часть: часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: рама
  - материал: spring_steel
    роль: защёлки
  - материал: silikon_40_50_shore_a
    роль: виброизоляторы
масштабируемость:
  режим: квантуемая
  параметры:
  - масса_kg
  - выработка_энергии_W
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 4.0
      выработка_энергии_W: 0
      выработка_тепла_W: 10
    max:
      масса_kg: 12.0
      выработка_энергии_W: 1500
      выработка_тепла_W: 250
  закон_масштабирования:
    масса: по_числу_ячеек_и_модулей
    энергия: пропорционально_ёмкости_Wh
    тепловыделение: пропорционально_мощности_отдачи
  ограничивающие_части:
  - часть_SkyNet-PowerBackpack_cells
  - часть_SkyNet-PowerBackpack_bms
scaling_type: количественный
соединители: []
основные:
  масса_kg: 7.5
  габариты_mm:
    l: 360
    w: 280
    h: 200
  выработка_энергии_W:
    min: 0
    max: 1500
  выработка_тепла_W:
    min: 10
    max: 250
наследуемые: {}
дополнительные:
  тип_химии: NMC (LiNiMnCoO₂) / graphite
  ёмкость_Wh: 1500
  напряжение_номинал_V: 48
  время_разряда_ч: 4
  циклов_до_80_pct: 1000
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://en.wikipedia.org/wiki/Lithium_iron_phosphate_battery
    дата: '2026-11-29'
  создано: '2026-11-05'
  обновлено: 2026-11-30
---

# Изделие: SkyNet PowerBackpack — батарейный рюкзак (модульный Li-ion NMC 48 В × ~31 А·ч)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

SkyNet PowerBackpack — батарейный рюкзак (модульный Li-ion NMC 48 В × ~31 А·ч). Канон: модульный Li-ion блок (NMC/graphite) 48 В × ~31 А·ч. Заглушки «housing» и «mounting» заменены реальными узлами батареи: корпусом с теплорегуляцией и силовым разъёмом, и несущей рамой с креплением к платформе (включая тепловые и токовые интерфейсы).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_SkyNet-PowerBackpack_cells` — накопитель_энергии;
- `часть_SkyNet-PowerBackpack_bms` — накопитель_энергии;
- `часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem` — корпус;
- `часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama` — крепление;

## Используемые материалы

- `nmc_graphite` (форма: цилиндрические/призматические элементы) → [`nmc_graphite`](../../../материалы/nmc_graphite.md)
- `fr4` (форма: платы BMS) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: экструзия/фрезеровка) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: профильная рама) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: SkyNet-PowerBackpack_bms, SkyNet-PowerBackpack_cells
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem, SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama

## Принцип работы

SkyNet PowerBackpack — батарейный рюкзак (модульный Li-ion NMC 48 В × ~31 А·ч): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 2 заглушек (housing, mounting); существующие узлы (cells, bms) сохранены; доли пересчитаны по конструкции батарейного блока).

## Варианты реализации

- Ранцевые энергоузлы разных ёмкостей и масс.
- С разными типами накопителей (SC/батарея/гибрид).

## Источники

- NMC/graphite — референс класса Li-ion элементов (катоды NMC) — https://en.wikipedia.org/wiki/Lithium_iron_phosphate_battery

## Декомпозиция

```mermaid
graph TD
    izdelie_SkyNet-PowerBackpack["izdelie_SkyNet-PowerBackpack"]
    n1["часть_SkyNet-PowerBackpack_cells"]
    izdelie_SkyNet-PowerBackpack --> n1
    n2["часть_SkyNet-PowerBackpack_bms"]
    izdelie_SkyNet-PowerBackpack --> n2
    n3["часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem"]
    izdelie_SkyNet-PowerBackpack --> n3
    n4["часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama"]
    izdelie_SkyNet-PowerBackpack --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
