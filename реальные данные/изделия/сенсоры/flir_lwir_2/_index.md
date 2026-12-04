---
id: izdelie_flir_lwir_2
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
- часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal
- часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal
- часть_flir_lwir_2_vue_tz20_korpus_pn
- часть_flir_lwir_2_vue_tz20_plata_upravleniya
- часть_flir_lwir_2_vue_tz20_kreplenie
материалы_частей:
- часть: часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal
  материал: 7440-56-4
  форма: ИК-оптика из германия
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: germanii_монокристаллический
    обоснование_выбора: основной вариант материала germanii
    источник_обоснования: web_search
- часть: часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal
  материал: al_6061-t6
  форма: точёные корпусные детали
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_flir_lwir_2_vue_tz20_korpus_pn
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_flir_lwir_2_vue_tz20_plata_upravleniya
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_flir_lwir_2_vue_tz20_kreplenie
  материал: al_6061-t6
  форма: фрезерованные плиты
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-56-4
  форма: ИК-оптика из германия
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal
- материал: al_6061-t6
  форма: точёные корпусные детали
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_flir_lwir_2_vue_tz20_korpus_pn
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_flir_lwir_2_vue_tz20_plata_upravleniya
- материал: al_6061-t6
  форма: фрезерованные плиты
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_flir_lwir_2_vue_tz20_kreplenie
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
    url: https://oem.flir.com/about/news/flir-systems-introduces-vue-tz20-dual-thermal-camera-drone-payload;
      https://www.apliter.com/wp-content/uploads/2021/11/Vue-TZ20-R-Datasheet-APLITER.pdf;
      https://www.irmarinetech.com/en/products/documents//26375VueTZ20-UserManual-US.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal
  технология: almaznoe_tochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-56-4
    роль: линзы длиннофокусного ИК-объектива
  - материал: al_6061-t6
    роль: корпус камеры и оправка объектива
  - материал: 12036-21-4
    роль: приёмная матрица Boson
- часть: часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal
  технология: mems_mikrobolometr
  доля_использования: 1.0
- часть: часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal
  технология: mems_mikrobolometr
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: halkogenidnoe_ik_steklo
    роль: линзы широкоугольного объектива
  - материал: al_6061-t6
    роль: корпус камеры и оправка
  - материал: 12036-21-4
    роль: приёмная матрица Boson
- часть: часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal
  технология: pretsizionnoe_formovanie_ik_optiki
  доля_использования: 1.0
- часть: часть_flir_lwir_2_vue_tz20_korpus_pn
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус нагрузки
  - материал: silikon_40_50_shore_a
    роль: уплотнения класса IP44
- часть: часть_flir_lwir_2_vue_tz20_korpus_pn
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_flir_lwir_2_vue_tz20_plata_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-50-8
    роль: проводящие слои, пайка, разъёмы
  - материал: 7440-21-3
    роль: процессорные кристаллы
- часть: часть_flir_lwir_2_vue_tz20_kreplenie
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: несущая монтажная плита
  - материал: ss_aisi_304
    роль: крепёж и оси
---

# Изделие: FLIR Vue TZ20 — сдвоенная LWIR тепловизионная полезная нагрузка (2× Boson 640×512), Teledyne FLIR

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

FLIR Vue TZ20 — сдвоенная LWIR тепловизионная полезная нагрузка (2× Boson 640×512), Teledyne FLIR. «FLIR LWIR ×2» соответствует единственному серийному «двойному LWIR» FLIR — полезной нагрузке Vue TZ20: две откалиброванные на заводе камеры Boson 640×512, широкоугольная (95° HFOV, объектив 4,9 мм) и узкоугольная (18° HFOV), дают 20-кратный цифровой тепловой зум; корпус 75×70×55 мм, 640 г, IP44, потребление <8 Вт, стриминг 30 Гц. FLIR не публикует массы узлов — все доли оценены от 640 г.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal` — тепловой_канал;
- `часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal` — тепловой_канал;
- `часть_flir_lwir_2_vue_tz20_korpus_pn` — корпус;
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — электронная_плата;
- `часть_flir_lwir_2_vue_tz20_kreplenie` — крепление;

## Используемые материалы

- `germanii` (форма: ИК-оптика из германия) → [`germanii`](../../../материалы/7440-56-4.md)
- `al_6061-t6` (форма: точёные корпусные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`almaznoe_tochenie`](../../../технологии/almaznoe_tochenie.md) — части: flir_lwir_2_vue_tz20_uzkougolnyi_kanal
- [`anodirovanie`](../../../технологии/anodirovanie.md) — части: flir_lwir_2_vue_tz20_korpus_pn
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: flir_lwir_2_vue_tz20_korpus_pn, flir_lwir_2_vue_tz20_kreplenie
- [`mems_mikrobolometr`](../../../технологии/mems_mikrobolometr.md) — части: flir_lwir_2_vue_tz20_shirokougolnyi_kanal, flir_lwir_2_vue_tz20_uzkougolnyi_kanal
- [`pretsizionnoe_formovanie_ik_optiki`](../../../технологии/pretsizionnoe_formovanie_ik_optiki.md) — части: flir_lwir_2_vue_tz20_shirokougolnyi_kanal
- [`smd_montazh_oplavleniem`](../../../технологии/smd_montazh_oplavleniem.md) — части: flir_lwir_2_vue_tz20_plata_upravleniya

## Принцип работы

FLIR Vue TZ20 — сдвоенная LWIR тепловизионная полезная нагрузка (2× Boson 640×512), Teledyne FLIR: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (полная масса полезной нагрузки 640 г и защита IP44 — пресс-релиз FLIR и datasheet Vue TZ20(-R); разбивка по узлам — инженерная оценка (открытых teardown нет), с учётом известной массы ядер Boson (7,5 г без объектива) и длиннофокусной ИК-оптики узкого канала).

## Варианты реализации

- LWIR-модули FLIR-класса 2-го поколения.
- С закрытыми (cooled) и неохлаждаемыми (VOx) матрицами.

## Источники

- FLIR Systems Introduces Vue TZ20 Dual Thermal Camera Drone Payload (пресс-релиз) — https://oem.flir.com/about/news/flir-systems-introduces-vue-tz20-dual-thermal-camera-drone-payload
- Vue TZ20-R Datasheet (APLITER): 75×70×55 мм, 640 г, подвес 128×154×141 мм — https://www.apliter.com/wp-content/uploads/2021/11/Vue-TZ20-R-Datasheet-APLITER.pdf
- FLIR Vue TZ20 User Manual (2× Boson 640×512, 30 Гц, <8 Вт, 95° HFOV 4,9 мм) — https://www.irmarinetech.com/en/products/documents//26375VueTZ20-UserManual-US.pdf
- Vue TZ20 — дилер (широкий 95°, узкий 18° HFOV) — https://rippingitoutdoors.com/products/flir-vue-tz20-dual-thermal-camera
- Teledyne FLIR: Radiometric Vue TZ20-R (640 г, IP44) — https://oem.flir.com/about/news/teledyne-flir-unveils-radiometric-vue-tz20-r-thermal-zoom-drone-payload

## Декомпозиция

```mermaid
graph TD
    izdelie_flir_lwir_2["izdelie_flir_lwir_2"]
    n1["часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal"]
    izdelie_flir_lwir_2 --> n1
    n2["часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal"]
    izdelie_flir_lwir_2 --> n2
    n3["часть_flir_lwir_2_vue_tz20_korpus_pn"]
    izdelie_flir_lwir_2 --> n3
    n4["часть_flir_lwir_2_vue_tz20_plata_upravleniya"]
    izdelie_flir_lwir_2 --> n4
    n5["часть_flir_lwir_2_vue_tz20_kreplenie"]
    izdelie_flir_lwir_2 --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
