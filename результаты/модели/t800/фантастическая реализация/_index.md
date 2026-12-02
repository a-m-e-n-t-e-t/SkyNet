---
id: SkyNet-T800
web_verification: terminator.fandom.com/wiki/T-800 + Reddit r/Terminator (2026-11-03)
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 35
    средняя_скорость_км_ч: 15
    масса_kg: 140
тип: модель_SkyNet
класс: гуманоидный
категория: стандартный
тип_модели: гуманоидный
источник_происхождения: фильм
функции:
- инфильтрация
- ' assassination'
- штурм
- телохранитель
канон_источник: 'The Terminator (1984), T2: Judgment Day (1991), T3, T: Salvation,
  T: Dark Fate'
произведения:
- work_001
- work_002
- work_003
- work_006
- work_026
- work_027
- work_037
- work_038
- work_039
- work_040
- work_041
- work_042
- work_045
- work_047
- work_048
- work_049
- work_051
производитель: Cyberdyne Systems / Скайнет
статус_реальности: canon
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: b4c
    толщина_мм:
      min: 2
      target: 10
  - номер: 2
    материал: ti6al4v
    толщина_мм:
      min: 2
      target: 10
  - номер: 3
    материал: uhmwpe_dyneema
    толщина_мм:
      min: 2
      target: 10
  тип_брони: гуманоидный
  соответствует_типу_модели: true
доступность: фантастический
expected_subsystems:
- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения
relations:
  successor_of: SkyNet-T850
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
источник: web_search
источник_разбора: канон
ии_перепроектирован:
  статус: false
  верификация: []
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  источник:
    тип: web_search
---

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости: 
  эми_защита:
          уровень: hardened
          порог_импульса_В_м:
                      min: 50000
                      target: 100000
          экранирование: faraday_cage (endoskeleton как клетка Фарадея)
          фильтры_питания: true
          оптическая_развязка: true
  термобарьер:
          рабочий_диапазон_C:
                      min: -50
                      target: 60
          предел_C:
                      min: -196
                      target: 1500
  удар:
          ускорение_g:
                      min: 50
                      target: 200
          drop_высота_m: 5
  вибрация: mil-std-810h
  пулестойкость: 'малый калибр (9mm, 5.56mm) — стоп; .50 BMG — пробивает корпус'
маскировка_инфильтратора: 
  роль_модели: infiltrator
  визуальная_маскировка:
          тип: static_camouflage (живая ткань поверх эндоскелета)
          имитация_лица: true
          имитация_голоса: true
  акустическая_маскировка: servo noise reduction (T-850 improvement)
  тепловая_маскировка: тепло живой ткани (T-800 ~37°C; T-1000 холодный металл)
  обнаружение_собаками: true
тактико_технические_характеристики: 
  мобильность:
          максимальная_скорость_км_ч: 35
          масса_кг: 140
          рост_см: 185
  cpu: 'Neural Net CPU (Cyberdyne), read-only/read-write switch (canon)'
  питание: 2 водородных топливных элемента; 120 лет на 1 ячейке (canon)
защита_от_собственной_радиации: неприменимо (без RTG); T-800 использует 2 водородных топливных элементов
кибербезопасность: 
  аппаратные_меры:
          HSM: true
          secure_boot: true
          TPM: true
          anti_tamper: zeroization
  iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto)
  шифрование: AES-256 + SkyNet proprietary
  skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя: 
  экранирование_блока_cpu: inertial shock dampers вокруг Neural Net CPU
  фильтры_питания: кабель-силовой с фильтрами EMI
  размещение_антенн: внутри черепа (слуховые сенсоры)
компоновка_изделий: 
  cpu_расположение: 'череп (endoskull, в инерционных амортизаторах)'
  энергетика: 2 водородных топливных элемента в грудной клетке (позиция сердца)
  серводвигатели: axial drive motors + clavicular trailing links
  сенсоры: 'оптические (40,000 bit display, 15x zoom, IR), слуховые, внутренний хронометр'
трассировка_соединителей: frictionless bearings + hydraulic servo-actuated control
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: 'Standalone (T-800): прямой SkyNet link; Rogue mode: автономные единицы возвращаются для sync'
единая_герметичность: IP67 (живая ткань требует герметичности для предотвращения некроза); cryogenic storage в hybermatrix перед развёртыванием
сертификация_модели_целого: 
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: 
  serial_number: SkyNet-XXX-NNNN
  production_date: post-2026 (Skynet autonomous manufacturing)
  deployments: []
  kill_count: 0
  last_mission: null
утилизация_после_120_лет: 'T-800 canon: 120 лет на 1 топливной ячейке; после истощения — замена ячеек или разборка'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-11-03
---
# SkyNet-T800

## Описание

T-800 Model 101 — каноническая модель; живая ткань поверх эндоскелета; CPU нейроморфный; источники энергии: 2 ячейки водородных топливных элементов.

## Источник канон

- **Произведение:** The Terminator (1984), T2: Judgment Day (1991), T3, T: Salvation, T: Dark Fate
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 185 |
| масса_кг | 140 |
| производитель | Cyberdyne Systems / Скайнет |
| класс | гуманоидный |
| категория | стандартный |
| тип_модели | гуманоидный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения

## Многослойная броня (§11.6)

Минимум слоёв по типу: 3 (§11.6). Макс. доля массы брони: 30%.

1. B₄C керамика (внешний жертвенный) (`b4c`)
2. Ti-6Al-4V (кин. слой) (`ti6al4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_001` — «The Terminator» (1984) → [`work_001.md`](../../../../фантастические данные/произведения/work_001.md)
- ✅ `work_002` — «Terminator 2: Judgment Day» (1991) → [`work_002.md`](../../../../фантастические данные/произведения/work_002.md)
- ✅ `work_003` — «Terminator 3: Rise of the Machines» (2003) → [`work_003.md`](../../../../фантастические данные/произведения/work_003.md)
- ✅ `work_006` — «Terminator: Dark Fate» (2019) → [`work_006.md`](../../../../фантастические данные/произведения/work_006.md)
- 📚 `work_026` — «Terminator/Robocop: Kill Your Machine» (1992) → [`work_026.md`](../../../../фантастические данные/произведения/work_026.md)
- 📚 `work_027` — «Robocop vs. Terminator» (1993) → [`work_027.md`](../../../../фантастические данные/произведения/work_027.md)
- 📚 `work_037` — «The Terminator (DOS)» (1991) → [`work_037.md`](../../../../фантастические данные/произведения/work_037.md)
- 📚 `work_038` — «Terminator 2029» (1992) → [`work_038.md`](../../../../фантастические данные/произведения/work_038.md)
- 📚 `work_039` — «RoboCop versus The Terminator» (1993) → [`work_039.md`](../../../../фантастические данные/произведения/work_039.md)
- 📚 `work_040` — «Terminator 2: Judgment Day (arcade)» (1991) → [`work_040.md`](../../../../фантастические данные/произведения/work_040.md)
- 📚 `work_041` — «Terminator 2: Judgment Day - Chess Wars» (1993) → [`work_041.md`](../../../../фантастические данные/произведения/work_041.md)
- 📚 `work_042` — «Terminator: Dawn of Fate» (2002) → [`work_042.md`](../../../../фантастические данные/произведения/work_042.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)
- 📚 `work_047` — «Terminator: Dark Fate — Defiance» (2023) → [`work_047.md`](../../../../фантастические данные/произведения/work_047.md)
- 📚 `work_048` — «Terminator: Survivors» (2025) → [`work_048.md`](../../../../фантастические данные/произведения/work_048.md)
- 📚 `work_049` — «Terminator Genisys: Future War» (2017) → [`work_049.md`](../../../../фантастические данные/произведения/work_049.md)
- 📚 `work_051` — «T2: Super Nintendo» (1993) → [`work_051.md`](../../../../фантастические данные/произведения/work_051.md)

## Источники

- Канон: The Terminator (1984), T2: Judgment Day (1991), T3, T: Salvation, T: Dark Fate

## Декомпозиция

```mermaid
graph TD
    T800["SkyNet-T800"]
    subgraph вычислительная
    t800_cpu["neural_net_cpu<br/>0.5 kg (0.4%)"]
    T800 --> t800_cpu
    end
    subgraph энергетическая
    t800_топливная_ячейка_1["hydrogen_fuel_cell<br/>5.0 kg (3.6%)"]
    T800 --> t800_топливная_ячейка_1
    t800_топливная_ячейка_2["hydrogen_fuel_cell<br/>5.0 kg (3.6%)"]
    T800 --> t800_топливная_ячейка_2
    end
    subgraph каркас
    t800_эндоскелет_торс["hyperalloy_endoskeleton<br/>50.0 kg (35.7%)"]
    T800 --> t800_эндоскелет_торс
    end
    subgraph приводная_система
    t800_рука_левая["servo_arm<br/>12.0 kg (8.6%)"]
    T800 --> t800_рука_левая
    t800_рука_правая["servo_arm<br/>12.0 kg (8.6%)"]
    T800 --> t800_рука_правая
    t800_нога_левая["servo_leg<br/>18.0 kg (12.9%)"]
    T800 --> t800_нога_левая
    t800_нога_правая["servo_leg<br/>18.0 kg (12.9%)"]
    T800 --> t800_нога_правая
    end
    subgraph сенсоры
    t800_оптический_сенсор_1["optical_camera<br/>0.2 kg (0.1%)"]
    T800 --> t800_оптический_сенсор_1
    t800_оптический_сенсор_2["optical_camera<br/>0.2 kg (0.1%)"]
    T800 --> t800_оптический_сенсор_2
    t800_аудио_сенсор["audio_microphone<br/>0.1 kg (0.1%)"]
    T800 --> t800_аудио_сенсор
    end
    subgraph система_связи
    t800_антенна["skyet_link_antenna<br/>0.3 kg (0.2%)"]
    T800 --> t800_антенна
    end
    subgraph навигация
    t800_гиро_навигация["imu_gyro<br/>0.5 kg (0.4%)"]
    T800 --> t800_гиро_навигация
    end
    subgraph прочее
    t800_ткань_кожа["living_tissue<br/>18.0 kg (12.9%)"]
    T800 --> t800_ткань_кожа
    end
```
