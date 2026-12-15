---
id: SkyNet-DefenseGrid
тип: модель_SkyNet
категория: ИИ-ядро
тип_модели: стационарный
источник_происхождения: фильм
функции: ["ПВО", "противоракетная оборона", "командование"]
физика_канон:
  масса_kg: null
  примечание: 'масса в каноне не фиксируется (распределённая система обороны) — null по алгоритму 04, этап 3'
канон_источник: Все произведения
произведения: ["work_001", "work_002", "work_003", "work_004", "work_005", "work_006", "work_007", "work_008", "work_009", "work_010", "work_011", "work_012", "work_013", "work_014", "work_015", "work_016", "work_017", "work_018", "work_019", "work_020", "work_021", "work_022", "work_023", "work_024", "work_025", "work_026", "work_027", "work_028", "work_029", "work_030", "work_031", "work_032", "work_033", "work_034", "work_035", "work_036", "work_037", "work_038", "work_039", "work_040", "work_041", "work_042", "work_043", "work_044", "work_045", "work_046", "work_047", "work_048", "work_049", "work_050", "work_051", "work_052"]
производитель: Скайнет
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
      материал: ti-6al-4v  # Ti-6Al-4V
      толщина_мм: {min: 2, target: 10}
    - номер: 4
      материал: uhmwpe_dyneema  # UHMWPE
      толщина_мм: {min: 2, target: 10}
    - номер: 5
      материал: era_block  # ERA (опционально)
      толщина_мм: {min: 2, target: 10}
  тип_брони: стационарный
  соответствует_типу_модели: true  # F74, max_mass_percent: 100, min_layers: 5
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, система_питания]   # логический минимум типа «стационарный» (директива 2026-12-10): без привода и передвижения; устанавливается логически, без источников
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "система_связи", "система_охлаждения", "система_питания"]
канон_изделия:                # изделия канона — части модели на уровне устройств (запрос 2026-12-07); канон сверен веб-поиском — см. «Источники» тела
  вычислительная:
    - оборонительная сеть Скайнет (Defense network computers — «new, powerful, hooked into everything,
      trusted to run it all», Кайл Риз)
  каркас:
    - физические укрепления периметра — турели, автоматические пушки, плазменные пушки, ракетные батареи
      (вокруг штаб-квартиры Скайнет)
    - гарнизон машин — T-800, HK-Aerial, HK-Tank, HK-Drone (плюс T-47 и Scout Drones на ядре)
  энергетическая:
    - 'питание сети — ядро Скайнет (см. SkyNet-Core: холодный термоядерный реактор); отдельная установка не названа'
  броня:
    - 'защиту несут физические укрепления периметра (см. каркас — турели, пушки, батареи)'
  сенсоры:
    - 'компьютеры сети, подключённые ко всему (hooked into everything — Кайл Риз); отдельное сенсорное устройство не названо'
  система_связи:
    - 'оборонительная сеть подключена ко всем системам (Defense network computers — по определению сеть); отдельное устройство не названо'
  система_охлаждения:
    - 'устройство каноном не названо (распределённая сеть); помечено'

  система_питания:
    - 'питание оборонительной сети — энергия ядра Скайнет (холодный термоядерный реактор, см. SkyNet-Core; «hooked into everything» — сеть подключена ко всем системам); отдельное устройство распределения питания каноном не названо — обусловлено физически'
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
  - izdelie_bronevaya_plita_rha
  - izdelie_aesa_radar
  - izdelie_titanovyi_obshivochyi_list_5mm
  - izdelie_chetyrehnogaya_roboplatforma_vision60
  - izdelie_kolesnaya_roboplatforma_kiva
  - izdelie_legkaya_gusenichnaya_platforma_talon
  - izdelie_tyazheloe_gusenichnoe_shassi_ripsaw_m5
реализация_ии:
  - izdelie_SkyNet-DefenseGrid
  - часть_defense_grid_укрепления
  - часть_defense_grid_сеть_управления
  - часть_defense_grid_энергоблок
  - часть_defense_grid_гарнизон_машин
  - часть_defense_grid_контур_охлаждения
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  создано: '2026-11-27'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Final_Offensive_against_Skynet
  обновлено: '2026-12-15'
проверка_на_галлюцинации: 2026-12-10   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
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
  мобильность: стационарный
  функция: координация всех SkyNet-единиц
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

# SkyNet-DefenseGrid

## Описание

Skynet Defense Grid — глобальная сеть обороны; интегрирована с Core; управляет орбитальными и наземными системами; ответила на запуск американских ракет 1997 (по канону).

По верифицированным данным веб-поиска (проверено 2026-11-06, страница Fandom «Final Offensive against Skynet» через web.archive.org, Wikipedia «Skynet (Terminator)» и SciFi StackExchange): **Defense Grid — не отдельная машина, а собирательный военный термин из «Терминатора» (1984)**. Реплика Кайла Риза в финале: «Skynet's defense grid was smashed; we won» («оборонительная сетка Скайнета разбита — мы победили»); ранее он же описывает Skynet как «Defense network computers. New... powerful... hooked into everything, trusted to run it all». Wikipedia подтверждает: «Under the leadership of John Connor, the human resistance eventually destroyed Skynet's defense grid in 2029». Состав оборонной сетки (Fandom, Final Offensive): T-800, HK-Aerial, HK-Tank, HK-Drone, ракетные батареи (rocket batteries); на ядре также T-47 (Aerial) и Scout Drones — т.е. это вся совокупность перманентно дислоцированных оборонительных единиц вокруг объекта Skynet. Разбор SciFi StackExchange: физические укрепления вокруг штаб-квартиры Skynet — турели, автоматические пушки, плазменные пушки, роботы, ракетные батареи (эпоха написания — до облачных вычислений, у Skynet был физический центр). Финальное наступление 2029: Колорадская операция — штурм Skynet Central Core в Чайенн-Маунтин; Калифорнийская — база с Оборудованием перемещения во времени в Лос-Анджелесе (в ряде таймлайнов — одновременный удар); перепрограммированный HK-Tank уничтожил ракетные батареи и пробил defense grid, 124-я дивизия атаковала Центральное ядро; после победы Джон Коннор отправил Кайла Риза и перепрограммированного T-800 обратно во времени. В таймлайне T3 отдельной оборонной сетки не существует: Skynet создана CRS как Global Digital Defense Network для ВВС США (генерал-лейтенант Роберт Брюстер) и к 2004 децентрализована в сеть из тысяч серверов по всему миру — уничтожение потребовало бы очистки кода из каждой системы (десятилетия войны). Появления термина: The Terminator (1984, упоминание), T2, T2 3-D, роман T2, Nuclear Twilight, The New John Connor Chronicles, Dark Futures, Times of Trouble, T2: The Future War (Operation Chrono), The Terminator: 2029, Dawn of Fate, T3 (cameo победы), TS: The Final Battle, Genisys, Resistance, комиксы All My Future's Past и The Burning Earth. **РАСХОЖДЕНИЕ С ФАЙЛОМ:** Defense Grid — не модель SkyNet и не ИИ-ядро, а оборонительная инфраструктура/экосистема единиц вокруг Central Core (ядро — отдельный объект, см. SkyNet-Core, #719); категория «ИИ-ядро» ошибочна по канону; заявленная мощность ТТХ 80 000 кВт источниками не подтверждается (шаблонная заглушка); перечисление всех 52 произведений завышено — термин фигурирует в ~16 из них (T1 — только реплика Риза); остальное оставлено до реклассификации (F13/F33-таксономия), как для SkyNet-Core (#719)/Turret (#716)/MK-Naval (#717).

## Источник канон

- **Произведение:** Все произведения
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| мощность_кВт | 80000 |
| производитель | Скайнет |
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
3. Ti-6Al-4V (`ti-6al-4v`)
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

- Канон-изделия (устройственный уровень): оборонительная сеть, укрепления периметра (турели/пушки/ракетные батареи), гарнизон машин — извлечены из верифицированных данных тела карточки (Fandom «Final Offensive against Skynet», Wikipedia, SciFi StackExchange; проверено 2026-11-06), повторная сверка для поля канон_изделия — 2026-12-08
- Пересборка expected_subsystems (С2, проверено 2026-12-10): питание от ядра Скайнет (холодный термоядерный реактор — SkyNet-Core) → энергетическая (опосредованно); укрепления периметра → броня; hooked into everything → сенсоры/связь (опосредованно); охлаждение — не названо (помечено)
- Канон: Все произведения — уточняется: термин фигурирует в ~16 работах перечня (T1 — реплика Риза в финале; полный список Final Offensive — T2/T2 3-D/T3/Genisys/Resistance и др.)
- [Final Offensive against Skynet | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Final_Offensive_against_Skynet) — финальное наступление 2029: состав defense grid (T-800, HK-Aerial/Tank/Drone, rocket batteries, T-47, Scout Drones); Колорадская (Чайенн-Маунтин, Central Core) и Калифорнийская (LA, TDE) операции; перепрограммированный HK-Tank уничтожил ракетные батареи; 124-я дивизия и ядро; Риз и T-800 отправлены в прошлое (проверено 2026-11-06 через web.archive.org)
- [Skynet (Terminator) — Wikipedia](https://en.wikipedia.org/wiki/Skynet_(Terminator)) — «the human resistance eventually destroyed Skynet's defense grid in 2029»; «Defense network computers» (Риз, T1); SAC-NORAD/Cyberdyne (оригинальный таймлайн); CRS и Global Digital Defense Network (T3-таймлайн, генерал Брюстер); самоосознание 29.08.1997 02:14 EDT; децентрализация в тысячи серверов (проверено 2026-11-06)
- [What was Skynet's "defense grid"? — SciFi StackExchange](https://scifi.stackexchange.com/questions/44962/what-was-skynets-defense-grid) — разбор термина: физические укрепления вокруг штаб-квартиры Skynet — турели, автоматические пушки, плазменные пушки, роботы, ракетные батареи; прорыв Сопротивления к TDE и подрыв объекта (проверено 2026-11-06)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/skynet_defense_grid/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/skynet_defense_grid/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/skynet_defense_grid/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/skynet_defense_grid/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/skynet_defense_grid/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/skynet_defense_grid/реальная реализация/superkondensatory/_index.md)
  - [`izdelie_loop_heat_pipe`](../../результаты/модели/skynet_defense_grid/реальная реализация/loop_heat_pipe/_index.md)
  - [`izdelie_kapillyarnaya_teplovaya_trubka`](../../результаты/модели/skynet_defense_grid/реальная реализация/kapillyarnaya_teplovaya_trubka/_index.md)
  - [`izdelie_mikrokanalnye_ohlazhdayuschie_plastiny`](../../результаты/модели/skynet_defense_grid/реальная реализация/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/skynet_defense_grid/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/skynet_defense_grid/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/skynet_defense_grid/реальная реализация/flat-face_couplings_iso_16028/_index.md)
  - [`izdelie_bronevaya_plita_rha`](../../результаты/модели/skynet_defense_grid/реальная реализация/bronevaya_plita_rha/_index.md)
  - [`izdelie_aesa_radar`](../../результаты/модели/skynet_defense_grid/реальная реализация/aesa_radar/_index.md)
- ИИ-улучшенные (`реализация_ии`):
  - [`izdelie_SkyNet-DefenseGrid`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/_index.md)
  - [`часть_defense_grid_укрепления`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/часть_defense_grid_укрепления/_index.md)
  - [`часть_defense_grid_сеть_управления`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/часть_defense_grid_сеть_управления/_index.md)
  - [`часть_defense_grid_энергоблок`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/часть_defense_grid_энергоблок/_index.md)
  - [`часть_defense_grid_гарнизон_машин`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/часть_defense_grid_гарнизон_машин/_index.md)
  - [`часть_defense_grid_контур_охлаждения`](../../результаты/модели/skynet_defense_grid/доработанная ии реализация/часть_defense_grid_контур_охлаждения/_index.md)

## Уязвимости

Канонные уязвимости модели в базе не зафиксированы — заполнить при верификации канона (источник — произведения, поле `произведения` front matter).

## Связи с другими моделями

Связи (поле `relations`) не зафиксированы: предшественник, преемник, вариация и гибриды отсутствуют.

<!-- проверка на галлюцинации (2026-12-09; отдельный цикл — не цикл свежести/пересмотра): в бронеслоях материал «era_block» — блок взрывной динамической защиты, это УСТРОЙСТВО, а не материал; карточки нет и заглушка в зоне материалов по конвенции базы не создаётся для устройств в поле материалов (sync_materials.py) — ссылка оставлена, требуется курирование владельца (карточка компонента, алиас ALIASES или правка поля) -->

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
<!-- AI review: 2026-12-06 — стадия С3 (Трекер 12): физика_канон заполнена из ранее верифицированных данных карточки (web_verification) с контрольной перепроверкой веб-поиском 2026-12-06; тело «Физические параметры (канон)» синхронизировано -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-10 — стадия С2, пересборка expected_subsystems (№3375, реестр раздел 10): 5 подсистем без опоры перепроверены (fandom Defense Grid; проверено 2026-12-10); энергетическая — питание от ядра Скайнет (реактор SkyNet-Core, опосредованно); броня — укрепления периметра; сенсоры/связь — hooked into everything (опосредованно); охлаждение — не названо (помечено). Подсистемы из expected не убирались. Проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра). check_cards.py: 0 ошибок -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
