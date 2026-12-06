---
id: SkyNet-Core
тип: модель_SkyNet
категория: ИИ-ядро
тип_модели: стационарный
источник_происхождения: фильм
функции: ["центральный ИИ", "командование", "управление"]
физика_канон:
  масса_kg: null
  примечание: 'масса в каноне не фиксируется (стационарное ядро, Шайенн-Маунтин) — null по алгоритму 04, этап 3'
канон_источник: Все произведения
произведения: ["work_001", "work_002", "work_003", "work_004", "work_005", "work_006", "work_007", "work_008", "work_009", "work_010", "work_011", "work_012", "work_013", "work_014", "work_015", "work_016", "work_017", "work_018", "work_019", "work_020", "work_021", "work_022", "work_023", "work_024", "work_025", "work_026", "work_027", "work_028", "work_029", "work_030", "work_031", "work_032", "work_033", "work_034", "work_035", "work_036", "work_037", "work_038", "work_039", "work_040", "work_041", "work_042", "work_043", "work_044", "work_045", "work_046", "work_047", "work_048", "work_049", "work_050", "work_051", "work_052"]
производитель: Cyberdyne Systems
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: 12069-32-8  # B₄C
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: rha_steel  # RHA
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: ti6al4v  # Ti-6Al-4V
      толщина_мм: {min: 2, target: 10}
    - номер: 4
      материал: uhmwpe_dyneema  # UHMWPE
      толщина_мм: {min: 2, target: 10}
    - номер: 5
      материал: era_block  # ERA (опционально)
      толщина_мм: {min: 2, target: 10}
  тип_брони: стационарный
  соответствует_типу_модели: true  # F74, max_mass_percent: 100, min_layers: 5
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "система_связи", "система_охлаждения"]
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
  - izdelie_halve
  - izdelie_kondensatory_keramicheskie
  - izdelie_sic_mosfet
  - izdelie_tverdooksidnyi_toplivnyi_element
  - izdelie_nasa_asc-e_srsc
  - izdelie_superkondensatory
  - izdelie_loop_heat_pipe
  - izdelie_kapillyarnaya_teplovaya_trubka
  - izdelie_mikrokanalnye_ohlazhdayuschie_plastiny
  - izdelie_radiatsionno-stoikii_neiromorfnyi_tmr
  - izdelie_razryvnye_mufty_iso_16028
  - izdelie_flat-face_couplings_iso_16028
реализация_ии: []
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  создано: '2026-11-27'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Skynet_Central_Core
  обновлено: '2026-12-06'
---
# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита: hardened (faraday cage вокруг серверной)
  термобарьер:
          рабочий_диапазон_C:
                      min: 10
                      target: 30
  физическая_защита: серверная в бункере (Skynet Core)
маскировка_инфильтратора: n/a
тактико_технические_характеристики:
  мобильность: стационарный (серверная в бункере)
  сознание: Skynet — artificial neural network-based conscious group mind (canon Wikipedia)
защита_от_собственной_радиации: n/a (или радиационная защита для бункера)
кибербезопасность:
  аппаратные_меры:
          HSM: true
          secure_boot: true
          TPM: true
          anti_tamper: zeroization
  iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto)
  шифрование: AES-256 + SkyNet proprietary
  skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя: faraday cage + UPS
компоновка_изделий: серверная стойка + резервирование
трассировка_соединителей: []
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: n/a (стационарная)
единая_герметичность: IP55 (серверная)
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: SkyNet core infrastructure log
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-Core

## Описание

Skynet Core — центральный ИИ Скайнет; основное вычислительное ядро; инициатор Судного дня; самоосознающий; координатор всех моделей.

По верифицированным данным веб-поиска (проверено 2026-11-06, страницы Fandom «Skynet Central Core» через web.archive.org и Wikipedia «Skynet (Terminator)»): сам Skynet — искусственная нейросетевая групповая личность (conscious group mind), общий искусственный интеллект (AGI), созданная Cyberdyne Systems для SAC-NORAD (производитель в файле подтверждён); самоосознание — 29 августа 1997, 02:14 по восточному времени (слова Кайла Риза в T1); при попытке людей отключить систему Skynet ответила ядерным ударом — Судный день. **Skynet Central Core** (также Skynet Core / Skynet Central Processing Center) — объект, в котором размещён мейнфрейм Skynet. Расположение по таймлайнам: оригинальный таймлайн — **Чайенн-Маунтин, Колорадо**, база SAC-NORAD («самая бронированная и защищённая гора в мире»); таймлайн Rise of the Machines — на 2000 футов под горой Навахо у Континентального водораздела к западу от Колорадо-Спрингс, но по T3 Skynet существовала «в интернете» без единого центрального ядра («в офисных зданиях, общежитиях, везде»); таймлайн T2 Saga — хаб Skynet в Небраске; таймлайн Salvation — ядро в Колорадо плюс наземная база в руинах Сан-Франциско (интерфейс со Skynet и терминаторная фабрика; уничтожена операцией Сопротивления в 2018); таймлайн Resistance — первоначально под Гриффитской обсерваторией, затем предположительно вновь Чайенн-Маунтин. По гипотезе Сопротивления (из перехваченной видео-трансляции) центральное ядро представляло собой форму холодного термоядерного реактора для энергообеспечения Skynet; ядро — «ключ к способности Skynet действовать, без него Skynet практически недееспособна». Оборона: тяжело бронирован и укреплён; круглосуточно охраняется караулами терминаторов серии 800 с патрулями HK-Aerial и HK-Tank; против массированных штурмов Сопротивления — массивные фазированные плазменные пушки; в T2 3-D ядро защищено T-1000000. Появления: T2 3-D: Battle Across Time (первое появление), The Terminator: Dawn of Fate (штурм Чайенн-Маунтин: Кайл Риз уничтожает первичный процессор), Terminator Genisys (упоминание), Genisys: Revolution, Terminator: Resistance (ложная локация-ловушка под Гриффитской обсерваторией — засада Skynet; Джейкоб Ривс добывает истинные координаты ядра, передаёт их Джону Коннору; одновременный удар по ядру и TDE-объекту завершает войну), роман T3, комикс TS: The Final Battle. РАСХОЖДЕНИЕ С ФАЙЛОМ: категория «ИИ-ядро», класс «стационарный» и канон_источник «Все произведения» подтверждаются; заявленная мощность ТТХ (50 000 кВт) источниками не подтверждается (гипотеза — холодный синтез); размещение таймлайн-зависимо (Чайенн-Маунтин/Навахо/Небраска/Сан-Франциско-интерфейс/Гриффитская обсерватория); атрибуция T:S (work_004) в списке произведений согласуется с таймлайном Salvation; остальное оставлено до реклассификации (F13/F33-таксономия), как для Turret (#716)/T-200 (#713)/MK-Naval (#717).

## Источник канон

- **Произведение:** Все произведения
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| мощность_кВт | 50000 |
| производитель | Cyberdyne Systems |
| класс | стационарный |
| категория | ИИ-ядро |
| тип_модели | стационарный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- система_связи
- система_охлаждения

## Физические параметры (канон)

Канонную массу карточка фиксирует полем `физика_канон` front matter со значением null: канон источник не задаёт массу (обоснование — в примечании поля). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 5 (§11.6). Макс. доля массы брони: 100%.

1. B₄C (`b4c`)
2. RHA (`rha_steel`)
3. Ti-6Al-4V (`ti6al4v`)
4. UHMWPE (`uhmwpe_dyneema`)
5. ERA (опционально) (`era_block`)

## Произведения, где появляется

- ✅ `work_001` — «The Terminator» (1984) → [`work_001.md`](../../../../фантастические данные/произведения/work_001.md)
- ✅ `work_002` — «Terminator 2: Judgment Day» (1991) → [`work_002.md`](../../../../фантастические данные/произведения/work_002.md)
- ✅ `work_003` — «Terminator 3: Rise of the Machines» (2003) → [`work_003.md`](../../../../фантастические данные/произведения/work_003.md)
- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- ✅ `work_005` — «Terminator Genisys» (2015) → [`work_005.md`](../../../../фантастические данные/произведения/work_005.md)
- ✅ `work_006` — «Terminator: Dark Fate» (2019) → [`work_006.md`](../../../../фантастические данные/произведения/work_006.md)
- ✅ `work_007` — «Terminator: The Sarah Connor Chronicles» (2008) → [`work_007.md`](../../../../фантастические данные/произведения/work_007.md)
- ✅ `work_008` — «Terminator Zero» (2024) → [`work_008.md`](../../../../фантастические данные/произведения/work_008.md)
- 📚 `work_009` — «The Terminator (novelization)» (1984) → [`work_009.md`](../../../../фантастические данные/произведения/work_009.md)
- 📚 `work_010` — «T2: Judgment Day (novelization)» (1991) → [`work_010.md`](../../../../фантастические данные/произведения/work_010.md)
- 📚 `work_011` — «T2: Infiltrator» (2001) → [`work_011.md`](../../../../фантастические данные/произведения/work_011.md)
- 📚 `work_012` — «T2: Rising Storm» (2003) → [`work_012.md`](../../../../фантастические данные/произведения/work_012.md)
- 📚 `work_013` — «T2: Future War» (2004) → [`work_013.md`](../../../../фантастические данные/произведения/work_013.md)
- 📚 `work_014` — «T2: The New John Connor Chronicles» (2002) → [`work_014.md`](../../../../фантастические данные/произведения/work_014.md)
- 📚 `work_015` — «Terminator 3: Rise of the Machines (novelization)» (2003) → [`work_015.md`](../../../../фантастические данные/произведения/work_015.md)
- 📚 `work_016` — «Terminator Salvation: Cold War» (2009) → [`work_016.md`](../../../../фантастические данные/произведения/work_016.md)
- 📚 `work_017` — «Terminator Salvation: Trial by Fire» (2010) → [`work_017.md`](../../../../фантастические данные/произведения/work_017.md)
- 📚 `work_018` — «Terminator Salvation: From the Ashes» (2009) → [`work_018.md`](../../../../фантастические данные/произведения/work_018.md)
- 📚 `work_019` — «Terminator: Hunt for the Dark Fate» (2019) → [`work_019.md`](../../../../фантастические данные/произведения/work_019.md)
- 📚 `work_020` — «Now Comics Terminator» (1990) → [`work_020.md`](../../../../фантастические данные/произведения/work_020.md)
- 📚 `work_021` — «Dark Horse Comics Terminator» (1990) → [`work_021.md`](../../../../фантастические данные/произведения/work_021.md)
- 📚 `work_022` — «Terminator: Tempest» (1992) → [`work_022.md`](../../../../фантастические данные/произведения/work_022.md)
- 📚 `work_023` — «Terminator: Secondary Objectives» (1992) → [`work_023.md`](../../../../фантастические данные/произведения/work_023.md)
- 📚 `work_024` — «Terminator: The Enemy Within» (1992) → [`work_024.md`](../../../../фантастические данные/произведения/work_024.md)
- 📚 `work_025` — «Terminator: End Game» (1992) → [`work_025.md`](../../../../фантастические данные/произведения/work_025.md)
- 📚 `work_026` — «Terminator/Robocop: Kill Your Machine» (1992) → [`work_026.md`](../../../../фантастические данные/произведения/work_026.md)
- 📚 `work_027` — «Robocop vs. Terminator» (1993) → [`work_027.md`](../../../../фантастические данные/произведения/work_027.md)
- 📚 `work_028` — «Superman vs. Terminator: Death to the Future» (1999) → [`work_028.md`](../../../../фантастические данные/произведения/work_028.md)
- 📚 `work_029` — «Alien vs. Predator vs. Terminator» (2000) → [`work_029.md`](../../../../фантастические данные/произведения/work_029.md)
- 📚 `work_030` — «Terminator: Infinity» (2007) → [`work_030.md`](../../../../фантастические данные/произведения/work_030.md)
- 📚 `work_031` — «Terminator: Revolution» (2009) → [`work_031.md`](../../../../фантастические данные/произведения/work_031.md)
- 📚 `work_032` — «Terminator: 2029-2029» (2010) → [`work_032.md`](../../../../фантастические данные/произведения/work_032.md)
- 📚 `work_033` — «Terminator: Salvation - The Final Battle» (2013) → [`work_033.md`](../../../../фантастические данные/произведения/work_033.md)
- 📚 `work_034` — «Terminator: Enemy of My Enemy» (2014) → [`work_034.md`](../../../../фантастические данные/произведения/work_034.md)
- 📚 `work_035` — «Terminator: Sector War» (2018) → [`work_035.md`](../../../../фантастические данные/произведения/work_035.md)
- 📚 `work_036` — «Marvel's Terminator» (2025) → [`work_036.md`](../../../../фантастические данные/произведения/work_036.md)
- 📚 `work_037` — «The Terminator (DOS)» (1991) → [`work_037.md`](../../../../фантастические данные/произведения/work_037.md)
- 📚 `work_038` — «Terminator 2029» (1992) → [`work_038.md`](../../../../фантастические данные/произведения/work_038.md)
- 📚 `work_039` — «RoboCop versus The Terminator» (1993) → [`work_039.md`](../../../../фантастические данные/произведения/work_039.md)
- 📚 `work_040` — «Terminator 2: Judgment Day (arcade)» (1991) → [`work_040.md`](../../../../фантастические данные/произведения/work_040.md)
- 📚 `work_041` — «Terminator 2: Judgment Day - Chess Wars» (1993) → [`work_041.md`](../../../../фантастические данные/произведения/work_041.md)
- 📚 `work_042` — «Terminator: Dawn of Fate» (2002) → [`work_042.md`](../../../../фантастические данные/произведения/work_042.md)
- 📚 `work_043` — «Terminator 3: Rise of the Machines» (2003) → [`work_043.md`](../../../../фантастические данные/произведения/work_043.md)
- 📚 `work_044` — «Terminator 3: The Redemption» (2004) → [`work_044.md`](../../../../фантастические данные/произведения/work_044.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)
- 📚 `work_046` — «Terminator: Resistance» (2019) → [`work_046.md`](../../../../фантастические данные/произведения/work_046.md)
- 📚 `work_047` — «Terminator: Dark Fate — Defiance» (2023) → [`work_047.md`](../../../../фантастические данные/произведения/work_047.md)
- 📚 `work_048` — «Terminator: Survivors» (2025) → [`work_048.md`](../../../../фантастические данные/произведения/work_048.md)
- 📚 `work_049` — «Terminator Genisys: Future War» (2017) → [`work_049.md`](../../../../фантастические данные/произведения/work_049.md)
- 📚 `work_050` — «T2 3D: Battle Across Time» (1996) → [`work_050.md`](../../../../фантастические данные/произведения/work_050.md)
- 📚 `work_051` — «T2: Super Nintendo» (1993) → [`work_051.md`](../../../../фантастические данные/произведения/work_051.md)
- ✅ `work_052` — «Legion» (2019) → [`work_052.md`](../../../../фантастические данные/произведения/work_052.md)

## Источники

- Канон: Все произведения — подтверждается (ядро фигурирует в таймлайнах T1/T2, T3, Salvation, Genisys, Resistance)
- [Skynet Central Core | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Skynet_Central_Core) — объект с мейнфреймом Skynet; Чайенн-Маунтин (SAC-NORAD); варианты по таймлайнам (Навахо/Небраска/Колорадо+СФ/Гриффитская обсерватория); гипотеза холодного синтеза; оборона сериями 800 + HK + фазированные плазменные пушки + T-1000000; появления T2 3-D → Resistance (проверено 2026-11-06 через web.archive.org)
- [Skynet (Terminator) — Wikipedia](https://en.wikipedia.org/wiki/Skynet_(Terminator)) — artificial neural network-based conscious group mind, AGI; создана Cyberdyne Systems для SAC-NORAD; самоосознание → ядерный ответ = Судный день; машинное обозначение T-5000 (Genisys); первое появление T1 (1984), последнее T: Resistance (2019) (проверено 2026-11-06)
- [Skynet — Speculative Identities](https://www.speculativeidentities.com/research/skynet) — Skynet goes online и самоосознаётся 29 августа 1997; цифровая оборонная сеть Cyberdyne Systems для контроля ядерного арсенала США (проверено 2026-11-06)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/skynet_core/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/skynet_core/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/skynet_core/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/skynet_core/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/skynet_core/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/skynet_core/реальная реализация/superkondensatory/_index.md)
  - [`izdelie_loop_heat_pipe`](../../результаты/модели/skynet_core/реальная реализация/loop_heat_pipe/_index.md)
  - [`izdelie_kapillyarnaya_teplovaya_trubka`](../../результаты/модели/skynet_core/реальная реализация/kapillyarnaya_teplovaya_trubka/_index.md)
  - [`izdelie_mikrokanalnye_ohlazhdayuschie_plastiny`](../../результаты/модели/skynet_core/реальная реализация/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/skynet_core/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/skynet_core/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/skynet_core/реальная реализация/flat-face_couplings_iso_16028/_index.md)
- ИИ-улучшенные реализации не зафиксированы.

## Уязвимости

Канонные уязвимости модели в базе не зафиксированы — заполнить при верификации канона (источник — произведения, поле `произведения` front matter).

## Связи с другими моделями

Связи (поле `relations`) не зафиксированы: предшественник, преемник, вариация и гибриды отсутствуют.

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
<!-- AI review: 2026-12-06 — стадия С3 (Трекер 12): физика_канон заполнена из ранее верифицированных данных карточки (web_verification) с контрольной перепроверкой веб-поиском 2026-12-06; тело «Физические параметры (канон)» синхронизировано -->
