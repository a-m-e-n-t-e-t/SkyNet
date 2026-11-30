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
  материал: dioksid_plutoniya-238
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
  материал: mo-pokrytie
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
  материал: sio2_amorphous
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
  - материал: dioksid_plutoniya-238
    роль: PuO2-таблетки
  - материал: pt
    роль: клэддинг (Pt-группа)
  - материал: b4c
    роль: аэрозащита (GIS-графит/B4C-класс)
  - материал: carbon_fiber_composite
    роль: графитовые оболочки (CFC)
- часть: часть_mmrtg_thermocouples
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pbte_teg
    роль: ветви PbTe/TAGS
  - материал: batio3
    роль: электроизоляция горячих спаёв (керамика)
  - материал: copper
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
  - материал: mo-pokrytie
    роль: МИ-экраны
  - материал: alumina
    роль: керамические изоляторы
  - материал: ss_316l
    роль: конструктив и крепёж
  - материал: fr4
    роль: плата коммутации
наследуемые_материалы:
- материал: dioksid_plutoniya-238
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
- материал: mo-pokrytie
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
- материал: sio2_amorphous
  форма: pyrogel_xte_промышленный_высокотемпературный
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_mmrtg_thermal_insulation
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
основные:
  масса_kg: 45
  выработка_энергии_W: 110
  выработка_тепла_W: 2000
наследуемые: {}
дополнительные:
  изотоп: Pu-238
  T_жизни_лет: 17
  источник: NASA Multi-Mission RTG (MMRTG) — Mars 2020 Perseverance
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://mars.nasa.gov/internal_resources/788/; https://en.wikipedia.org/wiki/Multi-mission_radioisotope_thermoelectric_generator;
  https://www.energy.gov/ne/articles/powering-curiosity-multi-mission-radioisotope-thermoelectric-generators
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://mars.nasa.gov/internal_resources/788/; https://en.wikipedia.org/wiki/Multi-mission_radioisotope_thermoelectric_generator;
      https://www.energy.gov/ne/articles/powering-curiosity-multi-mission-radioisotope-thermoelectric-generators
    дата: '2026-11-29'
  создано: *id001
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

- `dioksid_plutoniya-238` (форма: керамика) → [`dioksid_plutoniya-238`](../../../материалы/dioksid_plutoniya-238.md)
- `pbte_teg` (форма: термоэлементы) → [`pbte_teg`](../../../материалы/pbte_teg.md)
- `al_6061-t6` (форма: обечайка с оребрением) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `mo-pokrytie` (форма: многослойные экраны) → [`mo-pokrytie`](../../../материалы/mo-pokrytie.md)
- `al_6063-t5` (форма: T5_стенка_до_13мм) → [`al_6063-t5`](../../../материалы/al_6063-t5.md)
- `inconel_625` → [`inconel_625`](../../../материалы/inconel_625.md)
- `sio2_amorphous` (форма: pyrogel_xte_промышленный_высокотемпературный) → [`sio2_amorphous`](../../../материалы/sio2_amorphous.md)

## Принцип работы

MMRTG — Multi-Mission RTG (NASA/Teledyne: 8 модулей GPHS, термопары PbTe/TAGS, 4,8 кг PuO2): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 2 заглушек; существующие узлы (горячий/холодный узлы, изотоп, термопары, изоляция, разъём) сохранены; доли узлов — по данным NASA/DOE (масса ~45 кг, 4,8 кг PuO2, ~2 кВт тепла, ~110–120 Вт эл.)).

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
