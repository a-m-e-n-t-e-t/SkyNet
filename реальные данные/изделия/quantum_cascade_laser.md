---
id: izdelie_quantum_cascade_laser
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
- часть_quantum_cascade_laser_qcl_lazernyy_chip
- часть_quantum_cascade_laser_qcl_hhl_korpus
- часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul
- часть_quantum_cascade_laser_qcl_kollimacionnaya_optika
- часть_quantum_cascade_laser_qcl_plata_drayvera
- часть_quantum_cascade_laser_qcl_radiatornyy_korpus
материалы_частей:
- часть: часть_quantum_cascade_laser_qcl_lazernyy_chip
  материал: 22398-80-7
  форма: полупроводниковые пластины
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: inp_монокристаллический
    обоснование_выбора: основной вариант материала inp
    источник_обоснования: web_search
- часть: часть_quantum_cascade_laser_qcl_hhl_korpus
  материал: w-ni-fe
  форма: плитные основания
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: w-ni-fe-не-определён
    обоснование_выбора: основной вариант материала tungsten_alloy
    источник_обоснования: web_search
- часть: часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul
  материал: 1304-82-1
  форма: термоэлектрические столбики
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_quantum_cascade_laser_qcl_kollimacionnaya_optika
  материал: 1315-09-9
  форма: оптические детали
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: znse_optika_поликристаллический
    обоснование_выбора: основной вариант материала znse_optika
    источник_обоснования: web_search
- часть: часть_quantum_cascade_laser_qcl_plata_drayvera
  материал: fr4
  форма: платы
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_quantum_cascade_laser_qcl_radiatornyy_korpus
  материал: al_6061-t6
  форма: фрезерованные/литьевые корпуса
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 22398-80-7
  форма: полупроводниковые пластины
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_quantum_cascade_laser_qcl_lazernyy_chip
- материал: w-ni-fe
  форма: плитные основания
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_quantum_cascade_laser_qcl_hhl_korpus
- материал: 1304-82-1
  форма: термоэлектрические столбики
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul
- материал: 1315-09-9
  форма: оптические детали
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_quantum_cascade_laser_qcl_kollimacionnaya_optika
- материал: fr4
  форма: платы
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_quantum_cascade_laser_qcl_plata_drayvera
- материал: al_6061-t6
  форма: фрезерованные/литьевые корпуса
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_quantum_cascade_laser_qcl_radiatornyy_korpus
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
полнота_состава:
  статус: не_проверено
  причина: 'класс DFB-лазеров квантового каскада в герметичном HHL-корпусе с драйвером: Alpes Lasers/Thorlabs/mirSense — класс-референсы; карточка — типовой OEM-модуль из карточек базы, не конкретная модель — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.alpeslasers.ch/encapsulation-in-hhl-housing; https://www.thorlabs.com/quantum-and-interband-cascade-lasers-distributed-feedback-hhl-package;
      https://mirsense.com/wp-content/uploads/2021/04/Unimir_QCL_10to17microns_DS.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_quantum_cascade_laser_qcl_lazernyy_chip
  технология: mbe_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 22398-80-7
    роль: подложка InP и эпитаксиальная сверхрешётка
  - материал: 24304-00-5
    роль: субмонтаж чипа
  - материал: 7440-50-8
    роль: теплоотводная подложка
- часть: часть_quantum_cascade_laser_qcl_lazernyy_chip
  технология: litografiya_dfb_reshetki
  доля_использования: 1.0
- часть: часть_quantum_cascade_laser_qcl_hhl_korpus
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: w-ni-fe
    роль: основание из CuW (согласование ТКЛР с InP)
  - материал: kovar
    роль: крышка и выводы
  - материал: 1344-28-1
    роль: изоляторы выводов
- часть: часть_quantum_cascade_laser_qcl_hhl_korpus
  технология: galvanika
  доля_использования: 1.0
- часть: часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1304-82-1
    роль: ветви Пельтье
  - материал: 1344-28-1
    роль: керамические платы модуля
  - материал: 7440-50-8
    роль: токовая коммутация
- часть: часть_quantum_cascade_laser_qcl_kollimacionnaya_optika
  технология: almaznoe_tochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1315-09-9
    роль: асферическая ИК-линза
  - материал: 7631-86-9
    роль: просветляющие слои
- часть: часть_quantum_cascade_laser_qcl_kollimacionnaya_optika
  технология: ionno-luchevoe_raspylenie
  доля_использования: 1.0
- часть: часть_quantum_cascade_laser_qcl_plata_drayvera
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы драйвера и ТК
  - материал: 7440-50-8
    роль: дорожки и шины
  - материал: 7440-21-3
    роль: контроллеры и операционные усилители
- часть: часть_quantum_cascade_laser_qcl_radiatornyy_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус-радиатор
  - материал: 7782-42-5
    роль: термопрокладки
- часть: часть_quantum_cascade_laser_qcl_radiatornyy_korpus
  технология: anodirovanie
  доля_использования: 1.0
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: DFB-лазер квантового каскада в герметичном корпусе HHL (класс Alpes Lasers / Thorlabs / mirSense) в составе OEM-модуля с драйвером

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

DFB-лазер квантового каскада в герметичном корпусе HHL (класс Alpes Lasers / Thorlabs / mirSense) в составе OEM-модуля с драйвером. QCL — полупроводниковый лазер среднего ИК-диапазона (3–20 мкм) на межподзонных переходах сверхрешётки InGaAs/InAlAs на подложке InP; серийно поставляется в герметичном 9-выводном корпусе HHL с Peltier-элементом, датчиком NTC 10K4CG и коллимирующей ИК-оптикой. Изделие 0,5 кг — типовой OEM-модуль (HHL-лазер + плата драйвера в радиаторном корпусе); поэлементные массы производители не публикуют, доли — оценка.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_quantum_cascade_laser_qcl_lazernyy_chip` — лазерный_чип;
- `часть_quantum_cascade_laser_qcl_hhl_korpus` — корпус_hhl;
- `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` — термоэлектрический_модуль;
- `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` — коллимационная_оптика;
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — плата_драйвера;
- `часть_quantum_cascade_laser_qcl_radiatornyy_korpus` — радиатор_корпус;

## Используемые материалы

- `inp` (форма: полупроводниковые пластины) → [`inp`](../материалы/22398-80-7.md)
- `w-ni-fe` (форма: плитные основания) → [`w-ni-fe`](../материалы/w-ni-fe.md)
- `bi2te3` (форма: термоэлектрические столбики) → [`bi2te3`](../материалы/1304-82-1.md)
- `znse_optika` (форма: оптические детали) → [`znse_optika`](../материалы/1315-09-9.md)
- `fr4` (форма: платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные/литьевые корпуса) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`almaznoe_tochenie`](../технологии/almaznoe_tochenie.md) — части: quantum_cascade_laser_qcl_kollimacionnaya_optika
- [`anodirovanie`](../технологии/anodirovanie.md) — части: quantum_cascade_laser_qcl_radiatornyy_korpus
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: quantum_cascade_laser_qcl_radiatornyy_korpus
- [`galvanika`](../технологии/galvanika.md) — части: quantum_cascade_laser_qcl_hhl_korpus
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: quantum_cascade_laser_qcl_hhl_korpus
- [`ionno-luchevoe_raspylenie`](../технологии/ionno-luchevoe_raspylenie.md) — части: quantum_cascade_laser_qcl_kollimacionnaya_optika
- [`litografiya_dfb_reshetki`](../технологии/litografiya_dfb_reshetki.md) — части: quantum_cascade_laser_qcl_lazernyy_chip
- [`mbe_epitaksiya`](../технологии/mbe_epitaksiya.md) — части: quantum_cascade_laser_qcl_lazernyy_chip
- [`payka_silovyh_kontaktov`](../технологии/payka_silovyh_kontaktov.md) — части: quantum_cascade_laser_qcl_termoelektricheskiy_modul
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: quantum_cascade_laser_qcl_plata_drayvera

## Принцип работы

DFB-лазер квантового каскада в герметичном корпусе HHL (класс Alpes Lasers / Thorlabs / mirSense) в составе OEM-модуля с драйвером: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (габариты HHL 44,5×31,7×19 мм и состав корпуса (Peltier, NTC 10K4CG, коллимирующая оптика) — Alpes Lasers; доли узлов OEM-модуля 0,5 кг (HHL + драйвер + радиаторный корпус) — инженерная оценка).

## Варианты реализации

- QCL разных центральных длин волн (средний ИК).
- DFB (одночастотные) и FP-многомодовые.

## Источники

- Alpes Lasers — Packaging in HHL housing (44,5×31,7×19 мм, Peltier, NTC 10K4CG, М3) — https://www.alpeslasers.ch/encapsulation-in-hhl-housing
- Thorlabs — Quantum and Interband Cascade Lasers, DFB, HHL Package — https://www.thorlabs.com/quantum-and-interband-cascade-lasers-distributed-feedback-hhl-package
- mirSense — Single mode DFB CW QCL (10–17 мкм) — https://mirsense.com/wp-content/uploads/2021/04/Unimir_QCL_10to17microns_DS.pdf
- QCL in airborne atmospheric measurements: a review (Optica Express) — https://opg.optica.org/oe/fulltext.cfm?uri=oe-33-11-22745

## Декомпозиция

```mermaid
graph TD
    izdelie_quantum_cascade_laser["izdelie_quantum_cascade_laser"]
    n1["часть_quantum_cascade_laser_qcl_lazernyy_chip"]
    izdelie_quantum_cascade_laser --> n1
    n2["часть_quantum_cascade_laser_qcl_hhl_korpus"]
    izdelie_quantum_cascade_laser --> n2
    n3["часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul"]
    izdelie_quantum_cascade_laser --> n3
    n4["часть_quantum_cascade_laser_qcl_kollimacionnaya_optika"]
    izdelie_quantum_cascade_laser --> n4
    n5["часть_quantum_cascade_laser_qcl_plata_drayvera"]
    izdelie_quantum_cascade_laser --> n5
    n6["часть_quantum_cascade_laser_qcl_radiatornyy_korpus"]
    izdelie_quantum_cascade_laser --> n6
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
