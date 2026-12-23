---
id: izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: HTS_подшипник
использование: используется_в_реализации
стандарты:
- ISO 15241
альтернативы: [aktivnye_magnitnye_podshipniki, gidrostaticheskie_gazovye_podshipniki_na_gelii]   # (опц. поле, запись 2 2026-12-22) изделия-аналоги: стемы карточек; полный подбор — сравнение альтернатив и подбор наилучшего изделия (алгоритм 4.4 С6 / 4.5 С4)
исследовательская_группа: boeing_nasa
родитель: null
дочерние_части:
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat
- часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft
материалы_частей:
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco
  материал: 107539-20-8
  форма: массивные баки
  доля_массы: 0.2545
  оптимальная_структура:
    вариант_id: ybco-sp1
    обоснование_выбора: основной вариант материала ybco
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor
  материал: ndfeb
  форма: кольца
  доля_массы: 0.2227
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: основной вариант материала ndfeb
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska
  материал: 100cr6
  форма: подшипниковые кольца
  доля_массы: 0.1591
  оптимальная_структура:
    вариант_id: 100cr6-ototzhzhennyi
    обоснование_выбора: основной вариант материала 100cr6
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element
  материал: 107539-20-8
  доля_массы: 0.0909
  оптимальная_структура:
    вариант_id: ybco-sp1
    обоснование_выбора: основной вариант материала ybco
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet
  материал: ndfeb
  доля_массы: 0.0909
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: основной вариант материала ndfeb
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat
  материал: ss_aisi_304
  доля_массы: 0.0909
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft
  материал: ss_aisi_304
  доля_массы: 0.091
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
технологии_частей:
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco
  технология: hip-cvd
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 107539-20-8
    роль: сверхпроводящие баки
  - материал: ss_aisi_304
    роль: вакуумный корпус криостата
  - материал: 7440-59-7
    роль: теплоноситель/вакуумная изоляция
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ndfeb
    роль: магниты ротора
  - материал: al_6061-t6
    роль: ступица/маховик
- часть: часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 100cr6
    роль: подшипники подвески
  - материал: al_6061-t6
    роль: корпуса подвески
наследуемые_материалы:
- материал: 107539-20-8
  форма: массивные баки
  суммарная_доля_массы: 0.2545
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco
- материал: ndfeb
  форма: кольца
  суммарная_доля_массы: 0.2227
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor
- материал: 100cr6
  форма: подшипниковые кольца
  суммарная_доля_массы: 0.1591
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska
- материал: 107539-20-8
  форма: null
  суммарная_доля_массы: 0.0909
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element
- материал: ndfeb
  форма: null
  суммарная_доля_массы: 0.0909
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet
- материал: ss_aisi_304
  форма: null
  суммарная_доля_массы: 0.1819
  источники_частей:
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat
  - часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft
scaling_type: количественный
соединители: []
основные:
  масса_kg: 10
  габариты_mm:
    l: 220
    w: 220
    h: 200
  выработка_энергии_W: 0
  выработка_тепла_W: 1.5
наследуемые: {}
дополнительные:
  T_рабочая_C: -196
  N_критическая_об_мин: 10000
  примечание_тепло_баланс: 'суммарная криогенная нагрузка: статический теплоприток
    криостата ~1 Вт (излучение на полированных стенках + кондукция опор/трубопроводов,
    77 К) + потери YBCO-статора 0.3 Вт (гистерезис/вихревые от неоднородности поля
    ротора при номинальных об/мин) + собственные ~0.2 Вт (эдди в углепластиковом бандаже,
    ветровые в вакууме); Σ детей = 1.3 Вт ≤ номинал 1.5 Вт; при 0 об/мин — только
    теплоприток ~1.05 Вт; при 10000 об/мин — до ~3 Вт (Murakami Physica C 378 (2002)
    883: 8.03 Вт при 6000 об/мин для класса 838 Н — масштаб на 10 кг класс)'
  обоснование_габаритов: 'сборочная огибающая: корпус (housing) 180×180×120 мм — внутри
    криостат 170×170×90 мм и магнитная пара ротор Ø150/статор 30×30×15; в плане 220×220
    мм = корпус 180×180 + монтажный фланец с болтами и криогенными магистралями заливки
    LN2 (по 20 мм на сторону корпуса); по высоте 200 мм = корпус 120 + верхний выступ
    вала Ø42 мм (вал 42×42×150 мм частично выходит из корпуса для соединения с приводом)
    + сервисный зазор датчиков положения; V=220×220×200=9 680 000 мм³ ≥ ΣV детей×1.15=8
    946 540 мм³ (ΣV детей=7 779 600 мм³ — криостат 2 601 000 + housing 3 888 000 +
    hts_element 13 500 + magnet 1 012 500 + shaft 264 600), запас +8.2 %; оси: l 220≥180,
    w 220≥180, h 200≥150'
  источник: Boeing HTS bearing research
полнота_состава:
  статус: не_проверено
  причина: 'класс ВТСП магнитных подшипников (YBCO bulk + криостат): Werfel et al. 2012 — исследовательский референс, не серийное изделие — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.supraleiter-hersteller.de/fileadmin/user_upload/5-F-Werfel-et-al-2011-Supercond-Sci-Technol-25-014007.pdf;
      https://www.mdpi.com/2076-3417/15/23/12563; https://www.magneticbearings.org/app/uploads/publications/ismb16/ismb16_112.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Высокотемпературный сверхпроводящий магнитный подшипник (ВТСП-МП, YBCO bulk + криостат)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Высокотемпературный сверхпроводящий магнитный подшипник (ВТСП-МП, YBCO bulk + криостат). Реальная конструкция подтверждена: компактный YBCO-подшипник с встроенным Стирлинг-криокулером для мобильных применений (Werfel et al. 2012, Superconductor Science and Technology — 600+ цитирований); YBCO-балка в криостате + магнитный ротор (Espenhahn 2025: rotor/stator YBCO bearing в криостате, вибрационные испытания — magneticbearings.org). Заглушка заменена криостатным узлом с YBCO-баками.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco` — криостат;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor` — ротор;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska` — подвеска;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element` — YBCO_элемент;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet` — магнит_ротор;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat` — криостат;
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft` — вал;

## Используемые материалы

- `ybco` (форма: массивные баки) → [`ybco`](../материалы/107539-20-8.md)
- `ndfeb` (форма: кольца) → [`ndfeb`](../материалы/ndfeb.md)
- `100cr6` (форма: подшипниковые кольца) → [`100cr6`](../материалы/100cr6.md)
- `ybco` → [`ybco`](../материалы/107539-20-8.md)
- `ndfeb` → [`ndfeb`](../материалы/ndfeb.md)
- `ss_aisi_304` → [`ss_aisi_304`](../материалы/ss_aisi_304.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska, vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor
- [`hip-cvd`](../технологии/hip-cvd.md) — части: vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco

## Принцип работы

Высокотемпературный сверхпроводящий магнитный подшипник (ВТСП-МП, YBCO bulk + криостат): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена: криостат с YBCO — реальный узел (Werfel 2012: compact YBCO bearing with in-situ Stirling cryocooler); существующие доли узлов сохранены и сбалансированы).

## Варианты реализации

- ВТСП-подшипники YBCO-класса разных диаметров.
- С магнитными (NdFeC/SmCo) опорами и криостатами.

## Аналоги и заменители

Изделия-аналоги — сильные/слабые стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

- `aktivnye_magnitnye_podshipniki` — активные электромагнитные подшипники (карточка-заглушка: класс active magnetic bearings, АМБ): управляемая жёсткость и балансировка ротора в реальном времени датчиками и контуром тока; требуют электропитание, датчики и контроллер (отказ питания = авария ротора), наводки; ВТСП-подшипник пассивен — левитация без датчиков и контроля (силы пиннинга YBCO), ниже механические потери и трение (Unibo EDS; Coombs; PMS Lecture). Выбор: активное управление ротором — АМБ; пассивная левитация с минимальными потерями (маховики, криомашины) — ВТСП.
- `gidrostaticheskie_gazovye_podshipniki_na_gelii` — газостатические гелиевые подшипники (карточка): бесконтактность без сверхпроводников и криостата подшипника, но требуется внешнее давление газа; ВТСП — криостат с YBCO, зато нулевой расход газа и пассивность. Выбор: узлы с уже имеющимся криообеспечением — ВТСП; бесконтактный подшипник в криомеханизме без сверхпроводящих материалов — гелиевый газостатический.

## Источники

- Werfel et al. 2012 — Compact YBCO bearing with in-situ Stirling cryocooler (SuST) — https://www.supraleiter-hersteller.de/fileadmin/user_upload/5-F-Werfel-et-al-2011-Supercond-Sci-Technol-25-014007.pdf
- Espenhahn et al. 2025 — Levitation of an Aged Superconducting Magnetic Bearing (MDPI) — https://www.mdpi.com/2076-3417/15/23/12563
- ISMBrands — Vibration analysis of SMB under different temperatures (YBCO + cryocooler) — https://www.magneticbearings.org/app/uploads/publications/ismb16/ismb16_112.pdf

- Università di Bologna EDS — Levitation (конвенциональный магнитный подшипник улучшается сверхпроводящей технологией; сниппет): http://www.die.ing.unibo.it/Labs/SC/attivi/Levitation.htm (проверено 2026-12-23)
- Semantic Scholar — Coombs: Superconducting magnetic bearings (пассивные ВТСП-подшипники — низкое трение маховика, сила левитации между постоянным магнитом и объёмным YBCO; сниппет): https://www.semanticscholar.org/paper/Superconducting-magnetic-bearings-Coombs/6ad9dd0face9ab06ffc5f7e3949d8fb042067094 (проверено 2026-12-23)
- Scribd — PMS Lecture 3 (сверхпроводниковая левитация пассивна и проста против активной электромагнитной; сниппет): https://www.scribd.com/document/459143044/PMS-Lecture-3 (проверено 2026-12-23)
- Scribd — Superconductor Applications in Bearings (ВТСП-подшипники: выше КПД и меньше механических потерь/трения; сниппет): https://www.scribd.com/document/897091649/2-3-Superconductor-Bearings-Flywheels-And (проверено 2026-12-23)

## Декомпозиция

```mermaid
graph TD
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik["izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik"]
    n1["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n1
    n2["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n2
    n3["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n3
    n4["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n4
    n5["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n5
    n6["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n6
    n7["часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft"]
    izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik --> n7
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
