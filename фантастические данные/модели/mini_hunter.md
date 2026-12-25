---
id: SkyNet-MiniHunter
тип: модель_SkyNet
категория: воздушный_HK
тип_модели: воздушный
источник_происхождения: игра   # T2 3-D — аттракцион Universal (прецедент t70/t1000000)
функции: ["разведка_в_помещениях", "перехват_целей"]
опорные_прототипы: [izdelie_legkaya_rama_kvadrokoptera_f450]   # малая мультироторная платформа — класс малого дрона (прецедент hk_drone); специализированный дрон перехвата в помещениях — долг поиска
физика_канон:
  масса_kg: null
  примечание: 'масса в каноне не фиксируется — null по алгоритму 04, этап 3; долг поиска'
канон_источник: 'T2 3-D: Battle Across Time (1996)'
# web_verification: terminator.fandom.com/wiki/HK-Aerial (варианты) + robots.fandom.com/wiki/HK-Aerial (2026-12-24)
произведения: ["work_050"]
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
    - номер: 1
      материал: 12069-32-8  # B₄C (внешний)
      толщина_мм: {min: 2, target: 10}
    - номер: 2
      материал: ti-6al-4v  # Ti-6Al-4V (кин.)
      толщина_мм: {min: 2, target: 10}
    - номер: 3
      материал: uhmwpe_dyneema  # UHMWPE (арамидный)
      толщина_мм: {min: 2, target: 10}
  тип_брони: воздушный
  соответствует_типу_модели: true  # F74, min_layers: 3; слои условны — конструкционных данных канон не даёт
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "приводная_система", "система_связи", "навигация", "система_питания", "система_передвижения", "встроенное_оружие"]
канон_изделия:                # изделия канона — части модели на уровне устройств; канон сверен веб-поиском — см. «Источники» тела
  каркас:
    - 'малый летающий дрон («Mini Hunter» в списке вариантов HK-Aerial — Terminator Wiki; развёртывается из HK-Aerial: «A HK-Aerial is capable of storing several Mini Hunters as seen in T2 3-D»)'
  встроенное_оружие:
    - единичное вооружение («Mini Hunters are armed with a single...» — разбор кадров T2 3-D; тип оружия — долг поиска)
  сенсоры:
    - 'трекинг людей в замкнутых пространствах («deploy Mini-Hunter drones to track and terminate humans within enclosed areas such as ruined buildings» — robots.fandom); отдельное устройство не названо'
  вычислительная:
    - 'автономный поиск-уничтожение (миссия трекинга); отдельное устройство не названо'
  приводная_система:
    - 'несущий винт/маршевый привод малой БПЛА-схемы (детали — долг поиска)'
  энергетическая:
    - 'бортовое питание малого дрона; отдельный энергоузел не назван'
  система_связи:
    - 'связь с носителем HK-Aerial (развёртывание/сбор); отдельное устройство не названо'
  навигация:
    - 'полёт в разрушенных помещениях; отдельное устройство не названо'
  система_питания:
    - 'батарея/аккумулятор (детали — долг поиска)'
  система_передвижения:
    - 'полёт (маломасштабная воздушная платформа)'
  броня:
    - 'лёгкий корпус дрона; отдельная броня не названа'
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:   # партия BL 2026-12-25 (С6, issue №3375): копии изделий базы — ведомость реализаций Трекер 0; 11 из 11 подсистем (набор по прецеденту mhk_drone — малый дрон)
  - izdelie_ads-b_priemnik
  - izdelie_ballisticheskaya_panel_uhmwpe
  - izdelie_bldc
  - izdelie_brainchip_akida_2
  - izdelie_fn_m249_para
  - izdelie_iridium_sbd
  - izdelie_legkaya_rama_kvadrokoptera_f450
  - izdelie_lidar_robosense_ac1
  - izdelie_naklonnyi_elektorrotornyj_dvizhitel_u15ii
  - izdelie_nasa_asc-e_srsc
  - izdelie_superkondensatory
реализация_ии: []
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  создано: '2026-12-24'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/HK-Aerial
    дата: '2026-12-24'
  обновлено: '2026-12-25'
---

# SkyNet-MiniHunter

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder
требования_выживаемости:
  эми_защита: лёгкий дрон (класс БПЛА)
  термобарьер: лёгкий корпус

## Описание

Mini-Hunter — малый летающий дрон Скайнет из T2 3-D: Battle Across Time (1996):
занесён в список вариантов HK-Aerial («Hunter-Killer Aerial Recon Unit - HK-Bomber -
Mini Hunter - HK-Recon» — Terminator Wiki, страница HK-Aerial). Носитель —
воздушный HK: «The Mark Eight could also deploy Mini-Hunter drones to track and
terminate humans within enclosed areas such as ruined buildings» (robots.fandom,
HK-Aerial); «A HK-Aerial is capable of storing several Mini Hunters as seen in
T2 3-D: Battle Across Time. Mini Hunters are armed with a single [weapon]»
(разбор кадров T2 3-D). Назначение — поиск и перехват людей в замкнутых
пространствах (разрушенные здания), куда полноразмерные HK не проникают.

Отдельная от HK-Drone сущность (в списке вариантов HK-Aerial оба указаны
самостоятельными строками; HK-Drone — автономный малый разведчик, Mini-Hunter —
развертываемый из HK-Aerial дрон перехвата).

Перенос из ранних репозиториев: сущность «Mini-Hunter (small HK-Воздушный
variant)» числилась в аудите дельт в разделе «Сущность есть» со скриптовым
матчем к `hk_drone.md` (счёт 18.3 — по общим токенам класса, не сущности) —
вскрыто ревизией раздела по дополнению владельца (be7f6f8b2); отдельной карточки
в базе не было — создана заново с веб-верификацией (запись 2 «проблемы/нерешенные
проблемы.md», ревизия зоны моделей).

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | модель_SkyNet | — | canon |
| уровень_номер | 1 | — | canon |
| класс | малый развертываемый дрон HK-Aerial | — | canon |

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
- встроенное_оружие (канон расширяет expected — правило 2026-12-09)

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (масса — null: в каноне не фиксируется, алгоритм 04 этап 3). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Слои условны (конструкционных данных канон не даёт).

1. B₄C керамика (внешний жертвенный) (`b4c`)
2. Ti-6Al-4V (кин. слой) (`ti-6al-4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- 🎮 `work_050` — «T2 3-D: Battle Across Time» (1996) → [work_050.md](../произведения/work_050.md)

## Реализации

Промышленные (`реализация_промышленная`) — партия BL 2026-12-25 (С6, конвейер 4.4 этап 4 «сначала база»: копии изделий базы, ведомость реализаций Трекер 0; набор по прецеденту mhk_drone — малый дрон):
- [`izdelie_brainchip_akida_2`](../../результаты/модели/mini_hunter/реальная реализация/brainchip_akida_2/_index.md) — вычислительная
- [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/mini_hunter/реальная реализация/nasa_asc-e_srsc/_index.md) — энергетическая
- [`izdelie_legkaya_rama_kvadrokoptera_f450`](../../результаты/модели/mini_hunter/реальная реализация/legkaya_rama_kvadrokoptera_f450/_index.md) — каркас
- [`izdelie_ballisticheskaya_panel_uhmwpe`](../../результаты/модели/mini_hunter/реальная реализация/ballisticheskaya_panel_uhmwpe/_index.md) — броня
- [`izdelie_lidar_robosense_ac1`](../../результаты/модели/mini_hunter/реальная реализация/lidar_robosense_ac1/_index.md) — сенсоры
- [`izdelie_fn_m249_para`](../../результаты/модели/mini_hunter/реальная реализация/fn_m249_para/_index.md) — встроенное_оружие
- [`izdelie_bldc`](../../результаты/модели/mini_hunter/реальная реализация/bldc/_index.md) — приводная_система
- [`izdelie_iridium_sbd`](../../результаты/модели/mini_hunter/реальная реализация/iridium_sbd/_index.md) — система_связи
- [`izdelie_ads-b_priemnik`](../../результаты/модели/mini_hunter/реальная реализация/ads-b_priemnik/_index.md) — навигация
- [`izdelie_superkondensatory`](../../результаты/модели/mini_hunter/реальная реализация/superkondensatory/_index.md) — система_питания
- [`izdelie_naklonnyi_elektorrotornyj_dvizhitel_u15ii`](../../результаты/модели/mini_hunter/реальная реализация/naklonnyi_elektorrotornyj_dvizhitel_u15ii/_index.md) — система_передвижения

Реализация ИИ (`реализация_ии`) — пуста; очередь С7 (конвейер 4.4, следующие сессии).

## Уязвимости

Канонные уязвимости в источниках сессии не детализированы — заполнить при
верификации сцены T2 3-D (долг поиска).

## Связи с другими моделями

- Носитель: воздушный HK (карточки зоны `hk_aerial.md` / `aerostat.md`); соседние малые воздушные юниты: `SkyNet-HKDrone` (HK-Drone), `SkyNet-Aerostat`.

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

## Источник канон

- **Произведение:** T2 3-D: Battle Across Time (1996)
- **Тип:** аттракцион Universal (в базе — «игра», прецедент t70)
- **Каноничность:** canon

## Источники

- Terminator Wiki «HK-Aerial» (список вариантов: «Hunter-Killer Aerial Recon Unit - HK-Bomber - Mini Hunter - HK-Recon · Dragon - Scorpion - Manta - HK-Fighter - HK-Scout - HK-Drone - Skimmer») — <https://terminator.fandom.com/wiki/HK-Aerial> (проверено 2026-12-24 по выдаче)
- robots.fandom «HK-Aerial»: «The Mark Eight could also deploy Mini-Hunter drones to track and terminate humans within enclosed areas such as ruined buildings» — <https://robots.fandom.com/wiki/HK-Aerial> (проверено 2026-12-24)
- Разбор кадров T2 3-D (Jarol-Tilap, DeviantArt): «A HK-Aerial is capable of storing several Mini Hunters as seen in T2 3-D: Battle Across Time. Mini Hunters are armed with a single...» — <https://www.deviantart.com/jarol-tilap/art/HK-Aerial-977629701> (проверено 2026-12-24)
- T-проект, реестр моделей (модель «Mini-Hunter (small HK-Воздушный variant)», first_appearance: Various timelines — уточнено веб-поиском: T2 3-D) — перечень данных переноса (тонкий скелет — карточка верифицирована заново)

<!-- AI review: 2026-12-24 — ревизия раздела «Сущность есть» зоны моделей (дополнение владельца be7f6f8b2): скриптовый матч к hk_drone вскрыт (соседние, но разные сущности), карточка создана заново веб-верификацией; структура соответствует шаблону v11.0; физика — null с причиной (алгоритм 04, этап 3) -->
