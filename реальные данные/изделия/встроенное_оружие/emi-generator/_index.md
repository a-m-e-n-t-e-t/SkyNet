---
id: izdelie_emi-generator
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: встроенное_оружие
подтип: ЭМИ_генератор
стандарты: 
  - MIL-STD-461
исследовательская_группа: lockheed_martin
родитель: null
дочерние_части:
  - часть_emi-generator_capacitor_bank
  - часть_emi-generator_antenna
  - часть_emi-generator_switch
  - часть_emi-generator_source
  - часть_emi-generator_waveguide
  - часть_emi-generator_housing
материалы_частей:
  - часть: часть_emi-generator_capacitor_bank
    материал: ss_aisi_304
    доля_массы: 0.25
  - часть: часть_emi-generator_antenna
    материал: al_6061-t6
    доля_массы: 0.1
  - часть: часть_emi-generator_switch
    материал: tungsten
    доля_массы: 0.05
  - часть: часть_emi-generator_source
    материал: copper
    доля_массы: 0.015
  - часть: часть_emi-generator_waveguide
    материал: copper
    доля_массы: 0.15
  - часть: часть_emi-generator_housing
    материал: stal_st3
    доля_массы: 0.435
наследуемые_материалы:
  - материал: ss_aisi_304
    суммарная_доля_массы: 0.25
    источники_частей:
      - часть_emi-generator_capacitor_bank
  - материал: al_6061-t6
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_emi-generator_antenna
  - материал: tungsten
    суммарная_доля_массы: 0.05
    источники_частей:
      - часть_emi-generator_switch
  - материал: copper
    суммарная_доля_массы: 0.165
    источники_частей:
      - часть_emi-generator_source
      - часть_emi-generator_waveguide
  - материал: stal_st3
    суммарная_доля_массы: 0.435
    источники_частей:
      - часть_emi-generator_housing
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
          min: 50
          max: 1000
          nominal: 200
  габариты_mm:
          l: 1200
          w: 800
          h: 1200
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 100
          max: 2000
          nominal: 500
наследуемые: {}
дополнительные: 
  E_field_V_m: 50000
  источник: HPM weapon systems
  обоснование_габаритов: 'Промышленный напольный шкаф 19'' 800 мм (ширина) × 1200 мм (глубина) × 27U ≈ 1200 мм (высота; 1U=44.45 мм по EIA-310/IEC 60297): вмещает рупорную антенну ETS-Lindgren 3162-01 1062.7×647.7×746.8 мм (по глубине 1200 мм), корпус Ti-6Al-4V 600×500×1200 мм (полная высота шкафа), банк конденсаторов CDE WL 279×337×572 мм, коммутатор 350×160×160 мм, источник 70×70×300 мм и волновод WR-284; V(шкафа)=1.152 м³ ≥ Σ V(детей)×1.15=1.079 м³'
  источник_url: https://www.upcom.com.tr/products/server-rack-cabinet-19/
  источник_дата: 2026-11-10
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---

## Описание

ЭМИ-генератор (EMP — электромагнитный импульс) — оружие поражения электроники

Полное наименование (как в CSV): `ЭМИ-генератор (EMP — электромагнитный импульс) — оружие поражения электроники`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | встроенное_оружие | — | canon |
| подтип | ЭМИ_генератор | — | canon |
| масса | 200 | kg | canon |
| габариты (Д×Ш×В) | 1200×800×1200 | mm | canon |
| выработка энергии | 0 | W | canon |
| выработка тепла | 100–2000 | W | canon |
| тип узла | изделие | — | canon |
| уровень_номер | 1 | — | canon |


## Принцип работы

Требует описания на основе инженерного анализа.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_emi-generator_capacitor_bank` — батарея_конденсаторов;
- `часть_emi-generator_antenna` — антенна_рупор;
- `часть_emi-generator_switch` — коммутатор;
- `часть_emi-generator_source` — взрывной_источник;
- `часть_emi-generator_waveguide` — волновод;
- `часть_emi-generator_housing` — корпус.

## Используемые материалы

- `ss_aisi_304` → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `tungsten` → [`tungsten`](../../../материалы/tungsten.md)
- `copper` → [`copper`](../../../материалы/copper.md)
- `stal_st3` → [`stal_st3`](../../../материалы/stal_st3.md)

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---

## Декомпозиция

```mermaid
graph TD
    izdelie_emi-generator["izdelie_emi-generator"]
    n1["часть_emi-generator_capacitor_bank"]
    izdelie_emi-generator --> n1
    n2["часть_emi-generator_antenna"]
    izdelie_emi-generator --> n2
    n3["часть_emi-generator_switch"]
    izdelie_emi-generator --> n3
    n4["часть_emi-generator_source"]
    izdelie_emi-generator --> n4
    n5["часть_emi-generator_waveguide"]
    izdelie_emi-generator --> n5
    n6["часть_emi-generator_housing"]
    izdelie_emi-generator --> n6
```
