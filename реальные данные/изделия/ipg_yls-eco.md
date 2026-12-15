---
id: izdelie_ipg_yls-eco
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
- часть_ipg_yls-eco_ipg_yls_eco_shkaf
- часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya
- часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
- часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
- часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
- часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya
- часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
материалы_частей:
- часть: часть_ipg_yls-eco_ipg_yls_eco_shkaf
  материал: ss_aisi_304
  форма: листовые панели
  доля_массы: 0.29
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya
  материал: electrical_steel
  форма: шихтованные сердечники
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: m290-35a-teksturovannyi
    обоснование_выбора: основной вариант материала electrical_steel
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
  материал: 7440-50-8
  форма: паяные пакеты пластин
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
  материал: 7440-50-8
  форма: фрезерованные холодные плиты
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
  материал: al_6061-t6
  форма: корпуса
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya
  материал: fr4
  форма: платы
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
  материал: ss_aisi_304
  форма: оплётка и гильзы
  доля_массы: 0.02
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 380.0
  габариты_mm:
    l: 860
    w: 810
    h: 1210
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_ipg_yls-eco_ipg_yls_eco_shkaf
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: панели и двери
  - материал: stal_st3
    роль: силовая рама
- часть: часть_ipg_yls-eco_ipg_yls_eco_shkaf
  технология: lbw
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya
  технология: izolirovannye_emalyu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: electrical_steel
    роль: магнитопроводы трансформаторов и дросселей
  - материал: 7440-50-8
    роль: обмотки и силовые шины
  - материал: al_6061-t6
    роль: охладители силовых ключей
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: пластины водо-водяного теплообменника
  - материал: ss_316l
    роль: трубки, бак, фитинги
  - материал: 9002-84-0
    роль: уплотнения и прокладки
- часть: часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
  технология: lbw
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: холодные плиты и теплоотводы
  - материал: al_6061-t6
    роль: корпуса модулей
  - материал: 24304-00-5
    роль: субмонтажи диодов
- часть: часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
  технология: vityagivanie_opticheskogo_volokna
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: кварцевое двухоболочечное волокно
  - материал: al_6061-t6
    роль: герметичный бокс и катушка
  - материал: silikon-pena_20_30_shore_a
    роль: акустическое демпфирование
- часть: часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
  технология: splavlenie_opticheskih_volokon
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы управления
  - материал: 7440-50-8
    роль: дорожки, разъёмы, кабели
  - материал: 7440-21-3
    роль: контроллеры и ПЛИС
- часть: часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya
  технология: parylene_c
  доля_использования: 1.0
- часть: часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
  технология: pletenie_opletki
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: броня-оплётка и гильзы разъёмов
  - материал: 14808-60-7
    роль: кварцевое процессное волокно
  - материал: pe
    роль: внешняя оболочка кабеля
- часть: часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
  технология: obzhim_kontaktov
  доля_использования: 1.0
наследуемые_материалы:
- материал: ss_aisi_304
  форма: листовые панели
  суммарная_доля_массы: 0.29
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_shkaf
- материал: electrical_steel
  форма: шихтованные сердечники
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya
- материал: 7440-50-8
  форма: паяные пакеты пластин
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
- материал: 7440-50-8
  форма: фрезерованные холодные плиты
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
- материал: al_6061-t6
  форма: корпуса
  суммарная_доля_массы: 0.07
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
- материал: fr4
  форма: платы
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya
- материал: ss_aisi_304
  форма: оплётка и гильзы
  суммарная_доля_массы: 0.02
  источники_частей:
  - часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 50
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 50.0
    - 500.0
    единица: kg
  - имя: выходная_мощность
    диапазон:
    - 1000
    - 10000
    единица: W
  пределы:
    max_единиц_в_системе: 50
    min_мощности: 1000
    max_мощности: 10000
    min_массы: 50.0
    max_массы: 500.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на chiller+power supply); типовая установка: IPG YLS-2000-ECO (856×806×1206
    mm, 380 kg, 2 kW, 1070 nm, wall-plug efficiency >50%); YLS-10000-ECO (410-440
    kg, 10 kW)'
  ограничивающие_части:
  - часть_ipg_yls-eco_core (Yb-doped fiber + pump diodes — критическая зависимость
    от IPG Photonics поставок)
  - часть_ipg_yls-eco_housing (aluminum cabinet + air/water chiller — стандартное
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
    url: https://www.gophotonics.com/products/lasers/ipg-photonics/29-152-yls-1000-eco;
      https://www.ipgphotonics.com/resources/product-brochures/yls-eco-high-efficiency-lasers;
      https://pdf.directindustry.com/pdf/ipg-photonics-corporation/yls-eco-series/29249-1140218.html
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-12-08
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.ipgphotonics.com/products/lasers/industrial-cw-fiber-lasers/high-efficiency-fiber-lasers'
  проверено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: IPG Photonics YLS-1000-ECO — высокоэффективный иттербиевый волоконный лазер серии YLS-ECO (1–6 кВт, шкаф 380 кг)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

IPG Photonics YLS-1000-ECO — высокоэффективный иттербиевый волоконный лазер серии YLS-ECO (1–6 кВт, шкаф 380 кг). Реальный серийный продукт: IPG YLS-1000-ECO из линейки YLS-ECO (КПД от розетки >50 %, 1074±6 нм, режим CW/модулированный 0–5 кГц, стабильность ±2 %, регулировка 10–100 %). Шкаф 380 кг содержит избыточные модули одноэмиттерных насосных диодов, активное иттербиевое волокно в изолированном боксе, силовой блок IPG, жидкостный контур охлаждения, блок управления и процессный жгут; точных поэлементных масс IPG не публикует — доли инженерная оценка.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_ipg_yls-eco_ipg_yls_eco_shkaf` — шкаф;
- `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` — блок_питания;
- `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` — система_охлаждения;
- `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` — насосные_диодные_модули;
- `часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator` — волоконный_резонатор;
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — блок_управления;
- `часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut` — оптический_жгут;

## Используемые материалы

- `ss_aisi_304` (форма: листовые панели) → [`ss_aisi_304`](../материалы/ss_aisi_304.md)
- `electrical_steel` (форма: шихтованные сердечники) → [`electrical_steel`](../материалы/electrical_steel.md)
- `copper` (форма: паяные пакеты пластин) → [`copper`](../материалы/7440-50-8.md)
- `copper` (форма: фрезерованные холодные плиты) → [`copper`](../материалы/7440-50-8.md)
- `al_6061-t6` (форма: корпуса) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `fr4` (форма: платы) → [`fr4`](../материалы/fr4.md)
- `ss_aisi_304` (форма: оплётка и гильзы) → [`ss_aisi_304`](../материалы/ss_aisi_304.md)

## Используемые технологии

- [`izolirovannye_emalyu`](../технологии/izolirovannye_emalyu.md) — части: ipg_yls-eco_ipg_yls_eco_blok_pitaniya
- [`lbw`](../технологии/lbw.md) — части: ipg_yls-eco_ipg_yls_eco_shkaf, ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
- [`obzhim_kontaktov`](../технологии/obzhim_kontaktov.md) — части: ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
- [`parylene_c`](../технологии/parylene_c.md) — части: ipg_yls-eco_ipg_yls_eco_blok_upravleniya
- [`payka_silovyh_kontaktov`](../технологии/payka_silovyh_kontaktov.md) — части: ipg_yls-eco_ipg_yls_eco_blok_pitaniya, ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli
- [`pletenie_opletki`](../технологии/pletenie_opletki.md) — части: ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: ipg_yls-eco_ipg_yls_eco_shkaf
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: ipg_yls-eco_ipg_yls_eco_blok_upravleniya
- [`splavlenie_opticheskih_volokon`](../технологии/splavlenie_opticheskih_volokon.md) — части: ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator
- [`vityagivanie_opticheskogo_volokna`](../технологии/vityagivanie_opticheskogo_volokna.md) — части: ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator

## Принцип работы

IPG Photonics YLS-1000-ECO — высокоэффективный иттербиевый волоконный лазер серии YLS-ECO (1–6 кВт, шкаф 380 кг): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (общая масса 380 кг и габариты 856×806×1206 мм — карточка YLS-1000-ECO (GoPhotonics/IPG); распределение массы по узлам шкафа — инженерная оценка по составу промышленных волоконных лазеров IPG (БП с интегрированной защитой, контур охлаждения, избыточные диодные модули, акустически изолированный волоконный резонатор)).

## Варианты реализации

- IPG YLS-ECO волоконные лазеры разных мощностей.
- Конфигурации излучения (одномод/многомод).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): IPG Photonics YLS-ECO (продуктовая линейка High-Efficiency Fiber Lasers + лист данных YLS-серии): полный перечень по пунктам архитектуры шкафа — избыточные модули одноэмиттерных насосных диодов, активное иттербиевое волокно в изолированном боксе, силовой блок, жидкостный контур охлаждения, блок управления, процессный оптический жгут, шкаф (КПД >50 %, 1074±6 нм, CW/модуляция 0–5 кГц, 10–100 % регулировка): сопоставление обеих сторон — все 7 частей BOM (шкаф, блок питания, система охлаждения, насосные диодные модули, волоконный резонатор, блок управления, процессный оптический жгут) подтверждены архитектурой источника дословно; упущенных по источнику узлов нет; материалы шкафа/контура (нерж. сталь панелей и пр.) — инженерные оценки (IPG поэлементные массы и материалы не публикует — зафиксировано в карточке), не удаляются (п. 3.6); технологии источника (волоконная технология, литьё панелей, SMT-монтаж плат управления) имеют записи — https://www.ipgphotonics.com/products/lasers/industrial-cw-fiber-lasers/high-efficiency-fiber-lasers
- YLS-1000-ECO карточка (856×806×1206 мм, 380 кг, волокно 50/100/200 мкм) — https://www.gophotonics.com/products/lasers/ipg-photonics/29-152-yls-1000-eco
- IPG YLS-ECO High Efficiency Lasers Brochure (КПД >50 %) — https://www.ipgphotonics.com/resources/product-brochures/yls-eco-high-efficiency-lasers
- YLS-ECO SERIES — спецификация (1074±6 нм, CW/модуляция 0–5 кГц, ±2 %) — https://pdf.directindustry.com/pdf/ipg-photonics-corporation/yls-eco-series/29249-1140218.html
- YLS-Series datasheet (интегрированный куло́н/beam switch, габариты) — https://cdn.specpick.com/pdfs/photonics/29_152_yls_10000.pdf
- IPG YLS-5000/6000 Manual (встроенный чиллер, цепи безопасности) — https://www.scribd.com/document/860291955/IPG-YLS-5000-Manual

## Декомпозиция

```mermaid
graph TD
    izdelie_ipg_yls-eco["izdelie_ipg_yls-eco"]
    n1["часть_ipg_yls-eco_ipg_yls_eco_shkaf"]
    izdelie_ipg_yls-eco --> n1
    n2["часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya"]
    izdelie_ipg_yls-eco --> n2
    n3["часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya"]
    izdelie_ipg_yls-eco --> n3
    n4["часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli"]
    izdelie_ipg_yls-eco --> n4
    n5["часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator"]
    izdelie_ipg_yls-eco --> n5
    n6["часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya"]
    izdelie_ipg_yls-eco --> n6
    n7["часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut"]
    izdelie_ipg_yls-eco --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня МАТЕРИАЛОВ И ТЕХНОЛОГИЙ с продуктовой страницей IPG YLS-ECO от полного перечня источника (правила_полноты_состава.md, редакция 2026-12-06, веб-поиск 2026-12-08): статус «проверено», охват «материалы_и_технологии» на уровне модулей источника; все 7 частей подтверждены; материалы/доли — инженерные оценки (зафиксировано); check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->
