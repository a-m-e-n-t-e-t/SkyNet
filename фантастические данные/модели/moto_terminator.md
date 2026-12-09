---
id: SkyNet-MotoTerminator
тактико_технические_характеристики:
  мобильность:
    скорость_км_ч: 322
    тип: мотоциклетный
  вооружение: plasma_emitters
тип: модель_SkyNet
категория: наземный_HK
тип_модели: наземный_колёсный
источник_происхождения: фильм
функции:
- преследование
- патруль
- штурм
физика_канон:
  масса_kg: 220.0
  габариты_mm:
    l: 2100
    w: 800
    h: 1100
канон_источник: 'Terminator: Salvation (2009)'
# web_verification: terminator.fandom.com/wiki/Moto-Terminator (2026-11-03)
произведения:
- work_004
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
    материал: ti-6al-4v
    толщина_мм:
      min: 2
      target: 10
  - номер: 3
    материал: uhmwpe_dyneema
    толщина_мм:
      min: 2
      target: 10
  тип_брони: наземный_колёсный
  соответствует_типу_модели: true
expected_subsystems:
- вычислительная
- энергетическая
- каркас
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения
канон_изделия:                # изделия канона — части модели на уровне устройств (запрос 2026-12-07); канон сверен веб-поиском — см. «Источники» тела
  вычислительная:
    - бортовой ИИ (необитаемый аппарат; Джон Коннор захватил патрульную машину и взломал её систему)
  каркас:
    - мотоциклетный корпус низкого профиля без сиденья и руля
  сенсоры:
    - красные оптические сенсоры (red optic sensors)
  система_передвижения:
    - колёсное шасси (самая быстрая наземная машина Скайнета — до ~200 миль/ч / 320 км/ч)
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
    url: https://terminator.fandom.com/wiki/Moto-Terminator
    дата: '2026-11-11'
  обновлено: '2026-12-07'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# SkyNet-MotoTerminator


> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
## Описание

Moto-Terminator — автономный мотоцикл; 2 колеса; высокая скорость; плазменные орудия спереди; используется в погоне за людьми.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| масса | 180.0–250.0 (номинал 220.0) | kg | canon |
| габариты (Д×Ш×В) | 2100×800×1100 | mm | canon |
| тип узла | модель_SkyNet | — | canon |
| уровень_номер | 1 | — | canon |


## Источники

- https://terminator.fandom.com/wiki/Moto-Terminator — изделия канона (устройственный уровень): бортовой ИИ (взломан Джоном Коннором); мотоциклетный корпус низкого профиля без сиденья и руля; красные оптические сенсоры; колёсное шасси (до ~200 миль/ч). Вооружение — сдвоенные плазменные эмиттеры по бортам (в фильме; в арте — GE M134 миниган ×2 и M1919 Browning ×2) — подсистемы «вооружение» в expected_subsystems нет, учтено здесь источником (проверено 2026-12-07)
- Канон: Terminator: Salvation (2009)

## Декомпозиция

```mermaid
graph TD
    SkyNet_MotoTerminator["SkyNet-MotoTerminator"]
    izdelie_tverdooksidnyi_toplivnyi_element["izdelie_tverdooksidnyi_toplivnyi_element"]
    SkyNet_MotoTerminator --> izdelie_tverdooksidnyi_toplivnyi_element
    izdelie_SkyNet_HKAerial["izdelie_SkyNet-HKAerial"]
    SkyNet_MotoTerminator --> izdelie_SkyNet_HKAerial
    izdelie_lidar_robosense_ac1["izdelie_lidar_robosense_ac1"]
    SkyNet_MotoTerminator --> izdelie_lidar_robosense_ac1
    izdelie_radiatsionno_stoikii_neiromorfnyi_tmr["izdelie_radiatsionno-stoikii_neiromorfnyi_tmr"]
    SkyNet_MotoTerminator --> izdelie_radiatsionno_stoikii_neiromorfnyi_tmr
    izdelie_bldc_enkoder["izdelie_bldc_enkoder"]
    SkyNet_MotoTerminator --> izdelie_bldc_enkoder
```


## Источник канон

- **Произведение:** Terminator: Salvation (2009)
- **Тип:** фильм
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| число_осей | 1 |
| масса_кг | 350 |
| производитель | Скайнет |
| класс | наземный_колёсный |
| категория | наземный_HK |
| тип_модели | наземный_колёсный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Макс. доля массы брони: 40%.

1. B₄C (`b4c`)
2. Ti-6Al-4V (`ti-6al-4v`)
3. UHMWPE (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_004` — «Terminator Salvation» (2009) → [`work_004.md`](../../../../фантастические данные/произведения/work_004.md)
- 📚 `work_045` — «Terminator: Salvation (game)» (2009) → [`work_045.md`](../../../../фантастические данные/произведения/work_045.md)

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/moto_terminator/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/moto_terminator/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/moto_terminator/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - `izdelie_SkyNet-Cameron` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/moto_terminator/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/moto_terminator/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/moto_terminator/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/moto_terminator/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/moto_terminator/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/moto_terminator/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/moto_terminator/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/moto_terminator/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/moto_terminator/реальная реализация/flat-face_couplings_iso_16028/_index.md)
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
<!-- AI review: 2026-12-06 — стадия С6 (Трекер 12, алгоритм 14 этап 5): реализация_промышленная дополнена изделиями непокрытых подсистем (копии в реальная реализация/); процент модели пересчитает realizations.py -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
