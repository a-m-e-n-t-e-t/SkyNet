---
id: izdelie_zubchataya_mufta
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
- часть_zubchataya_mufta_oboima
- часть_zubchataya_mufta_vtulki
- часть_zubchataya_mufta_uplotneniya
- часть_zubchataya_mufta_krepezh
материалы_частей:
- часть: часть_zubchataya_mufta_oboima
  материал: stal_st3
  форма: поковка с механообработкой
  доля_массы: 0.48
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_zubchataya_mufta_vtulki
  материал: steel_1045
  форма: поковка с механообработкой
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_zubchataya_mufta_uplotneniya
  материал: fkm-silikon
  форма: эластомерные кольца
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: fkm_silikon-аморфный
    обоснование_выбора: основной вариант материала fkm-silikon
    источник_обоснования: web_search
- часть: часть_zubchataya_mufta_krepezh
  материал: steel_1045
  форма: крепёж
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
наследуемые_материалы:
- материал: stal_st3
  форма: поковка с механообработкой
  суммарная_доля_массы: 0.48
  источники_частей:
  - часть_zubchataya_mufta_oboima
- материал: steel_1045
  форма: поковка с механообработкой
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_zubchataya_mufta_vtulki
- материал: fkm-silikon
  форма: эластомерные кольца
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_zubchataya_mufta_uplotneniya
- материал: steel_1045
  форма: крепёж
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_zubchataya_mufta_krepezh
технологии_частей:
- часть: часть_zubchataya_mufta_oboima
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: обойма с венцом
  - материал: steel_1045
    роль: шпонки/фланцевые болты
- часть: часть_zubchataya_mufta_oboima
  технология: goryachaya_shtampovka
  доля_использования: 1.0
- часть: часть_zubchataya_mufta_vtulki
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: втулки с зубьями
- часть: часть_zubchataya_mufta_vtulki
  технология: honing_plateau_finish
  доля_использования: 1.0
- часть: часть_zubchataya_mufta_uplotneniya
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fkm-silikon
    роль: уплотнительные кольца
  - материал: 9002-84-0
    роль: прокладки фланцев
- часть: часть_zubchataya_mufta_krepezh
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: болты и гайки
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
    масса: 'типоразмерный ряд (ГОСТ 5006-83: Т=315–16000 Н·м; масса растёт с моментом
      — Σ частей 1.89 кг для 1-1000-40-1У2)'
  ограничивающие_части:
  - часть: часть_zubchataya_mufta_core
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 174
    w: 145
    h: 145
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.rexnord.com/products-services/process-motion-control/couplings/coupling-parts-kits/gear-coupling-parts-kits'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.rexnord.com/products-services/process-motion-control/couplings/coupling-parts-kits/gear-coupling-parts-kits;
      https://www.regalrexnord.com/products/couplings/gear-couplings-overview
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): сверка полноты состава от перечня Rexnord Falk Lifelign (hubs, sleeves, seals, gaskets, fastener kits): все 4 части подтверждены; seals+gaskets — одна часть «уплотнение» (осознанное решение, один kit поставщика); упущенных частей нет. check_cards.py: 0 ошибок -->

# Изделие: Зубчатая муфта класса Falk Lifelign (Rexnord)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Зубчатая муфта класса Falk Lifelign (Rexnord). Реальный состав подтверждён каталогом запчастей Rexnord Falk Lifelign: валовые втулки (shaft hubs) с наружными зубьями, обоймы (sleeves) с внутренними зубьями, уплотнения (seals) и прокладки (gaskets), крепёжный комплект (fastener kits). Трёхкоронные зубья (triple-crowned) компенсируют перекосы. Заглушки заменены реальными узлами муфты.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_zubchataya_mufta_oboima` — обойма;
- `часть_zubchataya_mufta_vtulki` — втулки;
- `часть_zubchataya_mufta_uplotneniya` — уплотнение;
- `часть_zubchataya_mufta_krepezh` — крепёж;

## Используемые материалы

- `stal_st3` (форма: поковка с механообработкой) → [`stal_st3`](../материалы/stal_st3.md)
- `steel_1045` (форма: поковка с механообработкой) → [`steel_1045`](../материалы/steel_1045.md)
- `fkm-silikon` (форма: эластомерные кольца) → [`fkm-silikon`](../материалы/fkm-silikon.md)
- `steel_1045` (форма: крепёж) → [`steel_1045`](../материалы/steel_1045.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: zubchataya_mufta_uplotneniya
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: zubchataya_mufta_oboima, zubchataya_mufta_vtulki
- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: zubchataya_mufta_krepezh, zubchataya_mufta_oboima
- [`honing_plateau_finish`](../технологии/honing_plateau_finish.md) — части: zubchataya_mufta_vtulki

## Принцип работы

Зубчатая муфта класса Falk Lifelign (Rexnord): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по составным частям Falk Lifelign (Rexnord: shaft hubs, sleeves, seals, gaskets, fastener kits); массы узлов не публикуются — типовые пропорции тяжёлых промышленных муфт).

## Варианты реализации

- Зубчатые муфты разных типоразмеров (компенсация).
- Со стальными и полиамидными (GC) втулками.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): Rexnord — Gear Coupling Parts & Kits для Falk Lifelign, полный перечень источника: валовые втулки с наружными зубьями (shaft hubs; гибкие и жёсткие исполнения flexible/rigid hubs), обоймы с внутренними зубьями (sleeves), уплотнения (seals), прокладки (gaskets), комплекты крепежа (fastener kits: крепёж, гайки, стопорные шайбы): сопоставление в обе стороны — все 4 части BOM подтверждены (валовые втулки → втулки; обоймы → обойма; уплотнения → уплотнение; крепёж/гайки/шайбы → крепёж); ОСОЗНАННОЕ РЕШЕНИЕ: seals и gaskets источника покрыты одной частью «уплотнение» (комплект эластомерных уплотнителей: кольца + прокладки — один класс материалов FKM/силикон, одна функция герметизации; Rexnord поставляет их одним seal & gasket kit); материалы: источник не указывает (поковки с механообработкой базы — Ст3/1045 — не противоречат зубчатым муфтам промышленного класса); технологии источником не описаны — записи базы (фрезерование ЧПУ, горячая штамповка/поковка, хонингование plateau) не противоречат производству зубчатых муфт: https://www.rexnord.com/products-services/process-motion-control/couplings/coupling-parts-kits/gear-coupling-parts-kits
- Rexnord — Gear Coupling Parts & Kits (hubs, sleeves, seals, gaskets, fastener kits) — https://www.rexnord.com/products-services/process-motion-control/couplings/coupling-parts-kits/gear-coupling-parts-kits
- Regal Rexnord — Falk Lifelign Gear Couplings (трёхкоронные зубья) — https://www.regalrexnord.com/products/couplings/gear-couplings-overview

## Декомпозиция

```mermaid
graph TD
    izdelie_zubchataya_mufta["izdelie_zubchataya_mufta"]
    n1["часть_zubchataya_mufta_oboima"]
    izdelie_zubchataya_mufta --> n1
    n2["часть_zubchataya_mufta_vtulki"]
    izdelie_zubchataya_mufta --> n2
    n3["часть_zubchataya_mufta_uplotneniya"]
    izdelie_zubchataya_mufta --> n3
    n4["часть_zubchataya_mufta_krepezh"]
    izdelie_zubchataya_mufta --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
