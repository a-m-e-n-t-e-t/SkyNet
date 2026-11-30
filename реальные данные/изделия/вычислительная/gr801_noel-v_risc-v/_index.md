---
id: izdelie_gr801_noel-v_risc-v
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: RISC-V_процессор
стандарты:
- RV64GC ISA
исследовательская_группа: cobham_gaisler
родитель: null
дочерние_части:
- часть_gr801_noel-v_risc-v_die
- часть_gr801_noel-v_risc-v_package
- часть_gr801_noel-v_risc-v_crystal_osc
- часть_gr801_noel-v_risc-v_flash
- часть_gr801_noel-v_risc-v_sram
- часть_gr801_noel-v_risc-v_substrate
- часть_gr801_noel-v_risc-v_thermal_pad
- часть_gr801_noel-v_risc-v_pins
- часть_gr801_noel-v_risc-v_capacitors
- часть_gr801_noel-v_risc-v_pcb
материалы_частей:
- часть: часть_gr801_noel-v_risc-v_die
  материал: si
  доля_массы: 0.015
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_package
  материал: epoksid_epon_828_teta
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: epon-828-teta-отверждённый
    обоснование_выбора: 'сшитая аморфная сетка заливки: атмосферное аминное отверждение
      без термонагрузки на прибор, адгезия к металлам/керамике, низкая усадка'
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_crystal_osc
  материал: quartz
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_flash
  материал: si
  доля_массы: 0.008
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_sram
  материал: si
  доля_массы: 0.008
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_substrate
  материал: epoksid_epon_828_teta
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: epon-828-teta-отверждённый
    обоснование_выбора: 'сшитая аморфная сетка заливки: атмосферное аминное отверждение
      без термонагрузки на прибор, адгезия к металлам/керамике, низкая усадка'
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_thermal_pad
  материал: silikon_40_50_shore_a
  доля_массы: 0.03
  оптимальная_структура:
    вариант_id: silikon-40-50-shore-a
    обоснование_выбора: основной вариант материала silikon_40_50_shore_a
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_pins
  материал: splav_sn-pb
  доля_массы: 0.008
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_capacitors
  материал: batio3
  доля_массы: 0.011
  оптимальная_структура:
    вариант_id: batio3-poli-ortonnnyi
    обоснование_выбора: основной вариант материала batio3
    источник_обоснования: web_search
- часть: часть_gr801_noel-v_risc-v_pcb
  материал: poliimid
  доля_массы: 0.65
  оптимальная_структура:
    вариант_id: pi-amorfnyi-plenka
    обоснование_выбора: основной вариант материала poliimid
    источник_обоснования: web_search
наследуемые_материалы:
- материал: si
  суммарная_доля_массы: 0.031
  источники_частей:
  - часть_gr801_noel-v_risc-v_die
  - часть_gr801_noel-v_risc-v_flash
  - часть_gr801_noel-v_risc-v_sram
- материал: epoksid_epon_828_teta
  суммарная_доля_массы: 0.26
  источники_частей:
  - часть_gr801_noel-v_risc-v_package
  - часть_gr801_noel-v_risc-v_substrate
- материал: quartz
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_gr801_noel-v_risc-v_crystal_osc
- материал: silikon_40_50_shore_a
  суммарная_доля_массы: 0.03
  источники_частей:
  - часть_gr801_noel-v_risc-v_thermal_pad
- материал: splav_sn-pb
  суммарная_доля_массы: 0.008
  источники_частей:
  - часть_gr801_noel-v_risc-v_pins
- материал: batio3
  суммарная_доля_массы: 0.011
  источники_частей:
  - часть_gr801_noel-v_risc-v_capacitors
- материал: poliimid
  суммарная_доля_массы: 0.65
  источники_частей:
  - часть_gr801_noel-v_risc-v_pcb
технологии_частей:
- часть: часть_gr801_noel-v_risc-v_die
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: обрабатываемый
- часть: часть_gr801_noel-v_risc-v_package
  технология: anderfill
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epoxy
    роль: обрабатываемый
- часть: часть_gr801_noel-v_risc-v_crystal_osc
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: quartz
    роль: обрабатываемый
- часть: часть_gr801_noel-v_risc-v_flash
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: обрабатываемый
- часть: часть_gr801_noel-v_risc-v_sram
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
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
  масса_kg: 0.01
  габариты_mm:
    l: 40
    w: 40
    h: 3.5
  выработка_энергии_W: 0
  выработка_тепла_W: 3
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.01 — номинал; диапазон 0.005–0.05 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '3 — номинал; диапазон 1–5 (v6: одно значение — одно свойство)'
  архитектура: RV64GC RISC-V 64-bit (NOEL-V)
  ядра: 1
  нейроморфный_движок: Brainchip Akida 1.0 — 8 узлов, 1024 MAC/такт
  тактовая_МГц: 1000
  техпроцесс: 28 нм FDSOI (STMicroelectronics)
  корпус: FCTEBGA 23×23 мм, 441 ball, шаг 1 мм
  питание: core 1.0 В, I/O 1.8 В и 3.3 В
  память: 8 МБ on-chip RAM (3.2 МБ для Akida), QSPI x2
  интерфейсы: PCIe Gen3 x4, GbE (GMII), CPI 8-bit, SpaceWire 4×200 Мбит/с, 2×CAN FD,
    SPI, 2×I2C, 3×UART, 16×GPIO
  стойкость: TID 50 krad(Si) гарантировано / 100 krad(Si) скрининг; SEL ≥60 МэВ·см²/мг
  источник: Frontgrade Gaisler (https://www.gaisler.com/products/gr801)
  форм_фактор: 'SoC-модуль: пакет FCTEBGA 23×23×1.5 мм (441 шар, шаг 1 мм) на несущей
    PCB 40×40×1.6 мм с обвязкой (кварц 3225, QSPI-flash, SRAM, MLCC-блокировка)'
  обоснование_габаритов: стек модуля = несущая PCB 40×40×1.6 мм (fanout FCTEBGA-441,
    8 слоёв) + BGA-шары 0.4 мм + пакет 1.5 мм (FCTEBGA 23×23, 441 ball, шаг 1 мм —
    gaisler.com/products/gr801) = 3.5 мм; V = 40×40×3.5 = 5600 мм³ ≥ ΣV(детей)×1.15
    = 4877 мм³ (F15g A), по осям 40≥40/40≥40/3.5≥1.6 (F15g B); земляной план кварца/flash/SRAM/конденсаторов
    на PCB ≤ 40×40 ✓
дата_создания: 2026-11-03
дата_обновления: 2026-11-30
источник: user_input
источник_разбора: веб-верификация
источник_url: https://www.gaisler.com/products/gr801
источник_дата: 2026-11-07
---
# Изделие: GR801 NOEL-V RISC-V

## Описание

GR801 — радиационно-стойкий SoC Frontgrade Gaisler: одножерный RISC-V NOEL-V (RV64GC) для системного управления + нейроморфный AI-движок Brainchip Akida™ 1.0 (8 узлов, 1024 MAC/такт, 1–4-битное квантование) на 28 нм FDSOI, корпус FCTEBGA 23×23 мм, 441 ball

Полное наименование (как в CSV): `GR801 NOEL-V RISC-V (rad-hard)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| габариты (Д×Ш×В) | 40×40×3.5 | mm | SoC-модуль: PCB 40×40×1.6 + шары 0.4 + пакет FCTEBGA 23×23×1.5 (gaisler.com) |
| выработка тепла | 3 | W | тепловой бюджет SoC-модуля: NOEL-V (core 1.0 В) + Akida, 28 нм FDSOI; min 1 / max 5 Вт |
| техпроцесс | 28 нм FDSOI | — | STMicroelectronics (gaisler.com/products/gr801) |
| стойкость | TID 50–100 krad(Si), SEL ≥60 МэВ·см²/мг | — | gaisler.com/products/gr801 |
| категория | электроника | — | canon |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 10 частей:

- `часть_gr801_noel-v_risc-v_die` — risc_v_кристалл;
- `часть_gr801_noel-v_risc-v_package` — корпус_FCTEBGA;
- `часть_gr801_noel-v_risc-v_crystal_osc` — кварцевый_резонатор;
- `часть_gr801_noel-v_risc-v_flash` — флеш_память;
- `часть_gr801_noel-v_risc-v_sram` — SRAM_кэш;
- `часть_gr801_noel-v_risc-v_substrate` — подложка;
- `часть_gr801_noel-v_risc-v_thermal_pad` — термопрокладка;
- `часть_gr801_noel-v_risc-v_pins` — пины;
- `часть_gr801_noel-v_risc-v_capacitors` — конденсаторы;
- `часть_gr801_noel-v_risc-v_pcb` — плата.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `epoksid_epon_828_teta` → [`epoksid_epon_828_teta`](../../../материалы/epoksid_epon_828_teta.md)
- `quartz` → [`quartz`](../../../материалы/quartz.md)
- `silikon_40_50_shore_a` → [`silikon_40_50_shore_a`](../../../материалы/silikon_40_50_shore_a.md)
- `splav_sn-pb` → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)
- `batio3` → [`batio3`](../../../материалы/batio3.md)
- `poliimid` → [`poliimid`](../../../материалы/poliimid.md)

## Принцип работы

NOEL-V (RV64GC) исполняет ОС и конвейер данных; AI-нагрузка (камера CPI, SpaceWire-потоки) уходит в Akida: SNN исполняются событийно — вычисление активируется только спайками, квантование 1–4 бита; FDSOI даёт подложечное смещение (энергоэффективность) и встроенную стойкость к одиночным событиям. Всё тепловыделение (номинал 3 Вт, min 1 / max 5) депонируется в кристалле и отводится пассивно: die → thermal_pad/подложка → плата. Вывод — PCIe Gen3 x4 или GbE в бортовой контур.

## Источники

- Frontgrade Gaisler, «GR801» — RV64GC (NOEL-V) + Akida 1.0, 28 нм FDSOI, FCTEBGA 23×23 мм, TID/SEL: https://www.gaisler.com/products/gr801 (проверено 2026-11-07)
- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_gr801_noel-v_risc-v["izdelie_gr801_noel-v_risc-v"]
    n1["часть_gr801_noel-v_risc-v_die"]
    izdelie_gr801_noel-v_risc-v --> n1
    n2["часть_gr801_noel-v_risc-v_package"]
    izdelie_gr801_noel-v_risc-v --> n2
    n3["часть_gr801_noel-v_risc-v_crystal_osc"]
    izdelie_gr801_noel-v_risc-v --> n3
    n4["часть_gr801_noel-v_risc-v_flash"]
    izdelie_gr801_noel-v_risc-v --> n4
    n5["часть_gr801_noel-v_risc-v_sram"]
    izdelie_gr801_noel-v_risc-v --> n5
    n6["часть_gr801_noel-v_risc-v_substrate"]
    izdelie_gr801_noel-v_risc-v --> n6
    n7["часть_gr801_noel-v_risc-v_thermal_pad"]
    izdelie_gr801_noel-v_risc-v --> n7
    n8["часть_gr801_noel-v_risc-v_pins"]
    izdelie_gr801_noel-v_risc-v --> n8
    n9["часть_gr801_noel-v_risc-v_capacitors"]
    izdelie_gr801_noel-v_risc-v --> n9
    n10["часть_gr801_noel-v_risc-v_pcb"]
    izdelie_gr801_noel-v_risc-v --> n10
```
