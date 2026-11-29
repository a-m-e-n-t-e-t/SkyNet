---
id: izdelie_sensora_volnovogo_fronta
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
  - часть_sensora_volnovogo_fronta_core
  - часть_sensora_volnovogo_fronta_housing
  - часть_sensora_volnovogo_fronta_connectors
  - часть_sensora_volnovogo_fronta_mounting
материалы_частей:
  - часть: часть_sensora_volnovogo_fronta_core
    материал: al_6061-t6
    доля_массы: 0.45
  - часть: часть_sensora_volnovogo_fronta_housing
    материал: al_6061-t6
    доля_массы: 0.35
  - часть: часть_sensora_volnovogo_fronta_connectors
    материал: latun_c36000
    доля_массы: 0.08
  - часть: часть_sensora_volnovogo_fronta_mounting
    материал: al_6061-t6
    доля_массы: 0.12
наследуемые_материалы:
  - материал: al_6061-t6
    суммарная_доля_массы: 0.92
    источники_частей:
      - часть_sensora_volnovogo_fronta_core
      - часть_sensora_volnovogo_fronta_housing
      - часть_sensora_volnovogo_fronta_mounting
  - материал: latun_c36000
    суммарная_доля_массы: 0.08
    источники_частей:
      - часть_sensora_volnovogo_fronta_connectors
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
# Изделие: сенсора волнового фронта

## Описание

сенсора волнового фронта (Шака-Гартмана)

Полное наименование (как в CSV): `сенсора волнового фронта (Шака-Гартмана)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_sensora_volnovogo_fronta_core` — основной_элемент;
- `часть_sensora_volnovogo_fronta_housing` — корпус;
- `часть_sensora_volnovogo_fronta_connectors` — разъёмы;
- `часть_sensora_volnovogo_fronta_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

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
    izdelie_sensora_volnovogo_fronta["izdelie_sensora_volnovogo_fronta"]
    n1["часть_sensora_volnovogo_fronta_core"]
    izdelie_sensora_volnovogo_fronta --> n1
    n2["часть_sensora_volnovogo_fronta_housing"]
    izdelie_sensora_volnovogo_fronta --> n2
    n3["часть_sensora_volnovogo_fronta_connectors"]
    izdelie_sensora_volnovogo_fronta --> n3
    n4["часть_sensora_volnovogo_fronta_mounting"]
    izdelie_sensora_volnovogo_fronta --> n4
```
