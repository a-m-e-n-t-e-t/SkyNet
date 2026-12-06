---
id: izdelie_fleksury_8_diskov_po_0_15_mm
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
- часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov
- часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy
- часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh
материалы_частей:
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov
  материал: spring_steel
  форма: штампованные мембраны
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: spring-steel-ototzhzhennyi
    обоснование_выбора: основной вариант материала spring_steel
    источник_обоснования: web_search
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy
  материал: al_6061-t6
  форма: точёные ступицы
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh
  материал: steel_1045
  форма: крепёж
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
полнота_состава:
  статус: проверено
  источник: 'https://www.lovejoy-inc.com/products/disc-couplings'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: spring_steel
    роль: диски
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: ступицы лёгких серий
  - материал: stal_st3
    роль: ступицы тяжёлых серий
- часть: часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: болты и втулки
scaling_type: количественный
соединители: []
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
наследуемые_материалы:
- материал: spring_steel
  форма: штампованные мембраны
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov
- материал: al_6061-t6
  форма: точёные ступицы
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy
- материал: steel_1045
  форма: крепёж
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh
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
  - имя: количество_дисков
    диапазон:
    - 3
    - 12
    единица: шт
  - имя: толщина_диска_mm
    диапазон:
    - 0.1
    - 0.3
    единица: mm
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.01
    max_массы: 0.5
    min_дисков: 3
    max_дисков: 12
  закон_масштабирования: 'линейный — масса_сборки = N × масса_диска (без overhead);
    типовая установка: Oxford-like flexure bearing (8 дисков × 0.15 мм BeCu, 5mm stroke
    linear compressor/cryocooler, ResearchGate 2026)'
  ограничивающие_части:
  - часть_fleksury_8_diskov_po_0_15_mm_core (BeCu flexure discs 0.15mm — критическая
    точность штамповки)
  - часть_fleksury_8_diskov_po_0_15_mm_housing (aluminum + anodizing — стандартное
    производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://gmteurope.de/en-us/flexible-disc-shaft-coupling-high-precision-alumin-50202020050;
      https://www.indiamart.com/proddetail/metal-beam-style-flexible-disc-coupling-2860025224862.html
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-06'
---

# Изделие: Гибкая дисковая муфта (flexible disc coupling) с пакетом тонких стальных дисков

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Гибкая дисковая муфта (flexible disc coupling) с пакетом тонких стальных дисков. Реальная конструкция подтверждена: гибкие дисковые муфты передают момент через пакет тонких стальных мембран (metal beam style flexible disc coupling — IndiaMART/GTM Europe), компенсируя перекосы; момент 58–100 Нм для малых типоразмеров 5–25 мм. Канон изделия — пакет из 8 дисков по 0,15 мм.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov` — пакет_мембран;
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy` — ступицы;
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh` — крепёж;

## Используемые материалы

- `spring_steel` (форма: штампованные мембраны) → [`spring_steel`](../материалы/spring_steel.md)
- `al_6061-t6` (форма: точёные ступицы) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `steel_1045` (форма: крепёж) → [`steel_1045`](../материалы/steel_1045.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy
- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov

## Принцип работы

Гибкая дисковая муфта (flexible disc coupling) с пакетом тонких стальных дисков: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции дисковой муфты: пакет тонких дисков и фланцевые ступицы — доминанты, крепёж — остальное).

## Варианты реализации

- Гибкие шарниры с разным числом дисков и толщинами.
- Материалы: пружинная сталь, бериллиевая бронза.

## Источники

- Сверка полноты состава (2026-12-06): Lovejoy (disc couplings: «disc packs are manufactured using high grade stainless steel (AISI-301)», исполнения 4/6/8 болтов) + Candy Controls («two aluminum or steel hubs and stainless steel plate springs or disc packs») + Americas Industries (гибкая муфта: алюминиевые ступицы с нерж. стальными дисками): гибкая дисковая муфта — пакет тонких пружинных нерж. дисков (AISI-301-класс), алюминиевые ступицы, стальной крепёж — все 3 части BOM (пакет дисков: spring_steel; ступицы: Al 6061; крепёж: сталь 1045) подтверждены, упущенных материалов нет: https://www.lovejoy-inc.com/products/disc-couplings
- GTM Europe — Flexible disc shaft coupling (high precision, aluminum) — https://gmteurope.de/en-us/flexible-disc-shaft-coupling-high-precision-alumin-50202020050
- IndiaMART — Metal Beam Style Flexible Disc Coupling (bore 25 mm, 100 Nm) — https://www.indiamart.com/proddetail/metal-beam-style-flexible-disc-coupling-2860025224862.html

## Декомпозиция

```mermaid
graph TD
    izdelie_fleksury_8_diskov_po_0_15_mm["izdelie_fleksury_8_diskov_po_0_15_mm"]
    n1["часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov"]
    izdelie_fleksury_8_diskov_po_0_15_mm --> n1
    n2["часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy"]
    izdelie_fleksury_8_diskov_po_0_15_mm --> n2
    n3["часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh"]
    izdelie_fleksury_8_diskov_po_0_15_mm --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->
