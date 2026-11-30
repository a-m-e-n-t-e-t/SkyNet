---
id: material_provodnikovaya_nanoreshetka
тип: материал
химический_состав: 'Проводниковая нанорешётка: MXene Ti₃C₂Tx (основа ~45 % массы) + Al-каркас (~27 %) + соединители/изоляция'
структурные_варианты:
- id: provodnikovaya_nanoreshetka-не-определён
  вариант: не_определён
  основной: да
  существует: да
  описание: 'базовая форма (кристаллическая_структура: не_определён); поля варианта — заполнить при верификации'

класс: композит                 # уточнено: нанорешётка = проводящая сетка в матрице                    # нормализовано по enum §12.3 (не был указан)
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: прочее
подтип: прочее
стандарты:
  - ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
  - часть_provodnikovaya_nanoreshetka_core
  - часть_provodnikovaya_nanoreshetka_housing
  - часть_provodnikovaya_nanoreshetka_connectors
  - часть_provodnikovaya_nanoreshetka_mounting
материалы_частей:
  - часть: часть_provodnikovaya_nanoreshetka_core
    материал: mxene
    доля_массы: 0.45
  - часть: часть_provodnikovaya_nanoreshetka_housing
    материал: aluminum
    доля_массы: 0.27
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
дополнительные:
  примечание_масса_kg: '5 — номинал; диапазон 0.1–100 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '0 — номинал; диапазон 0–100 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '1 — номинал; диапазон 0–100 (v6: одно значение — одно свойство)'
  цена_usd: null
источник_разбора: пользовательский ввод
метаданные:
  версия_схемы: 10.1
  версия_данных: 'реальная'
  реальность: реальный
  доступность_tlr: 9
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'пользовательский_ввод'
    разбор: 'пользовательский ввод'
  создано: '2026-11-03'
  обновлено: '2026-11-30'
---
# provodnikovaya_nanoreshetka

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Цена (`экономика.цена_usd_kg`) указывается для каждого структурного варианта отдельно —
> моно- и поликристаллические формы, волокно/плёнка/порошок одного материала стоят по-разному.

## Описание

Проводниковая нанорешётка (Al, шаг 200 нм, высота 500 нм) на сапфировой подложке

Полное наименование (как в CSV): `Проводниковая нанорешётка (Al, шаг 200 нм, высота 500 нм) на сапфировой подложке`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | прочее | — | canon |
| подтип | прочее | — | canon |
| масса | 0.1–100 (номинал 5) | kg | canon |
| габариты (Д×Ш×В) | 200×200×50 | mm | canon |
| выработка энергии | 0–100 | W | canon |
| выработка тепла | 0–100 | W | canon |
| тип узла | материал | — | canon |
| уровень_номер | 1 | — | canon |


## Принцип работы

Требует описания на основе инженерного анализа.

## Состав

Изделие верхнего уровня. Дочерние части не указаны (требуется декомпозиция).

## Используемые материалы

- `mxene` → [`mxene`](../материалы/mxene.md)
- `aluminum` → [`aluminum`](../материалы/aluminum.md)


## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_provodnikovaya_nanoreshetka["izdelie_provodnikovaya_nanoreshetka"]
    ______provodnikovaya_nanoreshetka_core["часть_provodnikovaya_nanoreshetka_core"]
    izdelie_provodnikovaya_nanoreshetka --> ______provodnikovaya_nanoreshetka_core
    ______provodnikovaya_nanoreshetka_housing["часть_provodnikovaya_nanoreshetka_housing"]
    izdelie_provodnikovaya_nanoreshetka --> ______provodnikovaya_nanoreshetka_housing
    ______provodnikovaya_nanoreshetka_connectors["часть_provodnikovaya_nanoreshetka_connectors"]
    izdelie_provodnikovaya_nanoreshetka --> ______provodnikovaya_nanoreshetka_connectors
    ______provodnikovaya_nanoreshetka_mounting["часть_provodnikovaya_nanoreshetka_mounting"]
    izdelie_provodnikovaya_nanoreshetka --> ______provodnikovaya_nanoreshetka_mounting
```
