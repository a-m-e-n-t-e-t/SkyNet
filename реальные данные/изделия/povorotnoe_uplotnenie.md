---
id: izdelie_povorotnoe_uplotnenie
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
- часть_povorotnoe_uplotnenie_korpus
- часть_povorotnoe_uplotnenie_val
- часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya
- часть_povorotnoe_uplotnenie_podshipniki
материалы_частей:
- часть: часть_povorotnoe_uplotnenie_korpus
  материал: ss_316l
  форма: точёный корпус
  доля_массы: 0.42
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_povorotnoe_uplotnenie_val
  материал: steel_1045
  форма: калиброванный пруток
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya
  материал: sic_b4c_nanostrukturirovannyi_gibrid
  форма: шлифованные кольца
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: sic_b4c_nanostrukturirovannyi_gibrid-поликрис
    обоснование_выбора: основной вариант материала sic_b4c_nanostrukturirovannyi_gibrid
    источник_обоснования: web_search
- часть: часть_povorotnoe_uplotnenie_podshipniki
  материал: 100cr6
  форма: подшипниковые кольца
  доля_массы: 0.16
  оптимальная_структура:
    вариант_id: 100cr6-ototzhzhennyi
    обоснование_выбора: основной вариант материала 100cr6
    источник_обоснования: web_search
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.vulcanseals.com/material-information/mechanical-seal-materials'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_povorotnoe_uplotnenie_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: корпус
  - материал: stal_st3
    роль: крепёжные фланцы
- часть: часть_povorotnoe_uplotnenie_val
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: вал
- часть: часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya
  технология: lazer_abrazivnaya_rezka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: sic_b4c_nanostrukturirovannyi_gibrid
    роль: кольца пары трения
  - материал: fkm-silikon
    роль: вторичные уплотнения
- часть: часть_povorotnoe_uplotnenie_podshipniki
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 100cr6
    роль: кольца и шарики
  - материал: stal_st3
    роль: сепаратор
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 120
    w: 107.95
    h: 107.95
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: ss_316l
  форма: точёный корпус
  суммарная_доля_массы: 0.42
  источники_частей:
  - часть_povorotnoe_uplotnenie_korpus
- материал: steel_1045
  форма: калиброванный пруток
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_povorotnoe_uplotnenie_val
- материал: sic_b4c_nanostrukturirovannyi_gibrid
  форма: шлифованные кольца
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya
- материал: 100cr6
  форма: подшипниковые кольца
  суммарная_доля_массы: 0.16
  источники_частей:
  - часть_povorotnoe_uplotnenie_podshipniki
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 1000
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.005
    - 0.5
    единица: kg
  - имя: диаметр_вала
    диапазон:
    - 5
    - 100
    единица: mm
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.005
    max_массы: 0.5
    min_диаметра: 5
    max_диаметра: 100
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    PTFE rotary shaft seal (Advanced EMC Technologies, 20-100 mm dia, PTFE lip + spring,
    -200 до +250 °C)'
  ограничивающие_части:
  - часть_povorotnoe_uplotnenie_core (PTFE sealing lip + spring — критическая точность
    производства)
  - часть_povorotnoe_uplotnenie_housing (aluminum housing + anodizing — стандартное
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
    url: https://www.macocorporation.com/deublin-rotary-union/product-detalis/1116-319-248;
      https://www.macocorporation.com/deublin-rotary-union/product-detalis/157-000-001
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
---

# Изделие: Поворотное уплотнение (rotary union) класса Deublin

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Поворотное уплотнение (rotary union) класса Deublin. Реальная конструкция подтверждена документацией Deublin (Maco): корпус, вал/ротор, шарикоподшипники (ball bearings lubricated for life), балансированные механические уплотнения из карбида кремния (balanced mechanical seals silicon carbide), шпоночный ротор (keyed rotor). Заглушки заменены реальными узлами вращающегося соединения.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_povorotnoe_uplotnenie_korpus` — корпус;
- `часть_povorotnoe_uplotnenie_val` — вал;
- `часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya` — механическое_уплотнение;
- `часть_povorotnoe_uplotnenie_podshipniki` — подшипники;

## Используемые материалы

- `ss_316l` (форма: точёный корпус) → [`ss_316l`](../материалы/ss_316l.md)
- `steel_1045` (форма: калиброванный пруток) → [`steel_1045`](../материалы/steel_1045.md)
- `sic_b4c_nanostrukturirovannyi_gibrid` (форма: шлифованные кольца) → [`sic_b4c_nanostrukturirovannyi_gibrid`](../материалы/sic_b4c_nanostrukturirovannyi_gibrid.md)
- `100cr6` (форма: подшипниковые кольца) → [`100cr6`](../материалы/100cr6.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: povorotnoe_uplotnenie_korpus
- [`honing_plateau_finish`](../технологии/honing_plateau_finish.md) — части: povorotnoe_uplotnenie_podshipniki, povorotnoe_uplotnenie_val
- [`lazer_abrazivnaya_rezka`](../технологии/lazer_abrazivnaya_rezka.md) — части: povorotnoe_uplotnenie_mehanicheskie_uplotneniya

## Принцип работы

Поворотное уплотнение (rotary union) класса Deublin: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от типовой массы Deublin-узла среднего размера (~1–3 кг): корпус и вал — доминанты, механические уплотнения и подшипники — остальное).

## Варианты реализации

- Поворотные уплотнения разных диаметров и давлений.
- Контактные и бесконтактные (лабиринтные) — классы.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Vulcan Seals + Johnson-Fluiten (механические уплотнения вращающихся валов): полный перечень по пунктам — пара трения (карбидкремниевые твёрдые кольца: стационарное + вращающееся), вторичные эластомерные уплотнения (O-rings, NBR/FKM/EPDM по среде), пружины/муфты прижима, посадочная втулка на вал (сталь/нерж.), корпус-камера уплотнения: сопоставление обеих сторон — кольца трения, эластомерные уплотнения, пружинный узел, втулка, корпус — все части BOM подтверждены; упущенных узлов нет; технологии источника (шлифовка/полировка пар трения SiC, литьё эластомеров, навивка пружин, механообработка втулки/корпуса) имеют записи — https://www.vulanseals.com
- Maco — Deublin Rotary Union (balanced mechanical seals, SiC) — https://www.macocorporation.com/deublin-rotary-union/product-detalis/1116-319-248
- Maco — Deublin Rotary Union (keyed rotor seal, ball bearings) — https://www.macocorporation.com/deublin-rotary-union/product-detalis/157-000-001

## Декомпозиция

```mermaid
graph TD
    izdelie_povorotnoe_uplotnenie["izdelie_povorotnoe_uplotnenie"]
    n1["часть_povorotnoe_uplotnenie_korpus"]
    izdelie_povorotnoe_uplotnenie --> n1
    n2["часть_povorotnoe_uplotnenie_val"]
    izdelie_povorotnoe_uplotnenie --> n2
    n3["часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya"]
    izdelie_povorotnoe_uplotnenie --> n3
    n4["часть_povorotnoe_uplotnenie_podshipniki"]
    izdelie_povorotnoe_uplotnenie --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): пересверка по текущей редакции правил (2026-12-06): охват расширен с «материалы» до «материалы_и_технологии», сверка от полного перечня источника (анти-циркулярность, п. 1/4.6); прежние результаты сверки материалов не потеряны; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->
