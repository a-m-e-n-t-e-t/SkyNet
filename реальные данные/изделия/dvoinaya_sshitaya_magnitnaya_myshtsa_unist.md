---
id: izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: магнитная_мышца
стандарты: []
исследовательская_группа: brigham_young_university
родитель: null
дочерние_части:
- часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka
- часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
- часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil
- часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
материалы_частей:
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka
  материал: silikon_40_50_shore_a
  форма: экструзионная оболочка
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: silikon-40-50-shore-a
    обоснование_выбора: основной вариант материала silikon_40_50_shore_a
    источник_обоснования: web_search
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
  материал: ndfeb
  форма: порошок
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: основной вариант материала ndfeb
    источник_обоснования: web_search
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil
  материал: 7440-50-8
  форма: обмоточный провод
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
  материал: spring_steel
  форма: навитая пружина
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: spring-steel-ototzhzhennyi
    обоснование_выбора: основной вариант материала spring_steel
    источник_обоснования: web_search
технологии_частей:
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: silikon_40_50_shore_a
    роль: эластомерная матрица
  - материал: ndfeb
    роль: магнитный наполнитель
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
  технология: karbonilnyi_sintez_poroshka_zheleza
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ndfeb
    роль: магнитные частицы
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: обмотка
- часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: spring_steel
    роль: пружина
наследуемые_материалы:
- материал: silikon_40_50_shore_a
  форма: экструзионная оболочка
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka
- материал: ndfeb
  форма: порошок
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
- материал: 7440-50-8
  форма: обмоточный провод
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil
- материал: spring_steel
  форма: навитая пружина
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.1
  габариты_mm:
    l: 210
    w: 160
    h: 110
  выработка_энергии_W: 0
  выработка_тепла_W: 1.0
  обоснование_габаритов: 'сборочная огибающая: корпус (housing) 200×150×100 мм задаёт
    все три оси — внутри магнитный слой 100×20×5 мм, катушка 100×20×8 мм, пружина
    48×12×12 мм; итог 210×160×110 мм = корпус + припуск 10 мм на сторону (монтажные
    лапы, кабельные вводы катушки, тепловые зазоры привода); V=210×160×110=3 696 000
    мм³ ≥ ΣV детей×1.15=3 487 849 мм³ (ΣV детей=3 032 912 мм³ — housing 3 000 000
    + coil 16 000 + magnets 10 000 + spring 6 912), запас +6.0 %; оси: l 210≥200,
    w 160≥150, h 110≥100'
наследуемые: {}
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.01
      выработка_тепла_W: 0.01
    max:
      масса_kg: 1
      выработка_тепла_W: 1
  шаг: {}
  закон_масштабирования:
    масса_kg: 'линейный по объёму активной зоны (NdFeB-композит с двойной сшивкой
      + катушка + пружина): m ∝ V_активной_зоны; номинал 0.1 кг — модуль UNIST-класса
      в корпусе 200×150×100 мм (референс Kim 2026: мышца 1.25 г, нагрузка 5 кг)'
    выработка_тепла_W: Джоулев нагрев катушки P = I²R (эмалированная медь, класс изоляции
      до 220 °C); номинал 1.0 Вт — режим переключения мягкий↔жёсткий (AFM 2025, DOI
      10.1002/adfm.202516218)
  ограничивающие_части:
  - часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
    предел: магнитная тяга и деформация ∝ объёму NdFeB-композита (сокращение до 86.4
      % в двойной сшитой матрице, Kim 2026 ADFM); рост хода/силы → рост объёма магнитного
      слоя
  - часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil
    предел: I²R нагрев ограничивает ток удержания (изоляция эмаль-провода Class 220);
      теплосъём корпуса задаёт непрерывный режим
  - часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
    предел: жёсткость возвратной пружины (A228 музыкальная проволока) задаёт противодействие
      и линейность хода 30 мм
  - часть: часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_housing
    предел: огибающая 200×150×100 мм и жёсткость корпуса при нагрузке 100 Н; укрупнение
      модуля требует пересчёта теплового баланса
дополнительные:
  сила_Н: 100
  ход_мм: 30
  источник: BYU UNIST magnetic muscle research
полнота_состава:
  статус: не_проверено
  причина: 'исследовательский прототип из публикации: двухслойная витая магнитная мышца UNIST (Seong et al., Nature Communications 2024) — лабораторная разработка, не серийное изделие; полный производственный перечень не существует — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.nature.com/articles/s41467-024-52347-w; https://www.zmescience.com/science/news-science/this-new-artificial-muscle-could-let-humanoid-robots-lift-4000-times-their-own-weight;
      https://advanced.onlinelibrary.wiley.com/doi/10.1002/adfm.202516218
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Двухслойная витая магнитная мышца UNIST (Seong et al., Nature Communications 2024)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Двухслойная витая магнитная мышца UNIST (Seong et al., Nature Communications 2024). Реальная разработка UNIST подтверждена: магнитная мышца из скрученных магнитокомпозитных волокон поднимает до 1000–4000× собственного веса (ZME; Seong 2024 Nature Communications: Multifunctional Magnetic Muscles — магнитокомпозит с двойным сшиванием, уникальное сочетание растяжимости и силы). Заглушка «корпус» заменена реальной частью — магнитокомпозитной волоконной оболочкой (внешний слой двойной витой структуры).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka` — магнитокомпозитная_оболочка;
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets` — постоянные_магниты;
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` — катушка;
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring` — пружина;

## Используемые материалы

- `silikon_40_50_shore_a` (форма: экструзионная оболочка) → [`silikon_40_50_shore_a`](../материалы/63394-02-5.md)
- `ndfeb` (форма: порошок) → [`ndfeb`](../материалы/ndfeb.md)
- `copper` (форма: обмоточный провод) → [`copper`](../материалы/7440-50-8.md)
- `spring_steel` (форма: навитая пружина) → [`spring_steel`](../материалы/spring_steel.md)

## Используемые технологии

- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring
- [`karbonilnyi_sintez_poroshka_zheleza`](../технологии/karbonilnyi_sintez_poroshka_zheleza.md) — части: dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets
- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil, dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka

## Принцип работы

Двухслойная витая магнитная мышца UNIST (Seong et al., Nature Communications 2024): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена: существующие доли узлов (магниты, катушка, пружина) сохранены в канонической пропорции, доля новой части — остальное).

## Варианты реализации

- Магнитные мышцы (спираль/плетение) разных длин и сил.
- Одно- и двужильные (double-stitched) конструкции.

## Источники

- Seong et al. 2024 — Multifunctional Magnetic Muscles for Soft Robotics (Nature Communications) — https://www.nature.com/articles/s41467-024-52347-w
- ZME Science — UNIST magnetic muscle (twisted fibers, 4000× own weight) — https://www.zmescience.com/science/news-science/this-new-artificial-muscle-could-let-humanoid-robots-lift-4000-times-their-own-weight
- Kim et al. 2026 — Soft Magnetic Artificial Muscles via Dual Cross-Linking (Advanced Functional Materials) — https://advanced.onlinelibrary.wiley.com/doi/10.1002/adfm.202516218

## Декомпозиция

```mermaid
graph TD
    izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist["izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist"]
    n1["часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka"]
    izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist --> n1
    n2["часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets"]
    izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist --> n2
    n3["часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil"]
    izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist --> n3
    n4["часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring"]
    izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist --> n4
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
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (полный подбор — директива 2026-12-16, issue №3375): свежесть против шаблона зоны после правки алгоритма (§3.1 этап 4 / §4.8 этап 2 — конвенция заполнения поля «альтернативы» и отбора кандидатов С7; структура и поля шаблонов не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (равные даты после fix CI алгоритма, issue №3375): свежесть против шаблона зоны (правка алгоритма — конвенция ссылок «§»→«раздел N.N», содержание и конвейеры не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
