---
id: izdelie_sic_mosfet
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: силовой_транзистор
стандарты:
- JEDEC JESD47
- AEC-Q101
исследовательская_группа: group_wolfspeed
родитель: null
дочерние_части:
- часть_sic_mosfet_die
- часть_sic_mosfet_lead_frame
- часть_sic_mosfet_wire_bonds
- часть_sic_mosfet_encapsulant
- часть_sic_mosfet_solder
- часть_sic_mosfet_gate_terminal
материалы_частей:
- часть: часть_sic_mosfet_die
  материал: monokristallicheskogo_sic
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: sic-4h-monokristal
    обоснование_выбора: основной вариант материала monokristallicheskogo_sic
    источник_обоснования: web_search
- часть: часть_sic_mosfet_lead_frame
  материал: copper
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_sic_mosfet_wire_bonds
  материал: al_bondwire
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: al-bondwire-отожжённая
    обоснование_выбора: основной вариант материала al_bondwire
    источник_обоснования: web_search
- часть: часть_sic_mosfet_encapsulant
  материал: epotek_301-2
  доля_массы: 0.42
  оптимальная_структура:
    вариант_id: epotek3012-otverzhdennyi
    обоснование_выбора: основной вариант материала epotek_301-2
    источник_обоснования: web_search
- часть: часть_sic_mosfet_solder
  материал: splav_sn-pb
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
- часть: часть_sic_mosfet_gate_terminal
  материал: al_bondwire
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: al-bondwire-отожжённая
    обоснование_выбора: основной вариант материала al_bondwire
    источник_обоснования: web_search
наследуемые_материалы:
- материал: monokristallicheskogo_sic
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_sic_mosfet_die
- материал: copper
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_sic_mosfet_lead_frame
- материал: al_bondwire
  суммарная_доля_массы: 0.21
  источники_частей:
  - часть_sic_mosfet_wire_bonds
  - часть_sic_mosfet_gate_terminal
- материал: epotek_301-2
  суммарная_доля_массы: 0.42
  источники_частей:
  - часть_sic_mosfet_encapsulant
- материал: splav_sn-pb
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_sic_mosfet_solder
технологии_частей:
- часть: часть_sic_mosfet_die
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: monokristallicheskogo_sic
    роль: обрабатываемый
- часть: часть_sic_mosfet_lead_frame
  технология: galvanika
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper_alloy
    роль: обрабатываемый
- часть: часть_sic_mosfet_wire_bonds
  технология: diffuzionnaya_svarka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: aluminum
    роль: обрабатываемый
- часть: часть_sic_mosfet_encapsulant
  технология: anderfill
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epoxy
    роль: обрабатываемый
- часть: часть_sic_mosfet_solder
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: lead_free_solder
    роль: обрабатываемый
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
  масса_kg: 0.003
  габариты_mm:
    l: 15.94
    w: 20.95
    h: 5.02
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.003 — номинал; диапазон 0.001–0.01 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '5 — номинал; диапазон 0.5–50 (v6: одно значение — одно свойство)'
  V_max_V: 1700
  I_max_A: 100
  Rds_on_mOhm: 25
  источник: Wolfspeed datasheet
  габариты_метод: корпусная спецификация TO-247 — envelope корпуса прибора (Toshiba
    package dimensions TO-247, 15.94×20.95×5.02 мм)
  обоснование_габаритов: дискретный SiC MOSFET в корпусе TO-247 — габариты приняты
    по реальной корпусной спецификации Toshiba 15.94×20.95×5.02 мм (та же корпоративная
    спецификация, что у выводной рамки части_sic_mosfet_lead_frame — рамка 15.5×20.5×0.6
    мм целиком внутри envelope, толщина рамки 0.6 в диапазоне 0.55–0.68 мм JEDEC TO-247AD
    по Vishay case outline 92825); корроборация Vishay TO-247AD (D 20.80–21.10 × E
    15.75–16.13 × высота 4.83–5.21 мм) подтверждает порядок величин; V(parent)=15.94×20.95×5.02=1676.4
    мм³ ≥ ΣV(детей)×1.15=301.3 мм³ (запас ×5.6) — die 5.5×4.5×0.18, solder 5.5×5.5×0.08,
    encapsulant 8×8×1, lead_frame 15.5×20.5×0.6, wire_bonds 5×0.3×0.3, gate_terminal
    1×0.6×0.05; по осям 15.94≥15.5 / 20.95≥20.5 / 5.02≥1.0 — F15g оба условия выполнены
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: SiC MOSFET

## Описание

SiC MOSFET (Wolfspeed CPM3-9000)

Полное наименование (как в CSV): `SiC MOSFET (Wolfspeed CPM3-9000)`

Дискретный силовой SiC MOSFET в корпусе TO-247: монокристаллический 4H-SiC кристалл (часть_sic_mosfet_die, 5.5×4.5×0.18 мм) напаивается на die pad выводной медной рамки (часть_sic_mosfet_lead_frame, 15.5×20.5×0.6 мм, C11000 с Ni-барьером и Ag-пайкой), соединяется алюминиевыми проводниками (часть_sic_mosfet_wire_bonds) и затворным выводом (часть_sic_mosfet_gate_terminal), фиксируется на подложке слоем пайки (часть_sic_mosfet_solder, bondline 80 мкм) и защищается эпоксидным glob-top компаундом (часть_sic_mosfet_encapsulant, 8×8×1 мм). Габариты изделия — envelope корпуса TO-247 15.94×20.95×5.02 мм (Toshiba package dimensions; корроборация Vishay case outline TO-247AD).

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | прочее | — | — |
| габариты (Д×Ш×В) | 15.94×20.95×5.02 | mm | Toshiba, TO-247 package dimensions; корроборация Vishay case outline TO-247AD 92825 |

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_sic_mosfet_die` — sic_кристалл;
- `часть_sic_mosfet_lead_frame` — силовые_выводы;
- `часть_sic_mosfet_wire_bonds` — проволочные_соединения;
- `часть_sic_mosfet_encapsulant` — эпоксидный_корпус;
- `часть_sic_mosfet_solder` — пайка_кристалла;
- `часть_sic_mosfet_gate_terminal` — затвор.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `monokristallicheskogo_sic` → [`monokristallicheskogo_sic`](../../../материалы/monokristallicheskogo_sic.md)
- `copper` → [`copper`](../../../материалы/copper.md)
- `al_bondwire` → [`al_bondwire`](../../../материалы/al_bondwire.md)
- `epotek_301-2` → [`epotek_301-2`](../../../материалы/epotek_301-2.md)
- `splav_sn-pb` → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)

## Принцип работы

Вертикальный траншейный SiC MOSFET: при положительном смещении затвора под затворным диэлектриком формируется инверсионный канал в 4H-SiC, ток течёт от истока через канал и дрейфовый эпитаксиальный слой к тыльному стоку (die pad рамки). Широкозонный SiC (критическое поле ~2.8 МВ/см, теплопроводность ~490 Вт/(м·К)) позволяет держать 1700 В блокировки при RDS(on) 25 мОм на кристалле 5.5×4.5 мм; тепло от кристалла отводится через пайку в медную рамку и фланец-Tab корпуса TO-247 на радиатор.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Toshiba, TO-247 package dimensions (15.94×20.95×5.02 мм): https://toshiba.semicon-storage.com/us/semiconductor/design-development/package/detail.TO-247.html (проверено 2026-11-06)
- Vishay, Case Outline for TO-247AD 3L (JEDEC TO-247AD — D 20.80–21.10, E 15.75–16.13, A 4.83–5.21 мм): https://www.vishay.com/docs/92825/packinfo_case_outline_to-247ad_3l.pdf (проверено 2026-11-08)

## Декомпозиция

```mermaid
graph TD
    izdelie_sic_mosfet["izdelie_sic_mosfet"]
    n1["часть_sic_mosfet_die"]
    izdelie_sic_mosfet --> n1
    n2["часть_sic_mosfet_lead_frame"]
    izdelie_sic_mosfet --> n2
    n3["часть_sic_mosfet_wire_bonds"]
    izdelie_sic_mosfet --> n3
    n4["часть_sic_mosfet_encapsulant"]
    izdelie_sic_mosfet --> n4
    n5["часть_sic_mosfet_solder"]
    izdelie_sic_mosfet --> n5
    n6["часть_sic_mosfet_gate_terminal"]
    izdelie_sic_mosfet --> n6
```
