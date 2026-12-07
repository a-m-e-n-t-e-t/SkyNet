---
id: SkyNet-Rev9
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 60
    масса_kg: 160
тип: модель_SkyNet
категория: жидкий_металл
тип_модели: гуманоидный
источник_происхождения: фильм
функции:
- инфильтрация
- ' assassination'
- двойная форма
физика_канон:
  масса_kg: 160.0
  примечание: 'рост_m=1.85'
канон_источник: 'Terminator: Dark Fate (2019)'
# web_verification: terminator.fandom.com/wiki/Rev-9 (2026-11-03)
произведения:
- work_006
- work_047
производитель: Legion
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
    - ИИ Legion (управляющий интеллект юнита; киберпатия — вторжение в компьютерные сети и управление ими касанием)
  сенсоры:
    - термовизор с проекцией HUD (визуальные данные о противниках поверх изображения)
    - ночное видение и кибер-зрение с зумом и фокусировкой цели
  броня:
    - внешняя оболочка mimetic polyalloy (полимиметическое поглощение — воспроизводит любой материал при касании; клинки из жидкой массы; самостоятельный ход в воде)
  каркас:
    - твёрдый эндоскелет (по описанию вики — углеродный; разделяется с оболочкой на два независимых юнита — Double unit polymimetic division)
relations:
  successor_of: SkyNet-TX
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
    url: https://terminator.fandom.com/wiki/Rev-9
    дата: '2026-11-07'
  обновлено: '2026-12-07'
---

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита:
          уровень: hardened
          уязвимость_к_EMP: true
  термобарьер:
          уязвимость_к_турбине: true
          предел_C: 1500
маскировка_инфильтратора:
  роль_модели: 'infiltrator (Dual: endoskeleton + polyalloy sheath)'
  тип: morphing (полисплав-оболочка)
  двойная_форма: true
  имитация_одежды: true
  взлом_устройств: true
  humor_lie: true
тактико_технические_характеристики:
  мобильность:
          максимальная_скорость_км_ч: 60
          прыжок_в_высоту_m: 10
          паркур: true
          подводная_форма: squid-like hydrodynamic (canon)
  cpu: жидкий молекулярный CPU во внешнем слое (как T-1000)
  питание: energy source (canon не уточняет)
  вооружение: лезвия из руки + хлыстообразные конечности (canon)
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

# SkyNet-Rev9

## Описание

Rev-9 — улучшенный T-X; эндоскелет углерод-алloy + разделяющаяся жидкометаллическая оболочка; может действовать как два юнита; источник: Legion (не Скайнет).

## Источник канон

- **Произведение:** Terminator: Dark Fate (2019)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 185 |
| масса_кг | 160 |
| производитель | Legion |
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

- ✅ `work_006` — «Terminator: Dark Fate» (2019) → [`work_006.md`](../../../../фантастические данные/произведения/work_006.md)
- 📚 `work_047` — «Terminator: Dark Fate — Defiance» (2023) → [`work_047.md`](../../../../фантастические данные/произведения/work_047.md)

## Источники

- https://terminator.fandom.com/wiki/Rev-9_(character) — изделия канона (устройственный уровень): ИИ Legion + киберпатия (вторжение в сети касанием); термовизор с HUD, ночное видение, кибер-зрение с зумом; твёрдый эндоскелет (углеродный — по описанию вики, см. также Rev-7) + оболочка mimetic polyalloy (полимиметическое поглощение, клинки); разделение на два независимых юнита (Double unit polymimetic division) (проверено 2026-12-07)
- Канон: Terminator: Dark Fate (2019)

## Декомпозиция

```mermaid
graph TD
    Rev9["SkyNet-Rev9"]
    subgraph каркас
    rev9_endoskeleton["carbon_endoskeleton<br/>80.0 kg (50.0%)"]
    Rev9 --> rev9_endoskeleton
    end
    subgraph вычислительная
    rev9_полисплав_оболочка["mimetic_polyalloy_sheath<br/>80.0 kg (50.0%)"]
    Rev9 --> rev9_полисплав_оболочка
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/rev9/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/rev9/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/rev9/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/rev9/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/rev9/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/rev9/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/rev9/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/rev9/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/rev9/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/rev9/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/rev9/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/rev9/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/rev9/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/rev9/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/rev9/реальная реализация/flat-face_couplings_iso_16028/_index.md)
- ИИ-улучшенные реализации не зафиксированы.

## Уязвимости

Канонные уязвимости модели в базе не зафиксированы — заполнить при верификации канона (источник — произведения, поле `произведения` front matter).

## Связи с другими моделями

- Преемник: `SkyNet-TX`

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
<!-- AI review: 2026-12-06 — стадия С3 (Трекер 12): физика_канон заполнена из ранее верифицированных данных карточки (web_verification) с контрольной перепроверкой веб-поиском 2026-12-06; тело «Физические параметры (канон)» синхронизировано -->
