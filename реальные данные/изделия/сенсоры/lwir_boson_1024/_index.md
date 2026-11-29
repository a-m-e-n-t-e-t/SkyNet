---
id: izdelie_lwir_boson_1024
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
- часть_lwir_boson_1024_boson_sx8_obektiv
- часть_lwir_boson_1024_boson_sx8_fpa
- часть_lwir_boson_1024_boson_sx8_plata_obrabotki
- часть_lwir_boson_1024_boson_sx8_zatvor_ffc
- часть_lwir_boson_1024_boson_sx8_korpus
- часть_lwir_boson_1024_boson_sx8_razemy
материалы_частей:
- часть: часть_lwir_boson_1024_boson_sx8_obektiv
  материал: germanii
  форма: ИК-оптика из германия
  доля_массы: 0.38
- часть: часть_lwir_boson_1024_boson_sx8_fpa
  материал: si
  форма: полупроводниковые кристаллы
  доля_массы: 0.12
- часть: часть_lwir_boson_1024_boson_sx8_plata_obrabotki
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.18
- часть: часть_lwir_boson_1024_boson_sx8_zatvor_ffc
  материал: al_6061-t6
  форма: тонколистовая деталь
  доля_массы: 0.04
- часть: часть_lwir_boson_1024_boson_sx8_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.25
- часть: часть_lwir_boson_1024_boson_sx8_razemy
  материал: becu
  форма: штампованные контакты
  доля_массы: 0.03
наследуемые_материалы:
- материал: germanii
  форма: ИК-оптика из германия
  суммарная_доля_массы: 0.38
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_obektiv
- материал: si
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_fpa
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_plata_obrabotki
- материал: al_6061-t6
  форма: тонколистовая деталь
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_zatvor_ffc
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_korpus
- материал: becu
  форма: штампованные контакты
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_lwir_boson_1024_boson_sx8_razemy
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
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://oem.flir.com/products/boson-sx8; https://www.oemcameras.com/pages/teledyne-flir-boson-sx8-thermal-imaging-cameras;
  https://groupgets.com/products/flir-boson-sx8
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://oem.flir.com/products/boson-sx8; https://www.oemcameras.com/pages/teledyne-flir-boson-sx8-thermal-imaging-cameras;
      https://groupgets.com/products/flir-boson-sx8
    дата: '2026-11-29'
  создано: *id001
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_lwir_boson_1024_boson_sx8_obektiv
  технология: almaznoe_tochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: germanii
    роль: основные линзы
  - материал: halkogenidnoe_ik_steklo
    роль: линзы хроматической коррекции
  - материал: al_6061-t6
    роль: оправка объектива
- часть: часть_lwir_boson_1024_boson_sx8_obektiv
  технология: pretsizionnoe_formovanie_ik_optiki
  доля_использования: 1.0
- часть: часть_lwir_boson_1024_boson_sx8_fpa
  технология: mems_mikrobolometr
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: кристалл ROIC
  - материал: vox
    роль: термочувствительный слой мембран
  - материал: alumina
    роль: вакуумированный корпус кристалла
- часть: часть_lwir_boson_1024_boson_sx8_fpa
  технология: aktivnaya_matritsa
  доля_использования: 1.0
- часть: часть_lwir_boson_1024_boson_sx8_plata_obrabotki
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка печатной платы
  - материал: si
    роль: процессор и память
  - материал: copper
    роль: проводящие слои и пайка
- часть: часть_lwir_boson_1024_boson_sx8_zatvor_ffc
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: заслонка
  - материал: copper
    роль: катушка электропривода
- часть: часть_lwir_boson_1024_boson_sx8_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус
- часть: часть_lwir_boson_1024_boson_sx8_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_lwir_boson_1024_boson_sx8_razemy
  технология: obzhim_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: becu
    роль: пружинные контакты
  - материал: neilon_6_66
    роль: изоляторы разъёмов
---

# Изделие: FLIR Boson SX8 — LWIR-модуль SXGA 1280×1024 с шагом 8 мкм, Teledyne FLIR

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

FLIR Boson SX8 — LWIR-модуль SXGA 1280×1024 с шагом 8 мкм, Teledyne FLIR. «LWIR Boson 1024» из CSV соответствует серийному SXGA-модулю семейства Boson — Boson SX8: 1280×1024, шаг 8 мкм (первый NDAA-совместимый 8-мкм SXGA-модуль), 31,6×31,6×19,9 мм, 22,5 г без объектива, менее 2,25 Вт, объективы 12/18/24 мм и версия с 5-кратным непрерывным зумом CZ 15–75 мм. FLIR публикует только массу без объектива — доли узлов оценены по суммарной оценочной массе ~40 г.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_lwir_boson_1024_boson_sx8_obektiv` — объектив;
- `часть_lwir_boson_1024_boson_sx8_fpa` — фотоприёмник;
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — электронная_плата;
- `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` — затвор_ffc;
- `часть_lwir_boson_1024_boson_sx8_korpus` — корпус;
- `часть_lwir_boson_1024_boson_sx8_razemy` — разъёмы;

## Используемые материалы

- `germanii` (форма: ИК-оптика из германия) → [`germanii`](../../../материалы/germanii.md)
- `si` (форма: полупроводниковые кристаллы) → [`si`](../../../материалы/si.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../материалы/fr4.md)
- `al_6061-t6` (форма: тонколистовая деталь) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `becu` (форма: штампованные контакты) → [`becu`](../../../материалы/becu.md)

## Принцип работы

FLIR Boson SX8 — LWIR-модуль SXGA 1280×1024 с шагом 8 мкм, Teledyne FLIR: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (масса ядра без объектива 22,5 г (конфигурация с затвором) и габариты 31,6×31,6×19,9 мм — GroupGets/oemcameras/Teledyne FLIR; масса объектива и разбивка узлов — инженерная оценка по семейству Boson (объектив ≈ 2/3 массы камеры с оптикой у Boson 640)).

## Источники

- Boson SX8 — продукт Teledyne FLIR OEM — https://oem.flir.com/products/boson-sx8
- Boson SX8 — спецификации дистрибьютора oemcameras (31,6×31,6×19,9 мм, 22,5 г, <2,25 Вт) — https://www.oemcameras.com/pages/teledyne-flir-boson-sx8-thermal-imaging-cameras
- FLIR Boson SX8 — GroupGets (22,5 г shuttered, удар 1500 g, объективы 12/18/24 мм) — https://groupgets.com/products/flir-boson-sx8
- Teledyne FLIR OEM: запуск Boson SX8 — первый NDAA-совместимый 8-мкм SXGA-модуль — https://oem.flir.com/about/news/teledyne-flir-oem-launches-boson-sx8-the-first-ndaa-compliant-8-%C2%B5m-sxga-lwir-thermal-camera-module
- Boson SX8 CZ 15–75 мм — версия с 5× непрерывным зумом — https://oem.flir.com/products/boson-sx8-cz/?model=2686-350
- Boson family — обзор семейства Teledyne FLIR OEM — https://oem.flir.com/boson-family

## Декомпозиция

```mermaid
graph TD
    izdelie_lwir_boson_1024["izdelie_lwir_boson_1024"]
    n1["часть_lwir_boson_1024_boson_sx8_obektiv"]
    izdelie_lwir_boson_1024 --> n1
    n2["часть_lwir_boson_1024_boson_sx8_fpa"]
    izdelie_lwir_boson_1024 --> n2
    n3["часть_lwir_boson_1024_boson_sx8_plata_obrabotki"]
    izdelie_lwir_boson_1024 --> n3
    n4["часть_lwir_boson_1024_boson_sx8_zatvor_ffc"]
    izdelie_lwir_boson_1024 --> n4
    n5["часть_lwir_boson_1024_boson_sx8_korpus"]
    izdelie_lwir_boson_1024 --> n5
    n6["часть_lwir_boson_1024_boson_sx8_razemy"]
    izdelie_lwir_boson_1024 --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

