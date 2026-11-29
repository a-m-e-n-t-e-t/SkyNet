---
id: izdelie_dielektricheskie_elastomernye_datchiki
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
стандарты: 
  - ISO 9001
исследовательская_группа: various
родитель: null
дочерние_части:
  - часть_dielektricheskie_elastomernye_datchiki_core
  - часть_dielektricheskie_elastomernye_datchiki_housing
  - часть_dielektricheskie_elastomernye_datchiki_connectors
  - часть_dielektricheskie_elastomernye_datchiki_mounting
материалы_частей:
  - часть: часть_dielektricheskie_elastomernye_datchiki_core
    материал: p_vdf-trfe-cfe
    доля_массы: 0.5
  - часть: часть_dielektricheskie_elastomernye_datchiki_housing
    материал: al_6061-t6
    доля_массы: 0.15
  - часть: часть_dielektricheskie_elastomernye_datchiki_connectors
    материал: latun_c36000
    доля_массы: 0.1
  - часть: часть_dielektricheskie_elastomernye_datchiki_mounting
    материал: uv-absorbing_pmma
    доля_массы: 0.25
наследуемые_материалы:
  - материал: p_vdf-trfe-cfe
    суммарная_доля_массы: 0.5
    источники_частей:
      - часть_dielektricheskie_elastomernye_datchiki_core
  - материал: al_6061-t6
    суммарная_доля_массы: 0.15
    источники_частей:
      - часть_dielektricheskie_elastomernye_datchiki_housing
  - материал: latun_c36000
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_dielektricheskie_elastomernye_datchiki_connectors
  - материал: uv-absorbing_pmma
    суммарная_доля_массы: 0.25
    источники_частей:
      - часть_dielektricheskie_elastomernye_datchiki_mounting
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
# Изделие: диэлектрические эластомерные датчики

## Описание

диэлектрические эластомерные датчики (DES)

Полное наименование (как в CSV): `диэлектрические эластомерные датчики (DES)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | прочее | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_dielektricheskie_elastomernye_datchiki_core` — основной_элемент;
- `часть_dielektricheskie_elastomernye_datchiki_housing` — корпус;
- `часть_dielektricheskie_elastomernye_datchiki_connectors` — разъёмы;
- `часть_dielektricheskie_elastomernye_datchiki_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `p_vdf-trfe-cfe` → [`p_vdf-trfe-cfe`](../../../материалы/p_vdf-trfe-cfe.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `latun_c36000` → [`latun_c36000`](../../../материалы/latun_c36000.md)
- `uv-absorbing_pmma` → [`uv-absorbing_pmma`](../../../материалы/uv-absorbing_pmma.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_dielektricheskie_elastomernye_datchiki["izdelie_dielektricheskie_elastomernye_datchiki"]
    n1["часть_dielektricheskie_elastomernye_datchiki_core"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n1
    n2["часть_dielektricheskie_elastomernye_datchiki_housing"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n2
    n3["часть_dielektricheskie_elastomernye_datchiki_connectors"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n3
    n4["часть_dielektricheskie_elastomernye_datchiki_mounting"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n4
```
