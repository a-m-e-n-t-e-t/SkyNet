---
id: izdelie_akusticheskaya_linza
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
- часть_akusticheskaya_linza_core
- часть_akusticheskaya_linza_housing
- часть_akusticheskaya_linza_connectors
- часть_akusticheskaya_linza_mounting
материалы_частей:
  - часть: часть_akusticheskaya_linza_core
    материал: al_6061-t6
    форма: силовые_элементы_конструкций
    доля_массы: 0.5
  - часть: часть_akusticheskaya_linza_housing
    материал: aluminum
    форма: корпуса_электроники
    доля_массы: 0.35
  - часть: часть_akusticheskaya_linza_connectors
    материал: latun_c36000
    форма: пруток_автоматный_ASTM_B16
    доля_массы: 0.05
  - часть: часть_akusticheskaya_linza_mounting
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.1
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
    l: 200
    w: 200
    h: 150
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
- часть: часть_akusticheskaya_linza_core
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_akusticheskaya_linza_housing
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
      - часть_akusticheskaya_linza_core
  - материал: aluminum
    форма: корпуса_электроники
    суммарная_доля_массы: 0.35
    источники_частей:
      - часть_akusticheskaya_linza_housing
  - материал: latun_c36000
    форма: пруток_автоматный_ASTM_B16
    суммарная_доля_массы: 0.05
    источники_частей:
      - часть_akusticheskaya_linza_connectors
  - материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_akusticheskaya_linza_mounting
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
    - 0.1
    - 5.0
    единица: kg
  - имя: рабочая_частота
    диапазон:
    - 80
    - 1000
    единица: kHz
  пределы:
    max_единиц_в_системе: 50
    min_массы: 0.1
    max_массы: 5.0
    min_частоты: 80
    max_частоты: 1000
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на mounting+electronics); типовая установка: KRISS detachable acoustic
    lens (25 μm resolution); Luneburg metamaterial lens (80 kHz, 3D spherical); HIFU
    trapezoidal-groove metasurface (250-1000 kHz)'
  ограничивающие_части:
  - часть_akusticheskaya_linza_core (metamaterial meta-atoms ~2mm unit cell — критическая
    точность производства)
  - часть_akusticheskaya_linza_housing (aluminum + anodizing MIL-A-8625 — стандартное
    производство)
источник_url: https://www.nature.com/articles/s41598-018-34581-7
источник_дата: '2026-11-11'
---


# Изделие: Акустическая линза

## Описание

Акустическая линза

Полное наименование (как в CSV): `Акустическая линза`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_akusticheskaya_linza_core` — основной_элемент;
- `часть_akusticheskaya_linza_housing` — корпус;
- `часть_akusticheskaya_linza_connectors` — разъёмы;
- `часть_akusticheskaya_linza_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `al_6061-t6` (форма: силовые_элементы_конструкций) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `aluminum` (форма: корпуса_электроники) → [`aluminum`](../../../материалы/aluminum.md)
- `latun_c36000` (форма: пруток_автоматный_ASTM_B16) → [`latun_c36000`](../../../материалы/latun_c36000.md)
- `al_6061-t6` (форма: крепёж_и_монтажные_плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_akusticheskaya_linza["izdelie_akusticheskaya_linza"]
    n1["часть_akusticheskaya_linza_core"]
    izdelie_akusticheskaya_linza --> n1
    n2["часть_akusticheskaya_linza_housing"]
    izdelie_akusticheskaya_linza --> n2
    n3["часть_akusticheskaya_linza_connectors"]
    izdelie_akusticheskaya_linza --> n3
    n4["часть_akusticheskaya_linza_mounting"]
    izdelie_akusticheskaya_linza --> n4
```
