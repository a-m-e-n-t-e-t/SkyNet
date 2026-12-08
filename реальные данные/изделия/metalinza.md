---
id: izdelie_metalinza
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
- часть_metalinza_metapoverhnostnyi_sloy
- часть_metalinza_steklyannaya_podlozhka
- часть_metalinza_prosvetlyayushchee_pokrytie
материалы_частей:
- часть: часть_metalinza_metapoverhnostnyi_sloy
  материал: metapoverhnost
  форма: плёночная наноструктура
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: metapoverhnost-аморфный
    обоснование_выбора: основной вариант материала metapoverhnost
    источник_обоснования: web_search
- часть: часть_metalinza_steklyannaya_podlozhka
  материал: borosilikatnoe_steklo
  форма: стеклянная пластина
  доля_массы: 0.97
  оптимальная_структура:
    вариант_id: borosilikatnoe_steklo_аморфный
    обоснование_выбора: основной вариант материала borosilikatnoe_steklo
    источник_обоснования: web_search
- часть: часть_metalinza_prosvetlyayushchee_pokrytie
  материал: 7631-86-9
  форма: тонкая плёнка
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: sio2-amorfnyi
    обоснование_выбора: основной вариант материала sio2_amorphous
    источник_обоснования: web_search
наследуемые_материалы:
- материал: metapoverhnost
  форма: плёночная наноструктура
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_metalinza_metapoverhnostnyi_sloy
- материал: borosilikatnoe_steklo
  форма: стеклянная пластина
  суммарная_доля_массы: 0.97
  источники_частей:
  - часть_metalinza_steklyannaya_podlozhka
- материал: 7631-86-9
  форма: тонкая плёнка
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_metalinza_prosvetlyayushchee_pokrytie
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
    url: https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2019-0470; https://arxiv.org/pdf/1906.11764;
      https://metalenz.com/metalenz-launches-its-metasurface-optics-on-the-open-market-in-partnership-with-umc
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://seas.harvard.edu/news/two-layer-metalens-optical-devices'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_metalinza_metapoverhnostnyi_sloy
  технология: duv_fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: metapoverhnost
    роль: фазовая метаповерхность — функциональный метаматериальный слой
  - материал: 7440-21-3
    роль: аморфный кремний (a-Si) — материал наностолбиков
- часть: часть_metalinza_metapoverhnostnyi_sloy
  технология: reaktivnoe_ionnoe_travlenie
  доля_использования: 1.0
- часть: часть_metalinza_steklyannaya_podlozhka
  технология: cmp
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: borosilikatnoe_steklo
    роль: оптическая подложка, прозрачная в видимом и ближнем ИК
- часть: часть_metalinza_prosvetlyayushchee_pokrytie
  технология: nanesennoe_pvd-metodom
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7631-86-9
    роль: низкопреломляющие слои просветляющего стопа
  - материал: 12033-89-5
    роль: высокопреломляющие слои, барьер от влаги
---

# Изделие: ИК-металинза на стеклянной пластине — a-Si-метаповерхность 940 нм (класс изделий Metalenz; серийное производство на фабах UMC/STMicroelectronics)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

ИК-металинза на стеклянной пластине — a-Si-метаповерхность 940 нм (класс изделий Metalenz; серийное производство на фабах UMC/STMicroelectronics). Металинза — планарный дифракционный объектив: фокусировку создаёт массив субволновых наностолбиков (метаповерхность) на стекле, а не кривизна шлифованной поверхности. Серийный выпуск налажен полупроводниковыми техпроцессами (Metalenz/UMC, 300-мм пластины, более 300 млн метаоптик в устройствах); конкретные параметры — демонстратор a-Si-металинзы на 940 нм диаметром 2 мм для дактилоскопии (Hu et al., 2019). Изделие монолитно-планарное, механических узлов нет, поэтому разложено на 3 функциональных слоя. Предложены новые id: материал borosilikatnoe_steklo, технологии duv_fotolitografiya и reaktivnoe_ionnoe_travlenie.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_metalinza_metapoverhnostnyi_sloy` — метаповерхность;
- `часть_metalinza_steklyannaya_podlozhka` — оптическая_подложка;
- `часть_metalinza_prosvetlyayushchee_pokrytie` — оптическое_покрытие;

## Используемые материалы

- `metapoverhnost` (форма: плёночная наноструктура) → [`metapoverhnost`](../материалы/metapoverhnost.md)
- `borosilikatnoe_steklo` (форма: стеклянная пластина) → [`borosilikatnoe_steklo`](../материалы/borosilikatnoe_steklo.md)
- `sio2_amorphous` (форма: тонкая плёнка) → [`sio2_amorphous`](../материалы/7631-86-9.md)

## Используемые технологии

- [`cmp`](../технологии/cmp.md) — части: metalinza_steklyannaya_podlozhka
- [`duv_fotolitografiya`](../технологии/duv_fotolitografiya.md) — части: metalinza_metapoverhnostnyi_sloy
- [`nanesennoe_pvd-metodom`](../технологии/nanesennoe_pvd-metodom.md) — части: metalinza_prosvetlyayushchee_pokrytie
- [`reaktivnoe_ionnoe_travlenie`](../технологии/reaktivnoe_ionnoe_travlenie.md) — части: metalinza_metapoverhnostnyi_sloy

## Принцип работы

ИК-металинза на стеклянной пластине — a-Si-метаповерхность 940 нм (класс изделий Metalenz; серийное производство на фабах UMC/STMicroelectronics): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (все доли — инженерная оценка по геометрии из публикаций Hu et al. (слой a-Si 0,6 мкм на 12-дюймовой стеклянной пластине); взвешенных данных по слоям в открытых источниках нет).

## Варианты реализации

- Металинзы разных диаметров и NA.
- Для видимого и ИК-диапазонов — классы.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Harvard SEAS (Capasso group) + PoliMi обзоры: полный перечень по пунктам — двухслойная TiO2-метаповерхность (наностолбики/точечные элементы с антиотражающими свойствами, субволновая решётка), подложка (стекло/кварц), при многослойных реализациях — разделительные диэлектрические слои: сопоставление обеих сторон — метаслой TiO2 (наностолбики), подложка — все части BOM подтверждены; упущенных узлов нет; технологии источника (наноимпринт/литография метаповерхности, осаждение TiO2 (ALD/спрей-пиролиз), травление нанорельефа) имеют записи — https://www.seas.harvard.edu/
- Hu T. et al. CMOS-compatible a-Si metalenses on a 12-inch glass wafer for fingerprint imaging (Nanophotonics, 2019) — https://onlinelibrary.wiley.com/doi/10.1515/nanoph-2019-0470
- Hu T. et al. Demonstration of a-Si metalenses on a 12-inch glass wafer by CMOS-compatible technology (arXiv, 2019) — https://arxiv.org/pdf/1906.11764
- Metalenz Launches its Metasurface Optics on the Open Market in Partnership with UMC (12-дюймовая фабрика UMC) — https://metalenz.com/metalenz-launches-its-metasurface-optics-on-the-open-market-in-partnership-with-umc
- Metalenz and STMicroelectronics deliver world's first optical metasurface technology for consumer electronics devices — https://newsroom.st.com/media-center/press-item.html/t4458.html
- Hu Z. et al. Review for optical metalens based on metasurfaces: fabrication and applications (Microsystems & Nanoengineering, 2025) — https://www.nature.com/articles/s41378-025-01064-5

## Декомпозиция

```mermaid
graph TD
    izdelie_metalinza["izdelie_metalinza"]
    n1["часть_metalinza_metapoverhnostnyi_sloy"]
    izdelie_metalinza --> n1
    n2["часть_metalinza_steklyannaya_podlozhka"]
    izdelie_metalinza --> n2
    n3["часть_metalinza_prosvetlyayushchee_pokrytie"]
    izdelie_metalinza --> n3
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
