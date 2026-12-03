---
id: izdelie_litii-tionilhloridnye_batarei
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_питания
подтип: литий-тионилхлоридная_батарея
стандарты:
- IEC 60086
- UN 3090
исследовательская_группа: saft_tadiran
родитель: null
дочерние_части:
- часть_litii-tionilhloridnye_batarei_anode
- часть_litii-tionilhloridnye_batarei_cathode
- часть_litii-tionilhloridnye_batarei_electrolyte
- часть_litii-tionilhloridnye_batarei_separator
- часть_litii-tionilhloridnye_batarei_case
- часть_litii-tionilhloridnye_batarei_terminal
материалы_частей:
- часть: часть_litii-tionilhloridnye_batarei_anode
  материал: 7439-93-2
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: lithium-поликрис
    обоснование_выбора: основной вариант материала lithium
    источник_обоснования: web_search
- часть: часть_litii-tionilhloridnye_batarei_cathode
  материал: carbon_ptfe
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: carbon-ptfe-пористый-gde
    обоснование_выбора: основной вариант материала carbon_ptfe
    источник_обоснования: web_search
- часть: часть_litii-tionilhloridnye_batarei_electrolyte
  материал: socl2_lialcl4_electrolit
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: socl2_lialcl4_electrolit-аморфный
    обоснование_выбора: основной вариант материала socl2_lialcl4_electrolit
    источник_обоснования: web_search
- часть: часть_litii-tionilhloridnye_batarei_separator
  материал: agm_steklovolokno
  доля_массы: 0.0009
  оптимальная_структура:
    вариант_id: agm-all-glass
    обоснование_выбора: основной вариант материала agm_steklovolokno
    источник_обоснования: web_search
- часть: часть_litii-tionilhloridnye_batarei_case
  материал: ss_aisi_304
  доля_массы: 0.1958
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_litii-tionilhloridnye_batarei_terminal
  материал: stal_st3
  доля_массы: 0.0033
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7439-93-2
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_anode
- материал: carbon_ptfe
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_cathode
- материал: socl2_lialcl4_electrolit
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_electrolyte
- материал: agm_steklovolokno
  суммарная_доля_массы: 0.0009
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_separator
- материал: ss_aisi_304
  суммарная_доля_массы: 0.1958
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_case
- материал: stal_st3
  суммарная_доля_массы: 0.0033
  источники_частей:
  - часть_litii-tionilhloridnye_batarei_terminal
технологии_частей:
- часть: часть_litii-tionilhloridnye_batarei_anode
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7439-93-2
    роль: обрабатываемый
- часть: часть_litii-tionilhloridnye_batarei_cathode
  технология: pogruzhenie_v_mo-shliker
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1333-86-4
    роль: обрабатываемый
- часть: часть_litii-tionilhloridnye_batarei_electrolyte
  технология: pogruzhenie_v_mo-shliker
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: socl2_lialcl4_electrolit
    роль: обрабатываемый
- часть: часть_litii-tionilhloridnye_batarei_separator
  технология: plazmennaya_aktivatsiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: polypropylene
    роль: обрабатываемый
- часть: часть_litii-tionilhloridnye_batarei_case
  технология: ebw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: обрабатываемый
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.3
  габариты_mm:
    l: 110
    w: 40
    h: 66
  выработка_энергии_W: 0.1
  выработка_тепла_W: 0.05
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.3 — номинал; диапазон 0.05–1.0 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '0.1 — номинал; диапазон 0.001–1 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '0.05 — номинал; диапазон 0.001–0.1 (v6: одно значение — одно свойство)'
  ёмкость_Ач: 19
  V: 3.6
  T_хранения_лет: 20
  источник: Saft LSH20 datasheet
  конфигурация: 3S1P — 3 элемента D последовательно (10.8 В), типовая заводская батарейная
    сборка Li-SOCl2
  габариты_метод: расчёт упаковки 3 элементов D + держатель (см. обоснование_габаритов)
  обоснование_габаритов: огибающая батареи из 3 элементов D в держателе — длина 3×34.2
    + межэлементные зазоры и никелевые шины ≈ 110 мм; ширина 34.2 + рёбра держателя
    ≈ 40 мм; высота 61.5 + изолятор основания и выводы ≈ 66 мм; размеры элемента подтверждены
    datasheets (Tadiran TL-5903 Ø34.0×61.5 99 г; EVE ER34615 Ø33.1×61.5 100 г); проверка
    F15g — Σ V детей 208983 мм³ ≤ 290400/1.15 = 252522 (запас 21 %), оси 110≥34, 40≥34,
    66≥62
метаданные:
  версия_схемы: 11.0
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'web_search'
    url: 'https://www.evlithium.com/li-socl2-battery/eve-er34615-19000mah-li-thionyl-chloride-d-cell.html'
    дата: '2026-11-08'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---
# Изделие: Литий-тионилхлоридные батареи

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter (поля `основные`, `дополнительные`, `материалы_частей` с вложенной `оптимальная_структура`, `технологии_частей`, `дочерние_части`, `масштабируемость`). Тело — повествование, ссылки и mermaid-граф; повторять значения запрещено (F26).

## Описание

Батарея из трёх литий-тионилхлоридных (Li-SOCl₂) bobbin-элементов D-размера, соединённых последовательно (3S1P → 10.8 В, 19 А·ч) — типовая заводская батарейная сборка для метрологических/телематических изделий. Каждый элемент — референс EVE ER34615 / Tadiran TL-5903 (Ø34.0–34.2 × 61.5 мм, 99–100 г): Li-анод-лайнер против стенки стального корпуса, пористый угольный бобин-катод (сажа + PTFE), стекловолоконный сепаратор, электролит LiAlCl₄/SOCl₂, герметичный корпус со стекло-металлическим вводом. Огибающая сборки 110×40×66 мм — три элемента в ряду в держателе.

Полное наименование (как в CSV): `Литий-тионилхлоридные батареи (Li-SOCl₂)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | энергетика | — | синхронизировано с YAML |
| конфигурация батареи | 3S1P (3 элемента D последовательно) | — | типовая заводская сборка Li-SOCl2 |
| габариты батареи | 110×40×66 | mm | расчёт упаковки 3 элементов Ø34.2×61.5 + держатель (обоснование в YAML) |
| масса батареи | 0.3 (0.05–1.0) | kg | 3 × 100 г (элемент) + держатель |
| референс-элемент | EVE ER34615 / Tadiran TL-5903 (D, bobbin) | — | EVE/evlithium, Tadiran |
| номинальное напряжение | 3.6 (элемент) / 10.8 (батарея 3S1P) | В | EVE ER34615; 3×3.6=10.8 |
| ёмкость | 19 | Ач | EVE ER34615 |
| макс. непрерывный разряд | 230 | мА | EVE ER34615 (на элемент) |
| макс. импульсный разряд | 300 | мА | EVE ER34615 (на элемент) |
| масса элемента | 100 | г | EVE ER34615 |
| габариты элемента | Ø33.1–34.2 × 61.5 | мм | EVE ER34615 / Tadiran TL-5903 |
| выработка тепла (номинал, 230 мА) | 0.05 | Вт | расчёт: (U_хол−U_раб)×I |

Тепловой бюджет (F15b): при максимальном непрерывном разряде 230 мА рабочее напряжение
bobbin-элемента ≈ 3.3–3.4 В против ЭДС 3.6 В (пассивация LiCl + омика) → пере-потенциал
≈ 0.22 В → тепло ≈ 0.05 Вт (6 % отдаваемой мощности 0.78 Вт). Импульс 300 мА: ≈ 0.1 Вт
(максимум диапазона). Холостой ход: ≤ 0.001 Вт (саморазряд ≤ 1 %/год). Проверено 2026-11-08,
источник: https://www.evlithium.com/li-socl2-battery/eve-er34615-19000mah-li-thionyl-chloride-d-cell.html

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_litii-tionilhloridnye_batarei_anode` — литий_анод;
- `часть_litii-tionilhloridnye_batarei_cathode` — угольный_катод;
- `часть_litii-tionilhloridnye_batarei_electrolyte` — thionyl_chloride;
- `часть_litii-tionilhloridnye_batarei_separator` — сепаратор;
- `часть_litii-tionilhloridnye_batarei_case` — корпус_нерж;
- `часть_litii-tionilhloridnye_batarei_terminal` — вывод.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `lithium` → [`lithium`](../../../материалы/7439-93-2.md)
- `carbon_ptfe` → [`carbon_ptfe`](../../../материалы/carbon_ptfe.md)
- `socl2_lialcl4_electrolit` → [`socl2_lialcl4_electrolit`](../../../материалы/socl2_lialcl4_electrolit.md)
- `agm_steklovolokno` → [`agm_steklovolokno`](../../../материалы/agm_steklovolokno.md)
- `ss_aisi_304` → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)
- `stal_st3` → [`stal_st3`](../../../материалы/stal_st3.md)

## Принцип работы

Литий-тионилхлоридный (Li-SOCl2) bobbin-элемент D-размера: Li-анод, катод из ацетиленовой
сажи с PTFE, жидкий электролит SOCl2 + LiAlCl4. Ток образуется при восстановлении SOCl2
на углеродном катоде и окислении Li на аноде; разрядный продукт LiCl пассивирует анод
(низкий саморазряд ≤ 1 %/год, срок хранения ≥ 10 лет). Энергоплотность — одна из самых
высоких среди первичных элементов (68.4 Вт·ч для ER34615). Рабочие температуры −55…+85 °C.
В батарее 3S1P три элемента соединены последовательно никелевыми шинами — 3 × 3.6 В = 10.8 В при ёмкости 19 А·ч; межэлементные зазоры изолированы держателем. Источник: EVE ER34615 spec (evlithium.com); https://en.wikipedia.org/wiki/Lithium_battery (проверено 2026-11-08).

## Варианты реализации

- Li-SOCl₂ элементы D/AA и батарейные сборки.
- С католитами разных составов (мощные/энергетические).

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- EVE ER34615 3.6V 19000mAh Li-SOCl2 D-cell spec (230 мА max cont, 300 мА pulse, 100 г, Ø33.1×61.5): https://www.evlithium.com/li-socl2-battery/eve-er34615-19000mah-li-thionyl-chloride-d-cell.html (проверено 2026-11-08)
- Дополнительно: Tenergy/Saft ER34615-класс D bobbin cells (типовые 19 Ач, 3.6 В)
- Tadiran TL-5903/TL-5930 (D, bobbin): Ø34.0×61.5 мм, 99 г, 19 Ач, 230 мА max cont — подтверждение габаритов/массы D-элемента: https://www.crazell.com/product/er34615-3-6v-19ah-size-d-battery-replace-tadiran-tlh-5903tl-5903 (проверено 2026-11-08)
- EVE ER34615 (simpower, 100 г): подтверждение массы элемента 0.1 кг: https://www.simpower.co.nz/product/individual-cells-batteries/lithium-batteries/lithium-thionyl-chloride-batt/3-6v-d-19ah-lithium-thionyl-chloride-er34615-eve/ (проверено 2026-11-08)

## Декомпозиция

```mermaid
graph TD
    izdelie_litii-tionilhloridnye_batarei["izdelie_litii-tionilhloridnye_batarei"]
    n1["часть_litii-tionilhloridnye_batarei_anode"]
    izdelie_litii-tionilhloridnye_batarei --> n1
    n2["часть_litii-tionilhloridnye_batarei_cathode"]
    izdelie_litii-tionilhloridnye_batarei --> n2
    n3["часть_litii-tionilhloridnye_batarei_electrolyte"]
    izdelie_litii-tionilhloridnye_batarei --> n3
    n4["часть_litii-tionilhloridnye_batarei_separator"]
    izdelie_litii-tionilhloridnye_batarei --> n4
    n5["часть_litii-tionilhloridnye_batarei_case"]
    izdelie_litii-tionilhloridnye_batarei --> n5
    n6["часть_litii-tionilhloridnye_batarei_terminal"]
    izdelie_litii-tionilhloridnye_batarei --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Для ии-улучшенной: предок + улучшения + real_check (§12.7).
