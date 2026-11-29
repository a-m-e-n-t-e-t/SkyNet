---
id: izdelie_pezoelektricheskie_mems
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
  - часть_pezoelektricheskie_mems_core
  - часть_pezoelektricheskie_mems_housing
  - часть_pezoelektricheskie_mems_connectors
  - часть_pezoelektricheskie_mems_mounting
материалы_частей:
  - часть: часть_pezoelektricheskie_mems_core
    материал: aln
    доля_массы: 0.25
  - часть: часть_pezoelektricheskie_mems_housing
    материал: al_6061-t6
    доля_массы: 0.45
  - часть: часть_pezoelektricheskie_mems_connectors
    материал: latun_c36000
    доля_массы: 0.15
  - часть: часть_pezoelektricheskie_mems_mounting
    материал: al_6061-t6
    доля_массы: 0.15
наследуемые_материалы:
  - материал: aln
    суммарная_доля_массы: 0.25
    источники_частей:
      - часть_pezoelektricheskie_mems_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.6
    источники_частей:
      - часть_pezoelektricheskie_mems_housing
      - часть_pezoelektricheskie_mems_mounting
  - материал: latun_c36000
    суммарная_доля_массы: 0.15
    источники_частей:
      - часть_pezoelektricheskie_mems_connectors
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
  масса_kg:
          min: 0.05
          max: 5
          nominal: 0.5
  габариты_mm:
          l: 100
          w: 100
          h: 50
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 0.1
          max: 10
          nominal: 2
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: Пьезоэлектрические MEMS

## Описание

Пьезоэлектрические MEMS

Полное наименование (как в CSV): `Пьезоэлектрические MEMS`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_pezoelektricheskie_mems_core` — основной_элемент;
- `часть_pezoelektricheskie_mems_housing` — корпус;
- `часть_pezoelektricheskie_mems_connectors` — разъёмы;
- `часть_pezoelektricheskie_mems_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `aln` → [`aln`](../../../материалы/aln.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `latun_c36000` → [`latun_c36000`](../../../материалы/latun_c36000.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_pezoelektricheskie_mems["izdelie_pezoelektricheskie_mems"]
    n1["часть_pezoelektricheskie_mems_core"]
    izdelie_pezoelektricheskie_mems --> n1
    n2["часть_pezoelektricheskie_mems_housing"]
    izdelie_pezoelektricheskie_mems --> n2
    n3["часть_pezoelektricheskie_mems_connectors"]
    izdelie_pezoelektricheskie_mems --> n3
    n4["часть_pezoelektricheskie_mems_mounting"]
    izdelie_pezoelektricheskie_mems --> n4
```
