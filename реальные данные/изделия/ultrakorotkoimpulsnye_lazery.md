---
id: izdelie_ultrakorotkoimpulsnye_lazery
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
использование: не_используется_в_реализации
стандарты:
- MIL-STD-810
- IEC 60068
альтернативы: [cw-lazer, ipg_yls-eco, quantum_cascade_laser]   # (опц. поле, запись 2 2026-12-22) изделия-аналоги: стемы карточек; полный подбор — сравнение альтернатив и подбор наилучшего изделия (алгоритм 4.4 С6 / 4.5 С4)
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
- часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
- часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
- часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya
- часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
- часть_ultrakorotkoimpulsnye_lazery_uspl_korpus
материалы_частей:
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
  материал: 1303-00-0
  форма: полупроводниковые чипы
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: gaas_монокристаллический
    обоснование_выбора: основной вариант материала gaas
    источник_обоснования: web_search
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
  материал: yb_kgw_kristall
  форма: оптические кристаллы
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: yb_kgw_kristall_монокристаллический
    обоснование_выбора: основной вариант материала yb_kgw_kristall
    источник_обоснования: web_search
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
  материал: 14808-60-7
  форма: оптические детали
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya
  материал: 1304-82-1
  форма: термоэлектрические столбики
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
  материал: fr4
  форма: платы
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_korpus
  материал: al_6061-t6
  форма: фрезерованные корпуса
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 800
    w: 400
    h: 200
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1303-00-0
    роль: чип InGaAs/GaAs
  - материал: 7440-50-8
    роль: теплоотвод
  - материал: 24304-00-5
    роль: субмонтаж
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
  технология: galvanika
  доля_использования: 1.0
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
  технология: metod_chohralskogo
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: yb_kgw_kristall
    роль: активная среда
  - материал: 7440-50-8
    роль: термостатированный держатель
  - материал: invar_36
    роль: юстируемые посадки с малым ТКЛР
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
  технология: frezervanie_chpu
  доля_использования: 1.0
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
  технология: ionno-luchevoe_raspylenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: суперполированные подложки зеркал
  - материал: 1303-00-0
    роль: структура SESAM (InGaAs/GaAs)
  - материал: 7631-86-9
    роль: диэлектрические покрытия
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
  технология: cmp
  доля_использования: 1.0
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1304-82-1
    роль: ветви Пельтье
  - материал: 1344-28-1
    роль: керамические платы TEC
  - материал: 7440-50-8
    роль: токовые перемычки
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы
  - материал: 7440-50-8
    роль: дорожки и шины
  - материал: 7440-21-3
    роль: контроллеры
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
  технология: parylene_c
  доля_использования: 1.0
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус-радиатор головки
  - материал: silikon_40_50_shore_a
    роль: уплотнения
- часть: часть_ultrakorotkoimpulsnye_lazery_uspl_korpus
  технология: anodirovanie
  доля_использования: 1.0
наследуемые_материалы:
- материал: 1303-00-0
  форма: полупроводниковые чипы
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
- материал: yb_kgw_kristall
  форма: оптические кристаллы
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
- материал: 14808-60-7
  форма: оптические детали
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
- материал: 1304-82-1
  форма: термоэлектрические столбики
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya
- материал: fr4
  форма: платы
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
- материал: al_6061-t6
  форма: фрезерованные корпуса
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_ultrakorotkoimpulsnye_lazery_uspl_korpus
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
    - 50.0
    - 300.0
    единица: kg
  - имя: длина_единицы
    диапазон:
    - 680.0
    - 1247.0
    единица: mm
  пределы:
    max_единиц_в_системе: 50
    min_массы: 50.0
    max_массы: 300.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.05 (5%
    overhead на system integration: chiller, power supply, control unit); типовая
    установка: Trumpf TruMicro 5000 (680×289×1060 mm, 200 kg) или Coherent Astrella
    (1247×792×262 mm, 280 kg)'
  ограничивающие_части:
  - часть_ultrakorotkoimpulsnye_lazery_core (Ti:Sa crystal + pump diodes — критическая
    зависимость от Coherent/Trumpf)
  - часть_ultrakorotkoimpulsnye_lazery_housing (aluminum extrusion + anodizing — стандартное
    производство)
полнота_состава:
  статус: не_проверено
  причина: 'класс компактных фемтосекундных осцилляторов Yb:KGW с электроникой управления: Laser At Work Hummingbird-1030 / Light Conversion FLINT — класс-референсы; карточка — обезличенный «USPL» из CSV, не конкретная модель — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.laseratwork.com/products/hummingbird-1030; https://www.laser2000.com/fr/en/lasers/84658-compact-femtosecond-laser-oscillator.html;
      https://lightcon.com/products/flint-high-repetition-rate-lasers
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Компактный фемтосекундный осциллятор Yb:KGW (класс Laser At Work Hummingbird-1030 / Light Conversion FLINT) с электроникой управления

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Компактный фемтосекундный осциллятор Yb:KGW (класс Laser At Work Hummingbird-1030 / Light Conversion FLINT) с электроникой управления. USPL канонической массы 0,5 кг интерпретирован как компактный фемтосекундный осциллятор Yb:KGW-класса: реальный продукт Hummingbird-1030 (1032 нм, >1 Вт, 50 МГц, 200 фс, головка <300 г) плюс плата управления дают ~0,5 кг. Декомпозиция — по типовой схеме диодно-накачиваемого SESAM-модулированного резонатора с термостабилизацией; поэлементных масс нет ни у одного производителя — доли оценка.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` — лазерный_диод;
- `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` — активный_кристалл;
- `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` — резонаторная_оптика;
- `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` — термостабилизация;
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — плата_управления;
- `часть_ultrakorotkoimpulsnye_lazery_uspl_korpus` — корпус;

## Используемые материалы

- `gaas` (форма: полупроводниковые чипы) → [`gaas`](../материалы/1303-00-0.md)
- `yb_kgw_kristall` (форма: оптические кристаллы) → [`yb_kgw_kristall`](../материалы/yb_kgw_kristall.md)
- `quartz` (форма: оптические детали) → [`quartz`](../материалы/14808-60-7.md)
- `bi2te3` (форма: термоэлектрические столбики) → [`bi2te3`](../материалы/1304-82-1.md)
- `fr4` (форма: платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпуса) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`anodirovanie`](../технологии/anodirovanie.md) — части: ultrakorotkoimpulsnye_lazery_uspl_korpus
- [`cmp`](../технологии/cmp.md) — части: ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: ultrakorotkoimpulsnye_lazery_uspl_korpus, ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
- [`galvanika`](../технологии/galvanika.md) — части: ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
- [`ionno-luchevoe_raspylenie`](../технологии/ionno-luchevoe_raspylenie.md) — части: ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam
- [`metod_chohralskogo`](../технологии/metod_chohralskogo.md) — части: ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod
- [`parylene_c`](../технологии/parylene_c.md) — части: ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya
- [`payka_silovyh_kontaktov`](../технологии/payka_silovyh_kontaktov.md) — части: ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya

## Принцип работы

Компактный фемтосекундный осциллятор Yb:KGW (класс Laser At Work Hummingbird-1030 / Light Conversion FLINT) с электроникой управления: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (масса головки <300 г и габариты 70×49×28 мм референсного Hummingbird-1030; состав резонатора Yb:KGW + SESAM — публикации по SESAM-модулированным Yb:KGW-лазерам; доли узлов — инженерная оценка для комплекта головка + электроника ~0,5 кг).

## Варианты реализации

- УКП-лазеры разных длительностей (нс/пс/фс).
- Длины волн (1064/532/1550 нм) — классы.

## Аналоги и заменители

Изделия-аналоги — сильные/слабые стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

- `cw-lazer` — CW DPSS 532 нм (карточка: Coherent Sapphire-класс): непрерывная мощность без импульсной электроники; фемто даёт холодную абляцию — нет времени на электрон-решёточное связывание, нет зон термического влияния, но снятие за импульс мало. Выбор: CW-задачи — DPSS; холодная микробработка — фемто.
- `ipg_yls-eco` — волоконный кВт-лазер (карточка: IPG): тепловая резка больших сечений; фемто — тонкие канавки/щели/деликатные структуры. Выбор: производительность резки — YLS-ECO; качество микрокромок — фемто.
- `quantum_cascade_laser` — ККЛ (карточка: средний ИК 3–20 мкм): спектроскопия газов; фемто — обработка. Выбор: сенсорика — QCL; обработка — фемто.

## Источники

- Laser At Work — Hummingbird-1030 (70×49×28 мм, <300 г, 50 МГц) — https://www.laseratwork.com/products/hummingbird-1030
- Laser2000 — Compact Femtosecond Laser Oscillator (>1 Вт, 1032 нм, 200 фс) — https://www.laser2000.com/fr/en/lasers/84658-compact-femtosecond-laser-oscillator.html
- Light Conversion — FLINT (Yb:KGW фс-осцилляторы, 10/40/80 МГц) — https://lightcon.com/products/flint-high-repetition-rate-lasers
- High-power SESAM Mode-locked Yb:KGW Laser (Current Optoelectronics, 2022) — https://www.coppjournal.org/journal/view.html?uid=1485

- Lopez (Laserod) — сравнение пико/фемто-абляции (cold processing против термического; малое снятие за импульс): https://laserod.com/wp-content/uploads/2022/08/Comparison-of-picosecond-and-femtosecond-laser-ablation-for-surface-engraving-of-metals-and_vkHx.pdf (проверено 2026-12-23)
- ResearchGate — фемто-абляция: длительность импульса не оставляет времени электрон-решёточному связыванию в металлах: https://www.researchgate.net/post/What-is-the-difference-between-laser-induced-breakdown-ablation-and-femtosecond-laser-ablation-of-a-material (проверено 2026-12-23)

## Декомпозиция

```mermaid
graph TD
    izdelie_ultrakorotkoimpulsnye_lazery["izdelie_ultrakorotkoimpulsnye_lazery"]
    n1["часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n1
    n2["часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n2
    n3["часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n3
    n4["часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n4
    n5["часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n5
    n6["часть_ultrakorotkoimpulsnye_lazery_uspl_korpus"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n6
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
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 2 «аудит дублей-заглушек», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.5 и 2.2 п. 3: сборщик фонда Б2, ALIASES, повторяющийся аудит; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 4 «вещества без CAS», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.2 и 1.5: очередь веществ без CAS и единый хелпер CAS фонда Б2; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375): свежесть против шаблона зоны после правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375): свежесть против шаблона зоны после правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
