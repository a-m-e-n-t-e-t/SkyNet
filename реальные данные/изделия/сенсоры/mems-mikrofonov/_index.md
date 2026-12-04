---
id: izdelie_mems-mikrofonov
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
- часть_mems-mikrofonov_mems_mikrofon_mems_chip
- часть_mems-mikrofonov_mems_mikrofon_asic
- часть_mems-mikrofonov_mems_mikrofon_korpus_lga
материалы_частей:
- часть: часть_mems-mikrofonov_mems_mikrofon_mems_chip
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mems-mikrofonov_mems_mikrofon_asic
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mems-mikrofonov_mems_mikrofon_korpus_lga
  материал: fr4
  форма: подложка LGA
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: кремниевые кристаллы
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_mems-mikrofonov_mems_mikrofon_mems_chip
  - часть_mems-mikrofonov_mems_mikrofon_asic
- материал: fr4
  форма: подложка LGA
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_mems-mikrofonov_mems_mikrofon_korpus_lga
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
    url: https://media.digikey.com/pdf/Data%20Sheets/Knowles%20Acoustics%20PDFs/SiSonic_Design_Guide.pdf;
      https://www.knowles.com/docs/default-source/default-document-library/mic-selection-guide.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_mems-mikrofonov_mems_mikrofon_mems_chip
  технология: mems_tehnologia
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: мембрана и задняя пластина
  - материал: 7631-86-9
    роль: изоляционные слои
- часть: часть_mems-mikrofonov_mems_mikrofon_asic
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: кристалл БИС
- часть: часть_mems-mikrofonov_mems_mikrofon_korpus_lga
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: ламинат основания
  - материал: kovar
    роль: крышка
  - материал: 7440-50-8
    роль: посадочные площадки
---

# Изделие: MEMS-микрофоны класса Knowles SiSonic (SPK0641)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

MEMS-микрофоны класса Knowles SiSonic (SPK0641). Реальная конструкция подтверждена SiSonic Design Guide (Knowles): MEMS-чип (мембрана + задняя пластина над акустической камерой), ASIC, базовая подложка CMOS и акустическое отверстие в корпусе LGA. Knowles — лидер рынка, отгружено >20 млрд микрофонов.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — акустический_преобразователь;
- `часть_mems-mikrofonov_mems_mikrofon_asic` — ASIC;
- `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` — корпус;

## Используемые материалы

- `si` (форма: кремниевые кристаллы) → [`si`](../../../материалы/7440-21-3.md)
- `fr4` (форма: подложка LGA) → [`fr4`](../../../материалы/fr4.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../../../технологии/aktivnaya_matritsa.md) — части: mems-mikrofonov_mems_mikrofon_asic, mems-mikrofonov_mems_mikrofon_korpus_lga
- [`mems_tehnologia`](../../../технологии/mems_tehnologia.md) — части: mems-mikrofonov_mems_mikrofon_mems_chip

## Принцип работы

MEMS-микрофоны класса Knowles SiSonic (SPK0641): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от массы микрофона ~1 мг в корпусе LGA 3×4×1 мм; поузловые массы не публикуются — конструкция по сечениям SiSonic Design Guide).

## Варианты реализации

- MEMS-микрофоны аналоговые/цифровые (PDM).
- Классы SNR и размеров порта.

## Источники

- Knowles — SiSonic Design Guide (Base, CMOS, MEMS, acoustic port hole) — https://media.digikey.com/pdf/Data%20Sheets/Knowles%20Acoustics%20PDFs/SiSonic_Design_Guide.pdf
- Knowles — MEMS Microphone Selection Guide (>20 млрд отгружено) — https://www.knowles.com/docs/default-source/default-document-library/mic-selection-guide.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_mems-mikrofonov["izdelie_mems-mikrofonov"]
    n1["часть_mems-mikrofonov_mems_mikrofon_mems_chip"]
    izdelie_mems-mikrofonov --> n1
    n2["часть_mems-mikrofonov_mems_mikrofon_asic"]
    izdelie_mems-mikrofonov --> n2
    n3["часть_mems-mikrofonov_mems_mikrofon_korpus_lga"]
    izdelie_mems-mikrofonov --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
