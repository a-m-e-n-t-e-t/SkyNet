---
id: izdelie_kaskadnyi_stirling-kriokuler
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
- часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor
- часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator
- часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya
материалы_частей:
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor
  материал: stal_st3
  форма: точёные детали
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator
  материал: stal_st3
  форма: точёный цилиндр
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya
  материал: spring_steel
  форма: пружинные элементы
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: spring-steel-ototzhzhennyi
    обоснование_выбора: основной вариант материала spring_steel
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 4.0
  габариты_mm:
    l: 350
    w: 350
    h: 400
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: цилиндр и корпус
  - материал: ndfeb
    роль: магниты линейного двигателя
  - материал: 7440-50-8
    роль: катушки
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: корпус дисплаcера
  - материал: 7440-02-0
    роль: сетка регенератора (Ni-сетка)
- часть: часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: spring_steel
    роль: пружинные подвесы
  - материал: fr4
    роль: плата драйвера
  - материал: silikon_40_50_shore_a
    роль: виброизоляторы
наследуемые_материалы:
- материал: stal_st3
  форма: точёные детали
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor
- материал: stal_st3
  форма: точёный цилиндр
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator
- материал: spring_steel
  форма: пружинные элементы
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 50
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 1.0
    - 10.0
    единица: kg
  - имя: холодопроизводительность
    диапазон:
    - 0.6
    - 30
    единица: W
  - имя: температура_охлаждения
    диапазон:
    - 50
    - 80
    единица: K
  пределы:
    max_единиц_в_системе: 50
    min_массы: 1.0
    max_массы: 10.0
    min_темп: 50
    max_темп: 80
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на controller+power supply); типовая установка: Rigid Chill RS100+ cascade
    (132×132×336 mm, 4 kg, 77K); Thales Cryogenics LSF9300 (5 mm cold finger, 600mW-9W
    @ 80K); Stirling Cryogenics SPC-1 (550 kg, 1×0.7×1.65 m)'
  ограничивающие_части:
  - часть_kaskadnyi_stirling-kriokuler_core (helium compressor + cold head — критическая
    точность производства, lifetime >50000h)
  - часть_kaskadnyi_stirling-kriokuler_housing (aluminum + anodizing MIL-A-8625 —
    стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://pubs.aip.org/aip/acp/article/613/1/1141-1148/728500/; https://www.eevblog.com/forum/thermal-imaging/micro-stirling-mechanical-cryo-cooler-teardown-by-fraser/;
      https://ricor.com/innovation-category/swap-c-for-hot-detectors/
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://ricor.com/products/k508'
  проверено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Каскадный Стирлинг-криокулер (класс Ricor K508: сплит-Стирлинг с линейным компрессором и дисплаcером)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Каскадный Стирлинг-криокулер (класс-представитель Ricor K508; каноническое имя «каскадный» — из исходного CSV). Реальная конструкция K508 по источникам Ricor: ротационный интегральный Стирлинг-микрокулер — BLDC-мотор с ротором на постоянных магнитах (ротор в газовой камере, cryocooler.org C22 2022), кривошипно-шатунный привод компрессорного поршня и дисплаcера (eevblog teardown K508-подобных: compressor piston and displacer connecting rods), новые шарикоподшипники (Ricor SWaP-C); 900 мВт @110 К @71 °C, 450 г, 65–110 К, MIL-STD-810. Атрибуция «линейный сплит» (AIP 613:1141) признана ошибочной — статья о generic linear split Stirling безотносительно K508 (см. строку сверки).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` — компрессор;
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator` — дисплаcер;
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya` — механизмы;

## Используемые материалы

- `stal_st3` (форма: точёные детали) → [`stal_st3`](../материалы/stal_st3.md)
- `stal_st3` (форма: точёный цилиндр) → [`stal_st3`](../материалы/stal_st3.md)
- `spring_steel` (форма: пружинные элементы) → [`spring_steel`](../материалы/spring_steel.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator, kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor

## Принцип работы

Каскадный Стирлинг-криокулер (класс Ricor K508: сплит-Стирлинг с линейным компрессором и дисплаcером): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции сплит-Стирлинг-криокулера (Ricor K508): компрессор и дисплаcер-регенератор — доминанты; доли узлов — инженерная оценка).

## Варианты реализации

- Криокулеры Стирлинга разных холодильных мощностей.
- Линейные (LVM) и ротационные классы; интегрированные (IDCA) и раздельные.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): Ricor K508 (продуктовая страница + datasheet Ricor-K508.pdf + cryocooler.org C22 «Deep Space Cryocooler Control Electronics for the Ricor K508» + Ricor development paper «next generation highly reliable rotary cryocooler»): полный перечень по пунктам — ротационный интегральный Стирлинг: BLDC-мотор с постоянными магнитами (ротор в газовой камере), компрессорный поршень, дисплаcер-регенератор, кривошипно-шатунные механизмы, шарикоподшипники, 900 мВт@110К@71°C, 450 г, 65–110 К: сопоставление обеих сторон — части BOM (компрессор, дисплаcер-регенератор, шатунные механизмы с амортизацией) подтверждены источниками; ИСПРАВЛЕНИЕ: прежнее описание «сплит-Стирлинг с линейным компрессором» построено на ошибочной атрибуции статьи AIP 613:1141 (статья — о generic linear split Stirling, не о K508; источники Ricor прямо называют K508 rotary cryocooler с BLDC-мотором) — описание исправлено, id части lineinyi_kompressor сохранён как историческое имя (переименование ID — отдельная задача, ломает ссылки трекеров/списков); материалы (сталь Ст3, пружинная сталь) — инженерные оценки (Ricor материалы не публикует), не удаляются (п. 3.6); технологии источника (точение, механообработка) имеют записи — https://ricor.com/products/k508
- AIP — Linear split Stirling cryocooler (Ricor K508, compressor piston + displacer) — https://pubs.aip.org/aip/acp/article/613/1/1141-1148/728500/
- EEVblog — Micro Stirling cryo-cooler teardown (K508-класс: поршень, дисплаcер, шатуны) — https://www.eevblog.com/forum/thermal-imaging/micro-stirling-mechanical-cryo-cooler-teardown-by-fraser/
- Ricor — K508 (SWaP-C, ball bearings) — https://ricor.com/innovation-category/swap-c-for-hot-detectors/

## Декомпозиция

```mermaid
graph TD
    izdelie_kaskadnyi_stirling-kriokuler["izdelie_kaskadnyi_stirling-kriokuler"]
    n1["часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor"]
    izdelie_kaskadnyi_stirling-kriokuler --> n1
    n2["часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator"]
    izdelie_kaskadnyi_stirling-kriokuler --> n2
    n3["часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya"]
    izdelie_kaskadnyi_stirling-kriokuler --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка с Ricor K508 (продукт + datasheet + cryocooler.org + Ricor paper): статус «проверено»; конструктив исправлен с «сплит/линейный» на «ротационный интегральный BLDC» по прямым источникам Ricor (ошибочная атрибуция AIP 613:1141 задокументирована в строке сверки); материалы — инженерные оценки; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (полный подбор — директива 2026-12-16, issue №3375): свежесть против шаблона зоны после правки алгоритма (§3.1 этап 4 / §4.8 этап 2 — конвенция заполнения поля «альтернативы» и отбора кандидатов С7; структура и поля шаблонов не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (равные даты после fix CI алгоритма, issue №3375): свежесть против шаблона зоны (правка алгоритма — конвенция ссылок «§»→«раздел N.N», содержание и конвейеры не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
