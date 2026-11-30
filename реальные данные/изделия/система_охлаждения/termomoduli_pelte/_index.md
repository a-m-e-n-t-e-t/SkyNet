---
id: izdelie_termomoduli_pelte
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_охлаждения
подтип: модуль_Пельтье
стандарты:
- JEDEC JESD47
исследовательская_группа: marlow_industries
родитель: null
дочерние_части:
- часть_termomoduli_pelte_peltier_couples
- часть_termomoduli_pelte_ceramic_top
- часть_termomoduli_pelte_electrodes
- часть_termomoduli_pelte_solder
- часть_termomoduli_pelte_wires
материалы_частей:
- часть: часть_termomoduli_pelte_peltier_couples
  материал: bi2te3
  форма: модуль_пельтье
  доля_массы: 0.517
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_termomoduli_pelte_ceramic_top
  материал: oksid_alyuminiya
  форма: electronic_substrate
  доля_массы: 0.233
  оптимальная_структура:
    вариант_id: al2o3-spechennaya
    обоснование_выбора: основной вариант материала oksid_alyuminiya
    источник_обоснования: web_search
- часть: часть_termomoduli_pelte_electrodes
  материал: copper
  форма: шины_и_заземление
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_termomoduli_pelte_solder
  материал: splav_sn-pb
  форма: smt_tht_пайка_pcb
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
- часть: часть_termomoduli_pelte_wires
  материал: copper
  форма: шины_и_заземление
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
наследуемые_материалы:
- материал: bi2te3
  форма: модуль_пельтье
  суммарная_доля_массы: 0.517
  источники_частей:
  - часть_termomoduli_pelte_peltier_couples
- материал: oksid_alyuminiya
  форма: electronic_substrate
  суммарная_доля_массы: 0.233
  источники_частей:
  - часть_termomoduli_pelte_ceramic_top
- материал: copper
  форма: шины_и_заземление
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_termomoduli_pelte_electrodes
  - часть_termomoduli_pelte_wires
- материал: splav_sn-pb
  форма: smt_tht_пайка_pcb
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_termomoduli_pelte_solder
технологии_частей:
- часть: часть_termomoduli_pelte_peltier_couples
  технология: vakuumnoe_spekanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: bi2te3
    роль: обрабатываемый
- часть: часть_termomoduli_pelte_ceramic_top
  технология: tape_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: oksid_alyuminiya
    роль: обрабатываемый
- часть: часть_termomoduli_pelte_electrodes
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
- часть: часть_termomoduli_pelte_solder
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: splav_sn-pb
    роль: обрабатываемый
- часть: часть_termomoduli_pelte_wires
  технология: volochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.005
      выработка_тепла_W: 1
    max:
      масса_kg: 0.5
      выработка_тепла_W: 100
  закон_масштабирования:
    масса: ≈ линейный от площади керамических пластин (40×40 мм типовой размер ряда
      10×10…62×62 мм)
    холодопроизводительность: Qc ∝ числу термопар (127 пар при 40×40 мм); Qmax 50
      Вт при ΔT 0 (Marlow TEC)
  ограничивающие_части:
  - часть: часть_termomoduli_pelte_peltier_couples
    причина: ZT≈1 Bi2Te3 задаёт ΔT_max 70 °C и Qc модуля
  - часть: часть_termomoduli_pelte_ceramic_top
    причина: теплопроводность и термостойкость Al2O3-подложки ограничивают плотность
      потока
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
основные:
  масса_kg: 0.05
  габариты_mm:
    l: 55
    w: 42
    h: 4
  выработка_энергии_W: 0
  выработка_тепла_W: 10
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.05 — номинал; диапазон 0.005–0.5 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '10 — номинал; диапазон 1–100 (v6: одно значение — одно свойство)'
  Qmax_W: 50
  dT_max_C: 70
  источник: Marlow Industries TEC
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: термомодули Пельтье

## Описание

термомодули Пельтье

Полное наименование (как в CSV): `термомодули Пельтье`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_termomoduli_pelte_peltier_couples` — термоэлементы;
- `часть_termomoduli_pelte_ceramic_top` — керамика_верх;
- `часть_termomoduli_pelte_electrodes` — электроды;
- `часть_termomoduli_pelte_solder` — припой;
- `часть_termomoduli_pelte_wires` — провода.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `bi2te3` (форма: модуль_пельтье) → [`bi2te3`](../../../материалы/bi2te3.md)
- `oksid_alyuminiya` (форма: electronic_substrate) → [`oksid_alyuminiya`](../../../материалы/oksid_alyuminiya.md)
- `copper` (форма: шины_и_заземление) → [`copper`](../../../материалы/copper.md)
- `splav_sn-pb` (форма: smt_tht_пайка_pcb) → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_termomoduli_pelte["izdelie_termomoduli_pelte"]
    n1["часть_termomoduli_pelte_peltier_couples"]
    izdelie_termomoduli_pelte --> n1
    n2["часть_termomoduli_pelte_ceramic_top"]
    izdelie_termomoduli_pelte --> n2
    n3["часть_termomoduli_pelte_electrodes"]
    izdelie_termomoduli_pelte --> n3
    n4["часть_termomoduli_pelte_solder"]
    izdelie_termomoduli_pelte --> n4
    n5["часть_termomoduli_pelte_wires"]
    izdelie_termomoduli_pelte --> n5
```
