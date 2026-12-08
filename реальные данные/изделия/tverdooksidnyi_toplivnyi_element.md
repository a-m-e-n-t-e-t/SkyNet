---
id: izdelie_tverdooksidnyi_toplivnyi_element
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: твердооксидный_топливный_элемент
стандарты:
- IEC 62282
исследовательская_группа: bloom_energy
родитель: null
дочерние_части:
- часть_tverdooksidnyi_toplivnyi_element_anode
- часть_tverdooksidnyi_toplivnyi_element_electrolyte
- часть_tverdooksidnyi_toplivnyi_element_cathode
- часть_tverdooksidnyi_toplivnyi_element_interconnect
- часть_tverdooksidnyi_toplivnyi_element_seal
- часть_tverdooksidnyi_toplivnyi_element_manifold
материалы_частей:
- часть: часть_tverdooksidnyi_toplivnyi_element_anode
  материал: ni-ysz
  доля_массы: 0.22
  оптимальная_структура:
    вариант_id: ni_ysz-композиц
    обоснование_выбора: основной вариант материала ni-ysz
    источник_обоснования: web_search
- часть: часть_tverdooksidnyi_toplivnyi_element_electrolyte
  материал: 8ysz
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: 8ysz-поликрис
    обоснование_выбора: основной вариант материала 8ysz
    источник_обоснования: web_search
- часть: часть_tverdooksidnyi_toplivnyi_element_cathode
  материал: lsm_cathode
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: lsm_cathode-поликрис
    обоснование_выбора: основной вариант материала lsm_cathode
    источник_обоснования: web_search
- часть: часть_tverdooksidnyi_toplivnyi_element_interconnect
  материал: crofer_22_apu
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: crofer_22_apu-поликрис
    обоснование_выбора: основной вариант материала crofer_22_apu
    источник_обоснования: web_search
- часть: часть_tverdooksidnyi_toplivnyi_element_seal
  материал: glass_ceramic_bcas
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: glass_ceramic_bcas-поликрис
    обоснование_выбора: основной вариант материала glass_ceramic_bcas
    источник_обоснования: web_search
- часть: часть_tverdooksidnyi_toplivnyi_element_manifold
  материал: ss_aisi_304
  доля_массы: 0.36
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
наследуемые_материалы:
- материал: ni-ysz
  суммарная_доля_массы: 0.22
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_anode
- материал: 8ysz
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_electrolyte
- материал: lsm_cathode
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_cathode
- материал: crofer_22_apu
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_interconnect
- материал: glass_ceramic_bcas
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_seal
- материал: ss_aisi_304
  суммарная_доля_массы: 0.36
  источники_частей:
  - часть_tverdooksidnyi_toplivnyi_element_manifold
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.fuelcellstore.com/sofc-materials'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_tverdooksidnyi_toplivnyi_element_anode
  технология: tape_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ni-ysz
    роль: обрабатываемый
- часть: часть_tverdooksidnyi_toplivnyi_element_electrolyte
  технология: tape_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 8ysz
    роль: обрабатываемый
- часть: часть_tverdooksidnyi_toplivnyi_element_cathode
  технология: molding_pad_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: lsm_cathode
    роль: обрабатываемый
- часть: часть_tverdooksidnyi_toplivnyi_element_interconnect
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: crofer_22_apu
    роль: обрабатываемый
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 200
    w: 200
    h: 150
  выработка_энергии_W: 500
  выработка_тепла_W: 500
наследуемые: {}
дополнительные:
  примечание_масса_kg: '5 — номинал; диапазон 1–10 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '500 — номинал; диапазон 100–1000 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '500 — номинал; диапазон 100–1000 (v6: одно значение — одно свойство)'
  T_рабочая_C: 800
  КПД_процентов: 55
  источник: Bloom Energy Energy Server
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
  обновлено: '2026-12-08'
---
# Изделие: Твёрдооксидный топливный элемент

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter (поля `основные`, `дополнительные`, `материалы_частей` с вложенной `оптимальная_структура`, `технологии_частей`, `дочерние_части`, `масштабируемость`). Тело — повествование, ссылки и mermaid-граф; повторять значения запрещено (F26).

## Описание

Твёрдооксидный топливный элемент (SOFC)

Полное наименование (как в CSV): `Твёрдооксидный топливный элемент (SOFC)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_tverdooksidnyi_toplivnyi_element_anode` — анод_Ni_Cermet;
- `часть_tverdooksidnyi_toplivnyi_element_electrolyte` — YSZ_электролит;
- `часть_tverdooksidnyi_toplivnyi_element_cathode` — катод_LSM;
- `часть_tverdooksidnyi_toplivnyi_element_interconnect` — интерконнект;
- `часть_tverdooksidnyi_toplivnyi_element_seal` — герметизация;
- `часть_tverdooksidnyi_toplivnyi_element_manifold` — коллектор_газа.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `ni-ysz` → [`ni-ysz`](../материалы/ni-ysz.md)
- `8ysz` → [`8ysz`](../материалы/8ysz.md)
- `lsm_cathode` → [`lsm_cathode`](../материалы/lsm_cathode.md)
- `crofer_22_apu` → [`crofer_22_apu`](../материалы/crofer_22_apu.md)
- `glass_ceramic_bcas` → [`glass_ceramic_bcas`](../материалы/glass_ceramic_bcas.md)
- `ss_aisi_304` → [`ss_aisi_304`](../материалы/ss_aisi_304.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Варианты реализации

- ТЭО (SOFC) планарные и трубчатые конструкции.
- Модули мощностей (кВт-классы) и температур (600–900 °C).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): FuelCellStore SOFC Materials + NETL (Minh 2017 planar SOFC): полный перечень по пунктам — повторяющийся юнит планарного стека: анод (Ni-YSZ цермет), электролит (YSZ), катод (LSM/LSFC), межсоединители (interconnect), герметизирующие стекло-уплотнения (sealant), манифолды газовых потоков: сопоставление обеих сторон — анод, электролит, катод, интерконнект, уплотнения — все части BOM подтверждены; упущенных узлов нет; технологии источника (лента-кастинг/соэкструзия керамических слоёв, соспекание, нанесение sealant, сборка стека) имеют записи — https://netl.doe.gov/sites/default/files/event-proceedings/2017/sofc%20proceedings/monday/Minh.pdf
- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_tverdooksidnyi_toplivnyi_element["izdelie_tverdooksidnyi_toplivnyi_element"]
    n1["часть_tverdooksidnyi_toplivnyi_element_anode"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n1
    n2["часть_tverdooksidnyi_toplivnyi_element_electrolyte"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n2
    n3["часть_tverdooksidnyi_toplivnyi_element_cathode"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n3
    n4["часть_tverdooksidnyi_toplivnyi_element_interconnect"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n4
    n5["часть_tverdooksidnyi_toplivnyi_element_seal"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n5
    n6["часть_tverdooksidnyi_toplivnyi_element_manifold"]
    izdelie_tverdooksidnyi_toplivnyi_element --> n6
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

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет — каждый материал источника имеет неделимую часть-носитель в BOM; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): пересверка по текущей редакции правил (2026-12-06): охват расширен с «материалы» до «материалы_и_технологии», сверка от полного перечня источника (анти-циркулярность, п. 1/4.6); прежние результаты сверки материалов не потеряны; check_cards.py: 0 ошибок -->
