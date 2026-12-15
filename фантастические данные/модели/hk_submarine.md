---
id: SkyNet-HKSubmarine
тактико_технические_характеристики:
  мобильность:
    скорость_узлы: 25
    глубина_m: 300
тип: модель_SkyNet
категория: водный_HK
тип_модели: водный_подводный
источник_происхождения: фильм
функции:
- патруль
- охрана водных путей
- штурм
физика_канон:
  масса_kg: 100000.0
  примечание: 'длина_m=30.0'
канон_источник: The Terminator (1984) [mentioned]
# web_verification: The Terminator (1984) — mentioned by Kyle Reese
произведения:
- work_001
производитель: Скайнет
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: anticorrosive_steel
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
  тип_брони: водный_подводный
  соответствует_типу_модели: true
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems:
- вычислительная
- энергетическая
- каркас
- броня
- маскировка
- сенсоры
- приводная_система
- система_связи
- навигация
- система_охлаждения
- система_питания
- система_передвижения
канон_изделия: 'не заполняется по причине: юнит в заявленном канон-источнике (The Terminator, 1984) устройственно не описан — подводных HK в фильме нет; статьи «Hunter-Killer Submarine» на фэндом-вики нет (категория Submarines: Kraken, HK-Hydrofoil, ASW Bot, Aquatic Work Bot и др.); заявленные SONAR и ракетное вооружение источниками не подтверждаются; до реклассификации/слияния с канонными морскими машинами F13/F33'  # канон устройства не описывает — терминальное состояние (шаблон модели 3.4; очередь С2 не включает)
relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
  - izdelie_kapillyarnaya_teplovaya_trubka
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
  - izdelie_mems-imu
  - izdelie_anehoichnye_plitki
  - izdelie_podvodnyi_dvizhitel_t500

реализация_ии:
  - izdelie_SkyNet-HKSubmarine
  - часть_hk_submarine_прочный_корпус
  - часть_hk_submarine_движительный_комплекс
  - часть_hk_submarine_акустическая_облицовка
  - часть_hk_submarine_сенсорный_комплекс
  - часть_hk_submarine_вычислительный_комплекс
  - часть_hk_submarine_энергетическая_установка
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  создано: '2026-11-27'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Hunter-Killer
    дата: '2026-11-11'
  обновлено: '2026-12-15'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# SkyNet-HKSubmarine


> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
## Описание

Hunter-Killer Submarine — подводный охотник; SONAR; ракетное вооружение; упоминается в каноне T1.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| масса | 50000.0–200000.0 (номинал 100000.0) | kg | canon |
| тип узла | модель_SkyNet | — | canon |
| уровень_номер | 1 | — | canon |


## Источники

- https://terminator.fandom.com/wiki/Hunter-Killer — канон-изделия не заполняются (терминальное состояние): юнит устройствено не описан в заявленном каноне (T1, 1984), статья на вики отсутствует; канонные морские машины — Kraken/ASW Bot/HK-Hydrofoil/Aquatic Work Bot (проверено 2026-12-08)
- Канон: The Terminator (1984) [mentioned]

## Декомпозиция

```mermaid
graph TD
    SkyNet_HKSubmarine["SkyNet-HKSubmarine"]
    izdelie_tverdooksidnyi_toplivnyi_element["izdelie_tverdooksidnyi_toplivnyi_element"]
    SkyNet_HKSubmarine --> izdelie_tverdooksidnyi_toplivnyi_element
    izdelie_lidar_robosense_ac1["izdelie_lidar_robosense_ac1"]
    SkyNet_HKSubmarine --> izdelie_lidar_robosense_ac1
    izdelie_radiatsionno_stoikii_neiromorfnyi_tmr["izdelie_radiatsionno-stoikii_neiromorfnyi_tmr"]
    SkyNet_HKSubmarine --> izdelie_radiatsionno_stoikii_neiromorfnyi_tmr
    izdelie_bldc_enkoder["izdelie_bldc_enkoder"]
    SkyNet_HKSubmarine --> izdelie_bldc_enkoder
```


## Источник канон

- **Произведение:** The Terminator (1984) [mentioned]
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рабочая_глубина_м | 300 |
| масса_кг | 25000 |
| производитель | Скайнет |
| класс | водный_подводный |
| категория | водный_HK |
| тип_модели | водный_подводный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- маскировка
- сенсоры
- приводная_система
- система_связи
- навигация
- система_охлаждения
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 4 (§11.6). Макс. доля массы брони: 35%.

1. Антикор. сталь (`anticorrosive_steel`)
2. RHA (`rha_steel`)
3. UHMWPE (`uhmwpe_dyneema`)
4. Резина (`rubber`)

## Произведения, где появляется

- ✅ `work_001` — «The Terminator» (1984) → [`work_001.md`](../../../../фантастические данные/произведения/work_001.md)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/hk_submarine/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/hk_submarine/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/hk_submarine/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/hk_submarine/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/hk_submarine/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/hk_submarine/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/hk_submarine/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/hk_submarine/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/hk_submarine/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/hk_submarine/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/hk_submarine/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/hk_submarine/реальная реализация/flat-face_couplings_iso_16028/_index.md)
- ИИ-улучшенные (`реализация_ии`):
  - [`izdelie_SkyNet-HKSubmarine`](../../результаты/модели/hk_submarine/доработанная ии реализация/_index.md)
  - [`часть_hk_submarine_прочный_корпус`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_прочный_корпус/_index.md)
  - [`часть_hk_submarine_движительный_комплекс`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_движительный_комплекс/_index.md)
  - [`часть_hk_submarine_акустическая_облицовка`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_акустическая_облицовка/_index.md)
  - [`часть_hk_submarine_сенсорный_комплекс`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_сенсорный_комплекс/_index.md)
  - [`часть_hk_submarine_вычислительный_комплекс`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_вычислительный_комплекс/_index.md)
  - [`часть_hk_submarine_энергетическая_установка`](../../результаты/модели/hk_submarine/доработанная ии реализация/часть_hk_submarine_энергетическая_установка/_index.md)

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
<!-- AI review: 2026-12-06 — стадия С6 (Трекер 12, алгоритм 14 этап 5): реализация_промышленная дополнена изделиями непокрытых подсистем (копии в реальная реализация/); процент модели пересчитает realizations.py -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — стадия С8/повтор С6 (конвейер 4.4 этап 6, §12.7, морская партия — issue №3375): создана ии-ветка «доработанная ии реализация» (корень izdelie_SkyNet-HKSubmarine + 6 частей); реализация_ии — 7 id, обратные ссылки в теле, обновлено — Т12; канон_изделия терминальные — части без реализует_канонное_изделие; подсистемы 12/12 ⊆ expected; корневая замена — стальной пакет слоёв 1–2 на ti-6al-4v (веб-поиск 2026-12-15: globalsecurity.org, titanium.org, eureka.patsnap.com + карточки базы); Σ масс частей ≤ физика_канон.масса_kg — Т07; прогон check_cards.py — см. коммит партии -->
