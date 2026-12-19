---
id: izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
использование: не_используется_в_реализации
стандарты:
- ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami
- часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val
- часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi
материалы_частей:
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami
  материал: cuchr1zr
  форма: точёная втулка
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: cuchr1zr-поликристаллический
    обоснование_выбора: основной вариант материала copper_alloy
    источник_обоснования: web_search
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val
  материал: stainless_steel_440c
  форма: точёный вал
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: 440c-martensitnyi
    обоснование_выбора: основной вариант материала stainless_steel_440c
    источник_обоснования: web_search
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi
  материал: ss_316l
  форма: обвязка
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
наследуемые_материалы:
- материал: cuchr1zr
  форма: точёная втулка
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami
- материал: stainless_steel_440c
  форма: точёный вал
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val
- материал: ss_316l
  форма: обвязка
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 200
    w: 200
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 1
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: не_проверено
  причина: 'класс газостатических (externally pressurized) подшипников на гелии: типовая архитектура без конкретного производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.sciencedirect.com/topics/engineering/aerostatic-bearing; https://bentlybearings.com/restriction-and-compensation;
      https://en.wikipedia.org/wiki/Air_bearing
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: cuchr1zr
    роль: бронзовая втулка
  - материал: ss_aisi_304
    роль: корпус и каналы
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stainless_steel_440c
    роль: вал
- часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi
  технология: lbw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: трубки и арматура
  - материал: 7440-59-7
    роль: рабочее тело (запас)
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Газостатические подшипники на гелии (externally pressurized gas bearings)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Газостатические подшипники на гелии (externally pressurized gas bearings). Реальная конструкция подтверждена: аэростатические подшипники требуют внешнего источника высокого давления (ScienceDirect: external source of high pressure gas); дросселирование (restriction) управляет потоком в зазор (Bently: Externally Pressurized Porous Gas Bearings require restriction to control the flow of air into the gap). Рабочее тело — гелий (инертность, низкая вязкость, криосовместимость).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami` — подшипниковая_втулка;
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val` — вал;
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi` — система_подачи;

## Используемые материалы

- `cuchr1zr` (форма: точёная втулка) → [`cuchr1zr`](../материалы/cuchr1zr.md)
- `stainless_steel_440c` (форма: точёный вал) → [`stainless_steel_440c`](../материалы/stainless_steel_440c.md)
- `ss_316l` (форма: обвязка) → [`ss_316l`](../материалы/ss_316l.md)

## Используемые технологии

- [`honing_plateau_finish`](../технологии/honing_plateau_finish.md) — части: gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val, gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami
- [`lbw`](../технологии/lbw.md) — части: gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi

## Принцип работы

Газостатические подшипники на гелии (externally pressurized gas bearings): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции аэростатических подшипников с внешним наддувом: втулка с дросселями — доминанта, остальное — система подачи и уплотнения).

## Варианты реализации

- Газостатические подшипники (He) разных диаметров.
- Радиальные и упорные (комбинированные) схемы.

## Источники

- ScienceDirect — Aerostatic Bearing overview (external high pressure gas) — https://www.sciencedirect.com/topics/engineering/aerostatic-bearing
- Bently Bearings — Restriction and Compensation of Gas Bearings — https://bentlybearings.com/restriction-and-compensation
- Wikipedia — Air bearing (aerostatic thin film) — https://en.wikipedia.org/wiki/Air_bearing

## Декомпозиция

```mermaid
graph TD
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii["izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii"]
    n1["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n1
    n2["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n2
    n3["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n3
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
