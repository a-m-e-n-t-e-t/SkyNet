---
id: izdelie_hasel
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
- часть_hasel_paket_meshochkov
- часть_hasel_zhidkii_dielektrik
- часть_hasel_elektrody
- часть_hasel_vysokovoltnyi_istochnik_vyvody
материалы_частей:
- часть: часть_hasel_paket_meshochkov
  материал: pet
  форма: полимерная плёнка
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: pet-аморфный
    обоснование_выбора: основной вариант материала pet
    источник_обоснования: web_search
- часть: часть_hasel_zhidkii_dielektrik
  материал: silikonovoe_maslo
  форма: силиконовое масло
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: silikonovoe_maslo_жидкость
    обоснование_выбора: основной вариант материала silikonovoe_maslo
    источник_обоснования: web_search
- часть: часть_hasel_elektrody
  материал: ionogel
  форма: гелевые слои
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: ionogel-аморфный
    обоснование_выбора: основной вариант материала ionogel
    источник_обоснования: web_search
- часть: часть_hasel_vysokovoltnyi_istochnik_vyvody
  материал: copper
  форма: гибкий провод
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
наследуемые_материалы:
- материал: pet
  форма: полимерная плёнка
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_hasel_paket_meshochkov
- материал: silikonovoe_maslo
  форма: силиконовое масло
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_hasel_zhidkii_dielektrik
- материал: ionogel
  форма: гелевые слои
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_hasel_elektrody
- материал: copper
  форма: гибкий провод
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_hasel_vysokovoltnyi_istochnik_vyvody
технологии_частей:
- часть: часть_hasel_paket_meshochkov
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pet
    роль: плёнка мешочков
- часть: часть_hasel_zhidkii_dielektrik
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ionnaya_zhidkost_emim_tfsi
    роль: ионная жидкость (в ионных HASEL-вариантах)
  - материал: silikonovoe_maslo
    роль: силиконовое масло — класс жидких диэлектриков HASEL
- часть: часть_hasel_elektrody
  технология: gidrofobnoe_pokrytie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ionogel
    роль: ионные гелевые электроды
  - материал: carbon_black
    роль: проводящие композиты
- часть: часть_hasel_vysokovoltnyi_istochnik_vyvody
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: жилы
  - материал: silikon_80_shore_a_steklyannye_mikrosfery
    роль: силиконовая ВН-изоляция
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  пределы:
    min:
      масса_kg: 0.05
    max:
      масса_kg: 50
  закон_масштабирования:
    масса: 'линейный (N × модульный актуатор 0.032 кг: core 0.005 + housing 0.015
      + connectors 0.002 + mounting 0.010)'
    сила: квадратично-напряжённый (Maxwell stress p = ε0εrE²/2, сила ∝ активной площади
      — Rothemund 2020)
  ограничивающие_части:
  - часть: часть_hasel_core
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
  масса_kg: 1
  габариты_mm:
    l: 100
    w: 60
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://www.science.org/doi/10.1126/scirobotics.aar3276; https://www.artimusrobotics.com/post/what-materials-are-used-in-hasel-actuators;
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6662077
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://www.science.org/doi/10.1126/scirobotics.aar3276; https://www.artimusrobotics.com/post/what-materials-are-used-in-hasel-actuators;
      https://pmc.ncbi.nlm.nih.gov/articles/PMC6662077
    дата: '2026-11-29'
  создано: *id001
  обновлено: '2026-11-29'
---

# Изделие: HASEL-актуаторы (Keplinger Group, Peano-HASEL — Science Robotics 2018)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

HASEL-актуаторы (Keplinger Group, Peano-HASEL — Science Robotics 2018). Реальная конструкция подтверждена: Peano-HASEL — серия прямоугольных мешочков (pouches) из гибкой нерастяжимой оболочки, заполненных жидким диэлектриком, с электродами (Kellaris 2018, Science Robotics; Artimus: три базовых компонента — полимерная плёнка-мешочек, жидкий диэлектрик, электроды). Электрическое поле смещает жидкость и даёт линейное сокращение.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_hasel_paket_meshochkov` — оболочка;
- `часть_hasel_zhidkii_dielektrik` — рабочая_жидкость;
- `часть_hasel_elektrody` — электроды;
- `часть_hasel_vysokovoltnyi_istochnik_vyvody` — выводы;

## Используемые материалы

- `pet` (форма: полимерная плёнка) → [`pet`](../../../материалы/pet.md)
- `silikonovoe_maslo` (форма: силиконовое масло) → [`silikonovoe_maslo`](../../../материалы/silikonovoe_maslo.md)
- `ionogel` (форма: гелевые слои) → [`ionogel`](../../../материалы/ionogel.md)
- `copper` (форма: гибкий провод) → [`copper`](../../../материалы/copper.md)

## Принцип работы

HASEL-актуаторы (Keplinger Group, Peano-HASEL — Science Robotics 2018): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции Peano-HASEL: доминирует плёночный пакет с жидким диэлектриком, электроды — заметная доля).

## Источники

- Kellaris et al. 2018 — Peano-HASEL actuators (Science Robotics) — https://www.science.org/doi/10.1126/scirobotics.aar3276
- Artimus Robotics — материалы HASEL (плёнка, жидкий диэлектрик, электроды) — https://www.artimusrobotics.com/post/what-materials-are-used-in-hasel-actuators
- Mitchell et al. 2019 — HASEL toolkit (PMC) — https://pmc.ncbi.nlm.nih.gov/articles/PMC6662077

## Декомпозиция

```mermaid
graph TD
    izdelie_hasel["izdelie_hasel"]
    n1["часть_hasel_paket_meshochkov"]
    izdelie_hasel --> n1
    n2["часть_hasel_zhidkii_dielektrik"]
    izdelie_hasel --> n2
    n3["часть_hasel_elektrody"]
    izdelie_hasel --> n3
    n4["часть_hasel_vysokovoltnyi_istochnik_vyvody"]
    izdelie_hasel --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
