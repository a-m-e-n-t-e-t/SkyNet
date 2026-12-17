---
id: izdelie_poristyi_gazovyi_podshipnik_iz_sic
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
- часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic
- часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus
- часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka
материалы_частей:
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic
  материал: sic_b4c_nanostrukturirovannyi_gibrid
  форма: спечённая пластина
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: sic_b4c_nanostrukturirovannyi_gibrid-поликрис
    обоснование_выбора: основной вариант материала sic_b4c_nanostrukturirovannyi_gibrid
    источник_обоснования: web_search
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus
  материал: ss_316l
  форма: точёный корпус
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka
  материал: ss_316l
  форма: стандартные детали
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
наследуемые_материалы:
- материал: sic_b4c_nanostrukturirovannyi_gibrid
  форма: спечённая пластина
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic
- материал: ss_316l
  форма: точёный корпус
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus
- материал: ss_316l
  форма: стандартные детали
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka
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
  причина: 'класс пористых газовых подшипников из карбида кремния (porous media bearing): New Way — класс-референс производителя; карточка — типовая архитектура из карточек базы — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.newwayairbearings.com/news/blog/4704/resilience-of-porous-media;
      https://bentlybearings.com/restriction-and-compensation; https://www.specialtycomponents.com/Resources/Technical-Articles/Introduction-to-Air-Bearings
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic
  технология: cvd
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: sic_b4c_nanostrukturirovannyi_gibrid
    роль: пористая пластина
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: корпус
  - материал: al_6061-t6
    роль: лёгкие исполнения
- часть: часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: обвязка
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Пористый газовый подшипник из карбида кремния (porous media air bearing, New Way class)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Пористый газовый подшипник из карбида кремния (porous media air bearing, New Way class). Реальная конструкция подтверждена: пористые газовые подшипники используют пористую среду (графит/керамика) как распределённый дроссель — New Way Air Bearings: porous media обеспечивает устойчивость плёнки и «resilience» к загрязнению; гелий/воздух подаётся через поры равномерно по всей площади (Bently: Externally Pressurized Porous Gas Bearings). Исполнение из SiC — термо/коррозионная стойкость.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic` — пористая_вставка;
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus` — корпус;
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka` — обвязка;

## Используемые материалы

- `sic_b4c_nanostrukturirovannyi_gibrid` (форма: спечённая пластина) → [`sic_b4c_nanostrukturirovannyi_gibrid`](../материалы/sic_b4c_nanostrukturirovannyi_gibrid.md)
- `ss_316l` (форма: точёный корпус) → [`ss_316l`](../материалы/ss_316l.md)
- `ss_316l` (форма: стандартные детали) → [`ss_316l`](../материалы/ss_316l.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka
- [`cvd`](../технологии/cvd.md) — части: poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus

## Принцип работы

Пористый газовый подшипник из карбида кремния (porous media air bearing, New Way class): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции пористых аэростатических подшипников: пористая вставка/пластина — функциональная доминанта, остальное — корпус и подающая обвязка).

## Варианты реализации

- Пористые газовые подшипники SiC разных диаметров.
- Пористость и геометрия — классы.

## Источники

- New Way Air Bearings — Porous Media resilience — https://www.newwayairbearings.com/news/blog/4704/resilience-of-porous-media
- Bently Bearings — Externally Pressurized Porous Gas Bearings — https://bentlybearings.com/restriction-and-compensation
- Specialty Components — Introduction to Air Bearings — https://www.specialtycomponents.com/Resources/Technical-Articles/Introduction-to-Air-Bearings

## Декомпозиция

```mermaid
graph TD
    izdelie_poristyi_gazovyi_podshipnik_iz_sic["izdelie_poristyi_gazovyi_podshipnik_iz_sic"]
    n1["часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n1
    n2["часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n2
    n3["часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n3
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
