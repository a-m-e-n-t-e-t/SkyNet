---
id: izdelie_pezo-mems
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
- часть_pezo-mems_pezo_mems_piezostruktura_aln
- часть_pezo-mems_pezo_mems_elektrody
- часть_pezo-mems_pezo_mems_podlozhka_si
- часть_pezo-mems_pezo_mems_korpus
материалы_частей:
- часть: часть_pezo-mems_pezo_mems_piezostruktura_aln
  материал: aln
  форма: тонкие плёнки
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: aln-поликрис
    обоснование_выбора: основной вариант материала aln
    источник_обоснования: web_search
- часть: часть_pezo-mems_pezo_mems_elektrody
  материал: mo-pokrytie
  форма: тонкие плёнки
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: mo-plasma-napylenie
    обоснование_выбора: основной вариант материала mo-pokrytie
    источник_обоснования: web_search
- часть: часть_pezo-mems_pezo_mems_podlozhka_si
  материал: si
  форма: кремниевые пластины
  доля_массы: 0.42
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_pezo-mems_pezo_mems_korpus
  материал: fr4
  форма: подложка LGA
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: aln
  форма: тонкие плёнки
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_pezo-mems_pezo_mems_piezostruktura_aln
- материал: mo-pokrytie
  форма: тонкие плёнки
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_pezo-mems_pezo_mems_elektrody
- материал: si
  форма: кремниевые пластины
  суммарная_доля_массы: 0.42
  источники_частей:
  - часть_pezo-mems_pezo_mems_podlozhka_si
- материал: fr4
  форма: подложка LGA
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_pezo-mems_pezo_mems_korpus
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 100
    w: 100
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 2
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
    url: https://www.tandfonline.com/doi/full/10.1080/10408436.2024.2406247; https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/aelm.202300015;
      https://www.nature.com/articles/s41378-025-01053-8
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_pezo-mems_pezo_mems_piezostruktura_aln
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: aln
    роль: пьезоплёнка
  - материал: aluminum
    роль: мишень-примесь (легирование)
- часть: часть_pezo-mems_pezo_mems_elektrody
  технология: fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: mo-pokrytie
    роль: электроды (Mo)
  - материал: pt
    роль: электроды (Pt)
- часть: часть_pezo-mems_pezo_mems_podlozhka_si
  технология: reaktivnoe_ionnoe_travlenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: подложка
  - материал: sio2_amorphous
    роль: жертвенные/изоляционные слои
- часть: часть_pezo-mems_pezo_mems_korpus
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: ламинат подложки
  - материал: kovar
    роль: крышка
  - материал: copper
    роль: контактные площадки
---

# Изделие: Пьезо-MEMS-устройства на плёнках AlN на кремнии (CMOS-совместимый пьезо-MEMS)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Пьезо-MEMS-устройства на плёнках AlN на кремнии (CMOS-совместимый пьезо-MEMS). Реальная архитектура CMOS-совместимого пьезо-MEMS на AlN подтверждена публикациями: распылённые плёнки AlN на Si (обзор Sandeep 2025, Tandfonline), биморфные консольные актуаторы AlN на вертикальных поверхностях Si (Bespalova 2023), применение в FBAR/SAW-фильтрах и зеркалах (Nature 2025, Jung). Заглушки заменены на узлы пьезо-MEMS-кристалла: пьезо-структура, электроды, кремниевая подложка, корпус.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_pezo-mems_pezo_mems_piezostruktura_aln` — пьезоструктура;
- `часть_pezo-mems_pezo_mems_elektrody` — электроды;
- `часть_pezo-mems_pezo_mems_podlozhka_si` — подложка;
- `часть_pezo-mems_pezo_mems_korpus` — корпус;

## Используемые материалы

- `aln` (форма: тонкие плёнки) → [`aln`](../../../материалы/24304-00-5.md)
- `mo-pokrytie` (форма: тонкие плёнки) → [`mo-pokrytie`](../../../материалы/7439-98-7.md)
- `si` (форма: кремниевые пластины) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: подложка LGA) → [`fr4`](../../../материалы/fr4.md)

## Используемые технологии

- [`fotolitografiya`](../../../технологии/fotolitografiya.md) — части: pezo-mems_pezo_mems_elektrody
- [`germetichnaya_pajka`](../../../технологии/germetichnaya_pajka.md) — части: pezo-mems_pezo_mems_korpus
- [`mocvd_epitaksiya`](../../../технологии/mocvd_epitaksiya.md) — части: pezo-mems_pezo_mems_piezostruktura_aln
- [`reaktivnoe_ionnoe_travlenie`](../../../технологии/reaktivnoe_ionnoe_travlenie.md) — части: pezo-mems_pezo_mems_podlozhka_si

## Принцип работы

Пьезо-MEMS-устройства на плёнках AlN на кремнии (CMOS-совместимый пьезо-MEMS): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по структуре пьезо-MEMS-устройства на кремниевой пластине: доминирует кремниевая подложка-носитель, функциональная пьезоплёнка AlN — доли микрометров).

## Варианты реализации

- ПьезоMEMS-датчики разных мод (гироскоп/акселерометр).
- Одиночные и инерциальные блоки.

## Источники

- Tandfonline — Piezoelectric aluminum nitride thin films for CMOS compatible MEMS: sputter deposition and doping (Sandeep 2025) — https://www.tandfonline.com/doi/full/10.1080/10408436.2024.2406247
- Advanced Portfolio — In-Plane AlN-based Actuator (Bespaloka 2023) — https://advanced.onlinelibrary.wiley.com/doi/full/10.1002/aelm.202300015
- Nature Microsystems — AlN for piezoelectric MEMS mirror, Sc-doping (Jung 2025) — https://www.nature.com/articles/s41378-025-01053-8

## Декомпозиция

```mermaid
graph TD
    izdelie_pezo-mems["izdelie_pezo-mems"]
    n1["часть_pezo-mems_pezo_mems_piezostruktura_aln"]
    izdelie_pezo-mems --> n1
    n2["часть_pezo-mems_pezo_mems_elektrody"]
    izdelie_pezo-mems --> n2
    n3["часть_pezo-mems_pezo_mems_podlozhka_si"]
    izdelie_pezo-mems --> n3
    n4["часть_pezo-mems_pezo_mems_korpus"]
    izdelie_pezo-mems --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
