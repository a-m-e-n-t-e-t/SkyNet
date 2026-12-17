---
id: izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: электромагнитная_муфта
стандарты:
- DIN VDE 0580
исследовательская_группа: kendrion_mayr
родитель: null
дочерние_части:
- часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor
- часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
- часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
- часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod
- часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
материалы_частей:
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor
  материал: 7439-89-6
  форма: мелкодисперсный порошок
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: karbonilnoe_zhelezo-поликрис
    обоснование_выбора: основной вариант материала karbonilnoe_zhelezo
    источник_обоснования: web_search
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
  материал: stal_st3
  форма: точёные барабаны
  доля_массы: 0.375
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
  материал: 7440-50-8
  форма: обмоточный провод
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod
  материал: stal_st3
  форма: точёный корпус
  доля_массы: 0.2083
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
  материал: stal_st3
  доля_массы: 0.1667
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://placidindustries.com/products/clutches/magnetic-particle-clutches'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor
  технология: karbonilnyi_sintez_poroshka_zheleza
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7439-89-6
    роль: магнитомягкий порошок класс
  - материал: ss_aisi_304
    роль: порошок нерж. стали (Placid)
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: магнитомягкие детали
  - материал: 100cr6
    роль: подшипники роторов
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: обмотка
  - материал: epoksid_epon_828_teta
    роль: пропитка
- часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: корпус-магнитопровод
  - материал: fkm-silikon
    роль: уплотнения валов и вводов
наследуемые_материалы:
- материал: 7439-89-6
  форма: мелкодисперсный порошок
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor
- материал: stal_st3
  форма: точёные барабаны
  суммарная_доля_массы: 0.375
  источники_частей:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
- материал: 7440-50-8
  форма: обмоточный провод
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
- материал: stal_st3
  форма: точёный корпус
  суммарная_доля_массы: 0.2083
  источники_частей:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod
- материал: stal_st3
  форма: null
  суммарная_доля_массы: 0.1667
  источники_частей:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 150
    w: 220
    h: 220
  выработка_энергии_W: 0
  выработка_тепла_W: 10
наследуемые: {}
дополнительные:
  M_ном_Нм: 50
  источник: Kendrion / Mayr electromagnetic clutches
  обоснование_габаритов: 'реальный габаритный бокс муфты 50 Нм класса FL50K (magnetic
    particle clutch): наружный диаметр D0 = 220 мм, полная длина L0 = 150 мм, вал
    Ø30 со шпонкой B8, фланец Ø110 M6; ориентация: l = осевая длина 150, w/h = диаметр
    220; F15g: (A) V(parent) = 150×220×220 = 7 260 000 мм³ ≥ ΣV(детей)×1.15 = 4 010
    850×1.15 = 4 612 478 мм³ (запас ×1.93); (B) оси: 150 ≥ 122 (дети l ≤ 120), 220
    ≥ 122, 220 ≥ 162 (housing h = 160); референс kids: housing 120×120×160 — внутренний
    монтажный объём корпуса в Ø220 габарите'
  источник_url: https://www.scribd.com/doc/317064781/Clutch-Fl50k-Powder-Magnetic-Particle
  источник_url_2: https://www.kendrion.com/en/products/clutches-and-brakes
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://placidindustries.com/engineering-resources/how-magnetic-particle-clutches-work;
      https://en.wikipedia.org/wiki/Magnetic_particle_clutch; https://placidindustries.com/products/clutches/magnetic-particle-clutches
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Электромагнитная порошковая муфта/тормоз (magnetic particle clutch, класс Placid Industries)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Электромагнитная порошковая муфта/тормоз (magnetic particle clutch, класс Placid Industries). Реальная конструкция подтверждена: зазор между ротором и статором заполнен мелким сухим порошком нержавеющей стали — порошок сыпучий, пока нет поля от неподвижной катушки (Placid Industries — How MPC Work); момент регулируется током без фрикционных дисков (Wikipedia). Заглушки заменены реальными узлами: рабочим зазором с порошком и корпусом-магнитопроводом.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor` — рабочий_зазор;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor` — ротор;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — электромагнит;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod` — корпус;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator` — статор;

## Используемые материалы

- `karbonilnoe_zhelezo` (форма: мелкодисперсный порошок) → [`karbonilnoe_zhelezo`](../материалы/7439-89-6.md)
- `stal_st3` (форма: точёные барабаны) → [`stal_st3`](../материалы/stal_st3.md)
- `copper` (форма: обмоточный провод) → [`copper`](../материалы/7440-50-8.md)
- `stal_st3` (форма: точёный корпус) → [`stal_st3`](../материалы/stal_st3.md)
- `stal_st3` → [`stal_st3`](../материалы/stal_st3.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod, elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
- [`karbonilnyi_sintez_poroshka_zheleza`](../технологии/karbonilnyi_sintez_poroshka_zheleza.md) — части: elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor
- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: elektromagnitnye_poroshkovye_mufty_i_tormoza_coil

## Принцип работы

Электромагнитная порошковая муфта/тормоз (magnetic particle clutch, класс Placid Industries): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 3 заглушек: существующие доли узлов (ротор с порошком, катушка) сохранены и сбалансированы реальной конструкцией Placid/Wikipedia).

## Варианты реализации

- Порошковые муфты/тормоза разных моментов и размеров.
- С водяным охлаждением (серии FZ) и воздушные (классы).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Placid Industries + Maxcess + Magtrol (конструкция магнитно-порошковых муфт/тормозов): полный перечень по пунктам — тонкий магнитный порошок, заполненный в зазор между ротором и корпусом (момент пропорционален току катушки; без возбуждения валы свободны, с возбуждением частицы выстраиваются в цепочки вдоль силовых линий, связывая ротор с корпусом), ротор (рабочий орган), катушка возбуждения (электрический ток создаёт поле), корпус-магнитопровод, статорные элементы: сопоставление обеих сторон — порошковый зазор, ротор, катушка, корпус-магнитопровод, статор — все 5 частей BOM подтверждены; упущенных узлов нет; материалы (порошок, сталь магнитопровода, Cu обмотки) — класс по источникам; технологии источника (обмотка катушек, механообработка ротора/корпуса, сборка с порошковым заполнением) имеют записи — https://www.maxcessintl.com/products/tension-controls/brakes-and-clutches
- Placid Industries — How Magnetic Particle Clutches Work (dry stainless steel powder, stationary coil) — https://placidindustries.com/engineering-resources/how-magnetic-particle-clutches-work
- Wikipedia — Magnetic particle clutch — https://en.wikipedia.org/wiki/Magnetic_particle_clutch
- Placid Industries — Magnetic Particle Clutches (variable torque) — https://placidindustries.com/products/clutches/magnetic-particle-clutches

## Декомпозиция

```mermaid
graph TD
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza["izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza"]
    n1["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n1
    n2["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n2
    n3["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n3
    n4["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n4
    n5["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): пересверка по текущей редакции правил (2026-12-06): охват расширен с «материалы» до «материалы_и_технологии», сверка от полного перечня источника (анти-циркулярность, п. 1/4.6); прежние результаты сверки материалов не потеряны; check_cards.py: 0 ошибок -->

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
