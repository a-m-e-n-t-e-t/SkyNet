---
id: izdelie_3d-pechatnye_dea
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
стандарты:
- IEC 60034
- ISO 1940
исследовательская_группа: maxon_faulhaber
родитель: null
дочерние_части:
- часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana
- часть_3d-pechatnye_dea_3d-pechatnye_elektrody
- часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie
материалы_частей:
- часть: часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana
  материал: silikon_20_30_shore_a
  форма: напечатанная мембрана
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: silikon_20_30_shore_a_аморфный
    обоснование_выбора: основной вариант материала silikon_20_30_shore_a
    источник_обоснования: web_search
- часть: часть_3d-pechatnye_dea_3d-pechatnye_elektrody
  материал: carbon_black
  форма: паста для печати
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: acetylene-black
    обоснование_выбора: основной вариант материала carbon_black
    источник_обоснования: web_search
- часть: часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie
  материал: neilon_6_66
  форма: FDM-деталь
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
технологии_частей:
- часть: часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana
  технология: 3d_pechat_silikona
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: silikon_20_30_shore_a
    роль: печатный диэлектрик
- часть: часть_3d-pechatnye_dea_3d-pechatnye_elektrody
  технология: 3d_pechat_silikona
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: carbon_black
    роль: проводящая фаза
  - материал: silikon_20_30_shore_a
    роль: эластомерная матрица электрода
- часть: часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie
  технология: 3d_pechat_silikona
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: neilon_6_66
    роль: печатный корпус
  - материал: silikon_40_50_shore_a
    роль: эластомерные демпферы рамы
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 150
    w: 90
    h: 85
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: silikon_20_30_shore_a
  форма: напечатанная мембрана
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana
- материал: carbon_black
  форма: паста для печати
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_3d-pechatnye_dea_3d-pechatnye_elektrody
- материал: neilon_6_66
  форма: FDM-деталь
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 100
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.01
    - 0.5
    единица: kg
  - имя: напряжение_управления
    диапазон:
    - 1000
    - 5000
    единица: V
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.01
    max_массы: 0.5
    min_напряжения: 1000
    max_напряжения: 5000
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы (3D-printed
    DEA soft actuator); типовая установка: 3D-printed DEA (silicone 40-50 Shore A
    + nylon 6/66 housing, 1-5 kV, 3D printing manufacturing)'
  ограничивающие_части:
  - часть_3d-pechatnye_dea_core (3D-printed silicone DEA membrane — критическая точность
    производства)
  - часть_3d-pechatnye_dea_housing (nylon 6/66 housing — стандартное производство)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182; https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: 3D-печатные DEA (печатные силиконовые диэлектрические актуаторы)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

3D-печатные DEA (печатные силиконовые диэлектрические актуаторы). Класс полностью 3D-печатных DEA: послойная печать силиконовой мембраны и податливых электродов (вместо предрастянутой VHB — мягкие силиконы, напечатанные DIW/струйной печатью). Конструктивные принципы те же DEA (SPE/Wiley; Kofod), но материал — печатный силикон, а электроды — проводящие композиты.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana` — эластомерная_мембрана;
- `часть_3d-pechatnye_dea_3d-pechatnye_elektrody` — электроды;
- `часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie` — корпус;

## Используемые материалы

- `silikon_20_30_shore_a` (форма: напечатанная мембрана) → [`silikon_20_30_shore_a`](../../../материалы/silikon_20_30_shore_a.md)
- `carbon_black` (форма: паста для печати) → [`carbon_black`](../../../материалы/carbon_black.md)
- `neilon_6_66` (форма: FDM-деталь) → [`neilon_6_66`](../../../материалы/neilon_6_66.md)

## Используемые технологии

- [`3d_pechat_silikona`](../../../технологии/3d_pechat_silikona.md) — части: 3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana, 3d-pechatnye_dea_3d-pechatnye_elektrody, 3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie

## Принцип работы

3D-печатные DEA (печатные силиконовые диэлектрические актуаторы): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции полностью печатного DEA: силиконовые слои — доминанта, печатные электроды и рамка — остальное).

## Варианты реализации

- Печатные DEA разной геометрии (стек/плоские).
- Материалы: силикон PU-классы (марки эластомеров).

## Источники

- SPE Wiley — DEA system (pre-strained film, compliant electrodes) — https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182
- Kofod 2001 — DEA actuators (Riso) — https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_3d-pechatnye_dea["izdelie_3d-pechatnye_dea"]
    n1["часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana"]
    izdelie_3d-pechatnye_dea --> n1
    n2["часть_3d-pechatnye_dea_3d-pechatnye_elektrody"]
    izdelie_3d-pechatnye_dea --> n2
    n3["часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie"]
    izdelie_3d-pechatnye_dea --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
