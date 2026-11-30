---
id: izdelie_reversivnye_pelte
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_охлаждения
подтип: реверсивный_модуль_Пельтье
стандарты:
- JEDEC JESD47
исследовательская_группа: group_ferrotec
родитель: null
дочерние_части:
- часть_reversivnye_pelte_peltier_couples
- часть_reversivnye_pelte_ceramic_top
- часть_reversivnye_pelte_electrodes
- часть_reversivnye_pelte_solder
материалы_частей:
- часть: часть_reversivnye_pelte_peltier_couples
  материал: bi2te3
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_reversivnye_pelte_ceramic_top
  материал: oksid_alyuminiya
  доля_массы: 0.28
  оптимальная_структура:
    вариант_id: al2o3-spechennaya
    обоснование_выбора: основной вариант материала oksid_alyuminiya
    источник_обоснования: web_search
- часть: часть_reversivnye_pelte_electrodes
  материал: copper
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_reversivnye_pelte_solder
  материал: splav_sn-pb
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
наследуемые_материалы:
- материал: bi2te3
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_reversivnye_pelte_peltier_couples
- материал: oksid_alyuminiya
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_reversivnye_pelte_ceramic_top
- материал: copper
  суммарная_доля_массы: 0.16
  источники_частей:
  - часть_reversivnye_pelte_electrodes
- материал: splav_sn-pb
  суммарная_доля_массы: 0.16
  источники_частей:
  - часть_reversivnye_pelte_solder
технологии_частей:
- часть: часть_reversivnye_pelte_peltier_couples
  технология: vakuumnoe_spekanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: bi2te3
    роль: обрабатываемый
- часть: часть_reversivnye_pelte_ceramic_top
  технология: tape_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: oksid_alyuminiya
    роль: обрабатываемый
- часть: часть_reversivnye_pelte_electrodes
  технология: galvanika
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
- часть: часть_reversivnye_pelte_solder
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: splav_sn-pb
    роль: соединяемый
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
    l: 40
    w: 40
    h: 4
  выработка_энергии_W: 0
  выработка_тепла_W: 10
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.05 — номинал; диапазон 0.005–0.5 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '10 — номинал; диапазон 1–100 (v6: одно значение — одно свойство)'
  Qmax_W: 100
  источник: Ferrotec 9500 series
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: Реверсивные Пельтье

## Описание

Реверсивные Пельтье

Полное наименование (как в CSV): `Реверсивные Пельтье`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_reversivnye_pelte_peltier_couples` — термоэлементы;
- `часть_reversivnye_pelte_ceramic_top` — керамика_верх;
- `часть_reversivnye_pelte_electrodes` — электроды;
- `часть_reversivnye_pelte_solder` — припой.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `bi2te3` → [`bi2te3`](../../../материалы/bi2te3.md)
- `oksid_alyuminiya` → [`oksid_alyuminiya`](../../../материалы/oksid_alyuminiya.md)
- `copper` → [`copper`](../../../материалы/copper.md)
- `splav_sn-pb` → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_reversivnye_pelte["izdelie_reversivnye_pelte"]
    n1["часть_reversivnye_pelte_peltier_couples"]
    izdelie_reversivnye_pelte --> n1
    n2["часть_reversivnye_pelte_ceramic_top"]
    izdelie_reversivnye_pelte --> n2
    n3["часть_reversivnye_pelte_electrodes"]
    izdelie_reversivnye_pelte --> n3
    n4["часть_reversivnye_pelte_solder"]
    izdelie_reversivnye_pelte --> n4
```
