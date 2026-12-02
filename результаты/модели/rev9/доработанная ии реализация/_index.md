---
id: izdelie_SkyNet-Rev9
тип: реализация_модели
базовая_модель: SkyNet-Rev9
используемые_технологии: [autoclave_composite_curing, parylene_c]
используемые_материалы: [carbon_fiber_composite, liquid_metal_polyalloy]
основные:
  масса_kg: 175.0
  рост_m: 1.88
наследуемые: {}
дополнительные:
  соответствующая_модель: SkyNet-Rev9
  канон_источник: фантастические данные/модели/rev9.md
предок: material_carbon_fiber_composite
улучшения:
- тип: замена_материала
  что: 'серийный Toray T700S-12K (4900 МПа, эпоксид LY 5052) → гуманоидный эндоскелет
    SkyNet-Rev9 (Rev-9, рост 1.88 m, масса 175 kg): 2 сегмента — эндоскелет (carbon_fiber_composite)
    + полисплавная оболочка (liquid_metal_polyalloy)'
  причина: 'canon: Rev-9 — AI-улучшенная версия Terminator (Terminator: Dark Fate,
    2019); реальный прототип Boston Dynamics Atlas (1.9 m, 90 kg) — Rev-9 вдвое тяжелее,
    требует CFRP (ρ=1.55 g/cm³, удельная прочность 2.5x > Ti-6Al-4V) для массы 87.5
    kg эндоскелета; liquid_metal_polyalloy (Galinstan 6.44 g/cm³, IEEE Sensors 2023)
    имитирует canon mimetic polyalloy'
  источник: web_search
- тип: добавление_технологии
  что: 'полисплавная оболочка (часть_rev9_полисплав_оболочка, liquid_metal_polyalloy,
    доля 0.5) — эластичная conductive кожа с эффектом шейпшифтинга; реальный аналог:
    stretchable liquid metal electronics (IEEE Sensors 2023)'
  причина: 'canon: Rev-9 имеет полисплавную оболочку над эндоскелетом для шейпшифтинга
    (terminator.fandom.com/wiki/Rev-9); в реальности — Galinstan+silicone composite
    (IEEE 2023) для soft robotics'
  источник: web_search
real_check:
  статус: требует_проверки
  метод: 'canon-спецификации Rev-9 (Terminator: Dark Fate, 2019, фантастические данные/модели/rev9.md,
    terminator.fandom.com/wiki/Rev-9): гуманоидный ассасин-инфильтратор, рост 1.88
    m, масса 175 kg, эндоскелет carbon_fiber_composite (CFRP T700S), полисплавная
    оболочка (mimetic polyalloy canon → liquid_metal_polyalloy real Galinstan+silicone);
    real-верификация: Toray T700S (ASTM D4018, 4900 МПа), Huntsman Araldite LY 5052
    (Tg 130 °C, TDS-118), Galinstan 68.5% Ga (IEEE Sensors 2023, ρ=6.44 g/cm³); реальный
    прототип Boston Dynamics Atlas (1.9 m, 90 kg, 28 DoF); mimetic polyalloy full
    shapeshifting — canon-декларация, real_check требует_проверки'
  физические_пределы_соблюдены:
  - 'Масса Rev-9 175 kg реалистична для антропометрии 1.88 m: эндоскелет CFRP 87.5
    kg (50.0%) + полисплавная оболочка 87.5 kg (50.0%) — оболочка тяжелая из-за плотности
    Galinstan 6.44 g/cm³'
  - 'Удельная прочность CFRP (3160 кН·м/кг для T700S, ρ=1.55) > Ti-6Al-4V (214 кН·м/кг):
    эндоскелет Rev-9 в 14.7x эффективнее Ti по удельной прочности'
  - Galinstan (T_плав -19 °C, T_кип 1300 °C, IEEE 2023) — реальная жидкометаллическая
    основа для mimetic polyalloy; Galinstan+silicone composite деформируется до 200%
    без потери проводимости
  - 'Полный shapeshifting (canon T-1000/Rev-9) — real_check требует_проверки: текущий
    state-of-art ограничен эластомерными композитами с проводящими жидкометаллическими
    каналами'
  - Mass distribution 50/50 между эндоскелетом и оболочкой — canon Rev-9 dual-layer
    design (carbon endoskeleton + polyalloy sheath); Galinstan 87.5 kg = ~13.6 L объёма
    при ρ=6.44 g/cm³ — физически реализуемо как тонкое покрытие 100-200 мкм + microchannel
    structure
метаданные:
  версия_схемы: 11.0
  версия: ии-улучшенная
  статус_реальности: real
  доступность: ии_проект
  статус: извлечено
  ии_перепроектирован: да
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Rev-9
    дата: '2026-11-07'
  создано: '2026-11-03'
  обновлено: '2026-11-11'
---
## Целевая модель

- **Базовая модель:** `SkyNet-Rev9` → [rev9](../../../../фантастические данные/модели/rev9.md)

## Состав реализации

**Изделия:**
- (не указаны)

**Технологии:**
- `autoclave_composite_curing` → [autoclave_composite_curing](../../../../реальные данные/технологии/autoclave_composite_curing.md)
- `parylene_c` → [parylene_c](../../../../реальные данные/технологии/parylene_c.md)

**Материалы:**
- `carbon_fiber_composite` → [carbon_fiber_composite](../../../../реальные данные/материалы/carbon_fiber_composite.md)
- `liquid_metal_polyalloy` → [liquid_metal_polyalloy](../../../../реальные данные/материалы/liquid_metal_polyalloy.md)

## Расчёт параметров

Значения реализации — в front matter (`основные`, `дополнительные`); карточка — копия изделия-оригинала (штатный механизм ведомости реализаций, Трекер 0), детальный BOM — в оригинале.

| Параметр | Источник значения |
|---|---|
| масса_kg | front matter (скопировано из карточки-оригинала изделия) |
| рост_m | front matter (скопировано из карточки-оригинала изделия) |
| подсистемы_покрыты | front matter: 0 подсистем(ы) |

## Описание

Wrapper-изделие для модели `SkyNet-Rev9` (тип: гуманоидный, подсистема: каркас).

Создано для поддержки декомпозиции: дочерние части (часть_*) ссылаются на
этот id как на родителя. Сама модель остаётся в фантастические данные/модели/.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | каркас | — | canon |
| подтип | прочее | — | canon |
| масса | 175.0 | kg | canon |
| тип узла | изделие | — | canon |
| уровень_номер | 1 | — | canon |


## Состав

Дочерние части:
- `часть_rev9_endoskeleton`
- `часть_rev9_полисплав_оболочка`

## Используемые технологии

- `autoclave_composite_curing` (доля: 1.0)
- `parylene_c` (доля: 1.0)


## Используемые материалы

- `carbon_fiber_composite` (форма: силовые_элементы_эндоскелета) → [`carbon_fiber_composite`](../../../../реальные данные/материалы/carbon_fiber_composite.md)
- `liquid_metal_polyalloy` (форма: эластомерная_оболочка_для_инфильтрации) → [`liquid_metal_polyalloy`](../../../../реальные данные/материалы/liquid_metal_polyalloy.md)


## Источники

- Wrapper-изделие создано автоматически (2026-11-03) для поддержки декомпозиции

## Декомпозиция

```mermaid
graph TD
    izdelie_SkyNet_Rev9["izdelie_SkyNet-Rev9"]
    ______rev9_endoskeleton["часть_rev9_endoskeleton"]
    izdelie_SkyNet_Rev9 --> ______rev9_endoskeleton
    ______rev9___________________["часть_rev9_полисплав_оболочка"]
    izdelie_SkyNet_Rev9 --> ______rev9___________________
```


## Связанная модель

- [`SkyNet-Rev9`](../../../../фантастические данные/модели/rev9.md) — модель SkyNet
