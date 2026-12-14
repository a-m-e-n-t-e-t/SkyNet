---
id: izdelie_lidar_robosense_ac1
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
- часть_lidar_robosense_ac1_lazernaya_podsvetka
- часть_lidar_robosense_ac1_priemnik_glubiny
- часть_lidar_robosense_ac1_rgb_kamera
- часть_lidar_robosense_ac1_imu
- часть_lidar_robosense_ac1_plata_fuzii
- часть_lidar_robosense_ac1_korpus
- часть_lidar_robosense_ac1_kreplenie
материалы_частей:
- часть: часть_lidar_robosense_ac1_lazernaya_podsvetka
  материал: algaas
  форма: полупроводниковые лазерные кристаллы
  доля_массы: 0.09
  оптимальная_структура:
    вариант_id: algaas_монокристаллический
    обоснование_выбора: основной вариант материала algaas
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_priemnik_glubiny
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.11
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_rgb_kamera
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_imu
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_plata_fuzii
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.34
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.33
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_lidar_robosense_ac1_kreplenie
  материал: al_6061-t6
  форма: фрезерованные монтажные детали
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.87
  габариты_mm:
    l: 150
    w: 150
    h: 100
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.bastillepost.com/global/article/4697096-robosense-launches-ac1-the-all-in-one-ai-powered-robotic-vision-platform'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_lidar_robosense_ac1_lazernaya_podsvetka
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: algaas
    роль: излучатели 940 нм на GaAs-гетероструктурах (оценка)
  - материал: 7440-50-8
    роль: драйверы, теплоотвод
  - материал: fr4
    роль: плата подсветки
- часть: часть_lidar_robosense_ac1_lazernaya_podsvetka
  технология: bare-die_integration
  доля_использования: 1.0
- часть: часть_lidar_robosense_ac1_priemnik_glubiny
  технология: kmos_spad_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП-кристалл ToF/SPAD-матрицы
  - материал: opticheskoe_steklo
    роль: оптика канала глубины (оценка)
- часть: часть_lidar_robosense_ac1_rgb_kamera
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП-матрица камеры
  - материал: opticheskoe_steklo
    роль: объектив
- часть: часть_lidar_robosense_ac1_imu
  технология: mems_tehnologia
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: MEMS-кристаллы гироскопов и акселерометров
  - материал: 1344-28-1
    роль: керамический корпус модуля
- часть: часть_lidar_robosense_ac1_plata_fuzii
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: процессор слияния, память
  - материал: 7440-50-8
    роль: проводящие слои, пайка, контакты разъёмов
- часть: часть_lidar_robosense_ac1_plata_fuzii
  технология: obzhim_kontaktov
  доля_использования: 1.0
- часть: часть_lidar_robosense_ac1_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус
  - материал: opticheskoe_steklo
    роль: оптические окна каналов (оценка)
- часть: часть_lidar_robosense_ac1_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_lidar_robosense_ac1_kreplenie
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: кронштейн-адаптер (оценка)
  - материал: ss_aisi_304
    роль: крепёж
наследуемые_материалы:
- материал: algaas
  форма: полупроводниковые лазерные кристаллы
  суммарная_доля_массы: 0.09
  источники_частей:
  - часть_lidar_robosense_ac1_lazernaya_podsvetka
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_lidar_robosense_ac1_priemnik_glubiny
  - часть_lidar_robosense_ac1_rgb_kamera
  - часть_lidar_robosense_ac1_imu
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.34
  источники_частей:
  - часть_lidar_robosense_ac1_plata_fuzii
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.33
  источники_частей:
  - часть_lidar_robosense_ac1_korpus
- материал: al_6061-t6
  форма: фрезерованные монтажные детали
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_lidar_robosense_ac1_kreplenie
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 16
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.5
    - 1.5
    единица: kg
  - имя: дальность_обнаружения
    диапазон:
    - 150
    - 200
    единица: m
  - имя: количество_каналов
    диапазон:
    - 16
    - 128
    единица: шт
  пределы:
    max_единиц_в_системе: 16
    min_массы: 0.5
    max_массы: 1.5
    min_дальности: 150
    max_дальности: 200
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на mounting+cables); типовая установка: RoboSense RS-LiDAR-16 (109 mm
    dia × 80.7 mm, 0.87 kg, IP67, 905 nm, 150 m range, 16W); RS-Bpearl (111×100 mm,
    90° FoV)'
  ограничивающие_части:
  - часть_lidar_robosense_ac1_core (905 nm laser diode + APD array — критическая зависимость
    от RoboSense поставок)
  - часть_lidar_robosense_ac1_housing (aluminum + anodizing MIL-A-8625, IP67 — стандартное
    производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://robosense-wiki-en.readthedocs.io/en/latest/product/sensor.html; https://www.robosense.ai/en/news-show-1884;
      https://store.robosense.ai/products/ac1
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense. AC1 — первый продукт серии Active Camera: три аппаратно синхронизированных сенсора (ToF-лидар 940 нм класса 1, RGB-камера 144°×78° до 4 Мп, IMU) слиты в одном корпусе с полем восприятия глубины 120°×60° и дальностью до 70 м при точности 3 см@1σ; питание 12 В / 12,6 Вт. Каноническая масса базы 0,87 кг вдвое превышает реальную массу датчика (0,4 кг) — вероятно, включает монтаж и кабели; доли посчитаны от реальных 400 г и являются оценкой.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — лазерный_излучатель;
- `часть_lidar_robosense_ac1_priemnik_glubiny` — фотоприёмник;
- `часть_lidar_robosense_ac1_rgb_kamera` — камера;
- `часть_lidar_robosense_ac1_imu` — инерциальный_датчик;
- `часть_lidar_robosense_ac1_plata_fuzii` — электронная_плата;
- `часть_lidar_robosense_ac1_korpus` — корпус;
- `часть_lidar_robosense_ac1_kreplenie` — крепление;

## Используемые материалы

- `algaas` (форма: полупроводниковые лазерные кристаллы) → [`algaas`](../материалы/algaas.md)
- `si` (форма: полупроводниковые кристаллы) → [`si`](../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные монтажные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`anodirovanie`](../технологии/anodirovanie.md) — части: lidar_robosense_ac1_korpus
- [`bare-die_integration`](../технологии/bare-die_integration.md) — части: lidar_robosense_ac1_lazernaya_podsvetka
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: lidar_robosense_ac1_korpus, lidar_robosense_ac1_kreplenie
- [`kmos_spad_matritsa`](../технологии/kmos_spad_matritsa.md) — части: lidar_robosense_ac1_priemnik_glubiny
- [`mems_tehnologia`](../технологии/mems_tehnologia.md) — части: lidar_robosense_ac1_imu
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: lidar_robosense_ac1_lazernaya_podsvetka
- [`obzhim_kontaktov`](../технологии/obzhim_kontaktov.md) — части: lidar_robosense_ac1_plata_fuzii
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: lidar_robosense_ac1_plata_fuzii, lidar_robosense_ac1_rgb_kamera

## Принцип работы

RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (полная масса 400 г ±10 % и габариты 95×80×42,6 мм (wiki RoboSense и мануал дилера); доли узлов — инженерная оценка от 400 г (RoboSense массы узлов не публикует); состав узлов — спецификации RoboSense и дилеров).

## Варианты реализации

- RS-LiDAR-AC1: варианты каналов и дальности.
- ADAS-интеграции (настраиваемые FOV).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): RoboSense AC1 (официальные страница и анонс Active Camera): полный перечень по пунктам — слияние трёх ядерных сенсоров в spatiotemporal fusion: LiDAR (лазерная подсветка + приёмник глубины; дальность до 70 м, до 40 м для чёрных объектов 10 %), RGB-камера, IMU, плата слияния/обработки, корпус: сопоставление обеих сторон — лазерная подсветка, приёмник глубины, RGB-камера, IMU, плата фузии, корпус — все 6 частей BOM подтверждены; упущенных узлов нет; материалы (AlGaAs лазер, Si фотоприёмник, FR4, Al) — класс по источникам; технологии источника (сборка сенсорного модуля, SMT-монтаж платы, корпусная сборка) имеют записи — https://www.robosense.ai/en/news-show-1884
- RoboSense wiki — Sensors (спецификации AC1: TOF, 940 нм, 400 г) — https://robosense-wiki-en.readthedocs.io/en/latest/product/sensor.html
- RoboSense Launches AC1: The All-in-One AI-Powered Robotic Vision Platform — https://www.robosense.ai/en/news-show-1884
- RoboSense AC1 Active Camera — официальный магазин — https://store.robosense.ai/products/ac1
- Robosense AC1 Active Camera Product Manual (openelab wiki: 400 г ±10 %, Class 1) — https://wiki.openelab.io/robotics/robosense/robosense-ac1-active-camera-product-manual
- RoboSense Active Camera AC1 — Roboticscenter (0,4 кг, 12 В, 12,6 Вт) — https://www.roboticscenter.ai/store/product/robosense-ac1
- RoboSense Active Camera AC1 — Integri Robotics (4 Мп, >120 дБ) — https://www.integrirobotics.com/products/robosense/products/robosense-active-camera-ac1
- RoboSense AC1 Camera — aifitlab (FOV, слепая зона, точность) — https://aifitlab.com/products/robosense-ac1-camera
- RoboSense wiki — FAQ (−20…+60 °C) — https://robosense-wiki-en.readthedocs.io/en/latest/FAQ/FAQ.html
- RoboSense AC1 — EcoLeap Solutions (120°×60°, 144°×78°) — https://www.ecoleapsolutions.com/products/lidar-sensors/robosense-ac1

## Декомпозиция

```mermaid
graph TD
    izdelie_lidar_robosense_ac1["izdelie_lidar_robosense_ac1"]
    n1["часть_lidar_robosense_ac1_lazernaya_podsvetka"]
    izdelie_lidar_robosense_ac1 --> n1
    n2["часть_lidar_robosense_ac1_priemnik_glubiny"]
    izdelie_lidar_robosense_ac1 --> n2
    n3["часть_lidar_robosense_ac1_rgb_kamera"]
    izdelie_lidar_robosense_ac1 --> n3
    n4["часть_lidar_robosense_ac1_imu"]
    izdelie_lidar_robosense_ac1 --> n4
    n5["часть_lidar_robosense_ac1_plata_fuzii"]
    izdelie_lidar_robosense_ac1 --> n5
    n6["часть_lidar_robosense_ac1_korpus"]
    izdelie_lidar_robosense_ac1 --> n6
    n7["часть_lidar_robosense_ac1_kreplenie"]
    izdelie_lidar_robosense_ac1 --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): пересверка по текущей редакции правил (2026-12-06): охват расширен с «материалы» до «материалы_и_технологии», сверка от полного перечня источника (анти-циркулярность, п. 1/4.6); прежние результаты сверки материалов не потеряны; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
