---
id: izdelie_dvs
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
- часть_dvs_dvs240_sensornyi_chip_dvs
- часть_dvs_dvs240_plata_elektroniki_imu
- часть_dvs_dvs240_korpus_polikarbonat
- часть_dvs_dvs240_opticheskii_uzel_cs
- часть_dvs_dvs240_razemnyi_uzel_usb
материалы_частей:
- часть: часть_dvs_dvs240_sensornyi_chip_dvs
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_dvs_dvs240_plata_elektroniki_imu
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.23
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_dvs_dvs240_korpus_polikarbonat
  материал: polikarbonat
  форма: фрезерованные корпусные детали
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: polikarbonat_аморфный
    обоснование_выбора: основной вариант материала polikarbonat
    источник_обоснования: web_search
- часть: часть_dvs_dvs240_opticheskii_uzel_cs
  материал: latun_c36000
  форма: точёные кольца
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: c36000-free-cutting
    обоснование_выбора: основной вариант материала latun_c36000
    источник_обоснования: web_search
- часть: часть_dvs_dvs240_razemnyi_uzel_usb
  материал: ss_aisi_304
  форма: оболочки разъёмов, винты
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_dvs_dvs240_sensornyi_chip_dvs
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.23
  источники_частей:
  - часть_dvs_dvs240_plata_elektroniki_imu
- материал: polikarbonat
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_dvs_dvs240_korpus_polikarbonat
- материал: latun_c36000
  форма: точёные кольца
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_dvs_dvs240_opticheskii_uzel_cs
- материал: ss_aisi_304
  форма: оболочки разъёмов, винты
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_dvs_dvs240_razemnyi_uzel_usb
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
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://docs.inivation.com/_static/hardware_guides/dvs240.pdf; https://inivation.com/wp-content/uploads/2023/03/DVS128.pdf;
      https://docs.inivation.com/hardware/current-products/davis346.html
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_dvs_dvs240_sensornyi_chip_dvs
  технология: event-driven_arhitektura
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: кристалл с пикселями DVS и APS
  - материал: 1344-28-1
    роль: керамический корпус чипа (оценка)
  - материал: 7440-50-8
    роль: выводы, металлизация
- часть: часть_dvs_dvs240_sensornyi_chip_dvs
  технология: aktivnaya_matritsa
  доля_использования: 1.0
- часть: часть_dvs_dvs240_plata_elektroniki_imu
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: микроконтроллер, МЭМС-IMU
  - материал: 7440-50-8
    роль: проводящие слои, пайка
- часть: часть_dvs_dvs240_korpus_polikarbonat
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: polikarbonat
    роль: фрезерованный корпус (новый материал)
  - материал: ss_aisi_304
    роль: резьбовые втулки, винты
- часть: часть_dvs_dvs240_opticheskii_uzel_cs
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: latun_c36000
    роль: кольцо CS-mount
  - материал: al_6061-t6
    роль: переходник CS→C
- часть: часть_dvs_dvs240_razemnyi_uzel_usb
  технология: obzhim_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: корпус разъёма, фиксирующие винты
  - материал: 7440-50-8
    роль: контакты
---

# Изделие: iniVation DVS 240 — событийная камера DVS 240×180 (семейство iniVation: DVS128, DAVIS240/346, DVXplorer)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

iniVation DVS 240 — событийная камера DVS 240×180 (семейство iniVation: DVS128, DAVIS240/346, DVXplorer). Изделие «DVS (Dynamic Vision Sensor)» конкретизировано как iniVation DVS 240 — серийная DVS-камера 240×180 с USB 3.0 во фрезерованном поликарбонатном корпусе (снята с производства, документация доступна). Декомпозиция самостоятельная и не дублирует Prophesee EVK4: гибридный чип DVS+APS с пикселем 18,5 мкм и кадровым режимом только для калибровки, встроенный 6-осевой IMU, комплект с вариофокальным C-mount объективом и переходником CS→C, фиксируемый винтами разъём USB. Каноническая масса базы 0,5 кг сохранена; доли — от оценённой реальной массы ≈75 г.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_dvs_dvs240_sensornyi_chip_dvs` — фотоприёмник;
- `часть_dvs_dvs240_plata_elektroniki_imu` — электронная_плата;
- `часть_dvs_dvs240_korpus_polikarbonat` — корпус;
- `часть_dvs_dvs240_opticheskii_uzel_cs` — оптический_байонет;
- `часть_dvs_dvs240_razemnyi_uzel_usb` — разъёмный_узел;

## Используемые материалы

- `si` (форма: полупроводниковые кристаллы) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../материалы/fr4.md)
- `polikarbonat` (форма: фрезерованные корпусные детали) → [`polikarbonat`](../../../материалы/polikarbonat.md)
- `latun_c36000` (форма: точёные кольца) → [`latun_c36000`](../../../материалы/latun_c36000.md)
- `ss_aisi_304` (форма: оболочки разъёмов, винты) → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: dvs_dvs240_sensornyi_chip_dvs
- [`event-driven_arhitektura`](../../../технологии/event-driven_arhitektura.md) — части: dvs_dvs240_sensornyi_chip_dvs
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: dvs_dvs240_korpus_polikarbonat
- [`obzhim_kontaktov`](../../../технологии/obzhim_kontaktov.md) — части: dvs_dvs240_razemnyi_uzel_usb
- [`smd_montazh_oplavleniem`](../../../технологии/smd_montazh_oplavleniem.md) — части: dvs_dvs240_plata_elektroniki_imu
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: dvs_dvs240_opticheskii_uzel_cs

## Принцип работы

iniVation DVS 240 — событийная камера DVS 240×180 (семейство iniVation: DVS128, DAVIS240/346, DVXplorer): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (масса DVS240 производителем не опубликована — суммарная оценка ≈75 г по аналогии с семейством iniVation (DVS128 — 65 г без объектива, DAVIS346 — 100 г, DVXplorer Lite — 75 г, по спецификациям iniVation); разбивка по узлам — инженерная оценка от ≈75 г).

## Варианты реализации

- Датчики давления/температуры ДВС разных классов.
- С аналоговым и цифровым (SENT) выходом.

## Источники

- iniVation DVS 240 — аппаратный гайд (240×180, пиксель 18,5 мкм, USB 3.0, поликарбонатный корпус, комплект с C-mount объективом и адаптером) — https://docs.inivation.com/_static/hardware_guides/dvs240.pdf
- iniVation DVS 128 — даташит (65 г без объектива, разъёмы, 23 мВт) — https://inivation.com/wp-content/uploads/2023/03/DVS128.pdf
- iniVation DAVIS346 — документация (100 г, анодированный алюминий, CS-mount) — https://docs.inivation.com/hardware/current-products/davis346.html
- MDPI Electronics — DVS240: 240×180, только события, встроенный 6-осевой IMU — https://www.mdpi.com/2079-9292/15/3/602/pdf
- TechRxiv (TacTax) — iniVation DVS240: 12 млн событий/с — https://www.techrxiv.org/doi/pdf/10.36227/techrxiv.14703051.v1
- Springer — Systems, Signals and Image Processing (DVS240 B: 30/60 мА при 5 В) — https://link.springer.com/content/pdf/10.1007/978-3-030-96878-6.pdf
- iniVation Product Specifications 2025 (массы и материалы корпусов семейства) — https://inivation.com/wp-content/uploads/2025/06/Product-Specifications-1.pdf
- arXiv: Recent Event Camera Innovations Survey (DVS240 снят с производства) — https://arxiv.org/html/2408.13627v2
- INI Sensors — архитектура DVS/DAVIS (события + APS-кадры) — https://sensors.ini.ch/research/areas/event-sensors-eyes-and-ears

## Декомпозиция

```mermaid
graph TD
    izdelie_dvs["izdelie_dvs"]
    n1["часть_dvs_dvs240_sensornyi_chip_dvs"]
    izdelie_dvs --> n1
    n2["часть_dvs_dvs240_plata_elektroniki_imu"]
    izdelie_dvs --> n2
    n3["часть_dvs_dvs240_korpus_polikarbonat"]
    izdelie_dvs --> n3
    n4["часть_dvs_dvs240_opticheskii_uzel_cs"]
    izdelie_dvs --> n4
    n5["часть_dvs_dvs240_razemnyi_uzel_usb"]
    izdelie_dvs --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
