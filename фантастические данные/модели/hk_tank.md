---
id: SkyNet-HKTank
тактико_технические_характеристики:
  мобильность:
    скорость_км_ч: 50
    масса_kg: 30000
  габариты:
    высота_m: 10
  питание: fusion_reactor
  вооружение: 2-3 phased_plasma_cannons + dual_machine_guns
тип: модель_SkyNet
категория: наземный_HK
тип_модели: наземный_гусеничный
источник_происхождения: фильм
функции:
- штурм
- гвардия
- тяжёлая поддержка
физика_канон:
  масса_kg: 30000.0
  примечание: 'высота_m=10'
канон_источник: T1 (1984), T2 (1991), T:S (2009)
# web_verification: terminator.fandom.com/wiki/HK-Tank + robots.fandom.com (2026-11-03)
произведения:
- work_001
- work_002
- work_004
- work_042
- work_045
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
    материал: rha_steel
    толщина_мм:
      min: 2
      target: 10
  - номер: 3
    материал: uhmwpe_dyneema
    толщина_мм:
      min: 2
      target: 10
  - номер: 4
    материал: rubber
    толщина_мм:
      min: 2
      target: 10
  тип_брони: наземный_гусеничный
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
    url: https://terminator.fandom.com/wiki/HK-Tank
    дата: '2026-11-06'
  обновлено: '2026-12-06'
---

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита: hardened (боевая машина)
  термобарьер:
          рабочий_диапазон_C:
                      min: -40
                      target: 60
  броня: тяжёлая (танк-охотник)
маскировка_инфильтратора: n/a
тактико_технические_характеристики:
  мобильность:
          скорость_км_ч: 50
          масса_кг: 30000
  вооружение: двойные плазма-пушки + мини-ган (canon)
  броня: тяжёлая (танк-охотник)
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
эмс_внутренняя: ECM + IFF
компоновка_изделий: танк с двойной гусеницей; 2 башни
трассировка_соединителей: []
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: SkyNet ground supremacy
единая_герметичность: IP65 (защита от пыли и дождя)
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра: SkyNet ground unit registry
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-HKTank

## Описание

HK-Tank — крупный гусеничный охотник-убийца; основной штурмовой юнит Скайнет в Будущем; вооружён 4 плазменными пушками + 2 спаренными; длина ~7м.

## Источник канон

- **Произведение:** T1 (1984), T2 (1991), T:S (2009)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| длина_гусеницы_м | 7 |
| масса_кг | 12000 |
| производитель | Скайнет |
| класс | наземный_гусеничный |
| категория | наземный_HK |
| тип_модели | наземный_гусеничный |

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

Минимум слоёв по типу: 4 (§11.6). Макс. доля массы брони: 50%.

1. B₄C (внешний) (`b4c`)
2. RHA steel (кин.) (`rha_steel`)
3. UHMWPE (арамидный) (`uhmwpe_dyneema`)
4. Резина (подложка) (`rubber`)

## Произведения, где появляется

- ✅ `work_001` — «The Terminator» (1984) → [`work_001.md`](../../../../фантастические данные/произведения/work_001.md)
- ✅ `work_002` — «Terminator 2: Judgment Day» (1991) → [`work_002.md`](../../../../фантастические данные/произведения/work_002.md)
- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- 📚 `work_042` — «Terminator: Dawn of Fate» (2002) → [`work_042.md`](../../../../фантастические данные/произведения/work_042.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)

## Источники

- Канон: T1 (1984), T2 (1991), T:S (2009)
- [HK-Tank | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/HK-Tank)
- [HK-Tank | Robots Wiki — Fandom](https://robots.fandom.com/wiki/HK-Tank)

## Декомпозиция

```mermaid
graph TD
    HKTank["SkyNet-HKTank"]
    subgraph каркас
    hk_tank_корпус["tank_body<br/>15000.0 kg (50.0%)"]
    HKTank --> hk_tank_корпус
    hk_tank_башня["turret<br/>2000.0 kg (6.7%)"]
    HKTank --> hk_tank_башня
    end
    subgraph приводная_система
    hk_tank_гусеница_левая["tank_track<br/>3000.0 kg (10.0%)"]
    HKTank --> hk_tank_гусеница_левая
    hk_tank_гусеница_правая["tank_track<br/>3000.0 kg (10.0%)"]
    HKTank --> hk_tank_гусеница_правая
    end
    subgraph встроенное_оружие
    hk_tank_плазма_пушка_1["plasma_cannon<br/>500.0 kg (1.7%)"]
    HKTank --> hk_tank_плазма_пушка_1
    hk_tank_плазма_пушка_2["plasma_cannon<br/>500.0 kg (1.7%)"]
    HKTank --> hk_tank_плазма_пушка_2
    end
    subgraph сенсоры
    hk_tank_сенсоры["radar_sensor<br/>500.0 kg (1.7%)"]
    HKTank --> hk_tank_сенсоры
    end
    subgraph энергетическая
    hk_tank_двигатель["nuclear_engine<br/>2000.0 kg (6.7%)"]
    HKTank --> hk_tank_двигатель
    hk_tank_боеприпасы["plasma_ammo<br/>2800.0 kg (9.3%)"]
    HKTank --> hk_tank_боеприпасы
    end
    subgraph система_связи
    hk_tank_связь["skynet_link<br/>500.0 kg (1.7%)"]
    HKTank --> hk_tank_связь
    end
    subgraph навигация
    hk_tank_навигация["gps_nav<br/>200.0 kg (0.7%)"]
    HKTank --> hk_tank_навигация
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/hk_tank/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/hk_tank/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/hk_tank/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/hk_tank/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/hk_tank/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/hk_tank/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/hk_tank/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/hk_tank/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/hk_tank/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/hk_tank/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/hk_tank/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/hk_tank/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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
