---
id: izdelie_ultrakorotkoimpulsnye_lazery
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
- часть_ultrakorotkoimpulsnye_lazery_core
- часть_ultrakorotkoimpulsnye_lazery_housing
- часть_ultrakorotkoimpulsnye_lazery_connectors
- часть_ultrakorotkoimpulsnye_lazery_mounting
материалы_частей:
  - часть: часть_ultrakorotkoimpulsnye_lazery_core
    материал: al_6061-t6
    форма: силовые_элементы_конструкций
    доля_массы: 0.5
  - часть: часть_ultrakorotkoimpulsnye_lazery_housing
    материал: aluminum
    форма: корпуса_электроники
    доля_массы: 0.405
  - часть: часть_ultrakorotkoimpulsnye_lazery_connectors
    материал: latun_c36000
    доля_массы: 0.025
  - часть: часть_ultrakorotkoimpulsnye_lazery_mounting
    материал: al_6061-t6
    доля_массы: 0.07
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
    l: 800
    w: 400
    h: 200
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
источник: web_search
источник_разбора: веб-верификация
технологии_частей:
- часть: часть_ultrakorotkoimpulsnye_lazery_core
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_ultrakorotkoimpulsnye_lazery_housing
  технология: anodirovanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: aluminum
    роль: обрабатываемый
наследуемые_материалы:
  - материал: al_6061-t6
    форма: силовые_элементы_конструкций
    суммарная_доля_массы: 0.5
    источники_частей:
      - часть_ultrakorotkoimpulsnye_lazery_core
  - материал: aluminum
    форма: корпуса_электроники
    суммарная_доля_массы: 0.405
    источники_частей:
      - часть_ultrakorotkoimpulsnye_lazery_housing
  - материал: latun_c36000
    суммарная_доля_массы: 0.025
    источники_частей:
      - часть_ultrakorotkoimpulsnye_lazery_connectors
  - материал: al_6061-t6
    суммарная_доля_массы: 0.07
    источники_частей:
      - часть_ultrakorotkoimpulsnye_lazery_mounting
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 50
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 50.0
    - 300.0
    единица: kg
  - имя: длина_единицы
    диапазон:
    - 680.0
    - 1247.0
    единица: mm
  пределы:
    max_единиц_в_системе: 50
    min_массы: 50.0
    max_массы: 300.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.05 (5%
    overhead на system integration: chiller, power supply, control unit); типовая
    установка: Trumpf TruMicro 5000 (680×289×1060 mm, 200 kg) или Coherent Astrella
    (1247×792×262 mm, 280 kg)'
  ограничивающие_части:
  - часть_ultrakorotkoimpulsnye_lazery_core (Ti:Sa crystal + pump diodes — критическая
    зависимость от Coherent/Trumpf)
  - часть_ultrakorotkoimpulsnye_lazery_housing (aluminum extrusion + anodizing — стандартное
    производство)
источник_url: https://www.trumpf.com/filestorage/TRUMPF_Master/Products/Lasers/02_Brochures/TRUMPF-short-ultrashort-pulsed-laser-brochure-TruMicro-EN.pdf
источник_дата: '2026-11-11'
---

# Изделие: Ультракороткоимпульсные лазеры

## Описание

Ультракороткоимпульсные лазеры (USPL)

Полное наименование (как в CSV): `Ультракороткоимпульсные лазеры (USPL)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_ultrakorotkoimpulsnye_lazery_core` — основной_элемент;
- `часть_ultrakorotkoimpulsnye_lazery_housing` — корпус;
- `часть_ultrakorotkoimpulsnye_lazery_connectors` — разъёмы;
- `часть_ultrakorotkoimpulsnye_lazery_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `al_6061-t6` (форма: силовые_элементы_конструкций) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `aluminum` (форма: корпуса_электроники) → [`aluminum`](../../../материалы/aluminum.md)
- `latun_c36000` → [`latun_c36000`](../../../материалы/latun_c36000.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_ultrakorotkoimpulsnye_lazery["izdelie_ultrakorotkoimpulsnye_lazery"]
    n1["часть_ultrakorotkoimpulsnye_lazery_core"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n1
    n2["часть_ultrakorotkoimpulsnye_lazery_housing"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n2
    n3["часть_ultrakorotkoimpulsnye_lazery_connectors"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n3
    n4["часть_ultrakorotkoimpulsnye_lazery_mounting"]
    izdelie_ultrakorotkoimpulsnye_lazery --> n4
```
