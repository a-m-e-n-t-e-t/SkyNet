---
id: izdelie_vodorodnye_toplivnye_elementy
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: водородный_топливный_элемент
стандарты:
- IEC 62282
- ISO 14687
исследовательская_группа: ballard_power
родитель: null
дочерние_части:
- часть_vodorodnye_toplivnye_elementy_membrane
- часть_vodorodnye_toplivnye_elementy_catalyst_anode
- часть_vodorodnye_toplivnye_elementy_catalyst_cathode
- часть_vodorodnye_toplivnye_elementy_gdl_anode
- часть_vodorodnye_toplivnye_elementy_gdl_cathode
- часть_vodorodnye_toplivnye_elementy_bipolar_plate
- часть_vodorodnye_toplivnye_elementy_gasket
- часть_vodorodnye_toplivnye_elementy_end_plate
материалы_частей:
- часть: часть_vodorodnye_toplivnye_elementy_membrane
  материал: 66796-30-3
  форма: PEM_мембрана_топливных_элементов
  доля_массы: 0.025
  оптимальная_структура:
    вариант_id: nafion-аморфный
    обоснование_выбора: основной вариант материала nafion
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_catalyst_anode
  материал: 7440-06-4
  форма: катализаторы_и_катализаторные_покрытия
  доля_массы: 0.004
  оптимальная_структура:
    вариант_id: pt-ototzhzhennyi
    обоснование_выбора: основной вариант материала pt
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_catalyst_cathode
  материал: 7440-06-4
  форма: катализаторы_и_катализаторные_покрытия
  доля_массы: 0.004
  оптимальная_структура:
    вариант_id: pt-ototzhzhennyi
    обоснование_выбора: основной вариант материала pt
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_gdl_anode
  материал: carbon_ptfe
  форма: безкаталитический_углеродный_GDL
  доля_массы: 0.025
  оптимальная_структура:
    вариант_id: carbon-ptfe-пористый-gde
    обоснование_выбора: основной вариант материала carbon_ptfe
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_gdl_cathode
  материал: carbon_ptfe
  доля_массы: 0.025
  оптимальная_структура:
    вариант_id: carbon-ptfe-пористый-gde
    обоснование_выбора: основной вариант материала carbon_ptfe
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_bipolar_plate
  материал: grafit_kompozit_bpp
  форма: пластина_PEM_стека
  доля_массы: 0.597
  оптимальная_структура:
    вариант_id: grafit_kompozit_bpp-композиц
    обоснование_выбора: основной вариант материала grafit_kompozit_bpp
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_gasket
  материал: fkm-silikon
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: fkm_silikon-аморфный
    обоснование_выбора: основной вариант материала fkm-silikon
    источник_обоснования: web_search
- часть: часть_vodorodnye_toplivnye_elementy_end_plate
  материал: ti-6al-4v
  форма: морские_и_химические_среды
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: ti64-ototzhzhennyi
    обоснование_выбора: основной вариант материала ti-6al-4v
    источник_обоснования: web_search
технологии_частей:
- часть: часть_vodorodnye_toplivnye_elementy_membrane
  технология: plazmennaya_aktivatsiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 66796-30-3
    роль: обрабатываемый
- часть: часть_vodorodnye_toplivnye_elementy_catalyst_anode
  технология: dc_magnetron_sputtering
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-06-4
    роль: обрабатываемый
- часть: часть_vodorodnye_toplivnye_elementy_catalyst_cathode
  технология: dc_magnetron_sputtering
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-06-4
    роль: обрабатываемый
- часть: часть_vodorodnye_toplivnye_elementy_gdl_anode
  технология: gidrofobnoe_pokrytie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 9002-84-0
    роль: обрабатываемый
- часть: часть_vodorodnye_toplivnye_elementy_bipolar_plate
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: grafit_kompozit_bpp
    роль: обрабатываемый
- часть: часть_vodorodnye_toplivnye_elementy_end_plate
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7429-90-5
    роль: обрабатываемый
наследуемые_материалы:
- материал: 66796-30-3
  форма: PEM_мембрана_топливных_элементов
  суммарная_доля_массы: 0.025
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_membrane
- материал: 7440-06-4
  форма: катализаторы_и_катализаторные_покрытия
  суммарная_доля_массы: 0.008
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_catalyst_anode
  - часть_vodorodnye_toplivnye_elementy_catalyst_cathode
- материал: carbon_ptfe
  форма: безкаталитический_углеродный_GDL
  суммарная_доля_массы: 0.025
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_gdl_anode
- материал: carbon_ptfe
  суммарная_доля_массы: 0.025
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_gdl_cathode
- материал: grafit_kompozit_bpp
  форма: пластина_PEM_стека
  суммарная_доля_массы: 0.597
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_bipolar_plate
- материал: fkm-silikon
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_gasket
- материал: ti-6al-4v
  форма: морские_и_химические_среды
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_vodorodnye_toplivnye_elementy_end_plate
scaling_type: количественный
соединители: []
основные:
  масса_kg: 25
  габариты_mm:
    l: 300
    w: 250
    h: 200
  выработка_энергии_W: 1000
  выработка_тепла_W: 1000
наследуемые: {}
дополнительные:
  примечание_масса_kg: '25 — номинал; диапазон 1–100 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '1000 — номинал; диапазон 100–5000 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '1000 — номинал; диапазон 100–5000 (v6: одно значение — одно свойство)'
  T_рабочая_C: 80
  КПД_процентов: 50
  обоснование_габаритов: 'огибающая стека PEM ТЭ: активная площадь ячейки 250×250
    мм (membrane 250×250×0.183 мм Nafion 117, bipolar_plate 250×250×2 мм, gasket 250×250×0.5
    мм, end_plate 250×250×10 мм) — по оси w огибающая = max(дети) = 250 мм (verify
    #2140); l 300 мм — запас на торцевые коллекторы реагентов и крепёж стека; h 200
    мм — стек из ~40 ячеек (шаг ячейки ~5 мм: BPP 2 мм + GDL 2×0.3 мм + мембрана 0.183
    мм + уплотнения) + торцевые пластины; V=300×250×200=15 000 000 мм³ ≥ ΣV детей×1.15=947
    859 мм³ (ΣV=824 225 мм³: membrane 11 437.5 + catalyst_anode 25 000 + catalyst_cathode
    37.5 + gdl_anode 2 800 + gdl_cathode 3 700 + bipolar_plate 125 000 + gasket 31
    250 + end_plate 625 000), запас ×15.8'
  обоснование_технологий: 'MEA-цепочка производства PEM ТЭ (web_search, verify #2140):
    plasma treatment/etching Nafion-мембраны — established стратегия улучшения межфазной
    адгезии и подавления поляризационных потерь (Ultra-low Mass Sputtered Catalyst,
    2017; ANU Fuel Cell Research); магнетронное напыление Pt — ultra-low loading 0.1
    мг/см² электроды (Villamayor et al. 2024; Cavarroc et al. 2009 — magnetron co-sputtering
    C+Pt, cited 154); гидрофобизация PTFE углеродной бумаги GDL (DOE Parts of a Fuel
    Cell; fuelcellstore GDL); фрезерование каналов ПЧ на графитовых биполярных пластинах
    — «graphite bipolar plates with machined grooves» (PEMFC schematics, academia.edu
    Next Generation Bipolar Plates); ЧПУ-фрезерование алюминиевых торцевых пластин
    с портами коллекторов'
  источник: Ballard PEM fuel cell
полнота_состава:
  статус: не_проверено
  причина: 'обобщённый класс водородных топливных элементов (PEM) из CSV: без производителя и модели; типовая архитектура (МЕА, газодиффузионные слои, биполярные пластины) из карточек базы — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'user_input'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---
# Изделие: Водородные топливные элементы

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter (поля `основные`, `дополнительные`, `материалы_частей` с вложенной `оптимальная_структура`, `технологии_частей`, `дочерние_части`, `масштабируемость`). Тело — повествование, ссылки и mermaid-граф; повторять значения запрещено (F26).

## Описание

Водородные топливные элементы (PEM)

Полное наименование (как в CSV): `Водородные топливные элементы (PEM)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 8 частей:

- `часть_vodorodnye_toplivnye_elementy_membrane` — PEM_мембрана;
- `часть_vodorodnye_toplivnye_elementy_catalyst_anode` — Pt_анод;
- `часть_vodorodnye_toplivnye_elementy_catalyst_cathode` — Pt_катод;
- `часть_vodorodnye_toplivnye_elementy_gdl_anode` — GDL_анод;
- `часть_vodorodnye_toplivnye_elementy_gdl_cathode` — GDL_катод;
- `часть_vodorodnye_toplivnye_elementy_bipolar_plate` — биполярная_пластина;
- `часть_vodorodnye_toplivnye_elementy_gasket` — уплотнение;
- `часть_vodorodnye_toplivnye_elementy_end_plate` — торцевая_пластина.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `nafion` (форма: PEM_мембрана_топливных_элементов) → [`nafion`](../материалы/66796-30-3.md)
- `pt` (форма: катализаторы_и_катализаторные_покрытия) → [`pt`](../материалы/7440-06-4.md)
- `carbon_ptfe` (форма: безкаталитический_углеродный_GDL) → [`carbon_ptfe`](../материалы/carbon_ptfe.md)
- `carbon_ptfe` → [`carbon_ptfe`](../материалы/carbon_ptfe.md)
- `grafit_kompozit_bpp` (форма: пластина_PEM_стека) → [`grafit_kompozit_bpp`](../материалы/grafit_kompozit_bpp.md)
- `fkm-silikon` → [`fkm-silikon`](../материалы/fkm-silikon.md)
- `ti-6al-4v` (форма: морские_и_химические_среды) → [`ti-6al-4v`](../материалы/ti-6al-4v.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Варианты реализации

- PEMFC (транспортные) и SOFC (стационарные) классы.
- Прямые (DFC) и высокотемпературные (PAFC/MCFC) варианты.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_vodorodnye_toplivnye_elementy["izdelie_vodorodnye_toplivnye_elementy"]
    n1["часть_vodorodnye_toplivnye_elementy_membrane"]
    izdelie_vodorodnye_toplivnye_elementy --> n1
    n2["часть_vodorodnye_toplivnye_elementy_catalyst_anode"]
    izdelie_vodorodnye_toplivnye_elementy --> n2
    n3["часть_vodorodnye_toplivnye_elementy_catalyst_cathode"]
    izdelie_vodorodnye_toplivnye_elementy --> n3
    n4["часть_vodorodnye_toplivnye_elementy_gdl_anode"]
    izdelie_vodorodnye_toplivnye_elementy --> n4
    n5["часть_vodorodnye_toplivnye_elementy_gdl_cathode"]
    izdelie_vodorodnye_toplivnye_elementy --> n5
    n6["часть_vodorodnye_toplivnye_elementy_bipolar_plate"]
    izdelie_vodorodnye_toplivnye_elementy --> n6
    n7["часть_vodorodnye_toplivnye_elementy_gasket"]
    izdelie_vodorodnye_toplivnye_elementy --> n7
    n8["часть_vodorodnye_toplivnye_elementy_end_plate"]
    izdelie_vodorodnye_toplivnye_elementy --> n8
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Для ии-улучшенной: предок + улучшения + real_check (§12.7).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->
