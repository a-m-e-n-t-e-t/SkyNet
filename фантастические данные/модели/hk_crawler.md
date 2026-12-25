---
id: SkyNet-HKCrawler
тип: модель_SkyNet
категория: наземный_HK
тип_модели: наземный_шагающий   # жукоподобное лапное шасси («bug-like HK-Crawler» — рецензия Terminator Terror II); прецедент LAV (локустоподобное шасси → наземный_шагающий)
источник_происхождения: настольная_ролевая_игра
функции: ["разведка", "штурм"]   # Series C Autonomous Scout — разведчик; Silverfish: Scout Assault Drone — скрытное нападение с тараном и подрывом
опорные_прототипы: [izdelie_chetyrehnogaya_roboplatforma_vision60]   # лапная робоплатформа — ближайший аналог жукоподобного шасси
физика_канон:
  масса_kg: null
  габариты_mm: {l: 6000, w: null, h: 1000}   # Silverfish: «a meter tall, six-meter-long segmented attack-drone» (Terminator Wiki); ширина не фиксируется — не заполняется по причине: ширины в источниках сессии нет — долг поиска
  примечание: 'масса не фиксируется — null по алгоритму 04, этап 3 (долг поиска); габариты — описание Silverfish (вырезанный контент T2)'
канон_источник: 'Terminator RPG (2021, Nightfall Games)'
# web_verification: terminator.fandom.com (страницы/реестры RPG, 2026-12-24): (Terminator Wiki, The Terminator RPG stat blocks; «bug-like HK-Crawler» — рецензия «Terminator Terror II» на книги RPG); партия AK 2026-12-24: псевдоним Silverfish (Terminator Wiki «Silverfish»: Cyberdyne Systems Series C Segmented Autonomous Scout Assault Drone, also known as HK-Crawler or Silverfish)
произведения: ["work_055", "work_010", "work_040", "work_046", "work_056"]   # RPG (стат-блоки) + Silverfish: новеллизация T2 (Frakes), аркада T2, Terminator: Resistance, CCG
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
  тип_брони: наземный_шагающий
  соответствует_типу_модели: true  # F74, min_layers: 3; слои условны — конструкционных данных источник не даёт, долг поиска
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems: ["вычислительная", "энергетическая", "каркас", "броня", "сенсоры", "встроенное_оружие", "приводная_система", "система_связи", "навигация", "система_питания", "система_передвижения"]
канон_изделия:                # изделия канона — части модели на уровне устройств; канон сверен веб-поиском — см. «Источники» тела
  броня:
    - 'тип брони по F74 (тип_модели наземный_шагающий) — названного устройства брони в верифицированных сниппетах нет — долг поиска; Silverfish: малая высота корпуса (низкий профиль) — скрытность и частичная защита от огня'
  сенсоры:
    - 'сенсорный состав юнита не детализирован в верифицированных сниппетах (канон сверен веб-поиском при создании карточки, 2026-12-24) — долг поиска; Silverfish: поиск командных постов человека (seeking human command posts)'
  встроенное_оружие:
    - 'Silverfish: таран с подрывом (plow headlong into the target and explode); вооружение стат-блоков RPG не детализировано в верифицированных сниппетах — долг поиска'
  каркас:
    - 'жукоподобное сегментированное лапное шасси HK-Crawler (Series C Autonomous Scout; Silverfish: сегментированный атакующий дрон ~1 м высотой и ~6 м длиной)'
  вычислительная:
    - 'автономный скаут-вычислитель; отдельное устройство не названо'
  энергетическая:
    - 'бортовое энергообеспечение; отдельный энергоузел не назван (долг поиска)'
  приводная_система:
    - 'приводы; детали не детализированы (долг поиска)'
  навигация:
    - 'наведение юнита; отдельное устройство не названо'
  система_связи:
    - 'приём команд сети Скайнет; отдельное устройство не названо'
  система_питания:
    - 'см. энергетическая; отдельная ячейка не названа'
  система_передвижения:
    - 'лапное передвижение (bug-like); Silverfish: ползание по земле (slither along the ground)'
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:   # партия AV 2026-12-25 (С6, issue №3375): копии изделий базы — ведомость реализаций Трекера 0; 11 из 11 — догрузка партией CC 2026-12-25 (встроенное_оружие) подсистем
  - izdelie_brainchip_akida_2
  - izdelie_tverdooksidnyi_toplivnyi_element
  - izdelie_reshetchatyi_karkas
  - izdelie_lidar_robosense_ac1
  - izdelie_tverdotelnyi_mmwave_radar
  - izdelie_hasel
  - izdelie_xbee_s2c
  - izdelie_ublox_neo-m9n
  - izdelie_superkondensatory
  - izdelie_chetyrehnogaya_roboplatforma_vision60
  - izdelie_m112_podryvnoi_zaryad   # встроенное_оружие — партия CC 2026-12-25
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
    url: https://terminator.fandom.com/wiki/The_Terminator_RPG_NPC_stat_blocks
    дата: '2026-12-24'
  обновлено: '2026-12-25'
---

# SkyNet-HKCrawler

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder
требования_выживаемости:
  эми_защита: мобильный HK-разведчик
  термобарьер: усиленная обшивка

## Описание

HK-Crawler (ФК-ползун; она же Silverfish — «Cyberdyne Systems Series C Segmented Autonomous Scout Assault Drone»)
— разведывательно-штурмовая машина Скайнет серии HK из настольной ролевой игры
Terminator RPG (2021, Nightfall Games; Kickstarter 2021, Core Rulebook — 2022): «HK-Crawler, Series C Autonomous Scout»
(Terminator Wiki, The Terminator RPG stat blocks; «bug-like HK-Crawler» — рецензия «Terminator Terror II» на книги RPG).
Разведчик (Autonomous Scout) серии C; в рецензии на книги RPG отнесён к «bug-like» машинам вместе с MHK-Drone.

Псевдоним Silverfish (партия AK, 2026-12-24): страница вики «Silverfish» идентифицирует ту же сущность —
«Cyberdyne Systems Series C Segmented Autonomous Scout Assault Drone, also known as HK-Crawler or Silverfish»:
сегментированный атакующий дрон (~1 м высотой, ~6 м длиной), похожий на insect-серебрянку, ползёт по земле в поисках
командных постов человека (низкий профиль — скрытность и частичная защита от огня), встретив цель — таранит её с подрывом.
Генезис сущности — вырезанный контент вступительного боя фильма T2 (в финальный монтаж не вошёл); далее — новеллизация
T2 (Frakes), комикс Nuclear Twilight (упоминания Suicide Mission/Dead Men Walking — не переносятся в произведения без
разбора текста), CCG, аркада T2, Terminator: Resistance, T2 RPG Sourcebook (вне базы), Terminator 2D: No Fate (вне базы).

Перенос из ранних репозиториев: сущность была в аудите дельт (строка-кандидат без диспозиции); карточки в базе не было
(партия O переноса; запись 3 «проблемы/нерешенные проблемы.md»). Прямой доступ к Fandom-страницам из
сандбокса заблокирован (HTTP 403) — верификация выполнена сниппетами web_search по страницам/реестрам Terminator Wiki;
полный текст страниц — долг поиска.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | модель_SkyNet | — | canon |
| уровень_номер | 1 | — | canon |
| класс | разведывательная машина серии HK (Series C) | — | canon |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- встроенное_оружие
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (масса — null: в источниках не фиксируется, алгоритм 04 этап 3). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Слои условны (конструкционных данных источник не даёт).

1. B₄C керамика (внешний жертвенный) (`b4c`)
2. Ti-6Al-4V (кин. слой) (`ti-6al-4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- 🎲 `work_055` — «Terminator RPG» (2021) → [work_055.md](../произведения/work_055.md)
- 📖 `work_010` — «T2: Judgment Day (novelization)» (1991) → [work_010.md](../произведения/work_010.md) — Silverfish
- 🕹 `work_040` — «Terminator 2: Judgment Day (arcade)» (1991) → [work_040.md](../произведения/work_040.md) — Silverfish
- 🎮 `work_046` — «Terminator: Resistance» (2019) → [work_046.md](../произведения/work_046.md) — Silverfish
- 🃏 `work_056` — «The Terminator Collectible Card Game» (2000) → [work_056.md](../произведения/work_056.md) — Silverfish

## Реализации

Промышленные (`реализация_промышленная`) — партия AV 2026-12-25 (С6, конвейер 4.4 этап 4 «сначала база»: копии изделий базы, ведомость реализаций Трекера 0):

- [`izdelie_brainchip_akida_2`](../../результаты/модели/hk_crawler/реальная реализация/brainchip_akida_2/_index.md) — вычислительная
- [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/hk_crawler/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md) — энергетическая
- [`izdelie_reshetchatyi_karkas`](../../результаты/модели/hk_crawler/реальная реализация/reshetchatyi_karkas/_index.md) — каркас, броня
- [`izdelie_lidar_robosense_ac1`](../../результаты/модели/hk_crawler/реальная реализация/lidar_robosense_ac1/_index.md) — сенсоры
- [`izdelie_tverdotelnyi_mmwave_radar`](../../результаты/модели/hk_crawler/реальная реализация/tverdotelnyi_mmwave_radar/_index.md) — сенсоры
- [`izdelie_hasel`](../../результаты/модели/hk_crawler/реальная реализация/hasel/_index.md) — приводная_система
- [`izdelie_xbee_s2c`](../../результаты/модели/hk_crawler/реальная реализация/xbee_s2c/_index.md) — система_связи
- [`izdelie_ublox_neo-m9n`](../../результаты/модели/hk_crawler/реальная реализация/ublox_neo-m9n/_index.md) — навигация
- [`izdelie_superkondensatory`](../../результаты/модели/hk_crawler/реальная реализация/superkondensatory/_index.md) — система_питания
- [`izdelie_chetyrehnogaya_roboplatforma_vision60`](../../результаты/модели/hk_crawler/реальная реализация/chetyrehnogaya_roboplatforma_vision60/_index.md) — система_передвижения
- [`izdelie_m112_podryvnoi_zaryad`](../../результаты/модели/hk_crawler/реальная реализация/m112_podryvnoi_zaryad/_index.md) — встроенное_оружие

Покрытие: 11 из 11 подсистем (100 %) — партия CC 2026-12-25: `встроенное_оружие` закрыто подрывным зарядом M112 (брикет C-4; материал c_4 и технология прессования созданы карточками партии по Wikipedia) — подрывная часть тарана Silverfish (таран — кинетика корпуса); вооружение стат-блоков RPG не детализировано — долг поиска. ИИ-улучшенных реализаций нет (`реализация_ии` пуста) — очередь С7.

## Уязвимости

Канонные уязвимости в источниках сессии не детализированы — заполнить при
верификации описаний стат-блоков (долг поиска). Silverfish: малая высота —
сложность обнаружения, но частичная защита от огня (низкий профиль).

## Связи с другими моделями

- Серия HK линии RPG: hk_ball, hk_hovercraft, hk_jet, hk_walker (партия O); «bug-like» группа: mhk_drone.
- Соседний тип: hk_ball (сфера) — тот же реестр стат-блоков.
- Соседние мины вики-реестра (каждая — своё произведение): Spider Mine (spider_mine.md, аркада Salvation), Seeker (seeker.md, The Terminator: 2029), Spider Bomb (spider_bomb.md, Genisys: Revolution), Orb (не верифицируется — долг поиска).

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

## Источник канон

- **Произведение:** Terminator RPG (2021)
- **Тип:** настольная ролевая игра
- **Каноничность:** canon

## Источники

- Terminator Wiki «The Terminator RPG stat blocks» — <https://terminator.fandom.com/wiki/The_Terminator_RPG_NPC_stat_blocks>
- Рецензия «Terminator Terror II» (Reviews from R'lyeh) — новые машины книг RPG: «from the bug-like HK-Crawler, MHK-Drone, and HK-Jet to HK-Tank MK 2, HK-Walker...»
- skynet_old, карточка hk-crawler.md (источник «Terminator RPG (2021, Nightfall Games)»; тонкий скелет — карточка верифицирована заново)
- Terminator Wiki «Silverfish» (партия AK, 2026-12-24) — «Cyberdyne Systems Series C Segmented Autonomous Scout Assault Drone, also known as HK-Crawler or Silverfish»: сегментированный дрон ~1 м высотой/6 м длиной, ползает в поисках командных постов, таранит цель с подрывом; генезис — вырезанный контент T2; появления: новеллизация T2 (Frakes), CCG, аркада T2, Terminator: Resistance — <https://terminator.fandom.com/wiki/Silverfish> (проверено 2026-12-24)

<!-- AI review: 2026-12-24 — партия O переноса серии RPG: карточка создана веб-верификацией (сниппеты web_search; Fandom-страницы из сандбокса недоступны — 403, полные тексты — долг); произведение work_055 создано этой же партией; структура — шаблон v11.0; физика — null с причиной -->
