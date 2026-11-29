---
id: izdelie_kaskadnyi_stirling-kriokuler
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
- часть_kaskadnyi_stirling-kriokuler_core
- часть_kaskadnyi_stirling-kriokuler_housing
- часть_kaskadnyi_stirling-kriokuler_connectors
- часть_kaskadnyi_stirling-kriokuler_mounting
материалы_частей:
  - часть: часть_kaskadnyi_stirling-kriokuler_core
    материал: al_6061-t6
    форма: силовые_элементы_конструкций
    доля_массы: 0.5
  - часть: часть_kaskadnyi_stirling-kriokuler_housing
    материал: aluminum
    форма: корпуса_электроники
    доля_массы: 0.41
  - часть: часть_kaskadnyi_stirling-kriokuler_connectors
    материал: becu
    форма: пруток_автоматный_ASTM_B16
    доля_массы: 0.03
  - часть: часть_kaskadnyi_stirling-kriokuler_mounting
    материал: stal_st3
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.06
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
    min: 1.0
    max: 10.0
    nominal: 4.0
  габариты_mm:
    l: 350
    w: 350
    h: 400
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
- часть: часть_kaskadnyi_stirling-kriokuler_core
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_kaskadnyi_stirling-kriokuler_housing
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
      - часть_kaskadnyi_stirling-kriokuler_core
  - материал: aluminum
    форма: корпуса_электроники
    суммарная_доля_массы: 0.41
    источники_частей:
      - часть_kaskadnyi_stirling-kriokuler_housing
  - материал: becu
    форма: пруток_автоматный_ASTM_B16
    суммарная_доля_массы: 0.03
    источники_частей:
      - часть_kaskadnyi_stirling-kriokuler_connectors
  - материал: stal_st3
    форма: крепёж_и_монтажные_плиты
    суммарная_доля_массы: 0.06
    источники_частей:
      - часть_kaskadnyi_stirling-kriokuler_mounting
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
    - 1.0
    - 10.0
    единица: kg
  - имя: холодопроизводительность
    диапазон:
    - 0.6
    - 30
    единица: W
  - имя: температура_охлаждения
    диапазон:
    - 50
    - 80
    единица: K
  пределы:
    max_единиц_в_системе: 50
    min_массы: 1.0
    max_массы: 10.0
    min_темп: 50
    max_темп: 80
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на controller+power supply); типовая установка: Rigid Chill RS100+ cascade
    (132×132×336 mm, 4 kg, 77K); Thales Cryogenics LSF9300 (5 mm cold finger, 600mW-9W
    @ 80K); Stirling Cryogenics SPC-1 (550 kg, 1×0.7×1.65 m)'
  ограничивающие_части:
  - часть_kaskadnyi_stirling-kriokuler_core (helium compressor + cold head — критическая
    точность производства, lifetime >50000h)
  - часть_kaskadnyi_stirling-kriokuler_housing (aluminum + anodizing MIL-A-8625 —
    стандартное производство)
источник_url: https://rigidchill.com/stirling-cryocooler-buying-guide-types-temperature-range-and-pricing
источник_дата: '2026-11-11'
---




# Изделие: каскадный Стирлинг-криокулер

## Описание

каскадный Стирлинг-криокулер (Stirling cooler)

Полное наименование (как в CSV): `каскадный Стирлинг-криокулер (Stirling cooler)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_kaskadnyi_stirling-kriokuler_core` — основной_элемент;
- `часть_kaskadnyi_stirling-kriokuler_housing` — корпус;
- `часть_kaskadnyi_stirling-kriokuler_connectors` — разъёмы;
- `часть_kaskadnyi_stirling-kriokuler_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `al_6061-t6` (форма: силовые_элементы_конструкций) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `aluminum` (форма: корпуса_электроники) → [`aluminum`](../../../материалы/aluminum.md)
- `becu` (форма: пруток_автоматный_ASTM_B16) → [`becu`](../../../материалы/becu.md)
- `stal_st3` (форма: крепёж_и_монтажные_плиты) → [`stal_st3`](../../../материалы/stal_st3.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_kaskadnyi_stirling-kriokuler["izdelie_kaskadnyi_stirling-kriokuler"]
    n1["часть_kaskadnyi_stirling-kriokuler_core"]
    izdelie_kaskadnyi_stirling-kriokuler --> n1
    n2["часть_kaskadnyi_stirling-kriokuler_housing"]
    izdelie_kaskadnyi_stirling-kriokuler --> n2
    n3["часть_kaskadnyi_stirling-kriokuler_connectors"]
    izdelie_kaskadnyi_stirling-kriokuler --> n3
    n4["часть_kaskadnyi_stirling-kriokuler_mounting"]
    izdelie_kaskadnyi_stirling-kriokuler --> n4
```
