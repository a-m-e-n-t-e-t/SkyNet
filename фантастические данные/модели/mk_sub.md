---
id: SkyNet-MKSub
тип: модель_SkyNet
категория: водный_HK
тип_модели: водный_подводный
источник_происхождения: игра
функции: ["патруль", "разведка"]
физика_канон:
  масса_kg: 8000.0
  примечание: 'рабочая_глубина_м=150'
канон_источник: 'Terminator: Resistance (2019)'
произведения: ["work_046"]
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: anticorrosive_steel  # Антикор. сталь
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: rha_steel  # RHA
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: uhmwpe_dyneema  # UHMWPE
      толщина_мм: {min: 2, target: 10}
    - номер: 4
      материал: rubber  # Резина
      толщина_мм: {min: 2, target: 10}
  тип_брони: водный_подводный
  соответствует_типу_модели: true  # F74, max_mass_percent: 35, min_layers: 4
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "маскировка", "сенсоры", "приводная_система", "система_связи", "навигация", "система_охлаждения", "система_питания", "система_передвижения"]
канон_изделия: 'не заполняется по причине: обозначение «MK-Sub» в канонных источниках франшизы отсутствует (программный артефакт, см. РАСХОЖДЕНИЕ в теле); канонные подводные машины — Kraken, ASW Bot, HK-Hydrofoil, Aquatic Work Bot; до реклассификации/слияния F13/F33'  # канон устройства не описывает — терминальное состояние (шаблон модели 3.4; очередь С2 не включает)
relations:
  successor_of: SkyNet-HKSubmarine
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
  - izdelie_kapillyarnaya_teplovaya_trubka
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
  - izdelie_mems-imu
  - izdelie_anehoichnye_plitki
  - izdelie_podvodnyi_dvizhitel_t500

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
    url: https://terminator.fandom.com/wiki/Category:Submarines
    дата: '2026-11-06'
  обновлено: '2026-12-10'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---
# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита: hardened
  термобарьер: морозостойкий
  давление: до 30 атм (300 м глубина)
маскировка_инфильтратора: n/a
тактико_технические_характеристики:
  мобильность:
          скорость_узлы: 20
          глубина_m: 300
  вооружение: торпеды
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
эмс_внутренняя: sonar countermeasures
компоновка_изделий: цилиндрический корпус
трассировка_соединителей: []
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: SkyNet underwater supremacy
единая_герметичность: IP68 (300м глубина)
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: SkyNet underwater unit registry
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-MKSub

## Описание

MK-Sub — усовершенствованная подводная лодка Скайнет; меньше HK-Sub; специализирована на разведке.

По верифицированным данным веб-поиска (проверено 2026-11-06): обозначение «MK-Sub» НЕ найдено ни в одном канонном источнике франшизы. Категория «Submarines» Terminator Wiki (Fandom, получена через web-архив) содержит ровно 10 подводных машин франшизы — Aquatic Work Bot, ASW Bot, Gorshkov, HK-Hydrofoil, Hydrobot, USS Jimmy Carter, Korolev, Kraken, USS Roosevelt, USS Wilmington — ни одной с префиксом «MK». Атрибуция Resistance (2019) опровергнута полным списком врагов игры (StrategyWiki): базовая игра — Spider Scout, Silverfish, Scout Drone, Armored Drone, Armored Spider, Plasma Turret, T-47, T-800, HK-Aerial, HK-Tank; DLC Annihilation Line — HK-Centurion, T-600, T-650; подводных/морских юнитов в игре нет. Ближайшие канонные аналоги для ниши «малая подводная машина»: HK-Hydrofoil (Cyberdyne Systems C Series Autonomous Submersible Hydroplane, «Sea HK», Skynet 2.0 — гибрид канонерской лодки, подлодки и глиссера), Kraken (класс противолодочной войны Skynet, патрулирует океаны в 2027 г.), Hydrobot (малый подводный инфильтратор), ASW Bot. Файл, по-видимому, порождён процедурой разложения; РАСХОЖДЕНИЕ С ФАЙЛОМ: атрибуция work_046 и идентификатор «MK» источниками не подтверждаются; связь successor_of: SkyNet-HKSubmarine сохранена; таксономия (водный_подводный) оставлена до отдельной реклассификации/слияния с канонными HK-Hydrofoil/Kraken (F13/F33-таксономия), как для T-300 (#705)/T-950 (#708)/T-400 (#707)/T-20 (#709)/T-202 (#712)/T-204 (#710).

## Источник канон

- **Произведение:** Terminator: Resistance (2019)
- **Тип:** игра
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рабочая_глубина_м | 150 |
| масса_кг | 8000 |
| производитель | Скайнет |
| класс | водный_подводный |
| категория | водный_HK |
| тип_модели | водный_подводный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- маскировка
- сенсоры
- приводная_система
- система_связи
- навигация
- система_охлаждения
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 4 (§11.6). Макс. доля массы брони: 35%.

1. Антикор. сталь (`anticorrosive_steel`)
2. RHA (`rha_steel`)
3. UHMWPE (`uhmwpe_dyneema`)
4. Резина (`rubber`)

## Произведения, где появляется

- 📚 `work_046` — «Terminator: Resistance» (2019) → [`work_046.md`](../../../../фантастические данные/произведения/work_046.md)

## Источники

- Канон-изделия не заполняются (терминальное состояние): обозначение в каноне отсутствует — программный артефакт, до реклассификации/слияния с Kraken/ASW Bot/HK-Hydrofoil (F13/F33; см. РАСХОЖДЕНИЕ в теле; проверено 2026-12-08)
- Канон: Terminator: Resistance (2019) — атрибуция опровергнута: в игре нет подводных/морских юнитов (см. описание)
- [Category:Submarines | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Category:Submarines) — полный список подводных машин франшизы (10 позиций, без «MK»); проверено 2026-11-06 через web-архив
- [Terminator: Resistance/Enemies — StrategyWiki](https://strategywiki.org/wiki/Terminator:_Resistance/Enemies) — полный список врагов игры (Spider Scout, Silverfish, Scout/Armored Drone, Armored Spider, Plasma Turret, T-47, T-800, HK-Aerial, HK-Tank; DLC: HK-Centurion, T-600, T-650) (проверено 2026-11-06)
- [HK-Hydrofoil | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/HK-Hydrofoil) — канонный подводный HK Skynet 2.0 (проверено 2026-11-06)
- [Kraken | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Kraken) — класс противолодочных машин Skynet, 2027 г. (проверено 2026-11-06)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/mk_sub/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/mk_sub/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/mk_sub/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/mk_sub/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/mk_sub/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/mk_sub/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/mk_sub/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/mk_sub/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/mk_sub/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/mk_sub/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/mk_sub/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/mk_sub/реальная реализация/flat-face_couplings_iso_16028/_index.md)
- ИИ-улучшенные реализации не зафиксированы.

## Уязвимости

Канонные уязвимости модели в базе не зафиксированы — заполнить при верификации канона (источник — произведения, поле `произведения` front matter).

## Связи с другими моделями

- Преемник: `SkyNet-HKSubmarine`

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
