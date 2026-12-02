---
id: izdelie_reshetchatyi_karkas
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: каркас
подтип: прочее
стандарты:
- ASTM A36
- ISO 630
исследовательская_группа: group_boeing_lockheed
родитель: null
дочерние_части:
- часть_reshetchatyi_karkas_obshivka
- часть_reshetchatyi_karkas_reshetka_reber
- часть_reshetchatyi_karkas_uzly_soedineniya
материалы_частей:
- часть: часть_reshetchatyi_karkas_obshivka
  материал: al_6061-t6
  форма: лист
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_reshetchatyi_karkas_reshetka_reber
  материал: al_6061-t6
  форма: фрезерованные рёбра из плиты
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_reshetchatyi_karkas_uzly_soedineniya
  материал: al_6061-t6
  форма: фрезерованные вставки
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 50
  габариты_mm:
    l: 530
    w: 500
    h: 500
  выработка_энергии_W: 0
  выработка_тепла_W: 0.1
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_reshetchatyi_karkas_obshivka
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: алюминиевая обшивка
  - материал: carbon_fiber_composite
    роль: композитные исполнения (AFP — Addcomposites)
- часть: часть_reshetchatyi_karkas_reshetka_reber
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: рёбра
- часть: часть_reshetchatyi_karkas_uzly_soedineniya
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: узлы
  - материал: ti-6al-4v
    роль: высоконагруженные узлы
наследуемые_материалы:
- материал: al_6061-t6
  форма: лист
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_reshetchatyi_karkas_obshivka
- материал: al_6061-t6
  форма: фрезерованные рёбра из плиты
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_reshetchatyi_karkas_reshetka_reber
- материал: al_6061-t6
  форма: фрезерованные вставки
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_reshetchatyi_karkas_uzly_soedineniya
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 1000
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.5
    - 50.0
    единица: kg
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.5
    max_массы: 50.0
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    lattice frame (stal_st3 + aluminum, промышленный каркас)'
  ограничивающие_части:
  - часть_reshetchatyi_karkas_core (stal_st3 lattice structure — критическая сварная
    конструкция)
  - часть_reshetchatyi_karkas_housing (aluminum + anodizing — стандартное производство)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://en.wikipedia.org/wiki/Isogrid; https://ntrs.nasa.gov/citations/19730011184;
      https://ntrs.nasa.gov/api/citations/19720025227/downloads/19720025227.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: Решётчатый каркас (isogrid-панель: тонкая обшивка с решётчатым подкреплением)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Решётчатый каркас (isogrid-панель: тонкая обшивка с решётчатым подкреплением). Реальная конструкция подтверждена: isogrid — тонкая обшивка, подкреплённая треугольной (изотропной) решёткой рёбер (Wikipedia: thin skin reinforced by a lattice structure; NASA Isogrid Design Handbook 1973); применена на баках Delta (isogrid tank, ~50 % эффективнее вафельной — NASA NTRS Knighton 1972). Внуки заглушки (стрингеры/диафрагмы/фиттинги) поглощены реальными узлами каркаса.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_reshetchatyi_karkas_obshivka` — обшивка;
- `часть_reshetchatyi_karkas_reshetka_reber` — решётка;
- `часть_reshetchatyi_karkas_uzly_soedineniya` — фитинги;

## Используемые материалы

- `al_6061-t6` (форма: лист) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные рёбра из плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные вставки) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: reshetchatyi_karkas_obshivka, reshetchatyi_karkas_reshetka_reber, reshetchatyi_karkas_uzly_soedineniya

## Принцип работы

Решётчатый каркас (isogrid-панель: тонкая обшивка с решётчатым подкреплением): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции isogrid (NASA: обшивка + рёбра решётки): обшивка и рёбра — доминанты; внуки заглушки _core (стрингеры, диафрагмы, фиттинги) покрыты частями).

## Источники

- Wikipedia — Isogrid (thin skin + lattice) — https://en.wikipedia.org/wiki/Isogrid
- NASA NTRS — Isogrid Design Handbook — https://ntrs.nasa.gov/citations/19730011184
- NASA NTRS — Delta isogrid tank (Knighton 1972) — https://ntrs.nasa.gov/api/citations/19720025227/downloads/19720025227.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_reshetchatyi_karkas["izdelie_reshetchatyi_karkas"]
    n1["часть_reshetchatyi_karkas_obshivka"]
    izdelie_reshetchatyi_karkas --> n1
    n2["часть_reshetchatyi_karkas_reshetka_reber"]
    izdelie_reshetchatyi_karkas --> n2
    n3["часть_reshetchatyi_karkas_uzly_soedineniya"]
    izdelie_reshetchatyi_karkas --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
