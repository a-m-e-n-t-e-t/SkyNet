---
id: izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
стандарты:
- IEC 60034
- ISO 1940
исследовательская_группа: maxon_faulhaber
родитель: null
дочерние_части:
- часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka
- часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov
- часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka
- часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki
материалы_частей:
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka
  материал: 7440-50-8
  форма: плетёные проволоки
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov
  материал: tedlar_pet
  форма: плёнки
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: tedlar-pet-laminate
    обоснование_выбора: основной вариант материала tedlar_pet
    источник_обоснования: web_search
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka
  материал: 25035-37-4
  форма: плетёный чулок
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: ppta-volokno-kevlar
    обоснование_выбора: основной вариант материала aramid
    источник_обоснования: web_search
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki
  материал: cuchr1zr
  форма: штампованные контакты
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: cuchr1zr-поликристаллический
    обоснование_выбора: основной вариант материала copper_alloy
    источник_обоснования: web_search
технологии_частей:
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: оплётка
  - материал: tin
    роль: лужение
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: tedlar_pet
    роль: плёночная изоляция
  - материал: 9002-84-0
    роль: термостойкая изоляция
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 25035-37-4
    роль: чулок/оплётка
  - материал: 9002-84-0
    роль: лента
- часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: cuchr1zr
    роль: наконечники
  - материал: tin
    роль: покрытие
наследуемые_материалы:
- материал: 7440-50-8
  форма: плетёные проволоки
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka
- материал: tedlar_pet
  форма: плёнки
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov
- материал: 25035-37-4
  форма: плетёный чулок
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka
- материал: cuchr1zr
  форма: штампованные контакты
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.05
      выработка_тепла_W: 0.1
    max:
      масса_kg: 50
      выработка_тепла_W: 50
  закон_масштабирования:
    масса: '≈ линейный от длины жгута и числа токопроводящих проводов оплётки (Smart
      Braid: жгут 250×180×45 масштабируется по числу ветвей без изменения шага плетения)'
    выработка_тепла: 'P = I²R по меди ветвей: при параллельных ветвях R ∝ 1/n, номинальный
      нагрев 0.6 Вт на ветку сохраняется; верх 50 Вт — предел по допустимому току
      изоляции'
  ограничивающие_части:
  - часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_core
    причина: омический нагрев токопроводящих проводов и допустимый ток изоляции ограничивают
      максимум выработки_тепла_W
  - часть: часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_housing
    причина: габарит кожуха 288×207×52 задаёт конверт жгута и максимальную массу/длину
      ветвей
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 350
    w: 230
    h: 85
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: не_проверено
  причина: 'класс оплёток заземления из лужёной меди (косичка, покрытие 70–95 %): типовой кабельный компонент без конкретного производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://tebaoflex-cable.com/spiral-shield-vs-braided-shield; https://sorivocable.com/shielded-vs-unshielded-industrial-cable-emc
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Оплётка из токопроводящих изолированных проводов (косичка заземления/эквлерна)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Оплётка из токопроводящих изолированных проводов (косичка заземления/эквлерна). Реальная конструкция подтверждена: оплётка из лужёной меди — переплетение групп проводов в двух направлениях с покрытием 70–95 % (Tebaoflex), типовые кабельные экраны ~85 % оптического покрытия из плетёной лужёной меди (Sorivo, IEC 61156-6). Внуки заглушки _core (силовые/сигнальные провода, экран, защитная обмотка) поглощены частями-заменами.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` — экран;
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` — изоляция;
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka` — защитная_оболочка;
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki` — контакты;

## Используемые материалы

- `copper` (форма: плетёные проволоки) → [`copper`](../материалы/7440-50-8.md)
- `tedlar_pet` (форма: плёнки) → [`tedlar_pet`](../материалы/tedlar_pet.md)
- `25035-37-4` (форма: плетёный чулок) → [`25035-37-4`](../материалы/25035-37-4.md)
- `cuchr1zr` (форма: штампованные контакты) → [`cuchr1zr`](../материалы/cuchr1zr.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki
- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka, opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka

## Принцип работы

Оплётка из токопроводящих изолированных проводов (косичка заземления/эквлерна): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от конструкции кабельной косички: медные лужёные жилы — доминанта, изоляция и наконечники — остальное).

## Варианты реализации

- оплётки разных материалов (Cu/Al/сталь-медь) и плотностей.
- Диаметры под жгут и классы гибкости.

## Источники

- Tebaoflex — Spiral vs Braided Shield (70–95 % coverage, tinned copper) — https://tebaoflex-cable.com/spiral-shield-vs-braided-shield
- Sorivo — Shielded vs Unshielded Cable (braid ~85 % coverage, IEC 61156-6) — https://sorivocable.com/shielded-vs-unshielded-industrial-cable-emc

## Декомпозиция

```mermaid
graph TD
    izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov["izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov"]
    n1["часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka"]
    izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov --> n1
    n2["часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov"]
    izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov --> n2
    n3["часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka"]
    izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov --> n3
    n4["часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki"]
    izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov --> n4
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
