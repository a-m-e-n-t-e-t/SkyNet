---
id: SkyNet-T900
тип: модель_SkyNet
класс: гуманоидный
категория: стандартный
тип_модели: гуманоидный
источник_происхождения: фильм
функции: ["инфильтрация", "штурм", "охрана"]
канон_источник: 'Terminator: Salvation (2009), Terminator: Resistance (2019)'
произведения: ["work_004", "work_045", "work_046"]
производитель: Скайнет
статус_реальности: canon
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: b4c  # B₄C керамика (внешний жертвенный)
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: ti6al4v  # Ti-6Al-4V (кин. слой)
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: uhmwpe_dyneema  # UHMWPE Dyneema (арамидный подслой)
      толщина_мм: {min: 2, target: 10}
  тип_брони: гуманоидный
  соответствует_типу_модели: true  # F74, max_mass_percent: 30, min_layers: 3
доступность: фантастический
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "приводная_система", "система_связи", "навигация", "система_питания", "система_передвижения"]
relations:
  successor_of: SkyNet-T950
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
  - izdelie_SkyNet-LegActuator
  - izdelie_SkyNet-PowerBackpack
реализация_ии: []
источник: web_search
источник_url: 'https://terminator.fandom.com/wiki/T-900'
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
    url: https://terminator.fandom.com/wiki/T-900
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
          максимальная_скорость_км_ч:
                      min: 22
                      target: 35
          средняя_скорость_км_ч: 15
          время_разгона_0_30_сек: 3
  физическая_сила: 'T-800: 20% легче и 40% сильнее T-600; подъём ~200 кг одной рукой'
  прыжок_в_высоту_m: 2.0
  преодолеваемые_препятствия:
          высота_вертикальная_m: 2.0
          ширина_рывка_m: 3.0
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
# SkyNet-T900

## Описание

T-900 — продвинутый эндоскелет; плазменное оружие интегрировано; модель T:S; иногда с резиновой кожей, иногда эндоскелет.

По верифицированным данным веб-поиска: эндоскелет — hyperalloy (в варианте таймлайна TTSCC — с ключевым компонентом coltan), заметно прочнее титанового эндоскелета T-600; выпускался в двух ролях — стандартный штурмовой/охранный эндоскелет и продвинутый Infiltrator (копирует личность и память цели, имитирует поведение и эмоции); существует вариант с интегрированным бортовым плазменным вооружением. По расширенному канону (игры/новеллизации) серия создавалась в т.ч. для охоты на перепрограммированные сопротивлением терминаторы (T-800/T-850) — вдвое быстрее и сильнее предыдущих моделей.

## Источник канон

- **Произведение:** Terminator: Salvation (2009), Terminator: Resistance (2019)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 220 |
| масса_кг | 200 |
| производитель | Скайнет |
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

- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)
- 📚 `work_046` — «Terminator: Resistance» (2019) → [`work_046.md`](../../../../фантастические данные/произведения/work_046.md)

## Источники

- Канон: Terminator: Salvation (2009), Terminator: Resistance (2019)
- [T-900 (Rise of the Machines timeline) | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-900) — продвинутый эндоскелет, вариант с бортовым плазменным оружием (проверено 2026-11-06)
- [Infiltrator | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Infiltrator) — T-900 Infiltrator: копирование личности/памяти цели, имитация эмоций (проверено 2026-11-06)
