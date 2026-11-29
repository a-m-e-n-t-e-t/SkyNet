---
id: izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: электромагнитная_муфта
стандарты: 
  - DIN VDE 0580
исследовательская_группа: kendrion_mayr
родитель: null
дочерние_части:
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings
  - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing
материалы_частей:
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
    материал: copper
    доля_массы: 0.16
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
    материал: stal_st3
    доля_массы: 0.2
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
    материал: stal_st3
    доля_массы: 0.2
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder
    материал: karbonilnoe_zhelezo
    форма: mr_fluid_cip_ew
    доля_массы: 0.06
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings
    материал: 100cr6
    доля_массы: 0.06
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing
    материал: stal_st3
    доля_массы: 0.32
технологии_частей:
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
    технология: spiralnaya_navivka
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: copper
        роль: обрабатываемый
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
    технология: frezervanie_chpu
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: steel_1045
        роль: обрабатываемый
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
    технология: frezervanie_chpu
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: steel_1045
        роль: обрабатываемый
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder
    технология: karbonilnyi_sintez_poroshka_zheleza
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: karbonilnoe_zhelezo
        роль: обрабатываемый
  - часть: часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings
    технология: honing_plateau_finish
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: stainless_steel_440c
        роль: обрабатываемый

наследуемые_материалы:
  - материал: copper
    суммарная_доля_массы: 0.16
    источники_частей:
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil
  - материал: stal_st3
    суммарная_доля_массы: 0.72
    источники_частей:
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing
  - материал: karbonilnoe_zhelezo
    форма: mr_fluid_cip_ew
    суммарная_доля_массы: 0.06
    источники_частей:
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder
  - материал: 100cr6
    суммарная_доля_массы: 0.06
    источники_частей:
      - часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
основные: 
  масса_kg:
          min: 0.5
          max: 50
          nominal: 5
  габариты_mm:
          l: 150
          w: 220
          h: 220
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 1
          max: 100
          nominal: 10
наследуемые: {}
дополнительные: 
  M_ном_Нм: 50
  источник: Kendrion / Mayr electromagnetic clutches
  обоснование_габаритов: 'реальный габаритный бокс муфты 50 Нм класса FL50K (magnetic particle clutch): наружный диаметр D0 = 220 мм, полная длина L0 = 150 мм, вал Ø30 со шпонкой B8, фланец Ø110 M6; ориентация: l = осевая длина 150, w/h = диаметр 220; F15g: (A) V(parent) = 150×220×220 = 7 260 000 мм³ ≥ ΣV(детей)×1.15 = 4 010 850×1.15 = 4 612 478 мм³ (запас ×1.93); (B) оси: 150 ≥ 122 (дети l ≤ 120), 220 ≥ 122, 220 ≥ 162 (housing h = 160); референс kids: housing 120×120×160 — внутренний монтажный объём корпуса в Ø220 габарите'
  источник_url: https://www.scribd.com/doc/317064781/Clutch-Fl50k-Powder-Magnetic-Particle
  источник_url_2: https://www.kendrion.com/en/products/clutches-and-brakes
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: электромагнитные порошковые муфты и тормоза

## Описание

электромагнитные порошковые муфты и тормоза (magnetic particle brake/clutch) — промышленный узел передачи/регулирования момента через магнитопорошковый слой: номинальный момент 50 Нм (24 В, 2 А), DIN VDE 0580. Референсное исполнение — FL50K: наружный диаметр 220 мм, полная длина 150 мм, вал Ø30 мм со шпонкой B8, фланец Ø110 мм M6; корпус цилиндрический с катушкой статора и порошковой полостью. Масса номинал 5 кг (0.5–50 кг диапазон класса).

Полное наименование (как в CSV): `электромагнитные порошковые муфты и тормоза (magnetic particle brake/clutch)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |
| номинальный момент | 50 | N·m | FL50K magnetic particle clutch datasheet (50 Nm, 24 V / 2 A); Kendrion/Mayr класс |
| масса (ном.) | 5 | kg | класс 0.5–50 кг (DIN VDE 0580), муфта 50 Нм |
| габариты (Д×Ш×В) | 150×220×220 | mm | FL50K datasheet: D0 = 220 мм (наружный Ø), L0 = 150 мм (полная длина), вал Ø30/B8 |

(Масса/момент/габариты — реальные данные FL50K; остальные параметры — диапазоны класса по _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — электромагнит;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor` — ротор;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator` — статор;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder` — магнитный_порошок;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings` — подшипники;
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing` — корпус.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `copper` → [`copper`](../../../материалы/copper.md)
- `stal_st3` → [`stal_st3`](../../../материалы/stal_st3.md)
- `karbonilnoe_zhelezo` (форма: mr_fluid_cip_ew) → [`karbonilnoe_zhelezo`](../../../материалы/karbonilnoe_zhelezo.md)
- `100cr6` → [`100cr6`](../../../материалы/100cr6.md)

## Принцип работы

Магнитопорошковая передача момента: катушка возбуждения создаёт магнитный поток через рабочий зазор, заполненный ферромагнитным порошком (iron powder); в обесточенном состоянии порошок свободен и муфта проскальзывает, при подаче тока частицы выстраиваются по силовым линиям и связывают ротор со статором — момент регулируется плавно пропорционально току катушки (24 В / 2 А → 50 Нм). Применение: натяжение/торможение в перемоточных машинах, плавный пуск, защита от перегрузки; рассеиваемое тепло 10 Вт номинал (1–100 Вт диапазон) отводится корпусом.

## Источники

- FL50K Magnetic Particle Clutch — datasheet (50 Nm, 24 V / 2 A, D0 = 220, L0 = 150, вал Ø30/B8, фланец Ø110 M6): https://www.scribd.com/doc/317064781/Clutch-Fl50k-Powder-Magnetic-Particle (проверено 2026-11-08)
- Kendrion — Clutches and Brakes (электромагнитные муфты/тормоза, DIN VDE 0580): https://www.kendrion.com/en/products/clutches-and-brakes (проверено 2026-11-08)
- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza["izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza"]
    n1["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n1
    n2["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n2
    n3["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n3
    n4["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n4
    n5["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n5
    n6["часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing"]
    izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza --> n6
```
