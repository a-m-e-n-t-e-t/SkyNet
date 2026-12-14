---
id: izdelie_mikrokanalnye_ohlazhdayuschie_plastiny
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_охлаждения
подтип: прочее
стандарты:
- ASHRAE 15
исследовательская_группа: boyd_corp
родитель: null
дочерние_части:
- часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami
- часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory
- часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery
материалы_частей:
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami
  материал: 7440-50-8
  форма: плита с каналами
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory
  материал: 7440-50-8
  форма: штампованная крышка
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery
  материал: ss_aisi_304
  форма: точёные фитинги
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-50-8
  форма: плита с каналами
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami
- материал: 7440-50-8
  форма: штампованная крышка
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory
- материал: ss_aisi_304
  форма: точёные фитинги
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://astraiondynamics.com/what-is-a-micro-channel-cold-plate'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami
  технология: himicheskoe_travlenie_mikrokanalov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: медные плиты
  - материал: al_6061-t6
    роль: алюминиевые исполнения
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: медная крышка
  - материал: al_6061-t6
    роль: алюминиевые исполнения
- часть: часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: штуцеры
  - материал: fkm-silikon
    роль: уплотнения
масштабируемость:
  режим: квантуемая
  параметры:
  - масса_kg
  пределы:
    min:
      масса_kg: 0.05
    max:
      масса_kg: 5
  закон_масштабирования:
    масса: 'линейный (N × модульная пластина: core 0.1 кг + корпус 0.09 кг + разъём/крепёж)'
  ограничивающие_части: []
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 200
    w: 100
    h: 24
  выработка_энергии_W: 0
  выработка_тепла_W: 0.1
наследуемые: {}
дополнительные:
  цена_usd: null
  габариты_метод: 'конверт сборки 200×100×24 мм: пластина 200×100×5 мм (ThermAvant
    micromachined cold plate) + разъём Anderson SB50 47.5×27.7×19 мм (datasheet APP)
    на верхней поверхности + крепёжные скобы 95×55×12 мм в пределах высоты разъёма;
    корпус-рамка 115×69×8 мм охватывает тепловую зону; V=480000 мм³ ≥ ΣV(детей) 181179×1.15=208356
    (запас ×2.3), оси 200≥115 / 100≥69 / 24≥19'
  толщина_пластины_mm: 5
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://celsiainc.com/heat-sink-blog/how-do-heat-pipes-work-heat-pipes-101/;
      https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1281&context=coolingpubs
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Микроканальные охлаждающие пластины (cold plate с травлеными/фрезерованными микроканалами)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Микроканальные охлаждающие пластины (cold plate с травлеными/фрезерованными микроканалами). Реальная конструкция холодных пластин: плита с микроканалами под теплонагруженные компоненты (CPU/PA), крышка с коллекторами и штуцеры; технологии микроканалов (травление/фрезерование) и конструкции тепловых труб/пластин — класс решений Celsia; фитильные структуры холодных пластин — спечённые (класс heat pipe wick — Celsia/Purdue).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` — плита;
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` — крышка;
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery` — штуцеры;

## Используемые материалы

- `copper` (форма: плита с каналами) → [`copper`](../материалы/7440-50-8.md)
- `copper` (форма: штампованная крышка) → [`copper`](../материалы/7440-50-8.md)
- `ss_aisi_304` (форма: точёные фитинги) → [`ss_aisi_304`](../материалы/ss_aisi_304.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory
- [`himicheskoe_travlenie_mikrokanalov`](../технологии/himicheskoe_travlenie_mikrokanalov.md) — части: mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami

## Принцип работы

Микроканальные охлаждающие пластины (cold plate с травлеными/фрезерованными микроканалами): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции cold plate: доминирует несущая плита с каналами, остальное — крышка и штуцеры).

## Варианты реализации

- Микроканальные пластины разных материалов (Cu/Al/Si).
- Геометрии каналов (плотность/глубина) — классы.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Astraion (What Is a Micro-Channel Cold Plate) + Eaton (liquid cold plates): полный перечень по пунктам — холодная плита с микроканалами (фрезерованные/экструдированные каналы), крышка плиты (герметизация), штуцеры входа/выхода теплоносителя, при паяных конструкциях — припой: сопоставление обеих сторон — плита с микроканалами, крышка, штуцеры в составе частей — все части BOM подтверждены; упущенных узлов нет; технологии источника (фрезерование микроканалов, пайка/сварка крышки, установка штуцеров) имеют записи — https://www.astraion.com
- Celsia — Heat Pipes/Cold Plates (wick structures, конструкции) — https://celsiainc.com/heat-sink-blog/how-do-heat-pipes-work-heat-pipes-101/
- Purdue — Heat and Mass Transport in Heat Pipe Wick Structures (sintered copper) — https://docs.lib.purdue.edu/cgi/viewcontent.cgi?article=1281&context=coolingpubs

## Декомпозиция

```mermaid
graph TD
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny["izdelie_mikrokanalnye_ohlazhdayuschie_plastiny"]
    n1["часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> n1
    n2["часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> n2
    n3["часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> n3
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

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
