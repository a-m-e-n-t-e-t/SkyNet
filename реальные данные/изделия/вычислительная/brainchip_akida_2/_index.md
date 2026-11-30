---
id: izdelie_brainchip_akida_2
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: нейроморфный_процессор
стандарты:
- ISO 9001
- JEDEC JESD47
исследовательская_группа: brainchip_team
родитель: null
дочерние_части:
- часть_brainchip_akida_2_die
- часть_brainchip_akida_2_substrate
- часть_brainchip_akida_2_pins_balls
- часть_brainchip_akida_2_thermal_spreader
- часть_brainchip_akida_2_encapsulant
- часть_brainchip_akida_2_capacitors
- часть_brainchip_akida_2_pcb
материалы_частей:
- часть: часть_brainchip_akida_2_die
  материал: si
  доля_массы: 0.0057
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_substrate
  материал: ptfe
  доля_массы: 0.0297
  оптимальная_структура:
    вариант_id: ptfe-sintered
    обоснование_выбора: основной вариант материала ptfe
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_pins_balls
  материал: splav_sn-pb
  доля_массы: 0.0091
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_thermal_spreader
  материал: copper
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_encapsulant
  материал: epoksid_epon_828_teta
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: epon-828-teta-отверждённый
    обоснование_выбора: 'сшитая аморфная сетка заливки: атмосферное аминное отверждение
      без термонагрузки на прибор, адгезия к металлам/керамике, низкая усадка'
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_capacitors
  материал: batio3
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: batio3-poli-ortonnnyi
    обоснование_выбора: основной вариант материала batio3
    источник_обоснования: web_search
- часть: часть_brainchip_akida_2_pcb
  материал: fr4
  доля_массы: 0.5055
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: si
  суммарная_доля_массы: 0.0057
  источники_частей:
  - часть_brainchip_akida_2_die
- материал: ptfe
  суммарная_доля_массы: 0.0297
  источники_частей:
  - часть_brainchip_akida_2_substrate
- материал: splav_sn-pb
  суммарная_доля_массы: 0.0091
  источники_частей:
  - часть_brainchip_akida_2_pins_balls
- материал: copper
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_brainchip_akida_2_thermal_spreader
- материал: epoksid_epon_828_teta
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_brainchip_akida_2_encapsulant
- материал: batio3
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_brainchip_akida_2_capacitors
- материал: fr4
  суммарная_доля_массы: 0.5055
  источники_частей:
  - часть_brainchip_akida_2_pcb
технологии_частей:
- часть: часть_brainchip_akida_2_die
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_substrate
  технология: galvanika
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ptfe
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_pins_balls
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: splav_sn-pb
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_thermal_spreader
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_encapsulant
  технология: anderfill
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epoksid_epon_828_teta
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_capacitors
  технология: tape_casting
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: batio3
    роль: обрабатываемый
- часть: часть_brainchip_akida_2_pcb
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: обрабатываемый
масштабируемость:
  режим: фиксированная
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.005
      выработка_тепла_W: 0.02
    max:
      масса_kg: 0.05
      выработка_тепла_W: 0.05
  закон_масштабирования:
    масса: фиксированный
    тепловыделение: фиксированный
  ограничивающие_части:
  - часть_brainchip_akida_2_die
  - часть_brainchip_akida_2_capacitors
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
  масса_kg: 0.01
  выработка_тепла_W: 0.03
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.01 — номинал; диапазон 0.005–0.05 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '0.03 — номинал; диапазон 0.02–0.05 (v6: одно значение — одно свойство)'
  цена_usd: 250
  TOPS: 1.2
  weight_bits:
  - 1
  - 2
  - 4
  - 8
  SRAM_MB: 8
  источник: open-neuromorphic.org/hardware/akida-brainchip
дата_создания: 2026-11-03
дата_обновления: 2026-11-30
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: BrainChip Akida 2

## Описание

BrainChip Akida 2

Полное наименование (как в CSV): `BrainChip Akida 2`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_brainchip_akida_2_die` — кремниевый_кристалл;
- `часть_brainchip_akida_2_substrate` — подложка_FR5_BT;
- `часть_brainchip_akida_2_pins_balls` — пины_BGA;
- `часть_brainchip_akida_2_thermal_spreader` — теплораспределитель;
- `часть_brainchip_akida_2_encapsulant` — инкапсулянт;
- `часть_brainchip_akida_2_capacitors` — блокировка_питания;
- `часть_brainchip_akida_2_pcb` — плата_носитель.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `ptfe` → [`ptfe`](../../../материалы/ptfe.md)
- `splav_sn-pb` → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)
- `copper` → [`copper`](../../../материалы/copper.md)
- `epoksid_epon_828_teta` → [`epoksid_epon_828_teta`](../../../материалы/epoksid_epon_828_teta.md)
- `batio3` → [`batio3`](../../../материалы/batio3.md)
- `fr4` → [`fr4`](../../../материалы/fr4.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_brainchip_akida_2["izdelie_brainchip_akida_2"]
    n1["часть_brainchip_akida_2_die"]
    izdelie_brainchip_akida_2 --> n1
    n2["часть_brainchip_akida_2_substrate"]
    izdelie_brainchip_akida_2 --> n2
    n3["часть_brainchip_akida_2_pins_balls"]
    izdelie_brainchip_akida_2 --> n3
    n4["часть_brainchip_akida_2_thermal_spreader"]
    izdelie_brainchip_akida_2 --> n4
    n5["часть_brainchip_akida_2_encapsulant"]
    izdelie_brainchip_akida_2 --> n5
    n6["часть_brainchip_akida_2_capacitors"]
    izdelie_brainchip_akida_2 --> n6
    n7["часть_brainchip_akida_2_pcb"]
    izdelie_brainchip_akida_2 --> n7
```
