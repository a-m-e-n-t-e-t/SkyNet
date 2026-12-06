---
id: SkyNet-T600Early
тип: модель_SkyNet
категория: наземный_HK
тип_модели: наземный_гусеничный
источник_происхождения: фильм
функции: ["штурм", "патруль"]
физика_канон:
  масса_kg: 363.0
  примечание: 'рост_m≈1.83 («почти 6 футов»); масса «почти 800 фунтов» канона T:SCC/Resistance'
канон_источник: 'T: Salvation (2009) [early variant]'
произведения: ["work_004", "work_045"]
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: 12069-32-8  # B₄C (внешний)
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: rha_steel  # RHA steel (кин.)
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: uhmwpe_dyneema  # UHMWPE (арамидный)
      толщина_мм: {min: 2, target: 10}
    - номер: 4
      материал: rubber  # Резина (подложка)
      толщина_мм: {min: 2, target: 10}
  тип_брони: наземный_гусеничный
  соответствует_типу_модели: true  # F74, max_mass_percent: 50, min_layers: 4
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "приводная_система", "система_связи", "навигация", "система_питания", "система_передвижения"]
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
    url: https://terminator.fandom.com/wiki/T-600  # wayback: web.archive.org/web/20260731063644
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
          скорость_км_ч:
                      min: 20
                      target: 60
          преодоление_препятствий: гусеничный ход
  вооружение: двойные плазма-пушки + мини-ган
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

# SkyNet-T600Early

## Описание

T-600 (Series 600) — ранняя модель-инфильтратор Skynet на гуманоидной двуногой платформе, известная у бойцов Сопротивления как «Rubbers»: эндоскелет из титанового сплава, покрытый гладкой синтетической латексной кожей вместо живой ткани (Kyle Reese, T1: «The 600 series had rubber skin. We spotted them easy»). Рост почти 6 футов (~183 см), масса почти 800 фунтов (~363 кг). Series 600 послужила базой для разработки Series 700, эволюционировавшей в Series 800. В Terminator Salvation (2009) и одноимённой игре T-600 встречаются в двух вариантах — стандартный эндоскелет и «Skin Job» с резиновым кожным покровом; оба двуногие; серия также появляется в DLC Annihilation Line игры Terminator: Resistance.

**РАСХОЖДЕНИЕ (verify #724):** классификация «наземный_гусеничный» и исходное описание «ранний T-600 на гусеничной базе (позже стал бипедальным)» источниками не подтверждаются — в фильме и игре все T-600 двуногие; гусеничные машины в Salvation-таймлайне это T-1 и HK-Tank (про T-1: «Cyber Research Systems could not perfect bipedal walking military robots and therefore the earlier Terminator series were fitted with tank-like treads» — обобщение этой логики на T-600 и породило артефакт). Параметры «танк с двойной гусеницей; 2 башни», длина_гусеницы 2.4 м и масса 1500 кг — данные генерации без источника. Структура файла не менялась (прецедент #705–#722).

## Источник канон

- **Произведение:** T: Salvation (2009) [early variant]
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост | почти 6 футов (~183 см) |
| масса_кг | ~363 (почти 800 фунтов) |
| эндоскелет | титановый сплав |
| кожный покров | синтетический латекс («Rubbers») |
| варианты | стандартный эндоскелет; «Skin Job» |
| производитель | Скайнет |
| класс (по файлу) | наземный_гусеничный — РАСХОЖДЕНИЕ, источники: двуногий инфильтратор |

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

- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)

## Источники

- Канон: T: Salvation (2009) [early variant]
- T-600 — Terminator Wiki (Fandom): https://terminator.fandom.com/wiki/T-600 (снимок web.archive.org/web/20260731063644)
- Terminator Salvation (video game) — Terminator Wiki (Fandom): https://terminator.fandom.com/wiki/Terminator_Salvation_(video_game) (снимок web.archive.org/web/20251104165828)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/t600_early/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/t600_early/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/t600_early/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/t600_early/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/t600_early/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/t600_early/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/t600_early/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/t600_early/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/t600_early/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/t600_early/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/t600_early/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/t600_early/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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
