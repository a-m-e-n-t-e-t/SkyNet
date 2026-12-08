---
id: SkyNet-TX
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 80
    масса_kg: 150
тип: модель_SkyNet
категория: жидкий_металл
тип_модели: гуманоидный
источник_происхождения: фильм
функции:
- инфильтрация
- ' assassination'
- анти-терминатор
физика_канон:
  масса_kg: 150.0
  примечание: 'рост_m=1.75'
канон_источник: 'Terminator 3: Rise of the Machines (2003)'
# web_verification: terminator.fandom.com/wiki/T-X (2026-11-03) — "weighing in excess of 150 kilos"
произведения:
- work_003
- work_043
- work_044
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: 12069-32-8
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
канон_изделия:                # изделия канона — части модели на уровне устройств (запрос 2026-12-07); канон сверен веб-поиском — см. «Источники» тела
  вычислительная:
    - Nanotechnological Transjector (нано-инъектор — захват и перехват управления другими машинами касанием)
  энергетическая:
    - плазменный реактор (plasma reactor — силовая установка модели)
  броня:
    - ковкая керамо-титановая броня, армированная нано-волокнами углерода и титана
    - внешняя оболочка mimetic polyalloy (резервуары в черепной коробке; копирование облика при касании; усиливает общую защиту)
  приводная_система:
    - суставы с искусственной жидкостальною смазкой (шея — 360°, торс — ≥180°; кратковременный бег свыше 80 км/ч)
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
  обновлено: '2026-12-07'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/T-X
    дата: '2026-11-06'

# перенесено из второго блока v9:
# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder
# Реальные значения будут заполнены через web_search для каждой модели.
защита_от_собственной_радиации: 'неприменимо (без RTG); T-800 использует 2 водородных топливных элементов'
# legacy (вне шаблона v11): трассировка_соединителей: 'frictionless bearings + hydraulic servo-actuated control'
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: 'Standalone (T-800): прямой SkyNet link; Rogue mode: автономные единицы возвращаются для sync'
единая_герметичность: 'IP67 (живая ткань требует герметичности для предотвращения некроза); cryogenic storage в hybermatrix перед развёртыванием'
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: 'Skynet automated factory (Cyberdyne Systems / CRS)'
alice_specs: 'ALICE sync protocol v9.31 (SkyNet hive-mind)'
original_improved: 'canon'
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
  пулестойкость: малый калибр (9mm, 5.56mm) — стоп; .50 BMG — пробивает корпус
маскировка_инфильтратора:
  роль_модели: infiltrator (Terminatrix)
  тип: static_camouflage (живая ткань + эндоскелет, как T-850)
  shapeshift: ограниченный (миметический полисплав только для конечностей)
  nanotech: true
  сканирование_ДНК: true
# legacy (вне шаблона v11): кибербезопасность: |   аппаратные_меры: |     HSM: true |     secure_boot: true |     TPM: true |     anti_tamper: zeroization |   iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto) |   шифрование: AES-256 + SkyNet proprietary |   skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя:
  экранирование_блока_cpu: inertial shock dampers вокруг Neural Net CPU
  фильтры_питания: кабель-силовой с фильтрами EMI
  размещение_антенн: внутри черепа (слуховые сенсоры)
компоновка_изделий:
  cpu_расположение: череп (endoskull, в инерционных амортизаторах)
  энергетика: 2 водородных топливных элемента в грудной клетке (позиция сердца)
  серводвигатели: axial drive motors + clavicular trailing links
  сенсоры: оптические (40,000 bit display, 15x zoom, IR), слуховые, внутренний хронометр
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: источник_разбора=канон
журнал_экземпляра:
  serial_number: null   # поэкземплярный, в карточке модели не определён (§24.2)
  production_date: post-2026 (Skynet autonomous manufacturing)
  deployments: []
  kill_count: 0
  last_mission: null
  обновлено: '2026-11-27'
---
# SkyNet-TX

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).

## Описание

T-X (T-Xa) — гибрид: эндоскелет T-900 покрыт миметическим полисплавом (как у T-1000); встроено плазменное оружие в руку; женская внешность; миссия: убить лейтенантов Коннора.

## Источник канон

- **Произведение:** Terminator 3: Rise of the Machines (2003)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 175 |
| масса_кг | 150 |
| производитель | Скайнет |
| класс | гуманоидный |
| категория | жидкий_металл |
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

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Макс. доля массы брони: 30%.

1. B₄C керамика (внешний жертвенный) (`b4c`)
2. Ti-6Al-4V (кин. слой) (`ti6al4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_003` — «Terminator 3: Rise of the Machines» (2003) → [`work_003.md`](../../../../фантастические данные/произведения/work_003.md)
- 📚 `work_043` — «Terminator 3: Rise of the Machines» (2003) → [`work_043.md`](../../../../фантастические данные/произведения/work_043.md)
- 📚 `work_044` — «Terminator 3: The Redemption» (2004) → [`work_044.md`](../../../../фантастические данные/произведения/work_044.md)

## Источники

- https://terminator.fandom.com/wiki/T-X — изделия канона (устройственный уровень): плазменный реактор; ковкая керамо-титановая броня с нано-волокнами углерода и титана; оболочка mimetic polyalloy (резервуары в черепной коробке); суставы с искусственной жидкостальною смазкой (шея 360°, торс ≥180°, бег > 80 км/ч); Nanotechnological Transjector (захват машин). Встроенный арсенал — плазменная пушка правой руки, IAD-ChemTech, циркулярная пила — в expected_subsystems модели подсистемы «вооружение» нет, учтено здесь источником (проверено 2026-12-07)
- Канон: Terminator 3: Rise of the Machines (2003)
- [T-X | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/T-X)
- [T-X — Wikipedia](https://en.wikipedia.org/wiki/T-X)

## Декомпозиция

```mermaid
graph TD
    TX["SkyNet-TX"]
    subgraph вычислительная
    t_x_cpu["neural_net_cpu_tx<br/>0.5 kg (0.3%)"]
    TX --> t_x_cpu
    end
    subgraph каркас
    t_x_эндоскелет["hyperalloy_endoskeleton_tx<br/>75.0 kg (50.0%)"]
    TX --> t_x_эндоскелет
    end
    subgraph энергетическая
    t_x_топливная_ячейка_1["plasma_cell<br/>7.0 kg (4.7%)"]
    TX --> t_x_топливная_ячейка_1
    t_x_топливная_ячейка_2["plasma_cell<br/>7.0 kg (4.7%)"]
    TX --> t_x_топливная_ячейка_2
    end
    subgraph встроенное_оружие
    t_x_плазма_пушка["built_in_plasma_cannon<br/>15.0 kg (10.0%)"]
    TX --> t_x_плазма_пушка
    t_x_нанотех_инъектор["nanotech_injector<br/>2.0 kg (1.3%)"]
    TX --> t_x_нанотех_инъектор
    end
    subgraph приводная_система
    t_x_рука_левая["servo_arm<br/>10.0 kg (6.7%)"]
    TX --> t_x_рука_левая
    t_x_рука_правая["servo_arm<br/>10.0 kg (6.7%)"]
    TX --> t_x_рука_правая
    t_x_нога_левая["servo_leg<br/>14.0 kg (9.3%)"]
    TX --> t_x_нога_левая
    t_x_нога_правая["servo_leg<br/>14.0 kg (9.3%)"]
    TX --> t_x_нога_правая
    end
    subgraph сенсоры
    t_x_сенсоры["optical_audio_array<br/>1.0 kg (0.7%)"]
    TX --> t_x_сенсоры
    end
    subgraph прочее
    t_x_ткань_кожа["living_tissue_female<br/>4.0 kg (2.7%)"]
    TX --> t_x_ткань_кожа
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/t_x/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/t_x/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/t_x/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/t_x/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/t_x/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/t_x/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/t_x/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/t_x/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/t_x/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/t_x/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/t_x/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/t_x/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/t_x/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/t_x/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/t_x/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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
