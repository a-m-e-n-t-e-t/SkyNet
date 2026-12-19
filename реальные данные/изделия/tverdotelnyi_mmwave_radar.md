---
id: izdelie_tverdotelnyi_mmwave_radar
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
использование: используется_в_реализации
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
- часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki
- часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom
- часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
- часть_tverdotelnyi_mmwave_radar_ars408_kreplenie
материалы_частей:
- часть: часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
  материал: ptfe_microwave_substrate
  форма: микрополосковые платы
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: ptfe_microwave_substrate_композиционный
    обоснование_выбора: основной вариант материала ptfe_microwave_substrate
    источник_обоснования: web_search
- часть: часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.24
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom
  материал: pbt_gf30
  форма: детали литья под давлением
  доля_массы: 0.24
  оптимальная_структура:
    вариант_id: pbt_gf30_полукристаллический
    обоснование_выбора: основной вариант материала pbt_gf30
    источник_обоснования: web_search
- часть: часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
  материал: pbt_gf30
  форма: детали литья под давлением
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: pbt_gf30_полукристаллический
    обоснование_выбора: основной вариант материала pbt_gf30
    источник_обоснования: web_search
- часть: часть_tverdotelnyi_mmwave_radar_ars408_kreplenie
  материал: al_6061-t6
  форма: штампованные монтажные детали
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: ptfe_microwave_substrate
  форма: микрополосковые платы
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.24
  источники_частей:
  - часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki
- материал: pbt_gf30
  форма: детали литья под давлением
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom
  - часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
- материал: al_6061-t6
  форма: штампованные монтажные детали
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_tverdotelnyi_mmwave_radar_ars408_kreplenie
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
    url: https://hexagondownloads.blob.core.windows.net/public/AutonomouStuff/wp-content/uploads/2020/08/ARS-408-21-whitelabel.pdf;
      http://www.compotrade.ru/upload/variants/10/3/21c7caf12cd47e0d1afe53f3340095f6.pdf;
      https://advancedstructures.in/product-studies/automotive/continental-ars-4b-radar-teardown-should-cost-analysis
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-12-08
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'http://www.citoon.com/Upload/image/202109/6141a9ca478a6.pdf'
  проверено: '2026-12-08'
технологии_частей:
- часть: часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
  технология: fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ptfe_microwave_substrate
    роль: РЧ-подложка с антеннами
  - материал: 7440-50-8
    роль: патч-антенны и СВЧ-линии
  - материал: 7440-21-3
    роль: MMIC-трансиверы 77 ГГц (SiGe/RFCMOS)
- часть: часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
- часть: часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: микроконтроллер, базовый диапазон
  - материал: 7440-50-8
    роль: проводящие слои, пайка
- часть: часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pbt_gf30
    роль: крышка-обтекатель
- часть: часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pbt_gf30
    роль: крышка
  - материал: latun_c36000
    роль: контакты CAN-разъёма
- часть: часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
  технология: obzhim_kontaktov
  доля_использования: 1.0
- часть: часть_tverdotelnyi_mmwave_radar_ars408_kreplenie
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: кронштейн-адаптер (оценка)
  - материал: ss_aisi_304
    роль: крепёж
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Continental ARS408-21 — твердотельный радар большой дальности 77 ГГц (типовой представитель класса automotive 77–79 ГГц; класс электроники — однокристальные FMCW-чипсеты типа TI AWR1843)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Continental ARS408-21 — твердотельный радар большой дальности 77 ГГц (типовой представитель класса automotive 77–79 ГГц; класс электроники — однокристальные FMCW-чипсеты типа TI AWR1843). Типовой представитель 77-ГГц автомобильных радаров — Continental ARS408-21: дальность до 250 м, 320 г, корпус PBT GF30 (BASF Ultradur), интерфейс CAN 500 кбит/с. Конструкция класса подтверждена teardown TechInsights ARS408-21XX (плоская патч-решётка) и Yole/System Plus (ARS4-A); электроника класса — однокристальные FMCW-чипсеты типа TI AWR1843 (76–81 ГГц, 3 TX/4 RX, 45-нм RFCMOS, ARM Cortex-R4F). Доли массы узлов — оценка от реальных 320 г (канонические 0,5 кг базы превышают массу датчика).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — радиочастотная_плата;
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — электронная_плата;
- `часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom` — радиопрозрачная_крышка;
- `часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom` — крышка_с_разъёмом;
- `часть_tverdotelnyi_mmwave_radar_ars408_kreplenie` — крепление;

## Используемые материалы

- `ptfe_microwave_substrate` (форма: микрополосковые платы) → [`ptfe_microwave_substrate`](../материалы/ptfe_microwave_substrate.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `pbt_gf30` (форма: детали литья под давлением) → [`pbt_gf30`](../материалы/pbt_gf30.md)
- `al_6061-t6` (форма: штампованные монтажные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`fotolitografiya`](../технологии/fotolitografiya.md) — части: tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom, tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
- [`obzhim_kontaktov`](../технологии/obzhim_kontaktov.md) — части: tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: tverdotelnyi_mmwave_radar_ars408_kreplenie
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: tverdotelnyi_mmwave_radar_ars408_plata_obrabotki, tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami

## Принцип работы

Continental ARS408-21 — твердотельный радар большой дальности 77 ГГц (типовой представитель класса automotive 77–79 ГГц; класс электроники — однокристальные FMCW-чипсеты типа TI AWR1843): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (масса датчика 320 г, корпус PBT GF 30 (datasheet ARS408-21); двухплатная конструкция с алюминиевым экраном, серийно-запитанные патч-антенны 2 TX/3 RX на PTFE — teardown ARS 4-B (Advanced Structures); разбивка 320 г по узлам — инженерная оценка).

## Варианты реализации

- Твердотельные mmWave-радары (77/79 ГГц).
- Мимик-радары ( cascaded) и одиночные чипы.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): ARS 408-21 Data Sheet (Continental/дистрибьюторы): полный перечень по пунктам даташита — корпус передняя/задняя крышка PBT GF 30 black, габариты 138×91×31 мм, ~320 г, интерфейс 1× CAN high-speed, крепление, радарные платы (77 ГГц, digital beam-forming); teardown TechInsights/Yole ARS4xx (в списке источников): RF-плата с антеннами + плата обработки: сопоставление обеих сторон — RF-плата с антеннами (PTFE-подложка), плата обработки (FR4), передняя крышка-радом (PBT-GF30), задняя крышка с разъёмом (PBT-GF30, CAN), крепление — все 5 частей BOM подтверждены; материал корпуса PBT GF30 подтверждён даташитом дословно; упущенных по источнику узлов нет; технологии источника (микрополосковые платы, SMT-монтаж, литьё корпуса) имеют записи — http://www.citoon.com/Upload/image/202109/6141a9ca478a6.pdf
- ARS 408-21 Long Range Radar Sensor 77 GHz — Data Sheet (Hexagon/Autonomoustuff) — https://hexagondownloads.blob.core.windows.net/public/AutonomouStuff/wp-content/uploads/2020/08/ARS-408-21-whitelabel.pdf
- ARS 408-21 datasheet (320 г, PBT GF 30, CAN 500 кбит/с) — http://www.compotrade.ru/upload/variants/10/3/21c7caf12cd47e0d1afe53f3340095f6.pdf
- Continental ARS 4-B Radar Sensor Teardown & Cost Analysis (Advanced Structures) — https://advancedstructures.in/product-studies/automotive/continental-ars-4b-radar-teardown-should-cost-analysis
- TechInsights — Deep Dive Teardown of the Continental ARS408-21XX — https://www.techinsights.com/products/ddt-2006-813
- Yole Développement — Continental ARS4-A 77 GHz teardown report — https://www.slideshare.net/slideshow/continental-ars4a-77ghz-radar-2017-teardown-reverse-costing-report-published-by-yole-developpement/73218795
- TI AWR1843 — Single-Chip 77–79 GHz FMCW Radar Sensor — https://www.ti.com/product/AWR1843
- AUMOVIO (Continental Engineering Solutions) — ARS 408 — https://engineering-solutions.aumovio.com/components/ars-408
- ResearchGate — Automotive Radar in a UAV (ARS-408: 60 мс, 256 кластеров) — https://www.researchgate.net/publication/343558360_Automotive_Radar_in_a_UAV_to_Assess_Earth_Surface_Processes_and_Land_Responses

## Декомпозиция

```mermaid
graph TD
    izdelie_tverdotelnyi_mmwave_radar["izdelie_tverdotelnyi_mmwave_radar"]
    n1["часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami"]
    izdelie_tverdotelnyi_mmwave_radar --> n1
    n2["часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki"]
    izdelie_tverdotelnyi_mmwave_radar --> n2
    n3["часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom"]
    izdelie_tverdotelnyi_mmwave_radar --> n3
    n4["часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom"]
    izdelie_tverdotelnyi_mmwave_radar --> n4
    n5["часть_tverdotelnyi_mmwave_radar_ars408_kreplenie"]
    izdelie_tverdotelnyi_mmwave_radar --> n5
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
<!-- AI review: 2026-12-16 — волна соизменений С0 (полный подбор — директива 2026-12-16, issue №3375): свежесть против шаблона зоны после правки алгоритма (§3.1 этап 4 / §4.8 этап 2 — конвенция заполнения поля «альтернативы» и отбора кандидатов С7; структура и поля шаблонов не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (равные даты после fix CI алгоритма, issue №3375): свежесть против шаблона зоны (правка алгоритма — конвенция ссылок «§»→«раздел N.N», содержание и конвейеры не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 2 «аудит дублей-заглушек», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.5 и 2.2 п. 3: сборщик фонда Б2, ALIASES, повторяющийся аудит; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 4 «вещества без CAS», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.2 и 1.5: очередь веществ без CAS и единый хелпер CAS фонда Б2; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375): свежесть против шаблона зоны после правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375): свежесть против шаблона зоны после правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
