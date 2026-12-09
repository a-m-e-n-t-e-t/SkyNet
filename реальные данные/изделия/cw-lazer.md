---
id: izdelie_cw-lazer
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
- часть_cw-lazer_cw_lazer_korpus
- часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm
- часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
- часть_cw-lazer_cw_lazer_rezonatornaya_optika
- часть_cw-lazer_cw_lazer_termoelektricheskiy_modul
- часть_cw-lazer_cw_lazer_plata_upravleniya
материалы_частей:
- часть: часть_cw-lazer_cw_lazer_korpus
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.34
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm
  материал: 1303-00-0
  форма: полупроводниковые чипы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: gaas_монокристаллический
    обоснование_выбора: основной вариант материала gaas
    источник_обоснования: web_search
- часть: часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
  материал: nd_yvo4
  форма: оптические кристаллы
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: nd_yvo4_монокристаллический
    обоснование_выбора: основной вариант материала nd_yvo4
    источник_обоснования: web_search
- часть: часть_cw-lazer_cw_lazer_rezonatornaya_optika
  материал: 14808-60-7
  форма: оптические детали
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
- часть: часть_cw-lazer_cw_lazer_termoelektricheskiy_modul
  материал: 1304-82-1
  форма: термоэлектрические столбики
  доля_массы: 0.17
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_cw-lazer_cw_lazer_plata_upravleniya
  материал: fr4
  форма: платы
  доля_массы: 0.23
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 600
    w: 400
    h: 200
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_cw-lazer_cw_lazer_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус и термобаза
  - материал: silikon_40_50_shore_a
    роль: уплотнения разъёмов
- часть: часть_cw-lazer_cw_lazer_korpus
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1303-00-0
    роль: излучающий чип (гетероструктура InGaAlAs/GaAs)
  - материал: 7440-50-8
    роль: теплоотводное основание
  - материал: 24304-00-5
    роль: электроизоляционный субмонтаж
- часть: часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm
  технология: galvanika
  доля_использования: 1.0
- часть: часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
  технология: metod_chohralskogo
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: nd_yvo4
    роль: активный кристалл (генерация 1064 нм)
  - материал: 12690-20-9
    роль: нелинейный кристалл удвоения частоты
  - материал: invar_36
    роль: держатель с малым ТКЛР
- часть: часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
  технология: frezervanie_chpu
  доля_использования: 1.0
- часть: часть_cw-lazer_cw_lazer_rezonatornaya_optika
  технология: ionno-luchevoe_raspylenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: линзы и подложки зеркал
  - материал: 7631-86-9
    роль: диэлектрические зеркальные/просветляющие слои
- часть: часть_cw-lazer_cw_lazer_rezonatornaya_optika
  технология: cmp
  доля_использования: 1.0
- часть: часть_cw-lazer_cw_lazer_termoelektricheskiy_modul
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1304-82-1
    роль: ветви Пельтье
  - материал: 1344-28-1
    роль: керамические пластины модуля
  - материал: 7440-50-8
    роль: токовые перемычки
- часть: часть_cw-lazer_cw_lazer_plata_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: печатные платы драйвера
  - материал: 7440-50-8
    роль: токовые дорожки и шины
  - материал: 7440-21-3
    роль: контроллеры и силовые ключи
- часть: часть_cw-lazer_cw_lazer_plata_upravleniya
  технология: parylene_c
  доля_использования: 1.0
наследуемые_материалы:
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.34
  источники_частей:
  - часть_cw-lazer_cw_lazer_korpus
- материал: 1303-00-0
  форма: полупроводниковые чипы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm
- материал: nd_yvo4
  форма: оптические кристаллы
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
- материал: 14808-60-7
  форма: оптические детали
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_cw-lazer_cw_lazer_rezonatornaya_optika
- материал: 1304-82-1
  форма: термоэлектрические столбики
  суммарная_доля_массы: 0.17
  источники_частей:
  - часть_cw-lazer_cw_lazer_termoelektricheskiy_modul
- материал: fr4
  форма: платы
  суммарная_доля_массы: 0.23
  источники_частей:
  - часть_cw-lazer_cw_lazer_plata_upravleniya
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
    - 5.0
    - 200.0
    единица: kg
  - имя: длина_единицы
    диапазон:
    - 220.0
    - 900.0
    единица: mm
  пределы:
    max_единиц_в_системе: 50
    min_массы: 5.0
    max_массы: 200.0
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.05 (5%
    overhead на chiller+power supply); типовая установка: Coherent Diamond C-30 (220×327×106
    mm, 6 kg) для low-power, IPG YLS-2000 (580×900×1200 mm, 70 kg) для high-power'
  ограничивающие_части:
  - часть_cw-lazer_core (gain medium + pump diodes — критическая зависимость от IPG/Coherent)
  - часть_cw-lazer_housing (aluminum extrusion + anodizing — стандартное производство)
полнота_состава:
  статус: не_проверено
  причина: 'класс компактных CW DPSS-лазеров 532 нм (Nd:YVO4+KTP, накачка 808 нм): Coherent Sapphire LP / Thorlabs — класс-референсы; карточка — типовой OEM-модуль из CSV (обезличенный «CW-лазер»), не конкретная модель производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.coherent.com/resources/file/view/key/sapphire-lp-ds; https://www.thorlabs.com/532-nm-diode-pumped-solid-state-dpss-lasers;
      https://www.directed-energy.net/laser/sapphirepm.html
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Компактный CW DPSS-лазер 532 нм (класс Coherent Sapphire LP / Thorlabs 532 nm DPSS): Nd:YVO4+KTP, накачка диодом 808 нм

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Компактный CW DPSS-лазер 532 нм (класс Coherent Sapphire LP / Thorlabs 532 nm DPSS): Nd:YVO4+KTP, накачка диодом 808 нм. «CW-лазер» канонической массы 0,5 кг интерпретирован как серийный OEM-модуль непрерывного DPSS-лазера 532 нм (класс Coherent Sapphire: головка 125×70×34 мм, 0,35 кг, до 60 Вт потребления). Декомпозиция — по реальной схеме DPSS: диод 808 нм, композитный кристалл Nd:YVO4+KTP, TEC, резонаторная оптика, драйвер; поэлементные массы производитель не публикует, поэтому доли — оценка.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_cw-lazer_cw_lazer_korpus` — корпус;
- `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` — лазерный_диод;
- `часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp` — активный_элемент;
- `часть_cw-lazer_cw_lazer_rezonatornaya_optika` — оптика;
- `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` — термоэлектрический_модуль;
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — плата_управления;

## Используемые материалы

- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `gaas` (форма: полупроводниковые чипы) → [`gaas`](../материалы/1303-00-0.md)
- `nd_yvo4` (форма: оптические кристаллы) → [`nd_yvo4`](../материалы/nd_yvo4.md)
- `quartz` (форма: оптические детали) → [`quartz`](../материалы/14808-60-7.md)
- `bi2te3` (форма: термоэлектрические столбики) → [`bi2te3`](../материалы/1304-82-1.md)
- `fr4` (форма: платы) → [`fr4`](../материалы/fr4.md)

## Используемые технологии

- [`anodirovanie`](../технологии/anodirovanie.md) — части: cw-lazer_cw_lazer_korpus
- [`cmp`](../технологии/cmp.md) — части: cw-lazer_cw_lazer_rezonatornaya_optika
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: cw-lazer_cw_lazer_korpus, cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
- [`galvanika`](../технологии/galvanika.md) — части: cw-lazer_cw_lazer_nasosnyy_diod_808nm
- [`ionno-luchevoe_raspylenie`](../технологии/ionno-luchevoe_raspylenie.md) — части: cw-lazer_cw_lazer_rezonatornaya_optika
- [`metod_chohralskogo`](../технологии/metod_chohralskogo.md) — части: cw-lazer_cw_lazer_kristall_nd_yvo4_ktp
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: cw-lazer_cw_lazer_nasosnyy_diod_808nm
- [`parylene_c`](../технологии/parylene_c.md) — части: cw-lazer_cw_lazer_plata_upravleniya
- [`payka_silovyh_kontaktov`](../технологии/payka_silovyh_kontaktov.md) — части: cw-lazer_cw_lazer_termoelektricheskiy_modul
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: cw-lazer_cw_lazer_plata_upravleniya

## Принцип работы

Компактный CW DPSS-лазер 532 нм (класс Coherent Sapphire LP / Thorlabs 532 nm DPSS): Nd:YVO4+KTP, накачка диодом 808 нм: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (массы головки 0,35 кг и отдельного БП 0,25 кг из паспорта Coherent Sapphire LP; распределение по узлам внутри модуля 0,5 кг — инженерная оценка по teardown directed-energy.net и классической схеме DPSS-модуля).

## Варианты реализации

- CW-лазеры разных длин волн и мощностей.
- Одночастотные (узкая линия) и многомодовые классы.

## Источники

- Coherent Sapphire LP datasheet (головка 0,35 кг, БП 0,25 кг) — https://www.coherent.com/resources/file/view/key/sapphire-lp-ds
- Thorlabs 532 nm DPSS Lasers (Nd:YVO4 + KTP, накачка 808 нм) — https://www.thorlabs.com/532-nm-diode-pumped-solid-state-dpss-lasers
- Reverse-Engineering the Coherent Sapphire (teardown) — https://www.directed-energy.net/laser/sapphirepm.html
- Sapphire 532 SF — карточка изделия (головка 125×70×34 мм) — https://www.gophotonics.com/products/lasers/coherent-corp/29-263-sapphire-532-sf
- Diode-pumped solid-state laser — Wikipedia — https://en.wikipedia.org/wiki/Diode-pumped_solid-state_laser

## Декомпозиция

```mermaid
graph TD
    izdelie_cw-lazer["izdelie_cw-lazer"]
    n1["часть_cw-lazer_cw_lazer_korpus"]
    izdelie_cw-lazer --> n1
    n2["часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm"]
    izdelie_cw-lazer --> n2
    n3["часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp"]
    izdelie_cw-lazer --> n3
    n4["часть_cw-lazer_cw_lazer_rezonatornaya_optika"]
    izdelie_cw-lazer --> n4
    n5["часть_cw-lazer_cw_lazer_termoelektricheskiy_modul"]
    izdelie_cw-lazer --> n5
    n6["часть_cw-lazer_cw_lazer_plata_upravleniya"]
    izdelie_cw-lazer --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
