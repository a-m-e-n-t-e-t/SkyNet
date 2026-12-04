---
id: izdelie_flir_boson_640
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
- часть_flir_boson_640_boson_640_obektiv
- часть_flir_boson_640_boson_640_fpa
- часть_flir_boson_640_boson_640_plata_obrabotki
- часть_flir_boson_640_boson_640_zatvor_ffc
- часть_flir_boson_640_boson_640_korpus
- часть_flir_boson_640_boson_640_razemy
материалы_частей:
- часть: часть_flir_boson_640_boson_640_obektiv
  материал: halkogenidnoe_ik_steklo
  форма: прецизионно прессованные ИК-линзы
  доля_массы: 0.67
  оптимальная_структура:
    вариант_id: halkogenidnoe_ik_steklo_аморфный
    обоснование_выбора: основной вариант материала halkogenidnoe_ik_steklo
    источник_обоснования: web_search
- часть: часть_flir_boson_640_boson_640_fpa
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_flir_boson_640_boson_640_plata_obrabotki
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_flir_boson_640_boson_640_zatvor_ffc
  материал: al_6061-t6
  форма: тонколистовая деталь
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_flir_boson_640_boson_640_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.14
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_flir_boson_640_boson_640_razemy
  материал: becu
  форма: штампованные контакты
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: becu-tb-polikristallichesnyi
    обоснование_выбора: основной вариант материала becu
    источник_обоснования: web_search
наследуемые_материалы:
- материал: halkogenidnoe_ik_steklo
  форма: прецизионно прессованные ИК-линзы
  суммарная_доля_массы: 0.67
  источники_частей:
  - часть_flir_boson_640_boson_640_obektiv
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.07
  источники_частей:
  - часть_flir_boson_640_boson_640_fpa
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_flir_boson_640_boson_640_plata_obrabotki
- материал: al_6061-t6
  форма: тонколистовая деталь
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_flir_boson_640_boson_640_zatvor_ffc
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.14
  источники_частей:
  - часть_flir_boson_640_boson_640_korpus
- материал: becu
  форма: штампованные контакты
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_flir_boson_640_boson_640_razemy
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
    url: https://oem.flir.com/products/boson; https://groupgets-files.s3.amazonaws.com/boson/documents/Boson%20datasheet%2C%20102-2013-40%2C%20Rev%20340.pdf;
      https://www.oemcameras.com/products/20640as50-htm
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_flir_boson_640_boson_640_obektiv
  технология: pretsizionnoe_formovanie_ik_optiki
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: halkogenidnoe_ik_steklo
    роль: линзы объектива
  - материал: al_6061-t6
    роль: оправка (барель) объектива
- часть: часть_flir_boson_640_boson_640_fpa
  технология: mems_mikrobolometr
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: кристалл ROIC
  - материал: 12036-21-4
    роль: термочувствительный слой мембран
  - материал: 1344-28-1
    роль: вакуумированный корпус кристалла
- часть: часть_flir_boson_640_boson_640_fpa
  технология: aktivnaya_matritsa
  доля_использования: 1.0
- часть: часть_flir_boson_640_boson_640_plata_obrabotki
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка печатной платы
  - материал: 7440-21-3
    роль: VPU MA2155 и память
  - материал: 7440-50-8
    роль: проводящие слои и пайка
- часть: часть_flir_boson_640_boson_640_zatvor_ffc
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: заслонка
  - материал: 7440-50-8
    роль: катушка электропривода
- часть: часть_flir_boson_640_boson_640_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус и задняя крышка
- часть: часть_flir_boson_640_boson_640_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_flir_boson_640_boson_640_razemy
  технология: obzhim_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: becu
    роль: пружинные контакты
  - материал: 32131-17-2
    роль: изоляторы разъёмов
---

# Изделие: FLIR Boson 640×512 (шаг 12 мкм, VOx) — LWIR OEM-модуль, Teledyne FLIR

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

FLIR Boson 640×512 (шаг 12 мкм, VOx) — LWIR OEM-модуль, Teledyne FLIR. Стандарт современных LWIR-ядер FLIR: 640×512, 12 мкм VOx, корпус 21×21×11 мм, потребление от 500 мВт, ITAR-free и NDAA-совместимый. По teardown-отчёту Yole/System Plus объектив Boson — из халькогенидного ИК-стекла, кристалл матрицы вдвое меньше кристалла ISC0901 старых ядер (Tau 2), впервые применён процессор обработки VPU (MA2155, подтверждён обсуждением teardown на eevblog). Доля объектива — расчёт (23 − 7,5) г из 23 г; доли остальных узлов — оценка в пределах 7,5 г.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_flir_boson_640_boson_640_obektiv` — объектив;
- `часть_flir_boson_640_boson_640_fpa` — фотоприёмник;
- `часть_flir_boson_640_boson_640_plata_obrabotki` — электронная_плата;
- `часть_flir_boson_640_boson_640_zatvor_ffc` — затвор_ffc;
- `часть_flir_boson_640_boson_640_korpus` — корпус;
- `часть_flir_boson_640_boson_640_razemy` — разъёмы;

## Используемые материалы

- `halkogenidnoe_ik_steklo` (форма: прецизионно прессованные ИК-линзы) → [`halkogenidnoe_ik_steklo`](../../../материалы/halkogenidnoe_ik_steklo.md)
- `si` (форма: полупроводниковые кристаллы) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: тонколистовая деталь) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `becu` (форма: штампованные контакты) → [`becu`](../../../материалы/becu.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: flir_boson_640_boson_640_fpa
- [`anodirovanie`](../../../технологии/anodirovanie.md) — части: flir_boson_640_boson_640_korpus
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: flir_boson_640_boson_640_korpus
- [`mems_mikrobolometr`](../../../технологии/mems_mikrobolometr.md) — части: flir_boson_640_boson_640_fpa
- [`obzhim_kontaktov`](../../../технологии/obzhim_kontaktov.md) — части: flir_boson_640_boson_640_razemy
- [`pretsizionnoe_formovanie_ik_optiki`](../../../технологии/pretsizionnoe_formovanie_ik_optiki.md) — части: flir_boson_640_boson_640_obektiv
- [`shtampovka_listovaya`](../../../технологии/shtampovka_listovaya.md) — части: flir_boson_640_boson_640_zatvor_ffc
- [`smd_montazh_oplavleniem`](../../../технологии/smd_montazh_oplavleniem.md) — части: flir_boson_640_boson_640_plata_obrabotki

## Принцип работы

FLIR Boson 640×512 (шаг 12 мкм, VOx) — LWIR OEM-модуль, Teledyne FLIR: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (масса камеры 7,5 г без объектива и 23 г с объективом 9,2 мм/50° (радиометрическая конфигурация, данные дилеров Teledyne FLIR) — доля объектива расчётная из этих чисел; разбивка остальных 7,5 г — инженерная оценка; структура узлов — datasheet Boson и teardown-отчёт Yole/System Plus).

## Варианты реализации

- Boson 640: варианты объективов (FOV) и частот.
- С радиационной стойкостью (космос) и без.

## Источники

- Boson — продукт Teledyne FLIR OEM (12 мкм, 640×512/320×256, NDAA/ITAR-free) — https://oem.flir.com/products/boson
- FLIR Boson Datasheet, Rev 340 (GroupGets) — https://groupgets-files.s3.amazonaws.com/boson/documents/Boson%20datasheet%2C%20102-2013-40%2C%20Rev%20340.pdf
- Boson 640 9,2 мм 50° Radiometric — 23 г с объективом (oemcameras) — https://www.oemcameras.com/products/20640as50-htm
- Image Sensors World: FLIR Boson Teardown (Yole/System Plus) — http://image-sensors-world.blogspot.com/2017/09/flir-boson-teardown.html
- Yole/System Plus: FLIR Boson teardown report (PDF) — https://medias.yolegroup.com/uploads/2017/09/Yole_FLIR_Boson_IR_Camera_Bolometer_System_Plus_Consulting_SP17349_.pdf
- EEVblog: FLIR Boson 640 Variant Teardown (MA2155) — https://www.eevblog.com/forum/thermal-imaging/flir-boson-640-variant-teardown
- ПЕРГАМ (RU): FLIR Boson — новый миниатюрный тепловизор — https://www.pergam.ru/news/flir-boson.htm

## Декомпозиция

```mermaid
graph TD
    izdelie_flir_boson_640["izdelie_flir_boson_640"]
    n1["часть_flir_boson_640_boson_640_obektiv"]
    izdelie_flir_boson_640 --> n1
    n2["часть_flir_boson_640_boson_640_fpa"]
    izdelie_flir_boson_640 --> n2
    n3["часть_flir_boson_640_boson_640_plata_obrabotki"]
    izdelie_flir_boson_640 --> n3
    n4["часть_flir_boson_640_boson_640_zatvor_ffc"]
    izdelie_flir_boson_640 --> n4
    n5["часть_flir_boson_640_boson_640_korpus"]
    izdelie_flir_boson_640 --> n5
    n6["часть_flir_boson_640_boson_640_razemy"]
    izdelie_flir_boson_640 --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
