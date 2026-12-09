---
id: izdelie_aesa_radar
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
- часть_aesa_radar_aesa_antennaya_reshetka
- часть_aesa_radar_aesa_tr_moduli
- часть_aesa_radar_aesa_svch_trakt
- часть_aesa_radar_aesa_cifrovaya_plata
- часть_aesa_radar_aesa_korpus_ohlazhdenie
- часть_aesa_radar_aesa_montazhnyi_uzel
материалы_частей:
- часть: часть_aesa_radar_aesa_antennaya_reshetka
  материал: 7440-50-8
  форма: плёночные проводники
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_aesa_radar_aesa_tr_moduli
  материал: gan_hemt
  форма: полупроводниковые кристаллы
  доля_массы: 0.38
  оптимальная_структура:
    вариант_id: gan_hemt_монокристаллический
    обоснование_выбора: основной вариант материала gan_hemt
    источник_обоснования: web_search
- часть: часть_aesa_radar_aesa_svch_trakt
  материал: 7440-50-8
  форма: гальваническая медь
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_aesa_radar_aesa_cifrovaya_plata
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_aesa_radar_aesa_korpus_ohlazhdenie
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.14
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_aesa_radar_aesa_montazhnyi_uzel
  материал: al_6061-t6
  форма: фрезерованные монтажные детали
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 840
    w: 840
    h: 200
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
технологии_частей:
- часть: часть_aesa_radar_aesa_antennaya_reshetka
  технология: fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: патч-излучатели и фидерные линии
  - материал: ptfe_microwave_substrate
    роль: СВЧ-подложка
  - материал: stekloplastik
    роль: радиопрозрачный радом (оценка)
- часть: часть_aesa_radar_aesa_tr_moduli
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: gan_hemt
    роль: GaN-МИС усилителей мощности
  - материал: ltcc_substrate
    роль: LTCC-подложки и корпуса модулей
  - материал: 24304-00-5
    роль: керамические теплоотводы кристаллов
- часть: часть_aesa_radar_aesa_tr_moduli
  технология: bare-die_integration
  доля_использования: 1.0
- часть: часть_aesa_radar_aesa_svch_trakt
  технология: fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: толстые слои СВЧ-линий
  - материал: ptfe_microwave_substrate
    роль: СВЧ-подложка тракта
- часть: часть_aesa_radar_aesa_svch_trakt
  технология: galvanika
  доля_использования: 1.0
- часть: часть_aesa_radar_aesa_cifrovaya_plata
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-21-3
    роль: ПЛИС/SoC, АЦП/ЦАП
  - материал: 7440-50-8
    роль: проводящие слои, пайка, контакты разъёмов
- часть: часть_aesa_radar_aesa_korpus_ohlazhdenie
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус-холодная плата
  - материал: ss_aisi_304
    роль: крепёж и уплотнения
- часть: часть_aesa_radar_aesa_montazhnyi_uzel
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: фланец/кронштейн
  - материал: ss_aisi_304
    роль: крепёж
наследуемые_материалы:
- материал: 7440-50-8
  форма: плёночные проводники
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_aesa_radar_aesa_antennaya_reshetka
- материал: gan_hemt
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.38
  источники_частей:
  - часть_aesa_radar_aesa_tr_moduli
- материал: 7440-50-8
  форма: гальваническая медь
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_aesa_radar_aesa_svch_trakt
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_aesa_radar_aesa_cifrovaya_plata
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.14
  источники_частей:
  - часть_aesa_radar_aesa_korpus_ohlazhdenie
- материал: al_6061-t6
  форма: фрезерованные монтажные детали
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_aesa_radar_aesa_montazhnyi_uzel
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 100
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 45.0
    - 200.0
    единица: kg
  - имя: дальность_обнаружения
    диапазон:
    - 150
    - 200
    единица: km
  - имя: количество_t_r_modules
    диапазон:
    - 1000
    - 1500
    единица: шт
  пределы:
    max_единиц_в_системе: 100
    min_массы: 45.0
    max_массы: 200.0
    min_дальности: 150
    max_дальности: 200
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на mount+power supply); типовая установка: AN/APG-79 (Raytheon, F/A-18E/F
    Super Hornet, ~200 kg, 150 km range, GaAs T/R modules); PhantomStrike compact
    AESA (Raytheon 2021, 45 kg, 100% APG-79 capability)'
  ограничивающие_части:
  - часть_aesa_radar_core (GaAs/GaN T/R modules — критическая зависимость от Raytheon/RTX
    поставок; GaN (V)4 variant for USMC F/A-18C/D)
  - часть_aesa_radar_housing (al_6061-t6 + anodizing MIL-A-8625 — стандартное производство)
полнота_состава:
  статус: не_проверено
  причина: 'обобщённый класс малых РЛС с АФАР X-диапазона: изделие обезличено в CSV («AESA радар»), типовая архитектура собрана из карточек базы; Qorvo QPM1002/LTCC — компонентные референсы, не готовое изделие; единого серийного изделия с публичным производственным перечнем нет — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://rfessentials.com/resources/rf-glossary/aesa-radar; https://rfessentials.com/industry-news/radar-defense/aesa-tr-module-architecture;
      https://www.qorvo.com/products/p/QPM1002
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Компактная РЛС с АФАР X-диапазона — класс малых радаров с активной фазированной решёткой на GaAs/GaN T/R-модулях (компонентная база: Qorvo QPM1002, LTCC-модули)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Компактная РЛС с АФАР X-диапазона — класс малых радаров с активной фазированной решёткой на GaAs/GaN T/R-модулях (компонентная база: Qorvo QPM1002, LTCC-модули). Изделие обезличено («AESA радар»), канонические 0,5 кг соответствуют классу компактных радаров с активными решётками для БАС (реальные ориентиры из поиска: антенна XY-SAR-AESA 6,9 кг; T.Radar XCalar 5 кг с 1024 элементами на канал; Echodyne EchoFlight 817 г). Декомпозиция выполнена для типовой компактной АФАР X-диапазона на серийной компонентной базе (GaN T/R-модули класса Qorvo QPM1002, четырёхканальные T/R-модули на LTCC); все доли — оценка с опорой на данные RF Essentials о ~40 % массы на T/R-модули.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_aesa_radar_aesa_antennaya_reshetka` — антенная_решётка;
- `часть_aesa_radar_aesa_tr_moduli` — приемопередающий_модуль;
- `часть_aesa_radar_aesa_svch_trakt` — свч_тракт;
- `часть_aesa_radar_aesa_cifrovaya_plata` — электронная_плата;
- `часть_aesa_radar_aesa_korpus_ohlazhdenie` — корпус;
- `часть_aesa_radar_aesa_montazhnyi_uzel` — крепление;

## Используемые материалы

- `copper` (форма: плёночные проводники) → [`copper`](../материалы/7440-50-8.md)
- `gan_hemt` (форма: полупроводниковые кристаллы) → [`gan_hemt`](../материалы/gan_hemt.md)
- `copper` (форма: гальваническая медь) → [`copper`](../материалы/7440-50-8.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные монтажные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`bare-die_integration`](../технологии/bare-die_integration.md) — части: aesa_radar_aesa_tr_moduli
- [`fotolitografiya`](../технологии/fotolitografiya.md) — части: aesa_radar_aesa_antennaya_reshetka, aesa_radar_aesa_svch_trakt
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: aesa_radar_aesa_korpus_ohlazhdenie, aesa_radar_aesa_montazhnyi_uzel
- [`galvanika`](../технологии/galvanika.md) — части: aesa_radar_aesa_svch_trakt
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: aesa_radar_aesa_tr_moduli
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: aesa_radar_aesa_cifrovaya_plata

## Принцип работы

Компактная РЛС с АФАР X-диапазона — класс малых радаров с активной фазированной решёткой на GaAs/GaN T/R-модулях (компонентная база: Qorvo QPM1002, LTCC-модули): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (доля T/R-модулей ≈40 % массы радиоподсистемы AESA (RF Essentials), мощность 5–20 Вт на элемент, масса отдельного T/R-модуля — десятки граммов (32 г, ResearchGate); остальные доли — инженерная оценка от канонических 0,5 кг; структура узлов — блок-схема бортовой РЛС APAR (Zenodo): РЧ-фронтенд решётки, квад-T/R-модули, антенный бекплейн, цифровой бэкенд).

## Варианты реализации

- AESA-решётки X/S/C-диапазонов.
- Бортовые (самолётные) и наземные/корабельные — классы.

## Источники

- RF Essentials — AESA Radar (T/R 5–10 Вт, ~40 % массы подсистемы) — https://rfessentials.com/resources/rf-glossary/aesa-radar
- RF Essentials — AESA TR Module Architecture (5–20 Вт на элемент) — https://rfessentials.com/industry-news/radar-defense/aesa-tr-module-architecture
- Qorvo QPM1002 — GaN МИС X-диапазона 8,5–10,5 ГГц — https://www.qorvo.com/products/p/QPM1002
- MDPI — Design of an X-Band TR Module Based on LTCC — https://www.mdpi.com/2673-4591/118/1/29
- Zenodo — Design Trade-Offs for Airborne Phased Array Radar (блок-схема APAR) — https://zenodo.org/record/1264998/files/article.pdf
- ResearchGate — T/R module development for L-band phased array (32 г) — https://www.researchgate.net/publication/4204305_TR_module_development_for_large_aperture_L-band_phased_array
- Tron Future T.Radar XCalar — X-band software-defined AESA — https://www.tronfuture.com/products/t-radar-xcalar
- XY-Sensing XY-SAR-AESA (антенный блок 6,9 кг) — https://xysensing.com/en/products/XY-SAR-AESA
- Spectrum Control — X-Band Quad Beamforming TR Module — https://www.spectrumcontrol.com/asset/x-band-quad-beamforming-tr-module.pdf
- Echodyne EchoFlight — компактный радар БАС 817 г — https://www.echodyne.com/radar-systems/echoflight

## Декомпозиция

```mermaid
graph TD
    izdelie_aesa_radar["izdelie_aesa_radar"]
    n1["часть_aesa_radar_aesa_antennaya_reshetka"]
    izdelie_aesa_radar --> n1
    n2["часть_aesa_radar_aesa_tr_moduli"]
    izdelie_aesa_radar --> n2
    n3["часть_aesa_radar_aesa_svch_trakt"]
    izdelie_aesa_radar --> n3
    n4["часть_aesa_radar_aesa_cifrovaya_plata"]
    izdelie_aesa_radar --> n4
    n5["часть_aesa_radar_aesa_korpus_ohlazhdenie"]
    izdelie_aesa_radar --> n5
    n6["часть_aesa_radar_aesa_montazhnyi_uzel"]
    izdelie_aesa_radar --> n6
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
