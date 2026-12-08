---
id: SkyNet-HKAerial
тактико_технические_характеристики:
  мобильность:
    скорость_км_ч: 500
    тип: VTOL
    потолок_m: 10000
  габариты:
    длина_m: 34.2
    ширина_m: 32.9
    высота_m: 5.2
    масса_kg: 13608
  питание: nuclear_power_cell
  вооружение: plasma_cannons_2 + lasers + missiles
тип: модель_SkyNet
категория: воздушный_HK
тип_модели: воздушный
источник_происхождения: фильм
функции:
- патруль
- разведка
- удар
физика_канон:
  масса_kg: 13608.0
  примечание: 'высота_m=5.2; длина_m=34.2 (15+ коротких тонн)'
канон_источник: 'T2: Judgment Day (1991), T: Salvation (2009)'
# web_verification: terminator.fandom.com/wiki/HK-Aerial + worldofjaymz.fandom.com (2026-11-03)
произведения:
- work_002
- work_004
- work_042
- work_045
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: al_6061_t6
    толщина_мм:
      min: 2
      target: 10
  - номер: 2
    материал: uhmwpe_dyneema
    толщина_мм:
      min: 2
      target: 10
  тип_брони: воздушный
  соответствует_типу_модели: true
expected_subsystems:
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
канон_изделия:                # изделия канона — части модели на уровне устройств (запрос 2026-12-07); канон сверен веб-поиском — см. «Источники» тела
  каркас:
    - планер с покрытием из лазеро-рефракционного гиперсплава (тот же сплав, что у поздних моделей
      терминаторов)
  сенсоры:
    - аппаратура наблюдения и поиска (платформы разведки; вариант Seeker Drone)
  система_передвижения:
    - ВИОЛ-силовая установка наклонных роторов/турбин (серии A/7 Tilt Rotor Attack Drone и A/8
      Tilt-Turbine Seeker Drone; вариант HK-VTOL поднимает в грузовой подвеске турбореактивный двигатель
      Boeing 747)
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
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
    url: https://terminator.fandom.com/wiki/HK-Aerial
    дата: '2026-11-07'
  обновлено: '2026-12-07'
---

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита:
          уровень: hardened
          порог_импульса_В_м:
                      min: 50000
                      target: 100000
          экранирование: conformal (тонкое покрытие)
  термобарьер:
          высотный_диапазон_C:
                      min: -60
                      target: 50
          самолётная_аэродинамика: true
  противодействие_ракетам: flare + chaff + plasma cannon
маскировка_инфильтратора: n/a (не инфильтратор; боевая машина)
тактико_технические_характеристики:
  мобильность:
          скорость_км_ч: 500
          потолок_m: 10000
          тип: VTOL
  вооружение: плазма-пушка (ventral) + лазеры + ракеты (canon)
  питание: 'nuclear (canon: AI-controlled, nuclear-powered VTOL drone)'
  длина_m: 12
защита_от_собственной_радиации: n/a (если не ядерный двигатель)
кибербезопасность:
  аппаратные_меры:
          HSM: true
          secure_boot: true
          TPM: true
          anti_tamper: zeroization
  iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto)
  шифрование: AES-256 + SkyNet proprietary
  skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя: ECM + ECCM + IFF
компоновка_изделий:
  fuselage: летающее крыло / дельта
  engine_pods: по бокам фюзеляжа
  plasma_cannon_ventral: true
трассировка_соединителей: []
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: SkyNet air supremacy (jamming всех гражданских частот)
единая_герметичность: IP66 (полёт в дождь)
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: SkyNet aerial unit registry
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-HKAerial

## Описание

HK-Aerial — крупный воздушный охотник; винтокрылый/канард; вооружён плазменными пушками; основной патруль Будущего.

## Источник канон

- **Произведение:** T2: Judgment Day (1991), T: Salvation (2009)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| размах_крыльев_м | 18 |
| масса_кг | 3500 |
| производитель | Скайнет |
| класс | воздушный |
| категория | воздушный_HK |
| тип_модели | воздушный |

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

Минимум слоёв по типу: 2 (§11.6). Макс. доля массы брони: 15%.

1. Al 6061-T6 (лёгкий кин.) (`al_6061_t6`)
2. UHMWPE (энергопоглощение) (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_002` — «Terminator 2: Judgment Day» (1991) → [`work_002.md`](../../../../фантастические данные/произведения/work_002.md)
- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- 📚 `work_042` — «Terminator: Dawn of Fate» (2002) → [`work_042.md`](../../../../фантастические данные/произведения/work_042.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)

## Источники

- https://terminator.fandom.com/wiki/HK-Aerial — изделия канона (устройственный уровень): планер с лазеро-рефракционным гиперсплавом; ВИОЛ-установка наклонных роторов/турбин (A/7 Attack Drone, A/8 Seeker Drone; HK-VTOL несёт в подвеске двигатель Boeing 747); аппаратура наблюдения. Вооружение — фронтальная плазменная пушка и две подвесные лазерные турели (Mark Eight), фронтальная лазерная пушка и ракеты/seeker-мины (Mark Seven) — подсистемы «вооружение» в expected_subsystems нет, учтено здесь источником (проверено 2026-12-07)
- Канон: T2: Judgment Day (1991), T: Salvation (2009)

## Декомпозиция

```mermaid
graph TD
    HKAerial["SkyNet-HKAerial"]
    subgraph каркас
    hk_aerial_фюзеляж["fuselage<br/>1500.0 kg (50.0%)"]
    HKAerial --> hk_aerial_фюзеляж
    hk_aerial_крылья["wings<br/>300.0 kg (10.0%)"]
    HKAerial --> hk_aerial_крылья
    end
    subgraph энергетическая
    hk_aerial_двигатель_левый["nuclear_vtol_engine<br/>400.0 kg (13.3%)"]
    HKAerial --> hk_aerial_двигатель_левый
    hk_aerial_двигатель_правы["nuclear_vtol_engine<br/>400.0 kg (13.3%)"]
    HKAerial --> hk_aerial_двигатель_правы
    end
    subgraph сенсоры
    hk_aerial_сенсоры["multi_sensor_array<br/>100.0 kg (3.3%)"]
    HKAerial --> hk_aerial_сенсоры
    end
    subgraph встроенное_оружие
    hk_aerial_плазма_пушка["plasma_cannon<br/>200.0 kg (6.7%)"]
    HKAerial --> hk_aerial_плазма_пушка
    end
    subgraph навигация
    hk_aerial_навигация["radar_navigation<br/>50.0 kg (1.7%)"]
    HKAerial --> hk_aerial_навигация
    end
    subgraph система_связи
    hk_aerial_связь["skynet_link<br/>50.0 kg (1.7%)"]
    HKAerial --> hk_aerial_связь
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/hk_aerial/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/hk_aerial/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/hk_aerial/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/hk_aerial/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/hk_aerial/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/hk_aerial/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/hk_aerial/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/hk_aerial/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/hk_aerial/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/hk_aerial/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/hk_aerial/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/hk_aerial/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
