---
id: izdelie_perovskite_tandem
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: фотоэлектрический_модуль
стандарты: 
  - IEC 61215
  - IEC 61730
исследовательская_группа: oxford_pv
родитель: null
дочерние_части:
  - часть_perovskite_tandem_cells
  - часть_perovskite_tandem_front_glass
  - часть_perovskite_tandem_backsheet
  - часть_perovskite_tandem_frame
  - часть_perovskite_tandem_junction_box
  - часть_perovskite_tandem_encapsulant
материалы_частей:
  - часть: часть_perovskite_tandem_cells
    материал: si
    доля_массы: 0.06
  - часть: часть_perovskite_tandem_front_glass
    материал: low_iron_glass
    доля_массы: 0.55
  - часть: часть_perovskite_tandem_backsheet
    материал: tedlar_pet
    доля_массы: 0.09
  - часть: часть_perovskite_tandem_frame
    материал: aluminum_6063
    доля_массы: 0.2
  - часть: часть_perovskite_tandem_junction_box
    материал: peek
    доля_массы: 0.02
  - часть: часть_perovskite_tandem_encapsulant
    материал: etfe
    доля_массы: 0.08
наследуемые_материалы:
  - материал: si
    суммарная_доля_массы: 0.06
    источники_частей:
      - часть_perovskite_tandem_cells
  - материал: low_iron_glass
    суммарная_доля_массы: 0.55
    источники_частей:
      - часть_perovskite_tandem_front_glass
  - материал: tedlar_pet
    суммарная_доля_массы: 0.09
    источники_частей:
      - часть_perovskite_tandem_backsheet
  - материал: aluminum_6063
    суммарная_доля_массы: 0.2
    источники_частей:
      - часть_perovskite_tandem_frame
  - материал: peek
    суммарная_доля_массы: 0.02
    источники_частей:
      - часть_perovskite_tandem_junction_box
  - материал: etfe
    суммарная_доля_массы: 0.08
    источники_частей:
      - часть_perovskite_tandem_encapsulant
технологии_частей:
  - часть: часть_perovskite_tandem_front_glass
    технология: dc_magnetron_sputtering
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: sio2_amorphous
        роль: подложка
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
          min: 1
          max: 30
          nominal: 10
  габариты_mm:
          l: 1500
          w: 1000
          h: 53
  выработка_энергии_W:
          min: 100
          max: 500
          nominal: 300
  выработка_тепла_W:
          min: 50
          max: 200
          nominal: 100
наследуемые: {}
масштабируемость:
  режим: масштабируемая
  параметры: [масса_kg, выработка_энергии_W, выработка_тепла_W]
  пределы:
    min:
      масса_kg: 1
      выработка_энергии_W: 100
      выработка_тепла_W: 50
    max:
      масса_kg: 30
      выработка_энергии_W: 500
      выработка_тепла_W: 200
  шаг: {}
  закон_масштабирования:
    масса_kg: "линейный по площади апертуры S: m ≈ ρ_пов·S, ρ_пов ≈ 6.7 кг/м² (номинал 10 кг / 1.5 м²)"
    выработка_энергии_W: "линейный по площади апертуры: P ≈ q·S, q ≈ 200 Вт/м² (номинал 300 Вт / 1.5 м²; независимая проверка — Oxford PV 421 Вт / 1.68 м² ≈ 250 Вт/м²)"
    выработка_тепла_W: "линейный по площади апертуры: поглощённая без генерации доля спектра (~100 Вт при 1.5 м²)"
  ограничивающие_части:
    - часть: часть_perovskite_tandem_cells
      предел: площадь монолитного тандемного стека задаёт мощность (η=33%, q≈200 Вт/м² по канону); стек режется под нужную апертуру — линейное масштабирование
    - часть: часть_perovskite_tandem_front_glass
      предел: стандартные листы низкожелезистого стекла ограничивают апертуру (~1.6–2 м² для модуля 1.5×1.0 м)
    - часть: часть_perovskite_tandem_frame
      предел: жёсткость профиля Al 6063-T5 (высота 30–40 мм) ограничивает прогиб рамы при S>2 м² — укрупнение требует усиленного профиля
дополнительные: 
  КПД_процентов: 33
  источник: Oxford PV perovskite-on-silicon tandem
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: Perovskite tandem

## Описание

Perovskite tandem (солнечная ячейка)

Полное наименование (как в CSV): `Perovskite tandem (солнечная ячейка)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | прочее | — | — |
| КПД модуля | 33 | % | canon (дополнительные; лабораторные рекорды тандемных ячеек LONGi/Oxford PV 28.6–34%) |
| выработка энергии | 300 (100–500) | W | canon; атрибуция — тандемный стек ячеек (F15d) |
| выработка тепла | 100 (50–200) | W | canon (диссипация поглощённой части спектра) |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_perovskite_tandem_cells` — Si_ячейки;
- `часть_perovskite_tandem_front_glass` — переднее_стекло;
- `часть_perovskite_tandem_backsheet` — подложка;
- `часть_perovskite_tandem_frame` — рама_алюминий;
- `часть_perovskite_tandem_junction_box` — распредкоробка;
- `часть_perovskite_tandem_encapsulant` — инкапсулянт_EVA.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `low_iron_glass` → [`low_iron_glass`](../../../материалы/low_iron_glass.md)
- `tedlar_pet` → [`tedlar_pet`](../../../материалы/tedlar_pet.md)
- `aluminum_6063` → [`aluminum_6063`](../../../материалы/aluminum_6063.md)
- `peek` → [`peek`](../../../материалы/peek.md)
- `etfe` → [`etfe`](../../../материалы/etfe.md)

## Принцип работы

Перовскитно-кремниевый тандемный фотоэлектрический модуль (референс Oxford PV, IEC 61215/61730): монолитный 2-контактный стек — верхний перовскитный подэлемент (широкая запрещённая зона ~1.68 эВ) поглощает синюю/зелёную часть солнечного спектра, нижний кремниевый HJT-подэлемент (~1.12 эВ) — красную/ИК; последовательно включённые переходы суммируют напряжения и поднимают КПД выше предела одиночного кремния (рекорды: 28.6% ячейка NREL-certified 2023; 25% / 421 Вт полномасштабный модуль 1.68 м² Fraunhofer ISE 2024; 26.9% 60-ячеечный модуль 2024). Остальные части пакета (стекло/инкапсулянт/подложка/рама/коробка) обеспечивают оптический ввод, изоляцию и механическую защиту; поглощённое вне генерации тепло диссипируется (~100 Вт canon).

## Источники

- Oxford PV / Fraunhofer ISE, «Full-sized tandem PV module» (2024-01-31): 25% КПД, 421 Вт на 1.68 м² — https://www.oxfordpv.com/press-releases/oxford-pv-solar-sustainability-initiative (обращение 2026-11-08)
- PV-Tech, «Oxford PV unveils record 26.9% perovskite tandem module» (2024-06-19): https://www.pv-tech.org/oxford-pv-unveils-record-26-9-perovskite-tandem-module (обращение 2026-11-08)
- CSV: `начальные данные_final.csv` (пользовательский ввод) — canon: КПД 33%, 300 Вт, Oxford PV perovskite-on-silicon tandem

---


## Декомпозиция

```mermaid
graph TD
    izdelie_perovskite_tandem["izdelie_perovskite_tandem"]
    n1["часть_perovskite_tandem_cells"]
    izdelie_perovskite_tandem --> n1
    n2["часть_perovskite_tandem_front_glass"]
    izdelie_perovskite_tandem --> n2
    n3["часть_perovskite_tandem_backsheet"]
    izdelie_perovskite_tandem --> n3
    n4["часть_perovskite_tandem_frame"]
    izdelie_perovskite_tandem --> n4
    n5["часть_perovskite_tandem_junction_box"]
    izdelie_perovskite_tandem --> n5
    n6["часть_perovskite_tandem_encapsulant"]
    izdelie_perovskite_tandem --> n6
```
