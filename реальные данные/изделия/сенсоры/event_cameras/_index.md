---
id: izdelie_event_cameras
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
  - часть_event_cameras_core
  - часть_event_cameras_housing
  - часть_event_cameras_connectors
  - часть_event_cameras_mounting
материалы_частей:
  - часть: часть_event_cameras_core
    материал: al_6061-t6
    доля_массы: 0.4
  - часть: часть_event_cameras_housing
    материал: al_6061-t6
    доля_массы: 0.35
  - часть: часть_event_cameras_connectors
    материал: becu
    доля_массы: 0.1
  - часть: часть_event_cameras_mounting
    материал: al_6061-t6
    доля_массы: 0.15
наследуемые_материалы:
  - материал: al_6061-t6
    суммарная_доля_массы: 0.9
    источники_частей:
      - часть_event_cameras_core
      - часть_event_cameras_housing
      - часть_event_cameras_mounting
  - материал: becu
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_event_cameras_connectors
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
# Изделие: event cameras

## Описание

event cameras, DVS

Полное наименование (как в CSV): `event cameras, DVS`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_event_cameras_core` — основной_элемент;
- `часть_event_cameras_housing` — корпус;
- `часть_event_cameras_connectors` — разъёмы;
- `часть_event_cameras_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `becu` → [`becu`](../../../материалы/becu.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_event_cameras["izdelie_event_cameras"]
    n1["часть_event_cameras_core"]
    izdelie_event_cameras --> n1
    n2["часть_event_cameras_housing"]
    izdelie_event_cameras --> n2
    n3["часть_event_cameras_connectors"]
    izdelie_event_cameras --> n3
    n4["часть_event_cameras_mounting"]
    izdelie_event_cameras --> n4
```
