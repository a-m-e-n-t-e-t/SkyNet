---
id: izdelie_mems-imu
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
- часть_mems-imu_mems_imu_giroskop_kristall
- часть_mems-imu_mems_imu_akselerometr_kristall
- часть_mems-imu_mems_imu_asic
- часть_mems-imu_mems_imu_podlozhka_lga
- часть_mems-imu_mems_imu_korpus
материалы_частей:
- часть: часть_mems-imu_mems_imu_giroskop_kristall
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mems-imu_mems_imu_akselerometr_kristall
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mems-imu_mems_imu_asic
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mems-imu_mems_imu_podlozhka_lga
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_mems-imu_mems_imu_korpus
  материал: kovar
  форма: штампованная крышка
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: kovar_поликристаллический
    обоснование_выбора: основной вариант материала kovar
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: кремниевые кристаллы
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_mems-imu_mems_imu_giroskop_kristall
  - часть_mems-imu_mems_imu_akselerometr_kristall
  - часть_mems-imu_mems_imu_asic
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_mems-imu_mems_imu_podlozhka_lga
- материал: kovar
  форма: штампованная крышка
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_mems-imu_mems_imu_korpus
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
    url: https://www.analog.com/media/en/technical-documentation/data-sheets/adis16470.pdf;
      https://www.digikey.com/en/product-highlight/a/analog-devices/adis1647x-mini-mems-imu-2000-sec;
      https://www.eetimes.com/teardown-compares-combo-sensors/
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_mems-imu_mems_imu_giroskop_kristall
  технология: mems_tehnologia
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: резонансные структуры
  - материал: 14808-60-7
    роль: стеклянная крышка вакуумной полости
- часть: часть_mems-imu_mems_imu_akselerometr_kristall
  технология: mems_tehnologia
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: пробная масса и подвесы
- часть: часть_mems-imu_mems_imu_asic
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: кристалл БИС
  - материал: epoxy_molding
    роль: корпусирование
- часть: часть_mems-imu_mems_imu_podlozhka_lga
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: ламинат подложки
  - материал: 7440-50-8
    роль: посадочные площадки и выводы
  - материал: lead_free_solder
    роль: монтаж кристаллов
- часть: часть_mems-imu_mems_imu_korpus
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: kovar
    роль: металлическая крышка
  - материал: epoxy_molding
    роль: корпусирование
---

# Изделие: MEMS-инерциальный блок класса Analog Devices ADIS16470 (6-осевой IMU)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

MEMS-инерциальный блок класса Analog Devices ADIS16470 (6-осевой IMU). Архитектура подтверждена: ADIS16470 — трёхосный MEMS-гироскоп + трёхосный акселерометр в одном корпусе (даташит ADI); STMicro использует один MEMS-кристалл на 6 осей (EE Times teardown). Четыре заглушки заменены реальными узлами: кристаллы гироскопа и акселерометра, ASIC, подложка-носитель LGA, герметичный корпус.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_mems-imu_mems_imu_giroskop_kristall` — инерциальный_кристалл;
- `часть_mems-imu_mems_imu_akselerometr_kristall` — инерциальный_кристалл;
- `часть_mems-imu_mems_imu_asic` — ASIC;
- `часть_mems-imu_mems_imu_podlozhka_lga` — плата_носитель;
- `часть_mems-imu_mems_imu_korpus` — корпус;

## Используемые материалы

- `si` (форма: кремниевые кристаллы) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../материалы/fr4.md)
- `kovar` (форма: штампованная крышка) → [`kovar`](../../../материалы/kovar.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: mems-imu_mems_imu_asic, mems-imu_mems_imu_podlozhka_lga
- [`germetichnaya_pajka`](../../../технологии/germetichnaya_pajka.md) — части: mems-imu_mems_imu_korpus
- [`mems_tehnologia`](../../../технологии/mems_tehnologia.md) — части: mems-imu_mems_imu_akselerometr_kristall, mems-imu_mems_imu_giroskop_kristall

## Принцип работы

MEMS-инерциальный блок класса Analog Devices ADIS16470 (6-осевой IMU): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от реальной массы модуля ADIS16470 ~30 г (44-pin BGA 11×15×11 мм); поузловые массы производители не публикуют — конструктивная аналогия LGA/BGA-модулей).

## Варианты реализации

- MEMS-IMU разных классов точности (потребительские/тактические).
- 6/9 осей — конфигурации.

## Источники

- Analog Devices — ADIS16470 datasheet (трёхосный гироскоп + акселерометр, миниатюрный MEMS IMU) — https://www.analog.com/media/en/technical-documentation/data-sheets/adis16470.pdf
- DigiKey — ADIS1647x Mini MEMS IMU ±2000°/sec (44-pin BGA 11×15×11 мм) — https://www.digikey.com/en/product-highlight/a/analog-devices/adis1647x-mini-mems-imu-2000-sec
- EE Times — Teardown: комбинированные сенсоры STMicro (один MEMS-кристалл на 6 функций) — https://www.eetimes.com/teardown-compares-combo-sensors/

## Декомпозиция

```mermaid
graph TD
    izdelie_mems-imu["izdelie_mems-imu"]
    n1["часть_mems-imu_mems_imu_giroskop_kristall"]
    izdelie_mems-imu --> n1
    n2["часть_mems-imu_mems_imu_akselerometr_kristall"]
    izdelie_mems-imu --> n2
    n3["часть_mems-imu_mems_imu_asic"]
    izdelie_mems-imu --> n3
    n4["часть_mems-imu_mems_imu_podlozhka_lga"]
    izdelie_mems-imu --> n4
    n5["часть_mems-imu_mems_imu_korpus"]
    izdelie_mems-imu --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
