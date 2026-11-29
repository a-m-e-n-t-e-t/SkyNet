---
id: izdelie_poristyi_gazovyi_podshipnik_iz_sic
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
  - часть_poristyi_gazovyi_podshipnik_iz_sic_core
  - часть_poristyi_gazovyi_podshipnik_iz_sic_housing
  - часть_poristyi_gazovyi_podshipnik_iz_sic_connectors
  - часть_poristyi_gazovyi_podshipnik_iz_sic_mounting
материалы_частей:
  - часть: часть_poristyi_gazovyi_podshipnik_iz_sic_core
    материал: monokristallicheskogo_sic
    доля_массы: 0.4
  - часть: часть_poristyi_gazovyi_podshipnik_iz_sic_housing
    материал: al_6061-t6
    доля_массы: 0.48
  - часть: часть_poristyi_gazovyi_podshipnik_iz_sic_connectors
    материал: al_6061-t6
    доля_массы: 0.08
  - часть: часть_poristyi_gazovyi_podshipnik_iz_sic_mounting
    материал: ss_aisi_304
    доля_массы: 0.04
наследуемые_материалы:
  - материал: monokristallicheskogo_sic
    суммарная_доля_массы: 0.4
    источники_частей:
      - часть_poristyi_gazovyi_podshipnik_iz_sic_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.56
    источники_частей:
      - часть_poristyi_gazovyi_podshipnik_iz_sic_housing
      - часть_poristyi_gazovyi_podshipnik_iz_sic_connectors
  - материал: ss_aisi_304
    суммарная_доля_массы: 0.04
    источники_частей:
      - часть_poristyi_gazovyi_podshipnik_iz_sic_mounting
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
# Изделие: пористый газовый подшипник из SiC

## Описание

пористый газовый подшипник из SiC (NewWay Air Bearings)

Полное наименование (как в CSV): `пористый газовый подшипник из SiC (NewWay Air Bearings)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_poristyi_gazovyi_podshipnik_iz_sic_core` — основной_элемент;
- `часть_poristyi_gazovyi_podshipnik_iz_sic_housing` — корпус;
- `часть_poristyi_gazovyi_podshipnik_iz_sic_connectors` — разъёмы;
- `часть_poristyi_gazovyi_podshipnik_iz_sic_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `monokristallicheskogo_sic` → [`monokristallicheskogo_sic`](../../../материалы/monokristallicheskogo_sic.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `ss_aisi_304` → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_poristyi_gazovyi_podshipnik_iz_sic["izdelie_poristyi_gazovyi_podshipnik_iz_sic"]
    n1["часть_poristyi_gazovyi_podshipnik_iz_sic_core"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n1
    n2["часть_poristyi_gazovyi_podshipnik_iz_sic_housing"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n2
    n3["часть_poristyi_gazovyi_podshipnik_iz_sic_connectors"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n3
    n4["часть_poristyi_gazovyi_podshipnik_iz_sic_mounting"]
    izdelie_poristyi_gazovyi_podshipnik_iz_sic --> n4
```
