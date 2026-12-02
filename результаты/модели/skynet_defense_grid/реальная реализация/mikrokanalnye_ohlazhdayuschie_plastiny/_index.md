---
id: izdelie_mikrokanalnye_ohlazhdayuschie_plastiny
тип: реализация_модели
базовая_модель: SkyNet-DefenseGrid
используемые_изделия: [izdelie_mikrokanalnye_ohlazhdayuschie_plastiny]
используемые_технологии: [frezervanie_chpu]
используемые_материалы: [copper, al_6061-t6]
подсистемы_покрыты: [система_охлаждения]
основные:
  масса_kg: 0.5
  габариты_mm:
          l: 200
          w: 100
          h: 24
  выработка_энергии_W: 0
  выработка_тепла_W: 0.1
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.5 — номинал; диапазон 0.05–5 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '0.1 — номинал; диапазон 0–0.15 (v6: одно значение — одно свойство)'
  цена_usd: null
  габариты_метод: 'конверт сборки 200×100×24 мм: пластина 200×100×5 мм (ThermAvant micromachined cold plate) + разъём Anderson SB50 47.5×27.7×19 мм (datasheet APP) на верхней поверхности + крепёжные скобы 95×55×12 мм в пределах высоты разъёма; корпус-рамка 115×69×8 мм охватывает тепловую зону; V=480000 мм³ ≥ ΣV(детей) 181179×1.15=208356 (запас ×2.3), оси 200≥115 / 100≥69 / 24≥19'
  толщина_пластины_mm: 5
метаданные:
  версия_схемы: 11.0
  вариант: промышленный
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'web_search'
    url: 'https://www.thermavant.com/thermavant-products/cold-plates'
    дата: '2026-11-07'
  создано: '2026-11-03'
  обновлено: '2026-11-08'
---
# mikrokanalnye_ohlazhdayuschie_plastiny

> **Единый источник данных.** Итоговые значения реализации — в YAML front matter (`основные`, `дополнительные`); тело — повествование, ссылки и методика расчёта; повторять итоговые значения запрещено (F26).

## Целевая модель

- **Базовая модель:** `SkyNet-DefenseGrid` → [skynet_defense_grid](../../../../../фантастические данные/модели/skynet_defense_grid.md)

## Состав реализации

**Изделия:**
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` → [_index](../../../../../реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md)

**Технологии:**
- `frezervanie_chpu` → [frezervanie_chpu](../../../../../реальные данные/технологии/frezervanie_chpu.md)

**Материалы:**
- `copper` → [copper](../../../../../реальные данные/материалы/copper.md)
- `al_6061-t6` → [al_6061-t6](../../../../../реальные данные/материалы/al_6061-t6.md)

## Расчёт параметров

Значения реализации — в front matter (`основные`, `дополнительные`); карточка — копия изделия-оригинала (штатный механизм ведомости реализаций, Трекер 0), детальный BOM — в оригинале.

| Параметр | Источник значения |
|---|---|
| масса_kg | front matter (скопировано из карточки-оригинала изделия) |
| габариты_mm | front matter (скопировано из карточки-оригинала изделия) |
| выработка_энергии_W | front matter (скопировано из карточки-оригинала изделия) |
| выработка_тепла_W | front matter (скопировано из карточки-оригинала изделия) |
| подсистемы_покрыты | front matter: 1 подсистем(ы) |


## Описание

Микроканальная охлаждающая пластина (liquid cold plate) — пассивный теплообменник для отвода высоких тепловых потоков от силовой электроники/батарей: пластина 200×100×5 мм с внутренними микроканалами (0.3–0.5 мм), по которым прокачивается теплоноситель (деионизированная вода, EGW, PAO). Съём теплового потока до 50 Вт/см² (ThermAvant, micromachined/brazed cold plates). Корпус-рамка — алюминий al_6061-T6 — CNC-фрезерование (6061-T6 — базовый материал ~80 % cold plates: лёгкий, коррозионно-стойкий, анодируемый, k ≈ 167 Вт/(м·К), rivcut.com); тепловая зона (core) выполнена из меди Cu-ETP с микроканалами (ThermAvant micromachined). Масса пластины ~0.5 кг (оценка по плотности меди/алюминия и толщине стенок каналов).

Габарит изделия — конверт сборки **200×100×24 мм**: сама пластина 5 мм толщиной; разъём питания насоса Anderson SB50 (47.5×27.7×19 мм по datasheet Anderson Power Products) установлен на верхней поверхности; крепёжные скобы (95×55×12 мм) размещаются на верхней же поверхности в пределах высоты разъёма; корпус-рамка (115×69×8 мм) охватывает тепловую зону в основании. Объём конверта 480000 мм³ ≥ ΣV(детей)×1.15 = 208356 мм³ (запас ×2.3) — все 4 части физически помещаются в изделие (оси: 200≥115 / 100≥69 / 24≥19).

Родитель — верхний уровень подсистемы система_охлаждения. Состав: core (медная пластина с каналами), housing (фрезерованный корпус-рамка al_6061-T6), connectors (разъём Anderson SB50 50 А для насоса), mounting (крепёж 8×M4).

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | система_охлаждения | — | canon |
| подтип | прочее | — | canon |
| масса | 0.05–5 (номинал 0.5) | kg | canon |
| габариты (Д×Ш×В) | 200×100×24 | mm | canon |
| выработка энергии | 0 | W | canon |
| выработка тепла | 0–0.15 | W | canon |
| тип узла | изделие | — | canon |
| уровень_номер | 1 | — | canon |


## Принцип работы

Чип/источник тепла передаёт тепловой поток через контактную поверхность к медному core, где микроканалы заполняются теплоносителем. Прокачка теплоносителя насосом переносит тепло к радиатору/чиллеру за пределами пластины. Пластина пассивна: собственное тепловыделение определяется только джоулевыми потерями в разъёме питания насоса (Anderson SB50, 50 А, ~0.1 Вт) — именно это значение фигурирует в балансе F15b (parent 0.1 Вт ≥ Σ детей 0.1 Вт).

## Используемые технологии

- `frezervanie_chpu` (доля: 1.0)
- `frezervanie_chpu` (доля: 1.0)


## Используемые материалы

- `copper` (форма: теплосъём_и_экранирование) → [`copper`](../../../../../реальные данные/материалы/copper.md)
- `al_6061-t6` (форма: корпуса_электроники) → [`al_6061-t6`](../../../../../реальные данные/материалы/al_6061-t6.md)


## Источники

- ThermAvant Technologies — Cold Plates, High Heat Flux Thermal Management (heat flux до 50 W/cm², материалы Al/Cu/Cu-Mo/stainless, рабочие жидкости DI water/EGW/PAO): https://www.thermavant.com/thermavant-products/cold-plates (обращение 2026-11-07)
- Power-E — Жидкостная система охлаждения в современных корпусах (микроканальные охладители: тонкие медные листы, химическое травление каналов): https://power-e.ru/cooling/zhidkostnaya-sistema-ohlazhdeniya (обращение 2026-11-07)
- RivCut — Cold Plate Machining (Aluminum 6061-T6 — базовый материал ~80 % cold plates, CNC-фрезерование пластин и корпусов): https://www.rivcut.com/blog/cold-plate-machining (обращение 2026-11-10)
- PTSMAKE — CNC Machining for Liquid Cooling Components (CNC-обработка — доминирующий процесс изготовления cold plates, коллекторов и коннекторов): https://www.ptsmake.com/cnc-machining-for-liquid-cooling-components (обращение 2026-11-10)
- ToneCooling — Liquid Cold Plate Design Process (процессы: CNC machining, vacuum brazing, diffusion bonding, FSW): https://tonecooling.com/about-us/liquid-cold-plate-design-process (обращение 2026-11-10)
- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny["izdelie_mikrokanalnye_ohlazhdayuschie_plastiny"]
    ______mikrokanalnye_ohlazhdayuschie_plastiny_core["часть_mikrokanalnye_ohlazhdayuschie_plastiny_core"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> ______mikrokanalnye_ohlazhdayuschie_plastiny_core
    ______mikrokanalnye_ohlazhdayuschie_plastiny_housing["часть_mikrokanalnye_ohlazhdayuschie_plastiny_housing"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> ______mikrokanalnye_ohlazhdayuschie_plastiny_housing
    ______mikrokanalnye_ohlazhdayuschie_plastiny_connectors["часть_mikrokanalnye_ohlazhdayuschie_plastiny_connectors"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> ______mikrokanalnye_ohlazhdayuschie_plastiny_connectors
    ______mikrokanalnye_ohlazhdayuschie_plastiny_mounting["часть_mikrokanalnye_ohlazhdayuschie_plastiny_mounting"]
    izdelie_mikrokanalnye_ohlazhdayuschie_plastiny --> ______mikrokanalnye_ohlazhdayuschie_plastiny_mounting
```

## Чек-лист (только неавтоматизируемое; остальное — CI)

- [ ] базовая_модель существует; обратная ссылка проставлена в карточке модели.
- [ ] подсистемы_покрыты ⊆ expected_subsystems базовой модели; покрытие_функций_pct обосновано.
- [ ] используемые_* ссылаются на существующие карточки.
- [ ] Для ии-улучшенного варианта — блок §12.7 (предок, улучшения, real_check).
