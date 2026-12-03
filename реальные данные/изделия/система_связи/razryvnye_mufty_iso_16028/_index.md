---
id: izdelie_razryvnye_mufty_iso_16028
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
- часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami
- часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel
- часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata
материалы_частей:
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami
  материал: steel_1045
  форма: точёные корпуса
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel
  материал: steel_1045
  форма: расчётное сечение
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata
  материал: stainless_steel_440c
  форма: трос
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: 440c-martensitnyi
    обоснование_выбора: основной вариант материала stainless_steel_440c
    источник_обоснования: web_search
технологии_частей:
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: корпуса модулей
  - материал: fkm-silikon
    роль: уплотнения клапанов
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: срезные элементы
- часть: часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stainless_steel_440c
    роль: тросы и звенья
  - материал: 32131-17-2
    роль: пыльники
наследуемые_материалы:
- материал: steel_1045
  форма: точёные корпуса
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami
- материал: steel_1045
  форма: расчётное сечение
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel
- материал: stainless_steel_440c
  форма: трос
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.1
  габариты_mm:
    l: 60
    w: 60
    h: 140
  выработка_энергии_W: 0
  выработка_тепла_W: 1.2
  обоснование_габаритов: 'сборочная огибающая: корпус (housing) 46×46×110 мм — внутри
    ядро муфты 40×40×95 мм; в плане 60×60 мм = корпус 46×46 + монтажная скоба 40×32×5
    мм с винтами M5 и припуск на монтажные лапы (по ~14 мм на сторону); по высоте
    140 мм = корпус 110 мм + торцевой разъём M12 4-контактный A-code (19.5×19.5×45
    мм) на гидроманифольде сверху (~30 мм); V=60×60×140=504 000 мм³ ≥ ΣV детей×1.15=469
    512 мм³ (ΣV детей=408 271 мм³ — housing 232 760 + core 152 000 + connectors 17
    111 + mounting 6 400), запас +7.3 %; оси: l 60≥46, w 60≥46, h 140≥110'
наследуемые: {}
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.005
      выработка_тепла_W: 0.1
    max:
      масса_kg: 5
      выработка_тепла_W: 5
  шаг: {}
  закон_масштабирования:
    масса_kg: 'линейный по типоразмеру ISO 16028 (номинальный проход DN 6.3–25): m
      ∝ DN²·L (стальной корпус муфты + алюминиевый кожух); номинал 0.1 кг — типоразмер
      12 (корпус муфты Ø26 мм)'
    выработка_тепла_W: 'линейный по рабочему расходу Q при заданном Δp: P ≈ Δp·Q/η
      (гидравлическое трение в плоском клапане + ohmic-нагрев электромагнита); номинал
      1.2 Вт — Σ частей 1.1 Вт + собственное трение'
  ограничивающие_части:
  - часть: часть_razryvnye_mufty_iso_16028_core
    предел: корпус муфты (Ст3, токарная деталь) задаёт типоразмер DN и рабочее давление
      (серия Parker FEM ISO 16028 — до 450 bar для стального исполнения); рост DN
      → квадратичный рост массы
  - часть: часть_razryvnye_mufty_iso_16028_housing
    предел: фрезерованный корпус 6061-T6 с монтажными лапами задаёт огибающую сборки
      и жёсткость скобы при рывке срабатывания разрыва
  - часть: часть_razryvnye_mufty_iso_16028_connectors
    предел: M12 4-контактный A-code (IEC 61076-2-101) — один разъём на контур (электромагнит
      клапана + датчик потока); число контуров → число разъёмов растёт линейно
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
    url: https://www.stucchiusa.com/blog/glossary/iso-16028; https://www.fastercouplings.com/blog/iso-16028-coupler-297;
      https://ph.parker.com/us/en/product-list/series-fem-if-quick-coupling
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
---

# Изделие: Разрывные (аварийные отрывные) муфты профиля ISO 16028 (breakaway, класс стандарта ISO 16028)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Разрывные (аварийные отрывные) муфты профиля ISO 16028 (breakaway, класс стандарта ISO 16028). Реальная конструкция в рамках ISO 16028 (плоскоторцевые быстроразъёмы — Stucchi/Parker): разрывная муфта — два полукорпуса с клапанами, соединённые ослабленным разрывным узлом: при превышении тягового усилия (рывок шланга) узел разрушается по расчётному сечению, клапаны закрываются и обе стороны герметизируются, предотвращая разлив.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami` — корпус;
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel` — разрывной_узел;
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata` — крепёж;

## Используемые материалы

- `steel_1045` (форма: точёные корпуса) → [`steel_1045`](../../../материалы/steel_1045.md)
- `steel_1045` (форма: расчётное сечение) → [`steel_1045`](../../../материалы/steel_1045.md)
- `stainless_steel_440c` (форма: трос) → [`stainless_steel_440c`](../../../материалы/stainless_steel_440c.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami

## Принцип работы

Разрывные (аварийные отрывные) муфты профиля ISO 16028 (breakaway, класс стандарта ISO 16028): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции отрывной муфты: два клапанных модуля и разрывной узел — доминанты).

## Варианты реализации

- Разрывные муфты разных проходов (DN).
- Материалы корпусов и усилия разрыва.

## Источники

- Stucchi — ISO 16028 glossary (flat face hydraulic quick couplers) — https://www.stucchiusa.com/blog/glossary/iso-16028
- Faster — ISO 16028 couplers review — https://www.fastercouplings.com/blog/iso-16028-coupler-297
- Parker — FEM/IF Safety (leakage free disconnection, safety locking) — https://ph.parker.com/us/en/product-list/series-fem-if-quick-coupling

## Декомпозиция

```mermaid
graph TD
    izdelie_razryvnye_mufty_iso_16028["izdelie_razryvnye_mufty_iso_16028"]
    n1["часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami"]
    izdelie_razryvnye_mufty_iso_16028 --> n1
    n2["часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel"]
    izdelie_razryvnye_mufty_iso_16028 --> n2
    n3["часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata"]
    izdelie_razryvnye_mufty_iso_16028 --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
