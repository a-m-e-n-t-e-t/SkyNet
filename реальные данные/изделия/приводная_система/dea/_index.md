---
id: izdelie_dea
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
- часть_dea_elastomernaya_membrana
- часть_dea_podatlivye_elektrody
- часть_dea_zhestkaya_rama
- часть_dea_vysokovoltnye_vyvody
материалы_частей:
- часть: часть_dea_elastomernaya_membrana
  материал: elastomernaya_matritsa
  форма: предрастянутая плёнка
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: elastomer-silicone
    обоснование_выбора: основной вариант материала elastomernaya_matritsa
    источник_обоснования: web_search
- часть: часть_dea_podatlivye_elektrody
  материал: carbon_black
  форма: паста
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: acetylene-black
    обоснование_выбора: основной вариант материала carbon_black
    источник_обоснования: web_search
- часть: часть_dea_zhestkaya_rama
  материал: al_6061-t6
  форма: фрезерованные профильные детали
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_dea_vysokovoltnye_vyvody
  материал: copper
  форма: гибкий провод
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
технологии_частей:
- часть: часть_dea_podatlivye_elektrody
  технология: gidrofobnoe_pokrytie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: carbon_black
    роль: проводящая фаза смазки
  - материал: silikon_80_shore_a_steklyannye_mikrosfery
    роль: связующее смазки
- часть: часть_dea_zhestkaya_rama
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: рама
  - материал: tedlar_pet
    роль: акриловый аналог рамы (PMMA)
- часть: часть_dea_vysokovoltnye_vyvody
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: жилы выводов
  - материал: silikon_80_shore_a_steklyannye_mikrosfery
    роль: силиконовая изоляция ВН
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.08
  габариты_mm:
    l: 93
    w: 93
    h: 51
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: elastomernaya_matritsa
  форма: предрастянутая плёнка
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_dea_elastomernaya_membrana
- материал: carbon_black
  форма: паста
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_dea_podatlivye_elektrody
- материал: al_6061-t6
  форма: фрезерованные профильные детали
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_dea_zhestkaya_rama
- материал: copper
  форма: гибкий провод
  суммарная_доля_массы: 0.07
  источники_частей:
  - часть_dea_vysokovoltnye_vyvody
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
    - 0.05
    - 0.5
    единица: kg
  - имя: напряжение_управления
    диапазон:
    - 1500
    - 5000
    единица: V
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.05
    max_массы: 0.5
    min_напряжения: 1500
    max_напряжения: 5000
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы (soft actuator,
    no overhead); типовая установка: rolled DEA (6 mm dia × 21 mm, 1.7 g, 2.5 kV,
    PMC9656233); planar DEA 85×85×45 mm 80g (Danfoss PolyPower 80μm ELASTOSIL Film
    2030); prototype 43×37×27 mm 2.7 g (ScienceDirect 2024)'
  ограничивающие_части:
  - часть_dea_core (DE membrane VHB/ELASTOSIL Film 2030 + complying electrodes — критическая
    точность производства)
  - часть_dea_housing (aluminum frame 80×80 mm + anodizing — стандартное производство)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182; https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2021.672154/full;
      https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: Диэлектрический эластомерный актуатор (DEA): предрастянутая мембрана VHB 4910 в раме

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Диэлектрический эластомерный актуатор (DEA): предрастянутая мембрана VHB 4910 в раме. Реальная конструкция подтверждена: идеальная DEA-система — предрастянутая эластомерная плёнка на жёсткой раме, обе поверхности покрыты податливыми электродами (SPE/ Wiley); VHB 4910 с углеродной смазкой на обеих сторонах, активная область Ø12 мм (ResearchGate); мембрана равномерно биаксиально предрастягивается между парой поддерживающих кольцевых рам Ø60 мм (Liu 2021, Frontiers).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_dea_elastomernaya_membrana` — эластомерная_мембрана;
- `часть_dea_podatlivye_elektrody` — электроды;
- `часть_dea_zhestkaya_rama` — рама;
- `часть_dea_vysokovoltnye_vyvody` — выводы;

## Используемые материалы

- `elastomernaya_matritsa` (форма: предрастянутая плёнка) → [`elastomernaya_matritsa`](../../../материалы/elastomernaya_matritsa.md)
- `carbon_black` (форма: паста) → [`carbon_black`](../../../материалы/carbon_black.md)
- `al_6061-t6` (форма: фрезерованные профильные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `copper` (форма: гибкий провод) → [`copper`](../../../материалы/copper.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: dea_vysokovoltnye_vyvody
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: dea_zhestkaya_rama
- [`gidrofobnoe_pokrytie`](../../../технологии/gidrofobnoe_pokrytie.md) — части: dea_podatlivye_elektrody

## Принцип работы

Диэлектрический эластомерный актуатор (DEA): предрастянутая мембрана VHB 4910 в раме: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции рамочного DEA 80×80 мм (VHB-мембрана с обкладками в зажимной раме): мембрана и рама — доминанты, электроды и выводы — малые доли).

## Источники

- SPE Wiley — DEA: pre-strained film on rigid frame, compliant electrodes — https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182
- Frontiers — DEA VHB 4910 (bi-axial prestretch между рамами Ø60 мм) — https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2021.672154/full
- Kofod 2001 — VHB 4910 actuators (Riso report) — https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_dea["izdelie_dea"]
    n1["часть_dea_elastomernaya_membrana"]
    izdelie_dea --> n1
    n2["часть_dea_podatlivye_elektrody"]
    izdelie_dea --> n2
    n3["часть_dea_zhestkaya_rama"]
    izdelie_dea --> n3
    n4["часть_dea_vysokovoltnye_vyvody"]
    izdelie_dea --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
