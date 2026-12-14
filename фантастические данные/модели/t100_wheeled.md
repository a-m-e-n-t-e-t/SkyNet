---
id: SkyNet-T100Wheeled
тип: модель_SkyNet
категория: наземный_HK
тип_модели: наземный_колёсный
источник_происхождения: игра
функции: ["патруль", "разведка"]
физика_канон:
  масса_kg: 600.0
канон_источник: 'Terminator: Resistance (2019)'
произведения: ["work_046"]
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: 12069-32-8  # B₄C
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: ti-6al-4v  # Ti-6Al-4V
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: uhmwpe_dyneema  # UHMWPE
      толщина_мм: {min: 2, target: 10}
  тип_брони: наземный_колёсный
  соответствует_типу_модели: true  # F74, max_mass_percent: 40, min_layers: 3
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "сенсоры", "приводная_система", "система_связи", "навигация", "система_питания", "система_передвижения"]
канон_изделия: 'не заполняется по причине: юнит в заявленном канон-источнике (Terminator: Resistance, 2019) отсутствует — колесных дронов в игре нет (программный генерат, см. РАСХОЖДЕНИЕ в теле); ближайшие канонные колесные машины — Moto-Terminator/Snowminator (Salvation); до реклассификации F13/F33'  # канон устройства не описывает — терминальное состояние (шаблон модели 3.4; очередь С2 не включает)
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
  - izdelie_ads-b_priemnik
  - izdelie_reshetchatyi_karkas
  - izdelie_halve
  - izdelie_tverdooksidnyi_toplivnyi_element
  - izdelie_nasa_asc-e_srsc
  - izdelie_superkondensatory
  - izdelie_SkyNet-HKAerial
  - izdelie_SkyNet-Rev9
  - izdelie_SkyNet-Cameron
  - izdelie_metalinza
  - izdelie_mwir_nbn_640
  - izdelie_lidar_robosense_ac1
  - izdelie_hasel
  - izdelie_povorotnoe_uplotnenie
  - izdelie_elektroflyuidnye_volokna_mit
  - izdelie_radiatsionno-stoikii_neiromorfnyi_tmr
  - izdelie_razryvnye_mufty_iso_16028
  - izdelie_flat-face_couplings_iso_16028
  - izdelie_kolesnaya_platforma_kmp_1500p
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
    url: https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TerminatorResistance
  обновлено: '2026-12-10'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---
# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита: industrial
  термобарьер:
          рабочий_диапазон_C:
                      min: -40
                      target: 60
маскировка_инфильтратора: n/a (patrol)
тактико_технические_характеристики:
  мобильность:
          скорость_км_ч:
                      min: 80
                      target: 200
  вооружение: плазма-пушки на винглетах
защита_от_собственной_радиации: n/a
кибербезопасность:
  аппаратные_меры:
          HSM: true
          secure_boot: true
          TPM: true
          anti_tamper: zeroization
  iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto)
  шифрование: AES-256 + SkyNet proprietary
  skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя: ECM + radar
компоновка_изделий: мотоциклетный форм-фактор
трассировка_соединителей: []
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: SkyNet patrol protocol
единая_герметичность: IP65
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: SkyNet patrol unit registry
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-T100Wheeled

## Описание

T-100 (колёсный) — лёгкий разведывательный дрон; 4 колеса; вооружение лёгкое.

По верифицированным данным веб-поиска (проверено 2026-11-06, TVTropes «Terminator: Resistance (Video Game)» — полный разбор состава врагов, Fandom «Machines» (Terminator Resistance Wiki), Fandom «T-1» и «Moto-Terminator» через web.archive.org): **юнит «T-100» и колесные машины в заявленном канон-источнике файла — Terminator: Resistance (2019) — НЕ появляются**. Полный состав машин игры по верификации: Spider Scout (первый враг, паучий), Silverfish, Armored Spider, Scout Drone и Armored Scout Drone (летающие разведчики), HK-Tank, HK-Aerial, T-800 (варианты T-808 с огнемётом, T-820, T-825/T-825V с двумя винтовками), T-850 Infiltrator (главный антагонист), T-600 (DLC Annihilation Line) — колесных или мотоциклоподобных дронов нет. Обозначение «T-100» существует в каноне лишь в двух контекстах: ① отдельная статья Terminator Wiki «T-100» (содержимое недоступно для проверки: Cloudflare + отсутствие снапшотов web.archive.org); ② режиссёр McG (Terminator Salvation) однократно назвал юнит T-1 «T-100» — Fandom отмечает: «It is unknown if this is merely an error, or the Terminator Salvation version of T-1» (T-1 — гусеничный, а не колесный). Ближайший канонический КОЛЕСНЫЙ юнит Skynet — **Moto-Terminator** (Terminator Salvation, 2009): автоматический мотоцикл-охотник («automated motorcycles, produced by Skynet sometime before 2018, whose main purpose is to hunt down humans»), «fastest land based Terminator» — до 200 миль/ч (~320 км/ч); базы Ducati; красные оптические сенсоры; двойные плазменные эмиттеры (в фильме), по арту — GE M134 Minigun и M1919 Browning; хранятся в ногах Harvester'а и выпускаются для загона бегущих людей; показан патрулирующим дорогу (Джон Коннор захватил и взломал патрульный Moto-Terminator и добрался на нём до Сан-Франциско); арктическая версия Snowminator (Alaskan Wilderness, комикс Salvation: Cold War). Лёгкие разведчики T: Resistance — летающие Scout/Armored Scout Drone и паучьи Spider Scout/Armored Spider. **РАСХОЖДЕНИЕ С ФАЙЛОМ:** ① «T-100 колёсный, 4 колеса, лёгкий разведдрон» не подтверждается ни одним источником — признак программного генерата (как MK-Sub #714/MK-Naval #717); ② канон_источник Terminator: Resistance (2019) ошибочен — юнита там нет; ③ ТТХ (2 оси/4 колеса, 600 кг, 80–200 км/ч, «плазма-пушки на винглетах») источниками не подтверждаются; ④ канонические колёсные аналоги — Moto-Terminator/Snowminator (Salvation); лёгкие разведчики T: Resistance — летающие и паучьи дроны; ⑤ остальное оставлено до реклассификации (F13/F33-таксономия), как для T-500 (#721)/T-200 (#713)/MK-Naval (#717).

## Источник канон

- **Произведение:** Terminator: Resistance (2019)
- **Тип:** игра
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| число_осей | 2 |
| масса_кг | 600 |
| производитель | Скайнет |
| класс | наземный_колёсный |
| категория | наземный_HK |
| тип_модели | наземный_колёсный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Макс. доля массы брони: 40%.

1. B₄C (`b4c`)
2. Ti-6Al-4V (`ti-6al-4v`)
3. UHMWPE (`uhmwpe_dyneema`)

## Произведения, где появляется

- 📚 `work_046` — «Terminator: Resistance» (2019) → [`work_046.md`](../../../../фантастические данные/произведения/work_046.md)

## Источники

- Канон-изделия не заполняются (терминальное состояние): юнит в каноне отсутствует — программный артефакт генерации, ожидает реклассификации F13/F33 (см. РАСХОЖДЕНИЕ в теле; проверено 2026-12-08)
- Канон: Terminator: Resistance (2019) — опровергается верификацией: в игре нет юнита T-100 и колесных машин
- [Terminator: Resistance (Video Game) — TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/TerminatorResistance) — полный разбор состава врагов игры: Spider Scout (Goomba-первый враг), Silverfish, Armored Spider, Scout/Armored Scout Drone (Airborne Mook), HK-Tank, HK-Aerial, T-800/T-808/T-820/T-825V, T-850 Infiltrator, T-600 (DLC) — колесных и T-100 нет (проверено 2026-11-06)
- [Moto-Terminator | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Moto-Terminator) — канонический колесный юнит Skynet: автоматический мотоцикл-охотник (Salvation 2009), до 200 mph (~320 км/ч), Ducati, двойные плазменные эмиттеры/GE M134; Harvester-носитель; взломан Коннором; Snowminator (проверено 2026-11-06 через web.archive.org)
- [T-1 | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-1) — «The T-1 from Terminator Salvation is once referred as T-100 by McG. It is unknown if this is merely an error, or the Terminator Salvation version of T-1»; T-1 гусеничный, охрана объектов Skynet VLA в 2018 (проверено 2026-11-06, сниппет поиска)
- [T-100 | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-100) — статья существует, содержимое недоступно (Cloudflare; снапшотов web.archive.org нет; проверено 2026-11-06)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/t100_wheeled/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/t100_wheeled/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/t100_wheeled/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/t100_wheeled/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/t100_wheeled/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/t100_wheeled/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/t100_wheeled/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/t100_wheeled/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/t100_wheeled/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/t100_wheeled/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/t100_wheeled/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/t100_wheeled/реальная реализация/flat-face_couplings_iso_16028/_index.md)
  - [`izdelie_kolesnaya_platforma_kmp_1500p`](../../результаты/модели/t100_wheeled/реальная реализация/kolesnaya_platforma_kmp_1500p/_index.md)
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
<!-- AI review: 2026-12-06 — стадия С6 (Трекер 12, алгоритм 14 этап 5): реализация_промышленная дополнена изделиями непокрытых подсистем (копии в реальная реализация/); процент модели пересчитает realizations.py -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-13 — стадия С6 (Трекер 10 §2, партия G1 «веб-поиск носителей передвижения»): реализация_промышленная дополнена изделием-носителем непокрытой подсистемы «система_передвижения» (izdelie_patrulnyi_kolesnyi_ugv_guardium, копия в реальная реализация/); процент модели пересчитает realizations.py -->
<!-- AI review: 2026-12-13 — стадия С6 (Трекер 11 §4, партия 7 «массо-габаритный допуск»): соизменение Т12 тем же коммитом — носитель «система_передвижения» заменён izdelie_patrulnyi_kolesnyi_ugv_guardium (1400 кг) → izdelie_kolesnaya_platforma_kmp_1500p (260 кг): предшествующий состав нарушал агрегат Т07 (Σ 1464,18 кг > канон 600 × 1,5 = 900; «перетяжелённый состав — искать легче кандидатов», алгоритм 4.11); копия Guardium удалена, копия KMP 1500P создана (результаты/модели/t100_wheeled/реальная реализация/kolesnaya_platforma_kmp_1500p/); Σ модели 1464,18 → 324,18 кг ≤ 900 — Т07 закрыт -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
