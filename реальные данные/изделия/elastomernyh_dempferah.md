---
id: izdelie_elastomernyh_dempferah
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: каркас
подтип: прочее
стандарты:
- ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_elastomernyh_dempferah_elastomernyi_massiv
- часть_elastomernyh_dempferah_metallicheskie_armatury
- часть_elastomernyh_dempferah_krepiozh_i_regulirovki
материалы_частей:
- часть: часть_elastomernyh_dempferah_elastomernyi_massiv
  материал: epdm-kevlar
  форма: формованный массив
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: epdm_kevlar-поликрис
    обоснование_выбора: основной вариант материала epdm-kevlar
    источник_обоснования: web_search
- часть: часть_elastomernyh_dempferah_metallicheskie_armatury
  материал: stal_st3
  форма: штампованные/точёные детали
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_elastomernyh_dempferah_krepiozh_i_regulirovki
  материал: steel_1045
  форма: крепёж
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
наследуемые_материалы:
- материал: epdm-kevlar
  форма: формованный массив
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_elastomernyh_dempferah_elastomernyi_massiv
- материал: stal_st3
  форма: штампованные/точёные детали
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_elastomernyh_dempferah_metallicheskie_armatury
- материал: steel_1045
  форма: крепёж
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_elastomernyh_dempferah_krepiozh_i_regulirovki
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
  причина: 'класс rubber-to-metal виброизоляторов (Hutchinson/LORD — класс-референсы производителей линейки): карточка — типовой узел из карточек базы, не конкретная модель каталога — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://hutchinsonai.com/hutchinson-standard-anti-vibration-isolators; https://www.elastoproxy.com/center-bonded-rubber-mounts;
      https://moldtechrubber.com/molded-rubber-products/rubber-dampers-rubber-isolators
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_elastomernyh_dempferah_elastomernyi_massiv
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epdm-kevlar
    роль: EPDM-эластомер
  - материал: silikon_40_50_shore_a
    роль: силиконовый эластомер
  - материал: 9009-54-5
    роль: ПУ-эластомер (демпферы)
- часть: часть_elastomernyh_dempferah_metallicheskie_armatury
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: арматуры
  - материал: al_6061-t6
    роль: лёгкие исполнения
- часть: часть_elastomernyh_dempferah_krepiozh_i_regulirovki
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: крепёж и шайбы
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Виброизолирующие узлы на эластомерах (rubber-to-metal bonded isolators, класс Hutchinson/LORD)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Виброизолирующие узлы на эластомерах (rubber-to-metal bonded isolators, класс Hutchinson/LORD). Реальная конструкция подтверждена: вибродемпфирующие опоры — эластомер (натуральный каучук, неопрен, силикон или EPDM), привулканизированный к металлу (Hutchinson); центрально-связанные (center-bonded) узлы предотвращают передачу вибраций (Elastoproxy); формованные эластомерные компоненты (Moldtech).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_elastomernyh_dempferah_elastomernyi_massiv` — эластомерный_массив;
- `часть_elastomernyh_dempferah_metallicheskie_armatury` — арматура;
- `часть_elastomernyh_dempferah_krepiozh_i_regulirovki` — крепёж;

## Используемые материалы

- `epdm-kevlar` (форма: формованный массив) → [`epdm-kevlar`](../материалы/epdm-kevlar.md)
- `stal_st3` (форма: штампованные/точёные детали) → [`stal_st3`](../материалы/stal_st3.md)
- `steel_1045` (форма: крепёж) → [`steel_1045`](../материалы/steel_1045.md)

## Используемые технологии

- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: elastomernyh_dempferah_krepiozh_i_regulirovki, elastomernyh_dempferah_metallicheskie_armatury
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: elastomernyh_dempferah_elastomernyi_massiv

## Принцип работы

Виброизолирующие узлы на эластомерах (rubber-to-metal bonded isolators, класс Hutchinson/LORD): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции резинометаллических демпферов: доминирует эластомерный массив, остальное — металлические арматуры и крепёж).

## Варианты реализации

- Демпферы разных жёсткостей (Shore-классы) и типоразмеров.
- Составные демпферы (эластомер+металл-каркас) — несущие варианты.

## Источники

- Hutchinson — Standard Anti-Vibration Isolators (эластомер, вулканизация к металлу) — https://hutchinsonai.com/hutchinson-standard-anti-vibration-isolators
- Elastoproxy — Center-Bonded Rubber Mounts (rubber-to-metal bonded assemblies) — https://www.elastoproxy.com/center-bonded-rubber-mounts
- Moldtech — Rubber Dampers & Isolators (molded elastomeric) — https://moldtechrubber.com/molded-rubber-products/rubber-dampers-rubber-isolators

## Декомпозиция

```mermaid
graph TD
    izdelie_elastomernyh_dempferah["izdelie_elastomernyh_dempferah"]
    n1["часть_elastomernyh_dempferah_elastomernyi_massiv"]
    izdelie_elastomernyh_dempferah --> n1
    n2["часть_elastomernyh_dempferah_metallicheskie_armatury"]
    izdelie_elastomernyh_dempferah --> n2
    n3["часть_elastomernyh_dempferah_krepiozh_i_regulirovki"]
    izdelie_elastomernyh_dempferah --> n3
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
