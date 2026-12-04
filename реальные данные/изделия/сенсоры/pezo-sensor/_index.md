---
id: izdelie_pezo-sensor
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_pezo-sensor_pezo_sensor_kvarcevyi_element
- часть_pezo-sensor_pezo_sensor_icp_predusilitel
- часть_pezo-sensor_pezo_sensor_korpus_316l
- часть_pezo-sensor_pezo_sensor_razem
материалы_частей:
- часть: часть_pezo-sensor_pezo_sensor_kvarcevyi_element
  материал: 14808-60-7
  форма: пьезоэлементы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
- часть: часть_pezo-sensor_pezo_sensor_icp_predusilitel
  материал: fr4
  форма: мини-плата
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_pezo-sensor_pezo_sensor_korpus_316l
  материал: ss_316l
  форма: точёный корпус
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_pezo-sensor_pezo_sensor_razem
  материал: stainless_steel_440c
  форма: точёный корпус
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: 440c-martensitnyi
    обоснование_выбора: основной вариант материала stainless_steel_440c
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 14808-60-7
  форма: пьезоэлементы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_pezo-sensor_pezo_sensor_kvarcevyi_element
- материал: fr4
  форма: мини-плата
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_pezo-sensor_pezo_sensor_icp_predusilitel
- материал: ss_316l
  форма: точёный корпус
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_pezo-sensor_pezo_sensor_korpus_316l
- материал: stainless_steel_440c
  форма: точёный корпус
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_pezo-sensor_pezo_sensor_razem
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 100
    w: 100
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.pcb.com/resources/technical-information/introduction-to-industrial-accelerometers;
      https://www.pcb.com/contentStore/docs/pcb_corporate/vibration/products/manuals/320c15.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_pezo-sensor_pezo_sensor_kvarcevyi_element
  технология: mems_tehnologia
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: пьезопластины
  - материал: tungsten_alloy
    роль: сейсмическая масса
- часть: часть_pezo-sensor_pezo_sensor_icp_predusilitel
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка
  - материал: 7440-21-3
    роль: кристаллы усилителя
  - материал: lead_free_solder
    роль: монтаж
- часть: часть_pezo-sensor_pezo_sensor_korpus_316l
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: корпус
  - материал: ss_aisi_304
    роль: внутренние детали
- часть: часть_pezo-sensor_pezo_sensor_razem
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stainless_steel_440c
    роль: корпус разъёма
  - материал: 14808-60-7
    роль: изолятор выводов
  - материал: copper_alloy
    роль: контакт
---

# Изделие: Пьезоэлектрический акселерометр класса PCB Piezotronics (ICP®, кварцевый сдвиговый чувствительный элемент)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Пьезоэлектрический акселерометр класса PCB Piezotronics (ICP®, кварцевый сдвиговый чувствительный элемент). Реальная конструкция промышленных пьезоакселерометров подтверждена документацией PCB Piezotronics: сдвиговый кварцевый чувствительный элемент (shear sensing element), встроенный ICP-предусилитель, герметичный корпус из нержавеющей стали 316L с военным разъёмом. Заглушки заменены реальными узлами сенсора.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_pezo-sensor_pezo_sensor_kvarcevyi_element` — чувствительный_элемент;
- `часть_pezo-sensor_pezo_sensor_icp_predusilitel` — электроника;
- `часть_pezo-sensor_pezo_sensor_korpus_316l` — корпус;
- `часть_pezo-sensor_pezo_sensor_razem` — разъём;

## Используемые материалы

- `quartz` (форма: пьезоэлементы) → [`quartz`](../../../материалы/14808-60-7.md)
- `fr4` (форма: мини-плата) → [`fr4`](../../../материалы/fr4.md)
- `ss_316l` (форма: точёный корпус) → [`ss_316l`](../../../материалы/ss_316l.md)
- `stainless_steel_440c` (форма: точёный корпус) → [`stainless_steel_440c`](../../../материалы/stainless_steel_440c.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: pezo-sensor_pezo_sensor_icp_predusilitel
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: pezo-sensor_pezo_sensor_korpus_316l
- [`germetichnaya_pajka`](../../../технологии/germetichnaya_pajka.md) — части: pezo-sensor_pezo_sensor_razem
- [`mems_tehnologia`](../../../технологии/mems_tehnologia.md) — части: pezo-sensor_pezo_sensor_kvarcevyi_element

## Принцип работы

Пьезоэлектрический акселерометр класса PCB Piezotronics (ICP®, кварцевый сдвиговый чувствительный элемент): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от реальной массы пьезоакселерометра класса PCB 320C15 (2 г, миниатюрное исполнение) и TLD339A36; доминирует корпус нерж. стали 316L с разъёмом, чувствительный элемент — доли грамма).

## Варианты реализации

- Пьезодатчики (PZT-классы) разных геометрий.
- С усилителем заряда и ICP-исполнения.

## Источники

- PCB Piezotronics — Introduction to Industrial Accelerometers (shear sensing element, 316L, герметичные разъёмы) — https://www.pcb.com/resources/technical-information/introduction-to-industrial-accelerometers
- PCB — Model 320C15 ESS mini (2 gm), quartz shear ICP accelerometer — https://www.pcb.com/contentStore/docs/pcb_corporate/vibration/products/manuals/320c15.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_pezo-sensor["izdelie_pezo-sensor"]
    n1["часть_pezo-sensor_pezo_sensor_kvarcevyi_element"]
    izdelie_pezo-sensor --> n1
    n2["часть_pezo-sensor_pezo_sensor_icp_predusilitel"]
    izdelie_pezo-sensor --> n2
    n3["часть_pezo-sensor_pezo_sensor_korpus_316l"]
    izdelie_pezo-sensor --> n3
    n4["часть_pezo-sensor_pezo_sensor_razem"]
    izdelie_pezo-sensor --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
