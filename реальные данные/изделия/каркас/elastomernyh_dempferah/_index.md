---
id: izdelie_elastomernyh_dempferah
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: каркас
подтип: прочее
стандарты: 
  - ISO 9001
исследовательская_группа: various
родитель: null
дочерние_части:
  - часть_elastomernyh_dempferah_core
  - часть_elastomernyh_dempferah_housing
  - часть_elastomernyh_dempferah_connectors
  - часть_elastomernyh_dempferah_mounting
материалы_частей:
  - часть: часть_elastomernyh_dempferah_core
    материал: silikon_40_50_shore_a
    доля_массы: 0.55
  - часть: часть_elastomernyh_dempferah_housing
    материал: al_6061-t6
    доля_массы: 0.25
  - часть: часть_elastomernyh_dempferah_connectors
    материал: becu
    доля_массы: 0.02
  - часть: часть_elastomernyh_dempferah_mounting
    материал: stal_st3
    доля_массы: 0.18
наследуемые_материалы:
  - материал: silikon_40_50_shore_a
    суммарная_доля_массы: 0.55
    источники_частей:
      - часть_elastomernyh_dempferah_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.25
    источники_частей:
      - часть_elastomernyh_dempferah_housing
  - материал: becu
    суммарная_доля_массы: 0.02
    источники_частей:
      - часть_elastomernyh_dempferah_connectors
  - материал: stal_st3
    суммарная_доля_массы: 0.18
    источники_частей:
      - часть_elastomernyh_dempferah_mounting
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
          min: 0.1
          max: 100
          nominal: 5
  габариты_mm:
          l: 200
          w: 200
          h: 50
  выработка_энергии_W:
          min: 0
          max: 100
          nominal: 0
  выработка_тепла_W:
          min: 0
          max: 100
          nominal: 1
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: эластомерных демпферах

## Описание

эластомерных демпферах

Полное наименование (как в CSV): `эластомерных демпферах`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | прочее | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_elastomernyh_dempferah_core` — основной_элемент;
- `часть_elastomernyh_dempferah_housing` — корпус;
- `часть_elastomernyh_dempferah_connectors` — разъёмы;
- `часть_elastomernyh_dempferah_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `silikon_40_50_shore_a` → [`silikon_40_50_shore_a`](../../../материалы/silikon_40_50_shore_a.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `becu` → [`becu`](../../../материалы/becu.md)
- `stal_st3` → [`stal_st3`](../../../материалы/stal_st3.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_elastomernyh_dempferah["izdelie_elastomernyh_dempferah"]
    n1["часть_elastomernyh_dempferah_core"]
    izdelie_elastomernyh_dempferah --> n1
    n2["часть_elastomernyh_dempferah_housing"]
    izdelie_elastomernyh_dempferah --> n2
    n3["часть_elastomernyh_dempferah_connectors"]
    izdelie_elastomernyh_dempferah --> n3
    n4["часть_elastomernyh_dempferah_mounting"]
    izdelie_elastomernyh_dempferah --> n4
```
