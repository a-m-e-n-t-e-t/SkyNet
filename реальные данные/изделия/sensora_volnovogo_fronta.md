---
id: izdelie_sensora_volnovogo_fronta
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
- часть_sensora_volnovogo_fronta_wfs40_matrica_cmos
- часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
- часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb
- часть_sensora_volnovogo_fronta_wfs40_korpus
- часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount
материалы_частей:
- часть: часть_sensora_volnovogo_fronta_wfs40_matrica_cmos
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.17
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
  материал: 14808-60-7
  форма: микрооптические пластины
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
- часть: часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_sensora_volnovogo_fronta_wfs40_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount
  материал: al_6061-t6
  форма: точёные резьбовые кольца
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.17
  источники_частей:
  - часть_sensora_volnovogo_fronta_wfs40_matrica_cmos
- материал: 14808-60-7
  форма: микрооптические пластины
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_sensora_volnovogo_fronta_wfs40_korpus
- материал: al_6061-t6
  форма: точёные резьбовые кольца
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount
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
    url: https://www.thorlabs.com/item/WFS40-14AR; https://www.thorlabs.com/shack-hartmann-wavefront-sensors;
      https://www.meetoptics.com/detection-devices/wavefront-sensors/visible-wavefront-sensor/s/thorlabs/p/WFS40-14AR
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-12-08
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.thorlabs.com/shack-hartmann-wavefront-sensors'
  проверено: '2026-12-08'
технологии_частей:
- часть: часть_sensora_volnovogo_fronta_wfs40_matrica_cmos
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП-кристалл матрицы
  - материал: fr4
    роль: сенсорная плата
  - материал: 7440-50-8
    роль: металлизация, пайка
- часть: часть_sensora_volnovogo_fronta_wfs40_matrica_cmos
  технология: ion_implantation_si
  доля_использования: 1.0
- часть: часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
  технология: fotolitografiya_mikrooptiki
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: подложка с рельефом микролинз (плавленый кварц)
  - материал: al_6061-t6
    роль: оправка решётки
- часть: часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
  технология: nanesennoe_pvd-metodom
  доля_использования: 1.0
- часть: часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: контроллер USB, микросхемы
  - материал: 7440-50-8
    роль: проводящие слои, пайка
- часть: часть_sensora_volnovogo_fronta_wfs40_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: фрезерованный корпус (сплав — оценка)
  - материал: ss_aisi_304
    роль: резьбовые втулки, крепёж
- часть: часть_sensora_volnovogo_fronta_wfs40_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: точёное кольцо адаптера
- часть: часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount
  технология: anodirovanie
  доля_использования: 1.0
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Thorlabs WFS40-14AR — сенсор волнового фронта Шака–Гартмана большой апертуры (КМОП-камера 4,2 Мп + микролинзовая решётка 300 мкм)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Thorlabs WFS40-14AR — сенсор волнового фронта Шака–Гартмана большой апертуры (КМОП-камера 4,2 Мп + микролинзовая решётка 300 мкм). Изделие конкретизировано как Thorlabs WFS40-14AR — типовой коммерческий Шак–Гартман-сенсор: КМОП-камера 2048×2048 (область 11,26×11,26 мм) и сменная микролинзовая решётка MLA300M-14AR (шаг 300 мкм, ЭФР ≈14,6 мм, просветление 400–900 нм). Каноническая масса базы 0,5 кг сохранена, доли посчитаны от реальной массы 0,87 кг. Точность прибора λ/40 СКЗ при 633 нм, частота 10–98 к/с; доли узлов — оценка (разборок не найдено).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — фотоприёмник;
- `часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka` — микролинзовая_решётка;
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — электронная_плата;
- `часть_sensora_volnovogo_fronta_wfs40_korpus` — корпус;
- `часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount` — оптический_адаптер;

## Используемые материалы

- `si` (форма: полупроводниковые кристаллы) → [`si`](../материалы/7440-21-3.md)
- `quartz` (форма: микрооптические пластины) → [`quartz`](../материалы/14808-60-7.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: точёные резьбовые кольца) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: sensora_volnovogo_fronta_wfs40_matrica_cmos
- [`anodirovanie`](../технологии/anodirovanie.md) — части: sensora_volnovogo_fronta_wfs40_adapter_c_mount, sensora_volnovogo_fronta_wfs40_korpus
- [`fotolitografiya_mikrooptiki`](../технологии/fotolitografiya_mikrooptiki.md) — части: sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: sensora_volnovogo_fronta_wfs40_korpus
- [`ion_implantation_si`](../технологии/ion_implantation_si.md) — части: sensora_volnovogo_fronta_wfs40_matrica_cmos
- [`nanesennoe_pvd-metodom`](../технологии/nanesennoe_pvd-metodom.md) — части: sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb
- [`tokarnaya_obrabotka_chpu`](../технологии/tokarnaya_obrabotka_chpu.md) — части: sensora_volnovogo_fronta_wfs40_adapter_c_mount

## Принцип работы

Thorlabs WFS40-14AR — сенсор волнового фронта Шака–Гартмана большой апертуры (КМОП-камера 4,2 Мп + микролинзовая решётка 300 мкм): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (полная масса изделия 0,87 кг (страница Thorlabs WFS40-14AR); разбивка по узлам Thorlabs не публикует — инженерная оценка от 0,87 кг с опорой на состав изделия из документации (КМОП-камера + сменная MLA + корпус + адаптер SM1A9)).

## Варианты реализации

- Датчики волнового фронта Шэка-Гартмана разных чисел субапертур.
- Для видимого/ИК — спектральные классы.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): Thorlabs Shack-Hartmann WFS (продуктовая серия + руководство WFS20/30/40): полный перечень по пунктам конструкции — КМОП-камера (сенсорная головка 4,2 Мп 2048×2048, 11,26×11,26 мм) + смонтированная микролинзовая решётка MLA (шаг 150/300 мкм, AR-покрытие, подложка плавленый кварц), интерфейс USB 3 (кабель Type-A→Mini-B), корпус, оптический адаптер C-mount/SM1A9: сопоставление обеих сторон — матрица КМОП, микролинзовая решётка, плата интерфейса USB, корпус, адаптер C-mount — все 5 частей BOM подтверждены; упущенных по источнику узлов нет; материалы (Si, кварц MLA, FR4) — классы подтверждены источниками производителя, доли — инженерные оценки; технологии источника (микрооптика, SMT-монтаж, обработка корпуса) имеют записи — https://www.thorlabs.com/shack-hartmann-wavefront-sensors
- Thorlabs WFS40-14AR — страница изделия (апертура 11,26 мм, шаг 300 мкм, AR-покрытие, масса 0,87 кг) — https://www.thorlabs.com/item/WFS40-14AR
- Thorlabs Shack-Hartmann Wavefront Sensors — обзор серии (КМОП-сенсор + MLA, ЭФР 4,1/5,2/14,6 мм, линзлет 295×295 мкм) — https://www.thorlabs.com/shack-hartmann-wavefront-sensors
- MEETOPTICS — Thorlabs WFS40-14AR (точность λ/40, 10–98 fps, кабель USB 3 Type-A→Mini-B 3 м, адаптер SM1A9) — https://www.meetoptics.com/detection-devices/wavefront-sensors/visible-wavefront-sensor/s/thorlabs/p/WFS40-14AR
- Руководство Thorlabs WFS20/30/40 (WFS40: 4,2 Мп, 2048×2048, 11,26×11,26 мм) — https://device.report/m/246f9f6bce7831fc2846345022fe2e26e10bce3bd314991d9f409ced8b85cd3f
- Thorlabs Fused Silica Microlens Arrays (подложка — плавленый кварц) — https://www.thorlabs.com/fused-silica-microlens-arrays
- MEETOPTICS — Thorlabs WFS40-5C (73×73 активных линзлетов у 150-мкм версии) — https://www.meetoptics.com/detection-devices/wavefront-sensors/visible-wavefront-sensor/s/thorlabs/p/WFS40-5C
- ArtisanTG — ThorLabs WFS Manual (сменные решётки MLA150M-7AR / MLA300M-14AR) — https://www.artisantg.com/info/ThorLabs_WFS10_5C_Manual_2020619123357.pdf
- J. Primot — Theoretical description of Shack–Hartmann wave-front sensor (2003) — https://www.rayscience.com/Wavefront/sh%20oc%20222%20primot%202003.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_sensora_volnovogo_fronta["izdelie_sensora_volnovogo_fronta"]
    n1["часть_sensora_volnovogo_fronta_wfs40_matrica_cmos"]
    izdelie_sensora_volnovogo_fronta --> n1
    n2["часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka"]
    izdelie_sensora_volnovogo_fronta --> n2
    n3["часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb"]
    izdelie_sensora_volnovogo_fronta --> n3
    n4["часть_sensora_volnovogo_fronta_wfs40_korpus"]
    izdelie_sensora_volnovogo_fronta --> n4
    n5["часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount"]
    izdelie_sensora_volnovogo_fronta --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня МАТЕРИАЛОВ И ТЕХНОЛОГИЙ с внешним источником от полного перечня источника (правила_полноты_состава.md, редакция 2026-12-06, веб-поиск 2026-12-08): статус «проверено», охват «материалы_и_технологии», источник и дата; все части BOM подтверждены; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
