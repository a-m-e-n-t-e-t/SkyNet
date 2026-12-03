---
id: izdelie_eo_ir_kamera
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
- часть_eo_ir_kamera_teplvizionnyi_kanal
- часть_eo_ir_kamera_eo_kanal_4k
- часть_eo_ir_kamera_processornyi_blok
- часть_eo_ir_kamera_modul_datchikov
- часть_eo_ir_kamera_korpus
материалы_частей:
- часть: часть_eo_ir_kamera_teplvizionnyi_kanal
  материал: germanii
  форма: линзы
  доля_массы: 0.28
  оптимальная_структура:
    вариант_id: germanii_монокристаллический
    обоснование_выбора: основной вариант материала germanii
    источник_обоснования: web_search
- часть: часть_eo_ir_kamera_eo_kanal_4k
  материал: opticheskoe_steklo
  форма: линзы
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: opticheskoe_steklo_аморфный
    обоснование_выбора: основной вариант материала opticheskoe_steklo
    источник_обоснования: web_search
- часть: часть_eo_ir_kamera_processornyi_blok
  материал: fr4
  форма: многослойные платы
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_eo_ir_kamera_modul_datchikov
  материал: fr4
  форма: платы
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_eo_ir_kamera_korpus
  материал: al_6061-t6
  форма: фрезерованные корпуса
  доля_массы: 0.28
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 380
    w: 380
    h: 420
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_eo_ir_kamera_teplvizionnyi_kanal
  технология: dc_magnetron_sputtering
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: germanii
    роль: объектив LWIR-канала
  - материал: si
    роль: ROIC микроболометра
  - материал: vox
    роль: болометрический слой
  - материал: si3n4
    роль: мембраны пикселей
- часть: часть_eo_ir_kamera_teplvizionnyi_kanal
  технология: almaznoe_tochenie
  доля_использования: 1.0
- часть: часть_eo_ir_kamera_eo_kanal_4k
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: opticheskoe_steklo
    роль: линзы объектива
  - материал: si
    роль: CMOS-сенсор с активными пикселями
- часть: часть_eo_ir_kamera_processornyi_blok
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: печатная плата
  - материал: si
    роль: процессор и память
  - материал: ceramic_mlcc
    роль: конденсаторы
  - материал: lead_free_solder
    роль: пайка
- часть: часть_eo_ir_kamera_modul_datchikov
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: плата модуля
  - материал: si
    роль: MEMS-датчики и приёмник GPS
  - материал: ceramic_mlcc
    роль: пассивные компоненты
- часть: часть_eo_ir_kamera_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус и рама
  - материал: ss_316l
    роль: крепёж и оси подвеса
- часть: часть_eo_ir_kamera_korpus
  технология: anodirovanie
  доля_использования: 1.0
наследуемые_материалы:
- материал: germanii
  форма: линзы
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_eo_ir_kamera_teplvizionnyi_kanal
- материал: opticheskoe_steklo
  форма: линзы
  суммарная_доля_массы: 0.16
  источники_частей:
  - часть_eo_ir_kamera_eo_kanal_4k
- материал: fr4
  форма: многослойные платы
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_eo_ir_kamera_processornyi_blok
- материал: fr4
  форма: платы
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_eo_ir_kamera_modul_datchikov
- материал: al_6061-t6
  форма: фрезерованные корпуса
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_eo_ir_kamera_korpus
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
    - 5.0
    - 100.0
    единица: kg
  - имя: длина_единицы
    диапазон:
    - 200.0
    - 500.0
    единица: mm
  пределы:
    max_единиц_в_системе: 100
    min_массы: 5.0
    max_массы: 100.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на gimbal mount+control unit); типовая установка: FLIR Star SAFIRE 380-HD
    (380×380×420 mm, 25 kg), L3 Wescam MX-20 (460×460×550 mm, 50 kg)'
  ограничивающие_части:
  - часть_eo_ir_kamera_core (EO/IR sensor + optics — критическая зависимость от FLIR/L3/Raytheon)
  - часть_eo_ir_kamera_housing (aluminum + anodizing MIL-A-8625 — стандартное производство)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://oem.flir.com/products/duo-pro-r; https://vizaar-xtra.de/wp-content/uploads/2021/02/Duo-Pro-R-Datasheet-US.pdf;
      https://www.itm.com/pdfs/cache/www.itm.com/83402-1201/manual/83402-1201-manual.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
---

# Изделие: Двухканальная EO/IR-камера для БпЛА (видимый + ИК канал без собственного подвеса; прямой аналог — Teledyne FLIR Duo Pro R, 325–375 г)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Двухканальная EO/IR-камера для БпЛА (видимый + ИК канал без собственного подвеса; прямой аналог — Teledyne FLIR Duo Pro R, 325–375 г). «EO/IR камера (двойная)» — спаренная камера видимого и ИК-диапазонов для БпЛА без стабилизированного подвеса (стабилизацию обеспечивает внешняя рама). Лучший документированный аналог — FLIR Duo Pro R: неохлаждаемый LWIR-канал на ядре Tau 2 (VOx, 336×256 или 640×512) плюс 4K-видеокамера, GPS/IMU/магнитометр/барометр, слияние MSX и радиометрия. Доли — инженерная оценка от реальной массы 325–375 г, приведённая к базе 0,5 кг.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_eo_ir_kamera_teplvizionnyi_kanal` — тепловизионный_канал;
- `часть_eo_ir_kamera_eo_kanal_4k` — видеоканал;
- `часть_eo_ir_kamera_processornyi_blok` — процессорный_блок;
- `часть_eo_ir_kamera_modul_datchikov` — модуль_датчиков;
- `часть_eo_ir_kamera_korpus` — корпус;

## Используемые материалы

- `germanii` (форма: линзы) → [`germanii`](../../../материалы/7440-56-4.md)
- `opticheskoe_steklo` (форма: линзы) → [`opticheskoe_steklo`](../../../материалы/opticheskoe_steklo.md)
- `fr4` (форма: многослойные платы) → [`fr4`](../../../материалы/fr4.md)
- `fr4` (форма: платы) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпуса) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: eo_ir_kamera_eo_kanal_4k
- [`almaznoe_tochenie`](../../../технологии/almaznoe_tochenie.md) — части: eo_ir_kamera_teplvizionnyi_kanal
- [`anodirovanie`](../../../технологии/anodirovanie.md) — части: eo_ir_kamera_korpus
- [`dc_magnetron_sputtering`](../../../технологии/dc_magnetron_sputtering.md) — части: eo_ir_kamera_teplvizionnyi_kanal
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: eo_ir_kamera_korpus
- [`smd_montazh_oplavleniem`](../../../технологии/smd_montazh_oplavleniem.md) — части: eo_ir_kamera_modul_datchikov, eo_ir_kamera_processornyi_blok

## Принцип работы

Двухканальная EO/IR-камера для БпЛА (видимый + ИК канал без собственного подвеса; прямой аналог — Teledyne FLIR Duo Pro R, 325–375 г): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по реальным данным: полная масса Duo Pro R 325 г (375 г у версии 640 с объективом 25 мм) по datasheet viZaar/STEMMER; ядро FLIR Tau 2 — менее 72 г (брошюра FLIR Tau 2); габариты 87×82×69 мм; пропорции масштабированы на канонические 0,5 кг).

## Варианты реализации

- EO/IR-камеры (двухдиапазонные) разных FOV и охлаждения.
- Гиростабилизированные и стационарные платформы.

## Источники

- FLIR Duo Pro R — OEM-страница Teledyne FLIR — https://oem.flir.com/products/duo-pro-r
- FLIR Duo Pro R Datasheet (viZaar) — 325 г / 375 г (640-25 мм) — https://vizaar-xtra.de/wp-content/uploads/2021/02/Duo-Pro-R-Datasheet-US.pdf
- FLIR Duo Pro R User Guide (ITM) — 4K-сенсор 4000×3000, 2,8 мкм, объектив 4 мм f/2.8 — https://www.itm.com/pdfs/cache/www.itm.com/83402-1201/manual/83402-1201-manual.pdf
- FLIR Tau 2 Brochure — менее 72 г, VOx 17 мкм, <50 мК — https://www.unmannedsystemstechnology.com/wp-content/uploads/2012/04/FLIR-Tau2-Brochure.pdf
- OpticsPlanet — Duo Pro R 325 г, 87×82×69 мм — https://www.opticsplanet.com/flir-systems-duo-pro-r-thermal-imaging-camera.html

## Декомпозиция

```mermaid
graph TD
    izdelie_eo_ir_kamera["izdelie_eo_ir_kamera"]
    n1["часть_eo_ir_kamera_teplvizionnyi_kanal"]
    izdelie_eo_ir_kamera --> n1
    n2["часть_eo_ir_kamera_eo_kanal_4k"]
    izdelie_eo_ir_kamera --> n2
    n3["часть_eo_ir_kamera_processornyi_blok"]
    izdelie_eo_ir_kamera --> n3
    n4["часть_eo_ir_kamera_modul_datchikov"]
    izdelie_eo_ir_kamera --> n4
    n5["часть_eo_ir_kamera_korpus"]
    izdelie_eo_ir_kamera --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
