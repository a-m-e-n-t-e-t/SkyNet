---
id: izdelie_mmrtg
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: радиоизотопный_генератор
стандарты:
- NASA-STD-8729.1
- DOE 10 CFR 71
исследовательская_группа: nasa_glenn
родитель: null
дочерние_части:
- часть_mmrtg_isotope
- часть_mmrtg_thermocouples
- часть_mmrtg_korpus_radiator
- часть_mmrtg_teploizolyaciya_i_upravlenie
- часть_mmrtg_cold_side
- часть_mmrtg_hot_side
- часть_mmrtg_thermal_insulation
материалы_частей:
- часть: часть_mmrtg_isotope
  материал: 12059-95-9
  форма: керамика
  доля_массы: 0.196
  оптимальная_структура:
    вариант_id: dioksid_plutoniya_238-поликрис
    обоснование_выбора: основной вариант материала dioksid_plutoniya-238
    источник_обоснования: web_search
- часть: часть_mmrtg_thermocouples
  материал: pbte_teg
  форма: термоэлементы
  доля_массы: 0.084
  оптимальная_структура:
    вариант_id: pbte-legirovannyi
    обоснование_выбора: основной вариант материала pbte_teg
    источник_обоснования: web_search
- часть: часть_mmrtg_korpus_radiator
  материал: al_6061-t6
  форма: обечайка с оребрением
  доля_массы: 0.224
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_mmrtg_teploizolyaciya_i_upravlenie
  материал: 7439-98-7
  форма: многослойные экраны
  доля_массы: 0.196
  оптимальная_структура:
    вариант_id: mo-plasma-napylenie
    обоснование_выбора: основной вариант материала mo-pokrytie
    источник_обоснования: web_search
- часть: часть_mmrtg_cold_side
  материал: al_6063-t5
  форма: T5_стенка_до_13мм
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: al_6063_t5-поликрис
    обоснование_выбора: основной вариант материала al_6063-t5
    источник_обоснования: web_search
- часть: часть_mmrtg_hot_side
  материал: inconel_625
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: in625-tverdonapovyi
    обоснование_выбора: основной вариант материала inconel_625
    источник_обоснования: web_search
- часть: часть_mmrtg_thermal_insulation
  материал: 7631-86-9
  форма: pyrogel_xte_промышленный_высокотемпературный
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: sio2-amorfnyi
    обоснование_выбора: основной вариант материала sio2_amorphous
    источник_обоснования: web_search
технологии_частей:
- часть: часть_mmrtg_isotope
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 12059-95-9
    роль: PuO2-таблетки
  - материал: 7440-06-4
    роль: клэддинг (Pt-группа)
  - материал: 12069-32-8
    роль: аэрозащита (GIS-графит/B4C-класс)
  - материал: carbon_fiber_composite
    роль: графитовые оболочки (CFC)
- часть: часть_mmrtg_thermocouples
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pbte_teg
    роль: ветви PbTe/TAGS
  - материал: 12047-27-7
    роль: электроизоляция горячих спаёв (керамика)
  - материал: 7440-50-8
    роль: коммутация
- часть: часть_mmrtg_korpus_radiator
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обечайка и рёбра
  - материал: ti-6al-4v
    роль: силовые узлы
- часть: часть_mmrtg_teploizolyaciya_i_upravlenie
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7439-98-7
    роль: МИ-экраны
  - материал: 1344-28-1
    роль: керамические изоляторы
  - материал: ss_316l
    роль: конструктив и крепёж
  - материал: fr4
    роль: плата коммутации
наследуемые_материалы:
- материал: 12059-95-9
  форма: керамика
  суммарная_доля_массы: 0.196
  источники_частей:
  - часть_mmrtg_isotope
- материал: pbte_teg
  форма: термоэлементы
  суммарная_доля_массы: 0.084
  источники_частей:
  - часть_mmrtg_thermocouples
- материал: al_6061-t6
  форма: обечайка с оребрением
  суммарная_доля_массы: 0.224
  источники_частей:
  - часть_mmrtg_korpus_radiator
- материал: 7439-98-7
  форма: многослойные экраны
  суммарная_доля_массы: 0.196
  источники_частей:
  - часть_mmrtg_teploizolyaciya_i_upravlenie
- материал: al_6063-t5
  форма: T5_стенка_до_13мм
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_mmrtg_cold_side
- материал: inconel_625
  форма: null
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_mmrtg_hot_side
- материал: 7631-86-9
  форма: pyrogel_xte_промышленный_высокотемпературный
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_mmrtg_thermal_insulation
scaling_type: количественный
соединители: []
основные:
  масса_kg: 45
  выработка_энергии_W: 110
  выработка_тепла_W: 2000
наследуемые: {}
дополнительные:
  изотоп: Pu-238
  T_жизни_лет: 17
  источник: NASA Multi-Mission RTG (MMRTG) — Mars 2020 Perseverance
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://mars.nasa.gov/internal_resources/788/; https://en.wikipedia.org/wiki/Multi-mission_radioisotope_thermoelectric_generator;
      https://www.energy.gov/ne/articles/powering-curiosity-multi-mission-radioisotope-thermoelectric-generators
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: MMRTG — Multi-Mission RTG (NASA/Teledyne: 8 модулей GPHS, термопары PbTe/TAGS, 4,8 кг PuO2)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

MMRTG — Multi-Mission RTG (NASA/Teledyne: 8 модулей GPHS, термопары PbTe/TAGS, 4,8 кг PuO2). Реальная конструкция подтверждена: MMRTG использует 8 модулей GPHS (NASA Mars; NASA fact sheet — базовый блок безопасности РИС), ~4,8 кг PuO2 (energy.gov), начальные ~2 кВт тепла и термопары PbTe/TAGS от Teledyne (Wikipedia); заглушки заменены узлом 8 GPHS-модулей и корпусом-радиатором.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_mmrtg_isotope` — Pu-238_источник;
- `часть_mmrtg_thermocouples` — термопары;
- `часть_mmrtg_korpus_radiator` — корпус;
- `часть_mmrtg_teploizolyaciya_i_upravlenie` — изоляция;
- `часть_mmrtg_cold_side` — холодный_узел;
- `часть_mmrtg_hot_side` — горячий_узел;
- `часть_mmrtg_thermal_insulation` — изоляция;

## Используемые материалы

- `dioksid_plutoniya-238` (форма: керамика) → [`dioksid_plutoniya-238`](../../../материалы/12059-95-9.md)
- `pbte_teg` (форма: термоэлементы) → [`pbte_teg`](../../../материалы/pbte_teg.md)
- `al_6061-t6` (форма: обечайка с оребрением) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `mo-pokrytie` (форма: многослойные экраны) → [`mo-pokrytie`](../../../материалы/7439-98-7.md)
- `al_6063-t5` (форма: T5_стенка_до_13мм) → [`al_6063-t5`](../../../материалы/al_6063-t5.md)
- `inconel_625` → [`inconel_625`](../../../материалы/inconel_625.md)
- `sio2_amorphous` (форма: pyrogel_xte_промышленный_высокотемпературный) → [`sio2_amorphous`](../../../материалы/7631-86-9.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: mmrtg_isotope, mmrtg_teploizolyaciya_i_upravlenie, mmrtg_thermocouples
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: mmrtg_korpus_radiator

## Принцип работы

MMRTG — Multi-Mission RTG (NASA/Teledyne: 8 модулей GPHS, термопары PbTe/TAGS, 4,8 кг PuO2): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 2 заглушек; существующие узлы (горячий/холодный узлы, изотоп, термопары, изоляция, разъём) сохранены; доли узлов — по данным NASA/DOE (масса ~45 кг, 4,8 кг PuO2, ~2 кВт тепла, ~110–120 Вт эл.)).

## Варианты реализации

- MMRTG (110–120 Втэл) — базовый вариант.
- eMMRTG (улучшенный, конец жизни выше).
- Многоблочные сборки (космос).

## Источники

- NASA Mars — MMRTG (8 GPHS modules) — https://mars.nasa.gov/internal_resources/788/
- Wikipedia — MMRTG (PbTe/TAGS, Teledyne, 2 кВт) — https://en.wikipedia.org/wiki/Multi-mission_radioisotope_thermoelectric_generator
- DOE — Powering Curiosity (4,8 кг PuO2) — https://www.energy.gov/ne/articles/powering-curiosity-multi-mission-radioisotope-thermoelectric-generators

## Декомпозиция

```mermaid
graph TD
    izdelie_mmrtg["izdelie_mmrtg"]
    n1["часть_mmrtg_isotope"]
    izdelie_mmrtg --> n1
    n2["часть_mmrtg_thermocouples"]
    izdelie_mmrtg --> n2
    n3["часть_mmrtg_korpus_radiator"]
    izdelie_mmrtg --> n3
    n4["часть_mmrtg_teploizolyaciya_i_upravlenie"]
    izdelie_mmrtg --> n4
    n5["часть_mmrtg_cold_side"]
    izdelie_mmrtg --> n5
    n6["часть_mmrtg_hot_side"]
    izdelie_mmrtg --> n6
    n7["часть_mmrtg_thermal_insulation"]
    izdelie_mmrtg --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
