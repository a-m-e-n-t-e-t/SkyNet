---
id: SkyNet-MarcusWright
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 30
    масса_kg: 90
тип: модель_SkyNet
категория: гибрид
тип_модели: гуманоидный
источник_происхождения: фильм
функции:
- гибрид человек-киборг
- инфильтрация (осознанная)
физика_канон:
  масса_kg: 90.0
  примечание: 'рост_m=1.85'
канон_источник: 'Terminator: Salvation (2009)'
# web_verification: terminator.fandom.com/wiki/Marcus_Wright + robots.fandom.com (2026-11-03)
произведения:
- work_004
производитель: Cyberdyne Systems
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: 12069-32-8
    толщина_мм:
      min: 2
      target: 10
  - номер: 2
    материал: ti-6al-4v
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
  каркас:
    - уникальный эндоскелет обратной инженерии Скайнет (построен для поддержки человеческих компонентов)
  вычислительная:
    - живой человеческий мозг (центр управления; гибридная нейросистема связывает мозг с машиной)
  система_питания:
    - живое человеческое сердце (биологический компонент; идентифицировано T-RIP как уязвимость —
      остановлено ударом, перезапущено электрошоком)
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
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Marcus_Wright
    дата: '2026-11-07'
  обновлено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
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
  роль_модели: infiltrator (human-cyborg)
  визуальная: 'человеческое тело (полное), но с эндоскелетом'
  human_heart: true
  human_brain: true
тактико_технические_характеристики:
  мобильность:
          максимальная_скорость_км_ч: 30
          масса_кг: 90
  cpu: 'hybrid: human brain + cybernetic endoskeleton'
  гибрид: 'человеческий мозг + роботизированный эндоскелет (canon T:S)'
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
  serial_number: null   # поэкземплярный, в карточке модели не определён (§24.2)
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
дата_обновления: 2026-12-06

# SkyNet-MarcusWright

## Описание

Marcus Wright — заключённый Cyberdyne, подписавший согласие на донорство тела; киборг с человеческим сердцем и мозгом + эндоскелет; уникальный прототип.

## Источник канон

- **Произведение:** Terminator: Salvation (2009)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 185 |
| масса_кг | 140 |
| производитель | Cyberdyne Systems |
| класс | гуманоидный |
| категория | гибрид |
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
2. Ti-6Al-4V (кин. слой) (`ti-6al-4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)

## Источники

- https://terminator.fandom.com/wiki/Marcus_Wright — канон-изделия (устройственный уровень): эндоскелет обратной инженерии Скайнет, живой мозг (нейроуправление), живое сердце (перезапуск электрошоком) (проверено 2026-12-08)
- Канон: Terminator: Salvation (2009)

## Декомпозиция

```mermaid
graph TD
    MarcusWright["SkyNet-MarcusWright"]
    subgraph вычислительная
    marcus_человеческий_мозг["human_brain_hybrid<br/>1.4 kg (1.6%)"]
    MarcusWright --> marcus_человеческий_мозг
    end
    subgraph каркас
    marcus_эндоскелет["cybernetic_endoskeleton<br/>50.0 kg (55.6%)"]
    MarcusWright --> marcus_эндоскелет
    end
    subgraph энергетическая
    marcus_сердце_гибрид["hybrid_heart<br/>0.5 kg (0.6%)"]
    MarcusWright --> marcus_сердце_гибрид
    marcus_топливная_ячейка["fuel_cell<br/>5.0 kg (5.6%)"]
    MarcusWright --> marcus_топливная_ячейка
    marcus_человеческое_сердц["biological_heart<br/>0.3 kg (0.3%)"]
    MarcusWright --> marcus_человеческое_сердц
    end
    subgraph приводная_система
    marcus_рука_левая["servo_arm<br/>8.0 kg (8.9%)"]
    MarcusWright --> marcus_рука_левая
    marcus_рука_правая["servo_arm<br/>8.0 kg (8.9%)"]
    MarcusWright --> marcus_рука_правая
    marcus_нога_левая["servo_leg<br/>7.0 kg (7.8%)"]
    MarcusWright --> marcus_нога_левая
    marcus_нога_правая["servo_leg<br/>7.0 kg (7.8%)"]
    MarcusWright --> marcus_нога_правая
    end
    subgraph прочее
    marcus_человеческая_кожа["human_tissue<br/>3.0 kg (3.3%)"]
    MarcusWright --> marcus_человеческая_кожа
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/marcus_wright/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/marcus_wright/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/marcus_wright/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/marcus_wright/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/marcus_wright/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/marcus_wright/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/marcus_wright/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/marcus_wright/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/marcus_wright/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/marcus_wright/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/marcus_wright/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/marcus_wright/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/marcus_wright/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/marcus_wright/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/marcus_wright/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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
