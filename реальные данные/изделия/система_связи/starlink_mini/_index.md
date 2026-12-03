---
id: izdelie_starlink_mini
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_starlink_mini_fazirovannaya_reshetka
- часть_starlink_mini_sbc_catapult
- часть_starlink_mini_modul_wifi_i_bpp
- часть_starlink_mini_korpus_radiator
материалы_частей:
- часть: часть_starlink_mini_fazirovannaya_reshetka
  материал: fr4
  форма: многослойная антенна
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_starlink_mini_sbc_catapult
  материал: 7440-21-3
  форма: корпусированные БИС
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_starlink_mini_modul_wifi_i_bpp
  материал: fr4
  форма: модульные платы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_starlink_mini_korpus_radiator
  материал: al_6061-t6
  форма: литой корпус с оребрением
  доля_массы: 0.33
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1.16
  габариты_mm:
    l: 300
    w: 260
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_starlink_mini_fazirovannaya_reshetka
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: многослойная плата решётки
  - материал: 7440-50-8
    роль: патч-элементы и шины
  - материал: ptfe_microwave_substrate
    роль: СВЧ-слои
- часть: часть_starlink_mini_sbc_catapult
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: плата
  - материал: 7440-21-3
    роль: SoC и память
  - материал: 7440-50-8
    роль: проводники
- часть: часть_starlink_mini_modul_wifi_i_bpp
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы
  - материал: 7440-21-3
    роль: чипы Wi-Fi и ШИМ
  - материал: silikon_40_50_shore_a
    роль: термопрокладки
- часть: часть_starlink_mini_korpus_radiator
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус с рёбрами
  - материал: neilon_6_66
    роль: подставка и уплотнения
наследуемые_материалы:
- материал: fr4
  форма: многослойная антенна
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_starlink_mini_fazirovannaya_reshetka
- материал: 7440-21-3
  форма: корпусированные БИС
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_starlink_mini_sbc_catapult
- материал: fr4
  форма: модульные платы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_starlink_mini_modul_wifi_i_bpp
- материал: al_6061-t6
  форма: литой корпус с оребрением
  суммарная_доля_массы: 0.33
  источники_частей:
  - часть_starlink_mini_korpus_radiator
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
    - 0.5
    - 2.0
    единица: kg
  - имя: пропускная_способность
    диапазон:
    - 50
    - 250
    единица: Mbps
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.5
    max_массы: 2.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на cables+mount); типовая установка: Starlink Mini (SpaceX, 298×259×40
    mm, 1.16 kg, IP67, built-in Wi-Fi 6 router, 50-250 Mbps, ~3.8W power)'
  ограничивающие_части:
  - часть_starlink_mini_core (Ku-band phased-array antenna — критическая зависимость
    от SpaceX поставок)
  - часть_starlink_mini_housing (aluminum + anodizing + IP67 sealing — стандартное
    производство)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://x.com/olegkutkov/status/1817929594902585421; https://starlink.com/public-files/specification_sheet_mini.pdf;
      https://payloadspace.com/starlink-mini-impact-and-rapid-terminal-iteration-payload-research
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
---

# Изделие: Starlink Mini (SpaceX 2024: 1,10 кг; SoC Catapult, 2 цифровых формирователя луча, GNSS)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Starlink Mini (SpaceX 2024: 1,10 кг; SoC Catapult, 2 цифровых формирователя луча, GNSS). Реальная архитектура подтверждена teardown (Oleg Kutkov): новый SoC Catapult со встроенным secure core, однокристальная память 8 Гб, 2 цифровых формирователя луча (beamformer), GNSS-приёмник с внешним LNA и патч-антенной; официальный спецификат: 1,10 кг (1,16 кг с подставкой), размер ~12×10 дюймов (Payload). Антенная решётка + SoC-плата + Wi-Fi роутер + БП в корпусе-радиаторе.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_starlink_mini_fazirovannaya_reshetka` — антенна;
- `часть_starlink_mini_sbc_catapult` — вычислительная_плата;
- `часть_starlink_mini_modul_wifi_i_bpp` — связь_питание;
- `часть_starlink_mini_korpus_radiator` — корпус;

## Используемые материалы

- `fr4` (форма: многослойная антенна) → [`fr4`](../../../материалы/fr4.md)
- `si` (форма: корпусированные БИС) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: модульные платы) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: литой корпус с оребрением) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: starlink_mini_fazirovannaya_reshetka, starlink_mini_modul_wifi_i_bpp, starlink_mini_sbc_catapult
- [`lite_pod_davleniem`](../../../технологии/lite_pod_davleniem.md) — части: starlink_mini_korpus_radiator

## Принцип работы

Starlink Mini (SpaceX 2024: 1,10 кг; SoC Catapult, 2 цифровых формирователя луча, GNSS): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 2 заглушек; общий вес из официального спецификата 1,10 кг (2,43 lb), доли узлов — оценка по teardown Oleg Kutkov).

## Варианты реализации

- Starlink Mini (компакт) и Standard — классы.
- Региональные варианты (антенны/частоты).

## Источники

- Oleg Kutkov — Starlink Mini teardown (SoC Catapult, 8 Gb, 2 beamformer, GNSS) — https://x.com/olegkutkov/status/1817929594902585421
- Starlink — Mini Specifications (1,10 kg; 1,16 kg with kickstand) — https://starlink.com/public-files/specification_sheet_mini.pdf
- Payload — Starlink Mini impact (12×10 in, 2.5 lb) — https://payloadspace.com/starlink-mini-impact-and-rapid-terminal-iteration-payload-research

## Декомпозиция

```mermaid
graph TD
    izdelie_starlink_mini["izdelie_starlink_mini"]
    n1["часть_starlink_mini_fazirovannaya_reshetka"]
    izdelie_starlink_mini --> n1
    n2["часть_starlink_mini_sbc_catapult"]
    izdelie_starlink_mini --> n2
    n3["часть_starlink_mini_modul_wifi_i_bpp"]
    izdelie_starlink_mini --> n3
    n4["часть_starlink_mini_korpus_radiator"]
    izdelie_starlink_mini --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
