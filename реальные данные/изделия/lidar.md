---
id: izdelie_lidar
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
- часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
- часть_lidar_os1_lazernyi_peredatchik
- часть_lidar_os1_priemnik_spad
- часть_lidar_os1_plata_upravleniya
- часть_lidar_os1_korpus
- часть_lidar_os1_modul_pelte
- часть_lidar_os1_montazhnaya_kryshka
- часть_lidar_os1_razemy
материалы_частей:
- часть: часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
  материал: al_6061-t6
  форма: точёные корпусные детали
  доля_массы: 0.19
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_lidar_os1_lazernyi_peredatchik
  материал: algaas
  форма: полупроводниковые лазерные кристаллы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: algaas_монокристаллический
    обоснование_выбора: основной вариант материала algaas
    источник_обоснования: web_search
- часть: часть_lidar_os1_priemnik_spad
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_lidar_os1_modul_pelte
  материал: 1304-82-1
  форма: термоэлектрические пеллеты
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала 1304-82-1
    источник_обоснования: web_search
- часть: часть_lidar_os1_plata_upravleniya
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_lidar_os1_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.23
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_lidar_os1_montazhnaya_kryshka
  материал: al_6061-t6
  форма: фрезерованные монтажные детали
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_lidar_os1_razemy
  материал: becu
  форма: штампованные контакты
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: becu-tb-polikristallichesnyi
    обоснование_выбора: основной вариант материала becu
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.83
  габариты_mm:
    l: 130
    w: 130
    h: 80
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: вращающийся барабан с кольцевым окном
  - материал: 100cr6
    роль: шарикоподшипники узла вращения
  - материал: ndfeb
    роль: магниты электродвигателя
- часть: часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
  технология: frezervanie_chpu
  доля_использования: 1.0
- часть: часть_lidar_os1_modul_pelte
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1304-82-1
    роль: паяные термоэлектрические пеллеты
  - материал: 1344-28-1
    роль: керамические пластины пакета
- часть: часть_lidar_os1_lazernyi_peredatchik
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: algaas
    роль: лазерные гетероструктуры 865 нм (оценка)
  - материал: 7440-50-8
    роль: корпуса диодов и драйверы
  - материал: fr4
    роль: плата драйверов
- часть: часть_lidar_os1_lazernyi_peredatchik
  технология: bare-die_integration
  доля_использования: 1.0
- часть: часть_lidar_os1_priemnik_spad
  технология: 3d-stacking_tsv
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП-кристалл SPAD-матрицы
  - материал: opticheskoe_steklo
    роль: приёмная оптика (оценка)
- часть: часть_lidar_os1_plata_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: SoC, память
  - материал: 7440-50-8
    роль: проводящие слои, пайка
- часть: часть_lidar_os1_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпусные детали
  - материал: ss_aisi_304
    роль: крепёж
  - материал: 7440-50-8
    роль: контакты в основании
- часть: часть_lidar_os1_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_lidar_os1_montazhnaya_kryshka
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: крышка
  - материал: ss_aisi_304
    роль: крепёж
- часть: часть_lidar_os1_razemy
  технология: obzhim_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: becu
    роль: пружинные контакты
  - материал: 32131-17-2
    роль: изоляторы разъёмов
наследуемые_материалы:
- материал: 1304-82-1
  форма: термоэлектрические пеллеты
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_lidar_os1_modul_pelte
- материал: al_6061-t6
  форма: точёные корпусные детали
  суммарная_доля_массы: 0.19
  источники_частей:
  - часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
- материал: algaas
  форма: полупроводниковые лазерные кристаллы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_lidar_os1_lazernyi_peredatchik
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_lidar_os1_priemnik_spad
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.16
  источники_частей:
  - часть_lidar_os1_plata_upravleniya
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.23
  источники_частей:
  - часть_lidar_os1_korpus
- материал: al_6061-t6
  форма: фрезерованные монтажные детали
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_lidar_os1_montazhnaya_kryshka
- материал: becu
  форма: штампованные контакты
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_lidar_os1_razemy
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 32
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.5
    - 2.0
    единица: kg
  - имя: дальность_обнаружения
    диапазон:
    - 100
    - 200
    единица: m
  - имя: количество_каналов
    диапазон:
    - 16
    - 128
    единица: шт
  пределы:
    max_единиц_в_системе: 32
    min_массы: 0.5
    max_массы: 2.0
    min_дальности: 100
    max_дальности: 200
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на mounting+cables); типовая установка: Velodyne VLP-16 Puck (103 mm
    dia × 72 mm, 830 g, 100 m range, 8W, 16 channels, 905 nm)'
  ограничивающие_части:
  - часть_lidar_core (905 nm laser + APD array — критическая зависимость от Velodyne/Ouster
    поставок)
  - часть_lidar_housing (aluminum + anodizing MIL-A-8625 — стандартное производство)
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://electronics360.globalspec.com/article/17802/techinsights-teardown-ouster-os1-64-lidar-sensor'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://electronics360.globalspec.com/article/17802/techinsights-teardown-ouster-os1-64-lidar-sensor;
      https://www.techinsights.com/blog/stmicroelectronics-ouster-os1-lidar-spad-array-sensor-l3-chip-process-flow-analysis;
      https://data.ouster.io/downloads/datasheets/datasheet-revd-v2p0-os1.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): сверка полноты состава от перечня источника (TechInsights teardown, архив) — упущенная часть «модуль Пельтье» добавлена (новая карточка части + записи материалы_частей/наследуемые_материалы/технологии_частей; доля корпуса 0.26 → 0.23); статус полнота_состава = проверено, охват материалы_и_технологии; check_cards.py: 0 ошибок -->

# Изделие: Ouster OS-1 (OS1-64) — цифровая вращающаяся лидарная камера; типовой представитель класса «LIDAR» по условию чанка

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Ouster OS-1 (OS1-64) — цифровая вращающаяся лидарная камера; типовой представитель класса «LIDAR» по условию чанка. В CSV изделие обезличено («LIDAR»); по условию типовой представитель — Ouster OS-1. Каноническая масса базы 0,83 кг фактически совпадает с массой Velodyne VLP-16 (830 г, найдено в поиске), но доли посчитаны от реальной массы OS1-64 ≈ 0,45 кг и от канонической массы не зависят. Состав узлов подтверждён teardown TechInsights: главная плата на SoC Xilinx (2× ARM Cortex-A9 + ПЛИС), моторная плата, заказная SPAD-матрица (кристалл L3, STMicroelectronics), съёмные монтажные крышки (modular cap).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel` — сканирующий_узел;
- `часть_lidar_os1_lazernyi_peredatchik` — лазерный_передатчик;
- `часть_lidar_os1_priemnik_spad` — фотоприёмник;
- `часть_lidar_os1_plata_upravleniya` — электронная_плата;
- `часть_lidar_os1_korpus` — корпус;
- `часть_lidar_os1_montazhnaya_kryshka` — крепление;
- `часть_lidar_os1_razemy` — разъёмы;

## Используемые материалы

- `al_6061-t6` (форма: точёные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `algaas` (форма: полупроводниковые лазерные кристаллы) → [`algaas`](../материалы/algaas.md)
- `si` (форма: полупроводниковые кристаллы) → [`si`](../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные монтажные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `becu` (форма: штампованные контакты) → [`becu`](../материалы/becu.md)

## Используемые технологии

- [`3d-stacking_tsv`](../технологии/3d-stacking_tsv.md) — части: lidar_os1_priemnik_spad
- [`anodirovanie`](../технологии/anodirovanie.md) — части: lidar_os1_korpus
- [`bare-die_integration`](../технологии/bare-die_integration.md) — части: lidar_os1_lazernyi_peredatchik
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: lidar_os1_korpus, lidar_os1_montazhnaya_kryshka, lidar_os1_vrashchayushiysya_skaniyushchiy_uzel
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: lidar_os1_lazernyi_peredatchik
- [`obzhim_kontaktov`](../технологии/obzhim_kontaktov.md) — части: lidar_os1_razemy
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: lidar_os1_plata_upravleniya
- [`tokarnaya_obrabotka_chpu`](../технологии/tokarnaya_obrabotka_chpu.md) — части: lidar_os1_vrashchayushiysya_skaniyushchiy_uzel

## Принцип работы

Ouster OS-1 (OS1-64) — цифровая вращающаяся лидарная камера; типовой представитель класса «LIDAR» по условию чанка: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (реальная масса OS1-64: 377 г без крышки и 447 г с радиальной монтажной крышкой (дилер Autonomoustuff); доля монтажной крышки — расчёт (447−377)/447; доли остальных узлов — инженерная оценка от 447 г (производитель массы узлов не публикует); состав узлов — teardown TechInsights (Electronics360) и datasheet Ouster).

## Варианты реализации

- Механические (вращающиеся) и твердотельные LiDAR.
- 905/1550 нм классы дальности.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): TechInsights teardown Ouster OS1-64 (Electronics360, архивная копия): полный перечень источника — электроника трёх плат (SoC Xilinx dual-core ARM Cortex-A9/Zynq, FPGA Xilinx Artix-7, DDR3L SDRAM 512 МБ Micron ×2, NAND MLC 8 ГБ Micron, NOR flash 16 МБ Macronix, EEPROM 2 КБ Microchip, АЦП Maxim 12-бит, Ethernet-трансивер Marvell, CMOS MEMS осциллятор 125 МГц Microchip, приёмопередатчик Nexperia, компенсатор/регуляторы/шунт-мониторы TI, MOSFET TI + драйвер ON Semi, RF-детектор мощности AD) + оптико-механика по перечню стоимости (основание крепления, малый активный VCSEL-массив, модуль Пельтье, SPAD-массив, объективы №2 и №3 по 2 шт., нижний корпус, плата мотора): сопоставление в обе стороны — все 7 прежних частей BOM подтверждены (VCSEL-массив → лазерный передатчик; SPAD-массив + объективы №2/№3 → приёмник SPAD с приёмной оптикой; SoC/FPGA/память/трансиверы/АЦП → плата управления; нижний и верхний корпус → корпус; основание крепления → монтажная крышка; Ethernet/питание → разъёмы; двигатель + плата мотора + подшипники + окно → вращающийся сканирующий узел); УПУЩЕННОЕ ДОБАВЛЕНО: модуль Пельтье ($7,53 в перечне) — новая часть «часть_lidar_os1_modul_pelte» (BiTe 1304-82-1 + керамика 1344-28-1, доля 0.03, пайка) по п. 5 правил сверки; доля корпуса 0.26 → 0.23 (сумма долей = 1.00); база → источник: материалы Al 6061-T6/100Cr6/NdFeB/BeCu/FR4/AlGaAs/Si не противоречат источнику (teardown не перечисляет материалы корпуса и подшипников, только компоненты): https://electronics360.globalspec.com/article/17802/techinsights-teardown-ouster-os1-64-lidar-sensor
- TechInsights Teardown: Ouster OS1-64 lidar sensor (Electronics360) — https://electronics360.globalspec.com/article/17802/techinsights-teardown-ouster-os1-64-lidar-sensor
- STMicroelectronics Ouster OS1 LiDAR SPAD Array Sensor — L3 Chip (TechInsights) — https://www.techinsights.com/blog/stmicroelectronics-ouster-os1-lidar-spad-array-sensor-l3-chip-process-flow-analysis
- Ouster OS1 Mid-Range High-Resolution Imaging Lidar, datasheet rev D v2.0 — https://data.ouster.io/downloads/datasheets/datasheet-revd-v2p0-os1.pdf
- Ouster OS1 Datasheet (Dataspeed, 2019) — https://www.dataspeedinc.com/app/uploads/2019/10/Ouster-OS1-Datasheet.pdf
- Ouster OS1 — Autonomoustuff (вес 377 г без крышки / 447 г с radial cap) — https://autonomoustuff.com/products/ouster-os1
- OS1 Hardware User Manual (modular cap design) — https://data.ouster.io/downloads/hardware-user-manual/hardware-user-manual-rev05-os1.pdf
- Ouster OS1 Data Sheet (levelfivesupplies: 865 нм, 45°, расходимость 0,18°) — https://levelfivesupplies.com/wp-content/uploads/2019/03/OS1-Data-Sheet.pdf
- Ouster OS1 datasheet rev C v2.0 (14–20 Вт, 22–26 В) — https://data.ouster.io/downloads/datasheets/datasheet-revc-v2p0-os1.pdf
- Ouster OS1 (Stereolabs: IP68/IP69K, gPTP) — https://www.stereolabs.com/store/products/ouster-os1
- Ouster OS1 datasheet rev 7 v3.0 (90 м на цели 10 %) — https://data.ouster.io/downloads/datasheets/datasheet-rev7-v3p0-os1.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_lidar["izdelie_lidar"]
    n1["часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel"]
    izdelie_lidar --> n1
    n2["часть_lidar_os1_lazernyi_peredatchik"]
    izdelie_lidar --> n2
    n3["часть_lidar_os1_priemnik_spad"]
    izdelie_lidar --> n3
    n4["часть_lidar_os1_plata_upravleniya"]
    izdelie_lidar --> n4
    n5["часть_lidar_os1_korpus"]
    izdelie_lidar --> n5
    n6["часть_lidar_os1_montazhnaya_kryshka"]
    izdelie_lidar --> n6
    n7["часть_lidar_os1_razemy"]
    izdelie_lidar --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
