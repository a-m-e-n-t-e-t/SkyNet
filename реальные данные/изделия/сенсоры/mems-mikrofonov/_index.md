---
id: izdelie_mems-mikrofonov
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
  - часть_mems-mikrofonov_core
  - часть_mems-mikrofonov_housing
  - часть_mems-mikrofonov_connectors
  - часть_mems-mikrofonov_mounting
материалы_частей:
  - часть: часть_mems-mikrofonov_core
    материал: si
    доля_массы: 0.25
  - часть: часть_mems-mikrofonov_housing
    материал: al_6061-t6
    доля_массы: 0.45
  - часть: часть_mems-mikrofonov_connectors
    материал: poliimid
    доля_массы: 0.15
  - часть: часть_mems-mikrofonov_mounting
    материал: al_6061-t6
    доля_массы: 0.15
наследуемые_материалы:
  - материал: si
    суммарная_доля_массы: 0.25
    источники_частей:
      - часть_mems-mikrofonov_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.6
    источники_частей:
      - часть_mems-mikrofonov_housing
      - часть_mems-mikrofonov_mounting
  - материал: poliimid
    суммарная_доля_массы: 0.15
    источники_частей:
      - часть_mems-mikrofonov_connectors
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
# Изделие: MEMS-микрофонов

## Описание

MEMS-микрофонов

Полное наименование (как в CSV): `MEMS-микрофонов`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_mems-mikrofonov_core` — основной_элемент;
- `часть_mems-mikrofonov_housing` — корпус;
- `часть_mems-mikrofonov_connectors` — разъёмы;
- `часть_mems-mikrofonov_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `poliimid` → [`poliimid`](../../../материалы/poliimid.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_mems-mikrofonov["izdelie_mems-mikrofonov"]
    n1["часть_mems-mikrofonov_core"]
    izdelie_mems-mikrofonov --> n1
    n2["часть_mems-mikrofonov_housing"]
    izdelie_mems-mikrofonov --> n2
    n3["часть_mems-mikrofonov_connectors"]
    izdelie_mems-mikrofonov --> n3
    n4["часть_mems-mikrofonov_mounting"]
    izdelie_mems-mikrofonov --> n4
```
