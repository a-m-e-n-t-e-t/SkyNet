---
id: izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom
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
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas
- часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
- часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz
- часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
материалы_частей:
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas
  материал: 22398-80-7
  форма: пластина
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: inp_монокристаллический
    обоснование_выбора: основной вариант материала inp
    источник_обоснования: web_search
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
  материал: 7440-21-3
  форма: кристалл (die)
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz
  материал: 25068-38-6
  форма: микролинзовый рельеф
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: epoxy-dgeba-отверждённый
    обоснование_выбора: 'аморфная DGEBA-сетка: заливка/пропитка/склейка при комнатной
      температуре, электроизоляция'
    источник_обоснования: web_search
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
  материал: 1344-28-1
  форма: корпус LCC/LGA
  доля_массы: 0.93
  оптимальная_структура:
    вариант_id: alumina-96-спечённая
    обоснование_выбора: 'жёсткая электроизоляционная пластина: поликристаллическая
      спечённая керамика отводит тепло при сохранении изоляции'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 22398-80-7
  форма: пластина
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas
- материал: 7440-21-3
  форма: кристалл (die)
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
- материал: 25068-38-6
  форма: микролинзовый рельеф
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz
- материал: 1344-28-1
  форма: корпус LCC/LGA
  суммарная_доля_массы: 0.93
  источники_частей:
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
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
    url: https://www.sony-semicon.com/en/products/is/industry/swir/imx990-991.html;
      https://www.sony.com/en/SonyInfo/News/Press/202005/20-036E; https://www.techinsights.com/blog/image-sensor/groundbreaking-senswir-image-sensors-sony-imx990-imx991
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-12-08
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.sony-semicon.com/en/technology/industry/senswir.html'
  проверено: '2026-12-08'
технологии_частей:
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas
  технология: cvd
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ingaas
    роль: эпитаксиальные фотодиодные слои In0,53Ga0,47As
  - материал: 22398-80-7
    роль: подложка InP, прозрачная в SWIR-диапазоне
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
  технология: cu-cu_gibridnoe_soedinenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП-структуры схемы считывания
  - материал: 7440-50-8
    роль: медные площадки Cu-Cu соединения
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
  технология: cmp
  доля_использования: 1.0
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz
  технология: reflou_mikrolinz
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 25068-38-6
    роль: сферические микролинзы из отверждаемой смолы
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
  технология: bare-die_integration
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1344-28-1
    роль: керамический корпус с выводами
  - материал: 14808-60-7
    роль: окно-крышка, прозрачное до ~2,5 мкм
- часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
  технология: soglasovanie_ktr
  доля_использования: 1.0
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Sony IMX990/IMX991 SenSWIR — мультиспектральная КМОП-матрица видимого и ИК (SWIR) диапазона 0,4–1,7 мкм (гибрид InGaAs/InP + кремниевый ROIC, соединение Cu-Cu)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Sony IMX990/IMX991 SenSWIR — мультиспектральная КМОП-матрица видимого и ИК (SWIR) диапазона 0,4–1,7 мкм (гибрид InGaAs/InP + кремниевый ROIC, соединение Cu-Cu). Точное серийное соответствие названию — КМОП-матрица с ИК-диапазоном Sony IMX990 SenSWIR: 1,31 Мп, пиксель 5 мкм, спектр 0,4–1,7 мкм (видимый + коротковолновый ИК, т. е. мультиспектральная). Конструктивно это гибридный сенсор: фотодиоды InGaAs на подложке InP соединены медь-медь (Cu-Cu DBI) с кремниевой схемой считывания (IEDM 2019), что подтверждено teardown TechInsights. Упомянутый в описании FLIR Boson — тепловой модуль LWIR на неохлаждаемом VOx-микроболометре (12 мкм, 640×512, модуль от 7,5 г), а не КМОП-матрица; его данные учтены как контекст класса ИК-модулей. Промышленная поставка матрицы — в герметичном керамическом корпусе, который даёт основную массу упакованного изделия. Предложены новые id: материалы ingaas, inp; технологии cu-cu_gibridnoe_soedinenie, reflou_mikrolinz.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas` — фотоприёмник;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — микросхема_считывания;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz` — микрооптика;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom` — корпус_чипа;

## Используемые материалы

- `inp` (форма: пластина) → [`inp`](../материалы/22398-80-7.md)
- `si` (форма: кристалл (die)) → [`si`](../материалы/7440-21-3.md)
- `25068-38-6` (форма: микролинзовый рельеф) → [`25068-38-6`](../материалы/25068-38-6.md)
- `alumina` (форма: корпус LCC/LGA) → [`alumina`](../материалы/1344-28-1.md)

## Используемые технологии

- [`bare-die_integration`](../технологии/bare-die_integration.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom
- [`cmp`](../технологии/cmp.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
- [`cu-cu_gibridnoe_soedinenie`](../технологии/cu-cu_gibridnoe_soedinenie.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi
- [`cvd`](../технологии/cvd.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas
- [`reflou_mikrolinz`](../технологии/reflou_mikrolinz.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz
- [`soglasovanie_ktr`](../технологии/soglasovanie_ktr.md) — части: multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom

## Принцип работы

Sony IMX990/IMX991 SenSWIR — мультиспектральная КМОП-матрица видимого и ИК (SWIR) диапазона 0,4–1,7 мкм (гибрид InGaAs/InP + кремниевый ROIC, соединение Cu-Cu): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (геометрия кристалла из teardown TechInsights (фотоприёмная область ~7,4×6,0 мм) плюс инженерная оценка по типовым толщинам кристалла и керамического корпуса; взвешиваний узлов в открытых источниках нет).

## Варианты реализации

- Мульти/гиперспектральные матрицы с SWIR/NIR-диапазонами.
- Разные числа полос (4–25+).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): Sony Semiconductor SenSWIR (технологическая страница + флаер IMX990/991 + teardown TechInsights): полный перечень по пунктам — фотодиоды на слое InGaAs (фотоприёмник, 0,4–1,7 мкм), кремниевая схема считывания (Si ROIC), соединение Cu-Cu (гибридная структура), пиксель 5 мкм, 1,34 Мп; teardown TechInsights: структура кристалла, on-chip микролинзы, корпус с окном: сопоставление обеих сторон — фотоприёмный слой InGaAs, ROIC кремниевый, массив микролинз, корпус с окном — все 4 части BOM подтверждены; упущенных по источнику узлов нет; материалы (InP-подложка InGaAs, Si, микролинзовый рельеф, керамика корпуса) — классы подтверждены teardown, доли — оценки; технологии источника (гибридная сборка Cu-Cu, литография) имеют записи — https://www.sony-semicon.com/en/technology/industry/senswir.html
- Sony Semiconductor — SWIR Image Sensor IMX990/IMX991 (спецификации) — https://www.sony-semicon.com/en/products/is/industry/swir/imx990-991.html
- Sony press-release: SWIR Image Sensors... Across Both the Visible and Invisible Light Spectrums, 5 µm pixel (2020) — https://www.sony.com/en/SonyInfo/News/Press/202005/20-036E
- TechInsights — Groundbreaking SenSWIR Image Sensors by Sony: IMX990/IMX991 (teardown) — https://www.techinsights.com/blog/image-sensor/groundbreaking-senswir-image-sensors-sony-imx990-imx991
- Image Sensors World — Sony SenSWIR Reverse Engineered — http://image-sensors-world.blogspot.com/2021/05/sony-senswir-reverse-engineering.html
- Teledyne FLIR — Boson: неохлаждаемый LWIR-модуль, 12 мкм VOx-микроболометр (контекст) — https://oem.flir.com/products/boson
- FLIR Boson 640×512 — вес модуля от 7,5 г (контекст) — https://flircameras.com/products/flir-boson-640x480-18mm-htm

## Декомпозиция

```mermaid
graph TD
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom["izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom"]
    n1["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n1
    n2["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n2
    n3["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n3
    n4["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n4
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
