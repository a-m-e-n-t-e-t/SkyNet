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
  материал: 7440-21-3
  форма: корпусированный чип
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_iridium_sbd_bazovyi_processor
  материал: 7440-21-3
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
- материал: 7440-21-3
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
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.iridium.com/products/iridium-9603-module; https://maxtena.com/Products/SATCOM-Solutions/Iridium-Solutions/Iridium-Modems-and-Transceivers/M9603G;
      https://telemetry.groupcls.com/wp-content/uploads/2018/12/Iridium-9603-9603N_Developers-Guide.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-06'
полнота_состава:
  статус: проверено
  источник: 'https://www.iridium.com/products/iridium-9603-module'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_iridium_sbd_transformer_l_diapazona
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: трансиверная БИС
  - материал: 7440-50-8
    роль: СВЧ-тракт
  - материал: ptfe_microwave_substrate
    роль: СВЧ-подложка
- часть: часть_iridium_sbd_bazovyi_processor
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: БИС baseband
  - материал: fr4
    роль: подложка узла
- часть: часть_iridium_sbd_ekranirovannyi_korpus
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: экранный корпус
  - материал: cuchr1zr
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

- `si` (форма: корпусированный чип) → [`si`](../материалы/7440-21-3.md)
- `stal_st3` (форма: штампованный корпус) → [`stal_st3`](../материалы/stal_st3.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: iridium_sbd_bazovyi_processor, iridium_sbd_transformer_l_diapazona
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: iridium_sbd_ekranirovannyi_korpus

## Принцип работы

Iridium 9603 SBD-трансивер (самый малый коммерческий спутниковый модуль: 11,4 г): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (реальные массы от Iridium/Maxtena: модуль 11,4 г; доли узлов — оценка от конструкции single board transceiver).

## Варианты реализации

- Модемы 9602/9603 (форм-факторы).
- 9602N/9603 с антенные конфигурации.

## Источники

- Сверка полноты состава (2026-12-06): Iridium 9603 (официальная страница: «Single Board Module», 31,5×29,6×8,1 мм, 11,4 г, RoHS/FCC) + Developers Guide (9603/9603N: L-band SBD-трансивер для интеграции в host-систему, внешний антенный разъём): одноплатный модуль — L-band трансивер, базовый процессор на плате, экранирующий корпус — все 3 части BOM (трансформер L-диапазона: Si+Cu+PTFE-подложка; базовый процессор: Si+FR4; экранированный корпус: сталь) подтверждены, упущенных материалов нет: https://www.iridium.com/products/iridium-9603-module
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

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->
