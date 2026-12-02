---
id: SkyNet-T600
web_verification: terminator.fandom.com/wiki/T-600 + Facebook T2OfficialGroup + Stan
  Winston School (2026-11-03)
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 25
    масса_kg: 200
    рост_см: 213
тип: модель_SkyNet
класс: гуманоидный
категория: ранняя_наземная
тип_модели: гуманоидный
источник_происхождения: фильм
функции:
- охрана
- штурм
- инфильтрация (плохая)
канон_источник: 'The Terminator (1984), T2: Judgment Day (1991), Terminator Salvation
  (2009)'
произведения:
- work_001
- work_002
- work_040
- work_042
- work_045
производитель: Скайнет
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
  successor_of: SkyNet-T700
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
источник_url: https://terminator.fandom.com/wiki/T-600
источник_дата: 2026-11-06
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
    url: https://terminator.fandom.com/wiki/T-600
    дата: '2026-11-06'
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
  роль_модели: infiltrator (early)
  визуальная: rubber skin (canon) — легко обнаруживается
  обнаружение_собаками: true
тактико_технические_характеристики: 
  мобильность:
          максимальная_скорость_км_ч: 25
          масса_кг: 200
          рост_см: 240
  cpu: Neural Net CPU (ранняя версия)
  питание: 1 топливная ячейка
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
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-11-06
---
# SkyNet-T600

## Описание

T-600 — первая массовая модель; резиновая кожа (легко обнаружить); рост ~2.4м; вооружён Minigun M134; используется для охраны лагерей.

## Источник канон

- **Произведение:** The Terminator (1984), T2: Judgment Day (1991), Terminator Salvation (2009)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 240 |
| масса_кг | 230 |
| производитель | Скайнет |
| класс | гуманоидный |
| категория | ранняя_наземная |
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
- 📚 `work_040` — «Terminator 2: Judgment Day (arcade)» (1991) → [`work_040.md`](../../../../фантастические данные/произведения/work_040.md)
- 📚 `work_042` — «Terminator: Dawn of Fate» (2002) → [`work_042.md`](../../../../фантастические данные/произведения/work_042.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)

## Источники

- Канон: The Terminator (1984), T2: Judgment Day (1991), Terminator Salvation (2009)
- [T-600 (Original timeline) | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-600)
- [T-600 (Salvation timeline) | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-600/Salvation)

## Декомпозиция

```mermaid
graph TD
    T600["SkyNet-T600"]
    subgraph вычислительная
    t600_cpu["early_neural_cpu<br/>1.0 kg (0.5%)"]
    T600 --> t600_cpu
    end
    subgraph каркас
    t600_эндоскелет["titanium_endoskeleton<br/>150.0 kg (75.0%)"]
    T600 --> t600_эндоскелет
    end
    subgraph энергетическая
    t600_топливная_ячейка["fuel_cell<br/>10.0 kg (5.0%)"]
    T600 --> t600_топливная_ячейка
    end
    subgraph приводная_система
    t600_рука_левая["servo_arm<br/>15.0 kg (7.5%)"]
    T600 --> t600_рука_левая
    t600_рука_правая["servo_arm<br/>15.0 kg (7.5%)"]
    T600 --> t600_рука_правая
    t600_нога_левая["servo_leg<br/>4.0 kg (2.0%)"]
    T600 --> t600_нога_левая
    t600_нога_правая["servo_leg<br/>4.0 kg (2.0%)"]
    T600 --> t600_нога_правая
    end
    subgraph прочее
    t600_резиновая_кожа["rubber_skin<br/>1.0 kg (0.5%)"]
    T600 --> t600_резиновая_кожа
    end
```
