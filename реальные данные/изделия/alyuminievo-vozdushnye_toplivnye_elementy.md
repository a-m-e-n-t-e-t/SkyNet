---
id: izdelie_alyuminievo-vozdushnye_toplivnye_elementy
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: алюминиево-воздушный_ТЭ
стандарты:
- IEC 62282
исследовательская_группа: phiotech
родитель: null
дочерние_части:
- часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode
- часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde
- часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi
- часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami
- часть_alyuminievo-vozdushnye_toplivnye_elementy_anode
материалы_частей:
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode
  материал: carbon_ptfe
  форма: пористый лист GDE
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: carbon-ptfe-пористый-gde
    обоснование_выбора: основной вариант материала carbon_ptfe
    источник_обоснования: web_search
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde
  материал: carbon_paper
  форма: GDL-лист
  доля_массы: 0.1667
  оптимальная_структура:
    вариант_id: tgp-h-060
    обоснование_выбора: основной вариант материала carbon_paper
    источник_обоснования: web_search
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi
  материал: koh_aqueous
  форма: водный раствор
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: rastvor-koh-30
    обоснование_выбора: основной вариант материала koh_aqueous
    источник_обоснования: web_search
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami
  материал: al_6061-t6
  форма: корпус
  доля_массы: 0.1667
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_anode
  материал: aluminum_1100
  доля_массы: 0.1666
  оптимальная_структура:
    вариант_id: al1100-o-ototzhzhennyi
    обоснование_выбора: основной вариант материала aluminum_1100
    источник_обоснования: web_search
технологии_частей:
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7429-90-5
    роль: анод
  - материал: aluminum_1100
    роль: чистый Al-класс
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde
  технология: mokroe_osazhdenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: carbon_paper
    роль: газодиффузионная подложка
  - материал: pt_carbon
    роль: каталитический слой (Pt/C класс)
  - материал: 9002-84-0
    роль: гидрофобный слой
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: koh_aqueous
    роль: электролит
  - материал: tedlar_pet
    роль: сепарационные мембраны
- часть: часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус и кассеты
  - материал: 7440-50-8
    роль: токосъёмные шины
  - материал: fkm-silikon
    роль: уплотнения электролита
наследуемые_материалы:
- материал: carbon_ptfe
  форма: пористый лист GDE
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode
- материал: carbon_paper
  форма: GDL-лист
  суммарная_доля_массы: 0.1667
  источники_частей:
  - часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde
- материал: koh_aqueous
  форма: водный раствор
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi
- материал: al_6061-t6
  форма: корпус
  суммарная_доля_массы: 0.1667
  источники_частей:
  - часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami
- материал: aluminum_1100
  форма: null
  суммарная_доля_массы: 0.1666
  источники_частей:
  - часть_alyuminievo-vozdushnye_toplivnye_elementy_anode
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 420
    w: 310
    h: 300
  выработка_энергии_W: 100
  выработка_тепла_W: 100
наследуемые: {}
дополнительные:
  T_рабочая_C: 60
  КПД_процентов: 40
  обоснование_габаритов: 'модуль = корпус ячейки 420×300×250 (часть_housing) + воздушный
    коллектор с крышкой и заливочной горловиной сверху (+50 мм по h, +10 мм по w на
    подвод электролита) — компоновка типовых Al-air модулей: пакет пластин + верхняя
    крышка + система электролита (патент CN112542637B); V(bbox)=420×310×300=39 060
    000 мм³ ≥ ΣV(детей)×1.15=37 538 520 мм³ (Σ V детей=32 642 191, запас ×1.04); оси:
    l 420 ≥ max_child 420 (housing), w 310 ≥ 300 (housing), h 300 ≥ 250 (housing)'
  источник: Al-air fuel cell research
полнота_состава:
  статус: не_проверено
  причина: 'обобщённый класс алюминий-воздушных первичных элементов (Al-анод + воздушный катод + щелочной электролит): типовая электрохимическая архитектура без конкретного производителя и модели — внешний производственный перечень не существует, внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://en.wikipedia.org/wiki/Aluminium%E2%80%93air_battery; https://www.scibridge.org/uploads/2/4/4/6/24462278/scibridge_al_air_manual.pdf;
      https://www.sciencedirect.com/science/article/abs/pii/S0927796X25000191
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Алюминий-воздушные топливные элементы (Al-air primary cells: Al-анод + воздушный катод + щелочной электролит)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Алюминий-воздушные топливные элементы (Al-air primary cells: Al-анод + воздушный катод + щелочной электролит). Реальная конструкция подтверждена: Al-air — первичный элемент: алюминиевый анод реагирует с кислородом воздуха на катоде в водном электролите с образованием гидроксида алюминия (Wikipedia); три главных компонента — анод (Al), электролит (KOH в воде), катод (воздушный) (scibridge); воздушный катод — GDE с катализатором, ключевой узел ресурса (Xue 2025).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode` — газодиффузионный_электрод;
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde` — воздушный_катод;
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` — щелочной_электролит;
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` — корпус;
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_anode` — Al_анод;

## Используемые материалы

- `carbon_ptfe` (форма: пористый лист GDE) → [`carbon_ptfe`](../материалы/carbon_ptfe.md)
- `carbon_paper` (форма: GDL-лист) → [`carbon_paper`](../материалы/carbon_paper.md)
- `koh_aqueous` (форма: водный раствор) → [`koh_aqueous`](../материалы/koh_aqueous.md)
- `al_6061-t6` (форма: корпус) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `aluminum_1100` → [`aluminum_1100`](../материалы/7429-90-5.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: alyuminievo-vozdushnye_toplivnye_elementy_air_electrode, alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami
- [`mokroe_osazhdenie`](../технологии/mokroe_osazhdenie.md) — части: alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde

## Принцип работы

Алюминий-воздушные топливные элементы (Al-air primary cells: Al-анод + воздушный катод + щелочной электролит): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 4 заглушек; существующие узлы (анод, катод, электролит, сепаратор, газодиффузионный электрод) сохранены; доли пересчитаны по реальной конструкции Al-air).

## Варианты реализации

- Al-air элементы с солевым и щелочным электролитами.
- Механически перезаряжаемые (замена анода) и регенерируемые.

## Источники

- Wikipedia — Aluminium-air battery (первичный, Al + O2 в водном электролите) — https://en.wikipedia.org/wiki/Aluminium%E2%80%93air_battery
- SciBridge — Al/air experiment (анод Al + KOH + воздушный катод) — https://www.scibridge.org/uploads/2/4/4/6/24462278/scibridge_al_air_manual.pdf
- Xue 2025 — Air-breathing cathode for Al-air battery (ScienceDirect) — https://www.sciencedirect.com/science/article/abs/pii/S0927796X25000191

## Декомпозиция

```mermaid
graph TD
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy["izdelie_alyuminievo-vozdushnye_toplivnye_elementy"]
    n1["часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode"]
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy --> n1
    n2["часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde"]
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy --> n2
    n3["часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi"]
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy --> n3
    n4["часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami"]
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy --> n4
    n5["часть_alyuminievo-vozdushnye_toplivnye_elementy_anode"]
    izdelie_alyuminievo-vozdushnye_toplivnye_elementy --> n5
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
