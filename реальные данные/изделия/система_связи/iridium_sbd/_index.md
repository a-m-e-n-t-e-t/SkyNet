---
id: izdelie_iridium_sbd
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_iridium_sbd_transformer_l_diapazona
- часть_iridium_sbd_bazovyi_processor
- часть_iridium_sbd_ekranirovannyi_korpus
материалы_частей:
- часть: часть_iridium_sbd_transformer_l_diapazona
  материал: si
  форма: корпусированный чип
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_iridium_sbd_bazovyi_processor
  материал: si
  форма: корпусированный чип
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_iridium_sbd_ekranirovannyi_korpus
  материал: stal_st3
  форма: штампованный корпус
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
наследуемые_материалы:
- материал: si
  форма: корпусированный чип
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_iridium_sbd_transformer_l_diapazona
  - часть_iridium_sbd_bazovyi_processor
- материал: stal_st3
  форма: штампованный корпус
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_iridium_sbd_ekranirovannyi_korpus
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
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://www.iridium.com/products/iridium-9603-module; https://maxtena.com/Products/SATCOM-Solutions/Iridium-Solutions/Iridium-Modems-and-Transceivers/M9603G;
  https://telemetry.groupcls.com/wp-content/uploads/2018/12/Iridium-9603-9603N_Developers-Guide.pdf
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://www.iridium.com/products/iridium-9603-module; https://maxtena.com/Products/SATCOM-Solutions/Iridium-Solutions/Iridium-Modems-and-Transceivers/M9603G;
      https://telemetry.groupcls.com/wp-content/uploads/2018/12/Iridium-9603-9603N_Developers-Guide.pdf
    дата: '2026-11-29'
  создано: *id001
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_iridium_sbd_transformer_l_diapazona
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: трансиверная БИС
  - материал: copper
    роль: СВЧ-тракт
  - материал: ptfe_microwave_substrate
    роль: СВЧ-подложка
- часть: часть_iridium_sbd_bazovyi_processor
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: БИС baseband
  - материал: fr4
    роль: подложка узла
- часть: часть_iridium_sbd_ekranirovannyi_korpus
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: экранный корпус
  - материал: copper_alloy
    роль: контакты разъёма
  - материал: fr4
    роль: плата-основа
---

# Изделие: Iridium 9603 SBD-трансивер (самый малый коммерческий спутниковый модуль: 11,4 г)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Iridium 9603 SBD-трансивер (самый малый коммерческий спутниковый модуль: 11,4 г). Реальная конструкция подтверждена: Iridium 9603 — одноплатный трансивер 11,4 г, самый малый коммерческий спутниковый модуль (Iridium; Maxtena: single board, AT-команды, без SIM); интерфейсы — многовыводной разъём и антенный FL-коннектор под pigtail (Iridium Developers Guide).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_iridium_sbd_transformer_l_diapazona` — радиочасть;
- `часть_iridium_sbd_bazovyi_processor` — процессор;
- `часть_iridium_sbd_ekranirovannyi_korpus` — корпус;

## Используемые материалы

- `si` (форма: корпусированный чип) → [`si`](../../../материалы/si.md)
- `stal_st3` (форма: штампованный корпус) → [`stal_st3`](../../../материалы/stal_st3.md)

## Принцип работы

Iridium 9603 SBD-трансивер (самый малый коммерческий спутниковый модуль: 11,4 г): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (реальные массы от Iridium/Maxtena: модуль 11,4 г; доли узлов — оценка от конструкции single board transceiver).

## Источники

- Iridium — 9603 Module (smallest commercially available) — https://www.iridium.com/products/iridium-9603-module
- Maxtena — Iridium 9603 SBD Transceiver (11,4 г, single board) — https://maxtena.com/Products/SATCOM-Solutions/Iridium-Solutions/Iridium-Modems-and-Transceivers/M9603G
- Iridium 9603 Developers Guide (FL-коннектор под pigtail) — https://telemetry.groupcls.com/wp-content/uploads/2018/12/Iridium-9603-9603N_Developers-Guide.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_iridium_sbd["izdelie_iridium_sbd"]
    n1["часть_iridium_sbd_transformer_l_diapazona"]
    izdelie_iridium_sbd --> n1
    n2["часть_iridium_sbd_bazovyi_processor"]
    izdelie_iridium_sbd --> n2
    n3["часть_iridium_sbd_ekranirovannyi_korpus"]
    izdelie_iridium_sbd --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
