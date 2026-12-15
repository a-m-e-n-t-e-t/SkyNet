---
id: izdelie_ferritovye_klinya_na_kabelyah_sensorov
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
- часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso
- часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka
материалы_частей:
- часть: часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso
  материал: nizn_ferrit
  форма: спечённое кольцо
  доля_массы: 0.82
  оптимальная_структура:
    вариант_id: nizn_ferrit_поликристаллический
    обоснование_выбора: основной вариант материала nizn_ferrit
    источник_обоснования: web_search
- часть: часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka
  материал: 32131-17-2
  форма: литьё под давлением
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
наследуемые_материалы:
- материал: nizn_ferrit
  форма: спечённое кольцо
  суммарная_доля_массы: 0.82
  источники_частей:
  - часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso
- материал: 32131-17-2
  форма: литьё под давлением
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka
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
  причина: 'класс snap-on ферритовых ЭМИ-супрессоров (разрезное NiZn-кольцо в нейлоновом корпусе): типовой компонентный класс (KGS — референс линейки) — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.kgs-ind.com/products/emc/ferrite-core/round-cable-clamp; https://www.emc-directory.com/community/what-is-the-ferrite-clamp;
      https://uk.rs-online.com/web/p/ferrite-beads/2651681
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: nizn_ferrit
    роль: аналог по составу (ферритовый порошок)
- часть: часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 32131-17-2
    роль: корпус
  - материал: spring_steel
    роль: пружинная скоба
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Ферритовые клинья на кабелях (кабельные ЭМИ-супрессоры, класс snap-on ferrite, NiZn)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Ферритовые клинья на кабелях (кабельные ЭМИ-супрессоры, класс snap-on ferrite, NiZn). Реальная конструкция подтверждена: разрезное ферритовое кольцо (split toroidal core) из никель-цинкового феррита, полностью закрытое в пластиковом корпусе-защёлке (Nylon 6/6 snap-on housing — KGS); пассивный супрессор синфазных ВЧ-помех на кабеле (EMC Directory).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 2 частей:

- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso` — магнитопровод;
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka` — корпус;

## Используемые материалы

- `nizn_ferrit` (форма: спечённое кольцо) → [`nizn_ferrit`](../материалы/nizn_ferrit.md)
- `neilon_6_66` (форма: литьё под давлением) → [`neilon_6_66`](../материалы/32131-17-2.md)

## Используемые технологии

- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka

## Принцип работы

Ферритовые клинья на кабелях (кабельные ЭМИ-супрессоры, класс snap-on ferrite, NiZn): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от типовой массы кабельного супрессора Ø5–10 мм (~3–10 г): ферритовое кольцо — доминанта, пластиковый корпус-защёлка — остальное).

## Варианты реализации

- Ферритовые клинья разных материалов (MnZn/NiZn).
- Размеры под диаметр кабеля.

## Источники

- KGS — Round Cable Ferrite Core Clamp-Type (NiZn, Nylon 6/6 snap-on) — https://www.kgs-ind.com/products/emc/ferrite-core/round-cable-clamp
- EMC Directory — What is a Ferrite Clamp — https://www.emc-directory.com/community/what-is-the-ferrite-clamp
- Wurth Elektronik — Ferrite Bead Cable 742700 — https://uk.rs-online.com/web/p/ferrite-beads/2651681

## Декомпозиция

```mermaid
graph TD
    izdelie_ferritovye_klinya_na_kabelyah_sensorov["izdelie_ferritovye_klinya_na_kabelyah_sensorov"]
    n1["часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso"]
    izdelie_ferritovye_klinya_na_kabelyah_sensorov --> n1
    n2["часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka"]
    izdelie_ferritovye_klinya_na_kabelyah_sensorov --> n2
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
