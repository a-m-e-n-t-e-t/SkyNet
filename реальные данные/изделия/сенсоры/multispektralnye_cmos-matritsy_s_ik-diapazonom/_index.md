---
id: izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
стандарты: 
  - MIL-STD-810
  - IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors
  - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting
материалы_частей:
  - часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core
    материал: al_6061-t6
    доля_массы: 0.4
  - часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing
    материал: al_6061-t6
    доля_массы: 0.38
  - часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors
    материал: poliimid
    доля_массы: 0.08
  - часть: часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting
    материал: al_6061-t6
    доля_массы: 0.14
наследуемые_материалы:
  - материал: al_6061-t6
    суммарная_доля_массы: 0.92
    источники_частей:
      - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core
      - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing
      - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting
  - материал: poliimid
    суммарная_доля_массы: 0.08
    источники_частей:
      - часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors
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
          min: 0.05
          max: 5
          nominal: 0.5
  габариты_mm:
          l: 100
          w: 100
          h: 50
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 0.1
          max: 10
          nominal: 2
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: мультиспектральные CMOS-матрицы с ИК-диапазоном

## Описание

мультиспектральные CMOS-матрицы с ИК-диапазоном (как в FLIR Boson)

Полное наименование (как в CSV): `мультиспектральные CMOS-матрицы с ИК-диапазоном (как в FLIR Boson)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | сенсоры | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core` — основной_элемент;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing` — корпус;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors` — разъёмы;
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `al_6061-t6` → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `poliimid` → [`poliimid`](../../../материалы/poliimid.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom["izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom"]
    n1["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n1
    n2["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n2
    n3["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n3
    n4["часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting"]
    izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom --> n4
```
