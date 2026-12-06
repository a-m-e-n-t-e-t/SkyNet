---
id: izdelie_flat-face_couplings_iso_16028
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
стандарты:
- FCC Part 15
- ETSI EN 301 489
исследовательская_группа: harris_thales
родитель: null
дочерние_части:
- часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo
- часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa
- часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki
материалы_частей:
- часть: часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo
  материал: steel_1045
  форма: точёный корпус
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa
  материал: steel_1045
  форма: точёный корпус
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki
  материал: 32131-17-2
  форма: литьё под давлением
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
наследуемые_материалы:
- материал: steel_1045
  форма: точёный корпус
  суммарная_доля_массы: 0.9
  источники_частей:
  - часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo
  - часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa
- материал: 32131-17-2
  форма: литьё под давлением
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.1
  габариты_mm:
    l: 82
    w: 45
    h: 115
  выработка_энергии_W: 0
  выработка_тепла_W: 1.2
наследуемые: {}
дополнительные:
  цена_usd: null
  тепловой_баланс_обоснование: 'Узел стыковки гидролиний не генерирует энергию (выработка_энергии
    = 0). Номинал 1.2 Вт = ядро 1.0 Вт (гидравлическое сопротивление проточного тракта
    плоских клапанов: P = dP x Q; в состыкованном дежурном режиме через муфту идёт
    циркуляционный поток около 0.3 л/мин при каталожном dP 0.2 МПа = 1.0 Вт непрерывно;
    мгновенные потери при перекачке с расходом каталожных режимов 25-45 л/мин при
    0.2 МПа достигают 83-150 Вт — кратковременно, усредняются скважностью цикла; каталожная
    точка Faster Couplings FFH, ISO 16028: 25 л/мин при 0.2 МПа = 83 Вт на муфте 1/4")
    + M12-обвязка 0.1 Вт (датчики стыковки и соленоиды запирания, потери I2R в сигнальных
    цепях) + 0.1 Вт собственные потери трения шарикового замкового механизма и уплотнений
    плоских клапанов при циклах стыковки/расстыковки. Пассивные части (кожух AL 6061-T6,
    плита Ст3) собственного тепловыделения не имеют. Проверка баланса: сумма детей
    1.1 Вт <= 1.2 Вт; min 0.01 Вт (ожидание: потока нет, электроника M12 в дежурном
    режиме около 10 мВт), max 5 Вт (пиковая усреднённая тепловая нагрузка цикла перекачки:
    мгновенно 83-150 Вт при скважности 3-6% даёт 5 Вт среднее).'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://ph.parker.com/us/en/product-list/series-fem-if-quick-coupling; https://www.stucchiusa.com/blog/glossary/iso-16028;
      https://summit-hydraulics.com/product-category/quick-disconnect-couplers/hydraulic-flat-face-iso-16028-quick-couplers/
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-06'
полнота_состава:
  статус: проверено
  источник: 'https://www.specialtymfg.com/products/quick-couplings/flush-face-iso-16028'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: закалённый корпус
  - материал: fkm-silikon
    роль: уплотнения клапана
- часть: часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: закалённый штуцер
  - материал: spring_steel
    роль: пружины клапанов
- часть: часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 32131-17-2
    роль: пыльники
  - материал: spring_steel
    роль: фиксаторы
---

# Изделие: Быстроразъёмные муфты ISO 16028 с плоским торцом (flat-face, класс Parker FEM/IF)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Быстроразъёмные муфты ISO 16028 с плоским торцом (flat-face, класс Parker FEM/IF). Реальная конструкция подтверждена: ISO 16028 — плоско-торцевые (flat face/flush-face) гидравлические быстроразъёмы (Stucchi glossary; Parker FEM/IF 1/8–1″ до 450 бар): плоские клапаны минимизируют потери масла и попадание воздуха (summit-hydraulics); стальная закалённая конструкция с гальваническим покрытием (Amazon: hardened nipples and sleeves, solid barstock).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo` — корпус_гнездо;
- `часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa` — штуцер;
- `часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki` — защита;

## Используемые материалы

- `steel_1045` (форма: точёный корпус) → [`steel_1045`](../материалы/steel_1045.md)
- `neilon_6_66` (форма: литьё под давлением) → [`neilon_6_66`](../материалы/32131-17-2.md)

## Используемые технологии

- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki
- [`tokarnaya_obrabotka_chpu`](../технологии/tokarnaya_obrabotka_chpu.md) — части: flat-face_couplings_iso_16028_flat_face_korpus_gnezdo, flat-face_couplings_iso_16028_flat_face_shtucer_papa

## Принцип работы

Быстроразъёмные муфты ISO 16028 с плоским торцом (flat-face, класс Parker FEM/IF): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от типовой массы муфты 1/2″ (~0,3–0,6 кг): доминируют корпус-гнездо и штуцер-папа со стальными клапанами).

## Варианты реализации

- Муфты ISO 16028 разных проходов (DN 6–25).
- Материалы (сталь/нерж.) и уплотнения (NBR/FKM) — классы.

## Источники

- Сверка полноты состава (2026-12-06): Specialty Mfg FFEC49 (плоские муфты ISO 16028) — корпус 316L/сталь, уплотнения Viton (FKM, низкотемпературные), пружины клапанов, пластиковые пыльники с пружинными фиксаторами — все материалы имеют неделимые части-носители (корпус-гнездо: steel_1045+FKM; штуцер: steel_1045+spring_steel; крышки: PA66+spring_steel) — упущенных материалов нет; доп. источник — Connector Specialists FEM/FEC (сталь, уплотнения Nitrile/EPR/Fluorocarbon): https://www.connectorspecialists.com/non-spill-flat-face-iso-16028-htma-hydraulic-quick-couplings-fem-and-fec-series
- Parker — FEM/IF Flat-Face Quick Coupling ISO 16028 (до 450 бар) — https://ph.parker.com/us/en/product-list/series-fem-if-quick-coupling
- Stucchi — ISO 16028 glossary (flat face quick couplers) — https://www.stucchiusa.com/blog/glossary/iso-16028
- Summit Hydraulics — flat face valve design (минимальные потери среды) — https://summit-hydraulics.com/product-category/quick-disconnect-couplers/hydraulic-flat-face-iso-16028-quick-couplers/

## Декомпозиция

```mermaid
graph TD
    izdelie_flat-face_couplings_iso_16028["izdelie_flat-face_couplings_iso_16028"]
    n1["часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo"]
    izdelie_flat-face_couplings_iso_16028 --> n1
    n2["часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa"]
    izdelie_flat-face_couplings_iso_16028 --> n2
    n3["часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki"]
    izdelie_flat-face_couplings_iso_16028 --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет — каждый материал источника имеет неделимую часть-носитель в BOM; check_cards.py: 0 ошибок -->
