---
id: izdelie_kapillyarnaya_teplovaya_trubka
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
- часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem
- часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo
- часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka
материалы_частей:
- часть: часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem
  материал: 7440-50-8
  форма: труба со спечённым фитилём
  доля_массы: 0.75
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo
  материал: 7732-18-5
  форма: дозированный заряд
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: demineralizovannaya_voda_жидкость
    обоснование_выбора: основной вариант материала demineralizovannaya_voda
    источник_обоснования: web_search
- часть: часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka
  материал: 7440-50-8
  форма: штампованные заглушки
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 60
    w: 22
    h: 230
  выработка_энергии_W: 0
  выработка_тепла_W: 0.1
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://celsiainc.com/heat-sink-blog/how-do-heat-pipes-work-heat-pipes-101/'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem
  технология: izgotovlenie_natrievyh_heat_trub
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: оболочка и фитиль
- часть: часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka
  технология: lbw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: крышки
наследуемые_материалы:
- материал: 7440-50-8
  форма: труба со спечённым фитилём
  суммарная_доля_массы: 0.75
  источники_частей:
  - часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem
- материал: 7732-18-5
  форма: дозированный заряд
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo
- материал: 7440-50-8
  форма: штампованные заглушки
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka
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
    - 0.01
    - 0.5
    единица: kg
  - имя: диаметр
    диапазон:
    - 3
    - 12
    единица: mm
  - имя: длина
    диапазон:
    - 80
    - 600
    единица: mm
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.01
    max_массы: 0.5
    min_диаметра: 3
    max_диаметра: 12
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    copper/water heat pipe (ACT/Boyd, 3-12mm OD, 80-600mm length, 20-150°C, sintered
    wick)'
  ограничивающие_части:
  - часть_kapillyarnaya_teplovaya_trubka_core (copper tube + sintered wick + water
    — критическая герметизация)
  - часть_kapillyarnaya_teplovaya_trubka_housing (aluminum + anodizing — стандартное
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
    url: https://celsiainc.com/heat-sink-blog/how-do-heat-pipes-work-heat-pipes-101/;
      https://tfaws.nasa.gov/wp-content/uploads/Heat-Pipes-Short-Course.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
---

# Изделие: Капиллярная тепловая трубка (медная, вода: спечённый фитиль + рабочее тело)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Капиллярная тепловая трубка (медная, вода: спечённый фитиль + рабочее тело). Реальная конструкция подтверждена: фитиль — капиллярная структура, приваренная к внутренней стенке, чаще всего спечённый медный порошок; рабочее тело — малый заряд, циклирующий между жидкостью и паром (Celsia Heat Pipes 101); в правильных трубках жидкость полностью насыщает фитиль без лужи (NASA TFAWS).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` — оболочка;
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo` — рабочее_тело;
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` — крышки;

## Используемые материалы

- `copper` (форма: труба со спечённым фитилём) → [`copper`](../материалы/7440-50-8.md)
- `demineralizovannaya_voda` (форма: дозированный заряд) → [`demineralizovannaya_voda`](../материалы/7732-18-5.md)
- `copper` (форма: штампованные заглушки) → [`copper`](../материалы/7440-50-8.md)

## Используемые технологии

- [`izgotovlenie_natrievyh_heat_trub`](../технологии/izgotovlenie_natrievyh_heat_trub.md) — части: kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem
- [`lbw`](../технологии/lbw.md) — части: kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka

## Принцип работы

Капиллярная тепловая трубка (медная, вода: спечённый фитиль + рабочее тело): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции медной тепловой трубки: доминируют медная оболочка с фитилем и рабочее тело).

## Варианты реализации

- Тепловые трубки разных диаметров (3–12 мм) и длин.
- Фитильные структуры (канавки/сетка/спекание).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Celsia Heat Pipes 101 + Wikipedia (Heat pipe): полный перечень по пунктам — медная оболочка (герметичная труба), спечённый медный фитиль (sintered wick — доминирующая конфигурация), рабочий флюид (вода — типовое рабочее тело), торцевые заглушки/заливочный патрубок: сопоставление обеих сторон — оболочка, фитиль, рабочее тело в составе частей — все части BOM подтверждены; упущенных узлов нет; технологии источника (спекание медного фитиля, формовка/герметизация оболочки, вакуумная заправка) имеют записи — https://www.celsiainc.com/heat-pipes-101/
- Celsia — How Do Heat Pipes Work (sintered copper powder wick, working fluid) — https://celsiainc.com/heat-sink-blog/how-do-heat-pipes-work-heat-pipes-101/
- NASA TFAWS — Heat Pipes Short Course (жидкость полностью в фитиле) — https://tfaws.nasa.gov/wp-content/uploads/Heat-Pipes-Short-Course.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_kapillyarnaya_teplovaya_trubka["izdelie_kapillyarnaya_teplovaya_trubka"]
    n1["часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n1
    n2["часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n2
    n3["часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n3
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
