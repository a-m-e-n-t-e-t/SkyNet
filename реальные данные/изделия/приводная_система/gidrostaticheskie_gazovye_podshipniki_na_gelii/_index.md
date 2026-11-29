---
id: izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
стандарты: 
  - ISO 9001
исследовательская_группа: various
родитель: null
дочерние_части:
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_core
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_housing
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_connectors
  - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_mounting
материалы_частей:
  - часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_core
    материал: stal_st3
    доля_массы: 0.5
  - часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_housing
    материал: al_6061-t6
    доля_массы: 0.38
  - часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_connectors
    материал: neilon_6_66
    доля_массы: 0.03
  - часть: часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_mounting
    материал: latun_c36000
    доля_массы: 0.09
наследуемые_материалы:
  - материал: stal_st3
    суммарная_доля_массы: 0.5
    источники_частей:
      - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.38
    источники_частей:
      - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_housing
  - материал: neilon_6_66
    суммарная_доля_массы: 0.03
    источники_частей:
      - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_connectors
  - материал: latun_c36000
    суммарная_доля_массы: 0.09
    источники_частей:
      - часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_mounting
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
# Изделие: Гидростатические газовые подшипники на гелии

## Описание

Гидростатические газовые подшипники на гелии

Полное наименование (как в CSV): `Гидростатические газовые подшипники на гелии`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | прочее | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_core` — основной_элемент;
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_housing` — корпус;
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_connectors` — разъёмы;
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `stal_st3` → [`stal_st3`](../../../материалы/stal_st3.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `neilon_6_66` → [`neilon_6_66`](../../../материалы/neilon_6_66.md)
- `latun_c36000` → [`latun_c36000`](../../../материалы/latun_c36000.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii["izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii"]
    n1["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_core"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n1
    n2["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_housing"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n2
    n3["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_connectors"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n3
    n4["часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_mounting"]
    izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii --> n4
```
