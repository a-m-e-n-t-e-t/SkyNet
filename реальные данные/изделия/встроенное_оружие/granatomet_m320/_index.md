---
id: izdelie_granatomet_m320
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: встроенное_оружие
подтип: прочее
стандарты:
- MIL-STD-810
исследовательская_группа: group_general_dynamics
родитель: null
дочерние_части:
- часть_granatomet_m320_stvolnaya_gruppa
- часть_granatomet_m320_korpus
- часть_granatomet_m320_usm
- часть_granatomet_m320_kronshtein_picatinny
- часть_granatomet_m320_perednyaya_rukoyatka
- часть_granatomet_m320_mehanicheskiy_pritsel
материалы_частей:
- часть: часть_granatomet_m320_stvolnaya_gruppa
  материал: steel_4140
  форма: оружейные стволы
  доля_массы: 0.34
  оптимальная_структура:
    вариант_id: steel_4140_поликристаллический
    обоснование_выбора: основной вариант материала steel_4140
    источник_обоснования: web_search
- часть: часть_granatomet_m320_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_granatomet_m320_usm
  материал: neilon_6_66
  форма: литьё под давлением, стеклонаполненный полиамид
  доля_массы: 0.17
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
- часть: часть_granatomet_m320_kronshtein_picatinny
  материал: al_6061-t6
  форма: фрезерованный корпусной узел
  доля_массы: 0.09
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_granatomet_m320_perednyaya_rukoyatka
  материал: neilon_6_66
  форма: литьё под давлением
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
- часть: часть_granatomet_m320_mehanicheskiy_pritsel
  материал: al_6061-t6
  форма: фрезерованные детали
  доля_массы: 0.09
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: steel_4140
  форма: оружейные стволы
  суммарная_доля_массы: 0.34
  источники_частей:
  - часть_granatomet_m320_stvolnaya_gruppa
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_granatomet_m320_korpus
- материал: neilon_6_66
  форма: литьё под давлением, стеклонаполненный полиамид
  суммарная_доля_массы: 0.17
  источники_частей:
  - часть_granatomet_m320_usm
- материал: al_6061-t6
  форма: фрезерованный корпусной узел
  суммарная_доля_массы: 0.09
  источники_частей:
  - часть_granatomet_m320_kronshtein_picatinny
- материал: neilon_6_66
  форма: литьё под давлением
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_granatomet_m320_perednyaya_rukoyatka
- материал: al_6061-t6
  форма: фрезерованные детали
  суммарная_доля_массы: 0.09
  источники_частей:
  - часть_granatomet_m320_mehanicheskiy_pritsel
технологии_частей:
- часть: часть_granatomet_m320_stvolnaya_gruppa
  технология: volochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_4140
    роль: ствол и казённая камора
  - материал: steel_1045
    роль: ось шарнира и цапфы
- часть: часть_granatomet_m320_stvolnaya_gruppa
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
- часть: часть_granatomet_m320_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус-рамка
  - материал: steel_1045
    роль: защёлка и оси
- часть: часть_granatomet_m320_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_granatomet_m320_usm
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: neilon_6_66
    роль: корпус УСМ и пистолетная рукоятка
  - материал: steel_1045
    роль: ударник, шептало, спусковой крючок, пружины
- часть: часть_granatomet_m320_usm
  технология: frezervanie_chpu
  доля_использования: 1.0
- часть: часть_granatomet_m320_kronshtein_picatinny
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: кронштейн с зажимным замком
- часть: часть_granatomet_m320_perednyaya_rukoyatka
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: neilon_6_66
    роль: корпус рукоятки
- часть: часть_granatomet_m320_mehanicheskiy_pritsel
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: основание и кронштейн
  - материал: steel_1045
    роль: шкала и шарниры
- часть: часть_granatomet_m320_mehanicheskiy_pritsel
  технология: frezervanie_chpu
  доля_использования: 1.0
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1.62
  габариты_mm:
    l: 350
    w: 110
    h: 240
  выработка_энергии_W: 0
  выработка_тепла_W: 100
наследуемые: {}
дополнительные:
  цена_usd: null
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://en.wikipedia.org/wiki/M320_grenade_launcher; https://en.wikipedia.org/wiki/AG36
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: M320 Grenade Launcher Module (GLM), Heckler & Koch / Capco Inc., 40×46 мм SR

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

M320 Grenade Launcher Module (GLM), Heckler & Koch / Capco Inc., 40×46 мм SR. Найдена реальная архитектура и материалы: по Википедии (M320 и прототип AG36) — break-action стальной ствол с боковым откидыванием влево, «extensive use of polymers and high-strength aluminium», УСМ двойного действия, складная рукоятка, рамочный прицел 50–350 м. Поузловые массы в открытых ТМ не публикуются, поэтому доли — честная инженерная оценка, привязанная к 1,62 кг базовой конфигурации (2,2 кг с прикладом). Прицел AN/PSQ-18A в массу базовой конфигурации не входит.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_granatomet_m320_stvolnaya_gruppa` — ствольная_группа;
- `часть_granatomet_m320_korpus` — корпус;
- `часть_granatomet_m320_usm` — ударно_спусковой_механизм;
- `часть_granatomet_m320_kronshtein_picatinny` — кронштейн_крепления;
- `часть_granatomet_m320_perednyaya_rukoyatka` — рукоятка;
- `часть_granatomet_m320_mehanicheskiy_pritsel` — механический_прицел;

## Используемые материалы

- `steel_4140` (форма: оружейные стволы) → [`steel_4140`](../../../материалы/steel_4140.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `neilon_6_66` (форма: литьё под давлением, стеклонаполненный полиамид) → [`neilon_6_66`](../../../материалы/neilon_6_66.md)
- `al_6061-t6` (форма: фрезерованный корпусной узел) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `neilon_6_66` (форма: литьё под давлением) → [`neilon_6_66`](../../../материалы/neilon_6_66.md)
- `al_6061-t6` (форма: фрезерованные детали) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`anodirovanie`](../../../технологии/anodirovanie.md) — части: granatomet_m320_korpus
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: granatomet_m320_korpus, granatomet_m320_kronshtein_picatinny, granatomet_m320_mehanicheskiy_pritsel, granatomet_m320_usm
- [`lite_pod_davleniem`](../../../технологии/lite_pod_davleniem.md) — части: granatomet_m320_perednyaya_rukoyatka, granatomet_m320_usm
- [`shtampovka_listovaya`](../../../технологии/shtampovka_listovaya.md) — части: granatomet_m320_mehanicheskiy_pritsel
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: granatomet_m320_stvolnaya_gruppa
- [`volochenie`](../../../технологии/volochenie.md) — части: granatomet_m320_stvolnaya_gruppa

## Принцип работы

M320 Grenade Launcher Module (GLM), Heckler & Koch / Capco Inc., 40×46 мм SR: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (инженерная оценка по реальной конструкции (AG36/M320: откидной стальной ствол, алюминиевый корпус, полимерный УСМ) от полной массы 1,62 кг (Wikipedia M320: 3,57 lb базовая конфигурация)).

## Источники

- Wikipedia — M320 Grenade Launcher Module (массы 1,62/2,2 кг, УСМ двойного действия, боковое открывание казённика, прицелы) — https://en.wikipedia.org/wiki/M320_grenade_launcher
- Wikipedia — Heckler & Koch AG36 (прототип: стальной break-action ствол, полимеры и высокопрочный алюминий, откидывание вбок) — https://en.wikipedia.org/wiki/AG36

## Декомпозиция

```mermaid
graph TD
    izdelie_granatomet_m320["izdelie_granatomet_m320"]
    n1["часть_granatomet_m320_stvolnaya_gruppa"]
    izdelie_granatomet_m320 --> n1
    n2["часть_granatomet_m320_korpus"]
    izdelie_granatomet_m320 --> n2
    n3["часть_granatomet_m320_usm"]
    izdelie_granatomet_m320 --> n3
    n4["часть_granatomet_m320_kronshtein_picatinny"]
    izdelie_granatomet_m320 --> n4
    n5["часть_granatomet_m320_perednyaya_rukoyatka"]
    izdelie_granatomet_m320 --> n5
    n6["часть_granatomet_m320_mehanicheskiy_pritsel"]
    izdelie_granatomet_m320 --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
