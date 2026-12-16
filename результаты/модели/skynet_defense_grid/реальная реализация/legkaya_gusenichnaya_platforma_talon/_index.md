---
id: izdelie_legkaya_gusenichnaya_platforma_talon
тип: реализация_модели
базовая_модель: SkyNet-DefenseGrid
реализует_канонное_изделие: "гарнизон машин — T-800, HK-Aerial, HK-Tank, HK-Drone (плюс T-47 и Scout Drones на ядре)"

используемые_изделия:
- izdelie_legkaya_gusenichnaya_platforma_talon
подсистемы_покрыты:
- каркас

покрытие_функций_pct: 12
основные:
  масса_kg: 45
  габариты_mm:
    l: 864
    w: 572
    h: 279
  выработка_энергии_W: 0
  выработка_тепла_W: 0
наследуемые:
  lifetime_years:
    computed_from: SkyNet-DefenseGrid
дополнительные:
  цена_usd: 230000
  время_сборки_ч: 2.0
  уникальные_особенности: 'назначение модели SkyNet-DefenseGrid: копия закрывает подсистему каркас (ведомость реализаций, Трекер 0); состав и параметры — карточка-оригинал'

метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.army-technology.com/projects/talon-tracked-military-robot/; https://en.wikipedia.org/wiki/Foster-Miller_TALON; https://www.qinetiq.com/en/what-we-do/research-and-development/autonomous-systems/robotics/robotic-products/talon-medium-sized-tactical-robot
    дата: '2026-12-13'
  создано: '2026-12-14'
  обновлено: '2026-12-14'
  вариант: промышленный
проверка_на_галлюцинации: 2026-12-14   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# legkaya_gusenichnaya_platforma_talon — копия носителя реализации SkyNet-DefenseGrid

> **Единый источник данных.** Итоговые значения реализации — в YAML front matter (`основные`, `дополнительные`); тело — повествование, ссылки и методика расчёта; повторять итоговые значения запрещено (F26).

## Целевая модель

- **Базовая модель:** `SkyNet-DefenseGrid` → [skynet_defense_grid](../../../../../фантастические данные/модели/skynet_defense_grid.md)

## Соответствие канону

- **Канон:** `SkyNet-DefenseGrid` — The Terminator (1984), Terminator 2: Judgment Day (1991), Terminator 3: Rise of the Machines (2003), Terminator Salvation (2009), Terminator Genisys (2015), Terminator: Dark Fate (2019), Terminator: The Sarah Connor Chronicles (2008), Terminator Zero (2024), The Terminator (novelization) (1984), T2: Judgment Day (novelization) (1991), T2: Infiltrator (2001), T2: Rising Storm (2003), T2: Future War (2004), T2: The New John Connor Chronicles (2002), Terminator 3: Rise of the Machines (novelization) (2003), Terminator Salvation: Cold War (2009), Terminator Salvation: Trial by Fire (2010), Terminator Salvation: From the Ashes (2009), Terminator: Hunt for the Dark Fate (2019), Now Comics Terminator (1988), Dark Horse Comics Terminator (1990), Terminator: Tempest (1990), Terminator: Secondary Objectives (1991), Terminator: The Enemy Within (1992), The Terminator: Endgame (1992), Terminator/Robocop: Kill Your Machine (1992), Robocop vs. Terminator (1992), Superman vs. Terminator: Death to the Future (1999), Alien vs. Predator vs. Terminator (2000), Terminator: Infinity (2007), Terminator: Revolution (2009), The Terminator: 2029 (2010), Terminator: Salvation - The Final Battle (2013), Terminator: Enemy of My Enemy (2014), Terminator: Sector War (2018), Marvel's Terminator (2025), The Terminator (DOS) (1991), Terminator 2029 (1992), RoboCop versus The Terminator (1993), Terminator 2: Judgment Day (arcade) (1991), Terminator 2: Judgment Day - Chess Wars (1993), Terminator: Dawn of Fate (2002), Terminator 3: The Redemption (2004), Terminator: Salvation (game) (2009), Terminator: Resistance (2019), Terminator: Dark Fate — Defiance (2024), Terminator: Survivors (2026), Terminator Genisys: Future War (2017), T2 3D: Battle Across Time (1996), Terminator 2: Judgment Day (SNES) (1993), Legion (2019); канон-изделие подсистемы — «гарнизон машин — T-800, HK-Aerial, HK-Tank, HK-Drone (плюс T-47 и Scout Drones на ядре)».
- **Покрытие этой карточкой:** 1 из 8 — `каркас`.
- **Не покрыто карточкой:** 9 подсистем: `вычислительная`, `энергетическая`, `каркас`, `броня`, `сенсоры`, `приводная_система`, `система_связи`, `навигация`, `система_питания` — закрываются соседними реализациями модели.
- Карточка — копия изделия-оригинала (ведомость реализаций, Трекер 0): обоснование канон-назначения изделия — в оригинале.
- Числовые итоговые значения — в front matter (F26); здесь — свод соответствия.

## Состав реализации

**Изделия:**
- `izdelie_legkaya_gusenichnaya_platforma_talon` → [_index](../../../../../реальные данные/изделия/legkaya_gusenichnaya_platforma_talon.md)

## Расчёт параметров

Значения реализации — в front matter (`основные`, `дополнительные`); карточка — копия изделия-оригинала (штатный механизм ведомости реализаций, Трекер 0), детальный BOM — в оригинале.

| Параметр | Источник значения |
|---|---|
| масса_kg | front matter (скопировано из карточки-оригинала изделия) |
| габариты_mm | front matter (скопировано из карточки-оригинала изделия) |
| выработка_энергии_W | front matter (скопировано из карточки-оригинала изделия) |
| выработка_тепла_W | front matter (скопировано из карточки-оригинала изделия) |
| подсистемы_покрыты | front matter: 1 подсистема(ы) |
| покрытие_функций_pct | оценка ИИ (алгоритм 14, этап 5): 1 подсистем(ы) из 8 expected ≈ 12 % функций модели — пропорция подсистем |

## Ограничения

- Покрытие канона этой карточкой — 1 из 8 подсистем; полная реализация модели — совокупность карточек `результаты/модели/skynet_defense_grid/`.
- Карточка-копия: детальные ограничения (допуски, режимы, среды эксплуатации) — в карточке-оригинале изделия; здесь — только состав реализации.
- Канон «лёгкий гусеничный дрон»: TALON — лёгкая гусеничная тактическая платформа (45 кг, до 8,37 км/ч, нагрузка 45 кг) — носитель по классу лёгкого гусеничного робота.
- Статус реальности `real`: действуют ограничения реальных материалов и технологий — см. карточки используемых изделий/материалов/технологий.

## Пути улучшения

- Кандидат-предок для ии-улучшения по §12.7 (замена материала / параметра / добавление технологии): вариант промышленный, доступность `промышленный`.
- Направления расширения покрытия канона — непокрытые подсистемы базовой модели (см. «Соответствие канону»).
- Улучшения конкретных узлов — от карточки-оригинала изделия (эта карточка — копия состава).

## Источники

- Карточка-оригинал изделия — реальные данные/изделия/legkaya_gusenichnaya_platforma_talon.md (источники канонических параметров).
- Army Technology — TALON — https://www.army-technology.com/projects/talon-tracked-military-robot/
- Wikipedia — Foster-Miller TALON — https://en.wikipedia.org/wiki/Foster-Miller_TALON
- QinetiQ — TALON — https://www.qinetiq.com/en/what-we-do/research-and-development/autonomous-systems/robotics/robotic-products/talon-medium-sized-tactical-robot

## Чек-лист (только неавтоматизируемое; остальное — CI)

- [ ] базовая_модель существует; обратная ссылка проставлена в карточке модели.
- [ ] подсистемы_покрыты ⊆ expected_subsystems базовой модели; покрытие_функций_pct обосновано.
- [ ] используемые_* ссылаются на существующие карточки.
- [ ] Для ии-улучшенного варианта — блок §12.7 (предок, улучшения, real_check).

<!-- AI review: 2026-12-14 — стадия С6 (конвейер 4.9 этапы 4–5, Трекер 10 §11 «канонные устройства без реального покрытия»): копия изделия-оригинала назначена модели SkyNet-DefenseGrid для канонного устройства «гарнизон машин — T-800, HK-Aerial, HK-Tank, HK-Drone (плюс T-47 и Scout Drones на ядре)» (подсистема каркас); реализует_канонное_изделие — точная строка из канон_изделия; подсистемы_покрыты ⊆ expected_subsystems; цена/время сборки переиспользованы из установленных копий изделия; обратная ссылка — реализация_промышленная карточки модели SkyNet-DefenseGrid (Т12, тем же коммитом) -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (полный подбор — директива 2026-12-16, issue №3375): свежесть против шаблона зоны после правки алгоритма (§3.1 этап 4 / §4.8 этап 2 — конвенция заполнения поля «альтернативы» и отбора кандидатов С7; структура и поля шаблонов не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (равные даты после fix CI алгоритма, issue №3375): свежесть против шаблона зоны (правка алгоритма — конвенция ссылок «§»→«раздел N.N», содержание и конвейеры не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
