---
id: izdelie_pezoelektricheskie_mems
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
- часть_pezoelektricheskie_mems_piezoplanka_pzt
- часть_pezoelektricheskie_mems_kremnievye_membrany
- часть_pezoelektricheskie_mems_korpus_lga
материалы_частей:
- часть: часть_pezoelektricheskie_mems_piezoplanka_pzt
  материал: 12626-81-2
  форма: тонкие плёнки
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: pzt_keramika_поликристаллический
    обоснование_выбора: основной вариант материала pzt_keramika
    источник_обоснования: web_search
- часть: часть_pezoelektricheskie_mems_kremnievye_membrany
  материал: 7440-21-3
  форма: кремниевые пластины
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_pezoelektricheskie_mems_korpus_lga
  материал: fr4
  форма: подложка LGA
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 12626-81-2
  форма: тонкие плёнки
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_pezoelektricheskie_mems_piezoplanka_pzt
- материал: 7440-21-3
  форма: кремниевые пластины
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_pezoelektricheskie_mems_kremnievye_membrany
- материал: fr4
  форма: подложка LGA
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_pezoelektricheskie_mems_korpus_lga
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
    url: https://www.mdpi.com/2504-3900/1/4/364; https://www.comsol.com/model/piezoelectric-mems-speaker-78021;
      https://www.mdpi.com/1424-8220/21/1/157
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_pezoelektricheskie_mems_piezoplanka_pzt
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 12626-81-2
    роль: пьезоплёнка PZT
- часть: часть_pezoelektricheskie_mems_kremnievye_membrany
  технология: reaktivnoe_ionnoe_travlenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: мембраны и несущие структуры
  - материал: 7631-86-9
    роль: изоляция
- часть: часть_pezoelektricheskie_mems_korpus_lga
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: ламинат
  - материал: kovar
    роль: крышка
  - материал: 7440-50-8
    роль: контакты
---

# Изделие: Пьезоэлектрические МЭМС-устройства на тонких плёнках PZT/AlN на кремнии (класс пьезо-МЭМС сенсоров)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Пьезоэлектрические МЭМС-устройства на тонких плёнках PZT/AlN на кремнии (класс пьезо-МЭМС сенсоров). Реальная архитектура подтверждена: пьезо-МЭМС используют тонкие плёнки PZT/AlN на кремниевых мембранах/консолях с электродами (MDPI pMUT; COMSOL piezo MEMS speaker — PZT-слой с электродами на Si). Заглушки заменены на узлы пьезо-МЭМС кристалла, корпусированного в LGA.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_pezoelektricheskie_mems_piezoplanka_pzt` — пьезоструктура;
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — механоструктуры;
- `часть_pezoelektricheskie_mems_korpus_lga` — корпус;

## Используемые материалы

- `pzt_keramika` (форма: тонкие плёнки) → [`pzt_keramika`](../../../материалы/12626-81-2.md)
- `si` (форма: кремниевые пластины) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: подложка LGA) → [`fr4`](../../../материалы/fr4.md)

## Используемые технологии

- [`germetichnaya_pajka`](../../../технологии/germetichnaya_pajka.md) — части: pezoelektricheskie_mems_korpus_lga
- [`mocvd_epitaksiya`](../../../технологии/mocvd_epitaksiya.md) — части: pezoelektricheskie_mems_piezoplanka_pzt
- [`reaktivnoe_ionnoe_travlenie`](../../../технологии/reaktivnoe_ionnoe_travlenie.md) — части: pezoelektricheskie_mems_kremnievye_membrany

## Принцип работы

Пьезоэлектрические МЭМС-устройства на тонких плёнках PZT/AlN на кремнии (класс пьезо-МЭМС сенсоров): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по структуре пьезо-МЭМС-кристалла: доминирует кремниевая подложка и корпус, функциональная пьезоплёнка — микрометровый слой).

## Варианты реализации

- Пьезоэлектрические MEMS (PMUT-балки/мембраны).
- Одиночные элементы и массивы.

## Источники

- MDPI Proceedings — AlN-based pMUT array (Sadeghpour 2017) — https://www.mdpi.com/2504-3900/1/4/364
- COMSOL — Piezoelectric MEMS Speaker (PZT on Si, электроды, Si-слой) — https://www.comsol.com/model/piezoelectric-mems-speaker-78021
- MDPI Sensors — Directly Modulated PMUT (Pop 2020) — https://www.mdpi.com/1424-8220/21/1/157

## Декомпозиция

```mermaid
graph TD
    izdelie_pezoelektricheskie_mems["izdelie_pezoelektricheskie_mems"]
    n1["часть_pezoelektricheskie_mems_piezoplanka_pzt"]
    izdelie_pezoelektricheskie_mems --> n1
    n2["часть_pezoelektricheskie_mems_kremnievye_membrany"]
    izdelie_pezoelektricheskie_mems --> n2
    n3["часть_pezoelektricheskie_mems_korpus_lga"]
    izdelie_pezoelektricheskie_mems --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
