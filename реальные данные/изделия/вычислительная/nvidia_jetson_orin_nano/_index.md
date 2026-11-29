---
id: izdelie_nvidia_jetson_orin_nano
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: edge_AI_модуль
стандарты: 
  - JEDEC JESD47
  - PCIe 3.0
исследовательская_группа: nvidia
родитель: null
дочерние_части:
  - часть_nvidia_jetson_orin_nano_soc
  - часть_nvidia_jetson_orin_nano_memory
  - часть_nvidia_jetson_orin_nano_storage
  - часть_nvidia_jetson_orin_nano_pmic
  - часть_nvidia_jetson_orin_nano_wifi_bt
  - часть_nvidia_jetson_orin_nano_connectors
  - часть_nvidia_jetson_orin_nano_heat_sink
  - часть_nvidia_jetson_orin_nano_pcb
  - часть_nvidia_jetson_orin_nano_enclosure
материалы_частей:
  - часть: часть_nvidia_jetson_orin_nano_soc
    материал: si
    доля_массы: 0.1
  - часть: часть_nvidia_jetson_orin_nano_memory
    материал: epoksid_epon_828_teta
    доля_массы: 0.08
  - часть: часть_nvidia_jetson_orin_nano_storage
    материал: epoksid_epon_828_teta
    доля_массы: 0.05
  - часть: часть_nvidia_jetson_orin_nano_pmic
    материал: epoksid_epon_828_teta
    доля_массы: 0.06
  - часть: часть_nvidia_jetson_orin_nano_wifi_bt
    материал: fr4
    доля_массы: 0.04
  - часть: часть_nvidia_jetson_orin_nano_connectors
    материал: latun_c36000
    доля_массы: 0.05
  - часть: часть_nvidia_jetson_orin_nano_heat_sink
    материал: al_6063-t5
    доля_массы: 0.32
  - часть: часть_nvidia_jetson_orin_nano_pcb
    материал: fr4
    доля_массы: 0.2
  - часть: часть_nvidia_jetson_orin_nano_enclosure
    материал: al_6061-t6
    доля_массы: 0.1
наследуемые_материалы:
  - материал: si
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_nvidia_jetson_orin_nano_soc
  - материал: epoksid_epon_828_teta
    суммарная_доля_массы: 0.19
    источники_частей:
      - часть_nvidia_jetson_orin_nano_memory
      - часть_nvidia_jetson_orin_nano_storage
      - часть_nvidia_jetson_orin_nano_pmic
  - материал: fr4
    суммарная_доля_массы: 0.24
    источники_частей:
      - часть_nvidia_jetson_orin_nano_wifi_bt
      - часть_nvidia_jetson_orin_nano_pcb
  - материал: latun_c36000
    суммарная_доля_массы: 0.05
    источники_частей:
      - часть_nvidia_jetson_orin_nano_connectors
  - материал: al_6063-t5
    суммарная_доля_массы: 0.32
    источники_частей:
      - часть_nvidia_jetson_orin_nano_heat_sink
  - материал: al_6061-t6
    суммарная_доля_массы: 0.1
    источники_частей:
      - часть_nvidia_jetson_orin_nano_enclosure
технологии_частей:
  - часть: часть_nvidia_jetson_orin_nano_soc
    технология: ion_implantation_si
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: si
        роль: обрабатываемый
  - часть: часть_nvidia_jetson_orin_nano_memory
    технология: ion_implantation_si
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: si
        роль: обрабатываемый
  - часть: часть_nvidia_jetson_orin_nano_storage
    технология: ion_implantation_si
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: si
        роль: обрабатываемый
  - часть: часть_nvidia_jetson_orin_nano_heat_sink
    технология: frezervanie_chpu
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: aluminum
        роль: обрабатываемый
  - часть: часть_nvidia_jetson_orin_nano_pcb
    технология: smd_montazh_oplavleniem
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: fr4
        роль: обрабатываемый
  - часть: часть_nvidia_jetson_orin_nano_enclosure
    технология: frezervanie_chpu
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: aluminum
        роль: обрабатываемый
масштабируемость:
  режим: фиксированная
  параметры: [масса_kg, выработка_тепла_W]
  пределы:
    min: {масса_kg: 0.08, выработка_тепла_W: 7}
    max: {масса_kg: 0.15, выработка_тепла_W: 25}
  закон_масштабирования:
    масса: фиксированный
    тепловыделение: фиксированный
  ограничивающие_части: [часть_nvidia_jetson_orin_nano_soc, часть_nvidia_jetson_orin_nano_heat_sink]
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
          min: 0.08
          max: 0.15
          nominal: 0.13
  выработка_тепла_W:
          min: 7
          max: 25
          nominal: 15
наследуемые: {}
дополнительные: 
  TOPS: 67
  GPU: Ampere 1024 CUDA cores
  process_nm: 8
  цена_usd: 249
  источник: nvidia.com Jetson Orin Nano Super
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: NVIDIA Jetson Orin Nano

## Описание

NVIDIA Jetson Orin Nano

Полное наименование (как в CSV): `NVIDIA Jetson Orin Nano`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 9 частей:

- `часть_nvidia_jetson_orin_nano_soc` — SoC_модуль;
- `часть_nvidia_jetson_orin_nano_memory` — LPDDR_память;
- `часть_nvidia_jetson_orin_nano_storage` — eMMC_флеш;
- `часть_nvidia_jetson_orin_nano_pmic` — PMIC_питание;
- `часть_nvidia_jetson_orin_nano_wifi_bt` — WiFi_BT_модуль;
- `часть_nvidia_jetson_orin_nano_connectors` — разъёмы;
- `часть_nvidia_jetson_orin_nano_heat_sink` — радиатор;
- `часть_nvidia_jetson_orin_nano_pcb` — плата;
- `часть_nvidia_jetson_orin_nano_enclosure` — корпус.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `epoksid_epon_828_teta` → [`epoksid_epon_828_teta`](../../../материалы/epoksid_epon_828_teta.md)
- `fr4` → [`fr4`](../../../материалы/fr4.md)
- `latun_c36000` → [`latun_c36000`](../../../материалы/latun_c36000.md)
- `al_6063-t5` → [`al_6063-t5`](../../../материалы/al_6063-t5.md)
- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_nvidia_jetson_orin_nano["izdelie_nvidia_jetson_orin_nano"]
    n1["часть_nvidia_jetson_orin_nano_soc"]
    izdelie_nvidia_jetson_orin_nano --> n1
    n2["часть_nvidia_jetson_orin_nano_memory"]
    izdelie_nvidia_jetson_orin_nano --> n2
    n3["часть_nvidia_jetson_orin_nano_storage"]
    izdelie_nvidia_jetson_orin_nano --> n3
    n4["часть_nvidia_jetson_orin_nano_pmic"]
    izdelie_nvidia_jetson_orin_nano --> n4
    n5["часть_nvidia_jetson_orin_nano_wifi_bt"]
    izdelie_nvidia_jetson_orin_nano --> n5
    n6["часть_nvidia_jetson_orin_nano_connectors"]
    izdelie_nvidia_jetson_orin_nano --> n6
    n7["часть_nvidia_jetson_orin_nano_heat_sink"]
    izdelie_nvidia_jetson_orin_nano --> n7
    n8["часть_nvidia_jetson_orin_nano_pcb"]
    izdelie_nvidia_jetson_orin_nano --> n8
    n9["часть_nvidia_jetson_orin_nano_enclosure"]
    izdelie_nvidia_jetson_orin_nano --> n9
```
