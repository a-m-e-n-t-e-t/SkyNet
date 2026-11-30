---
id: izdelie_memristornye_matritsy
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: memristor_массив
стандарты: []
исследовательская_группа: group_hp_labs
родитель: null
дочерние_части:
- часть_memristornye_matritsy_crossbar
- часть_memristornye_matritsy_word_drivers
- часть_memristornye_matritsy_bit_sense
- часть_memristornye_matritsy_adc
- часть_memristornye_matritsy_controller
материалы_частей:
- часть: часть_memristornye_matritsy_crossbar
  материал: hfo2
  форма: high_k_затворная_диэлектрика
  доля_массы: 0.46
  оптимальная_структура:
    вариант_id: hfo2-поликрис
    обоснование_выбора: основной вариант материала hfo2
    источник_обоснования: web_search
- часть: часть_memristornye_matritsy_word_drivers
  материал: si
  форма: подложки_ис_и_мэмс
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_memristornye_matritsy_bit_sense
  материал: si
  форма: подложки_ис_и_мэмс
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_memristornye_matritsy_adc
  материал: si
  форма: подложки_ис_и_мэмс
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_memristornye_matritsy_controller
  материал: si
  форма: подложки_ис_и_мэмс
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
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
    l: 12
    w: 12
    h: 1
  выработка_энергии_W: 0
  выработка_тепла_W: 1.2
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.01 — номинал; диапазон 0.005–0.05 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '1.2 — номинал; диапазон 0.1–2.0 (v6: одно значение — одно свойство)'
  технология: memristor crossbar
  источник: HP Labs research
  источник_url: https://www.nature.com/articles/s41467-024-45670-9
  источник_url_2: https://www.frontiersin.org/journals/nanotechnology/articles/10.3389/fnano.2021.734121/full
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: web_search
источник_url: https://knowm.com/products/w-sdc-memristor-crossbars
источник_разбора: веб-верификация
источник_дата: '2026-11-11'
технологии_частей:
- часть: часть_memristornye_matritsy_crossbar
  технология: dc_magnetron_sputtering
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: tio2_memristor
    роль: обрабатываемый
- часть: часть_memristornye_matritsy_word_drivers
  технология: cmos_7nm_intel4
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: обрабатываемый
наследуемые_материалы:
- материал: hfo2
  форма: high_k_затворная_диэлектрика
  суммарная_доля_массы: 0.46
  источники_частей:
  - часть_memristornye_matritsy_crossbar
- материал: si
  форма: подложки_ис_и_мэмс
  суммарная_доля_массы: 0.54
  источники_частей:
  - часть_memristornye_matritsy_word_drivers
  - часть_memristornye_matritsy_bit_sense
  - часть_memristornye_matritsy_adc
  - часть_memristornye_matritsy_controller
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 1000
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.005
    - 0.05
    единица: kg
  - имя: размер_матрицы
    диапазон:
    - 8
    - 256
    единица: cells
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.005
    max_массы: 0.05
    min_матрицы: 8
    max_матрицы: 256
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на PCB+connectors); типовая установка: Knowm W-SDC memristor crossbar
    (8x8 to 32x32, 5×5 μm lateral, 2 nm feature); Intel Optane M.2 (80×22×2 mm, 10g,
    16-32 GB)'
  ограничивающие_части:
  - часть_memristornye_matritsy_crossbar (TiO2 + W-SDC memristors — критическая точность
    производства, lab-grade)
  - часть_memristornye_matritsy_word_drivers (silicon CMOS drivers — критическая зависимость
    от CMOS foundry)
---


# Изделие: мемристорные матрицы

## Описание

мемристорные матрицы (RRAM)

Полное наименование (как в CSV): `мемристорные матрицы (RRAM)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | прочее | — | — |
| рассеиваемая теплота (номинал) | 1.2 | W | Σ тепловыделения периферии crossbar (crossbar 0.5 + ADC 0.2 + bit_sense 0.15 + word_drivers 0.1 + controller 0.05 = 1.0 Вт) + запас 20 % на теплоотвод |
| рассеиваемая теплота (диапазон) | 0.1–2.0 | W | от спящего режима до пикового инференса; memristor crossbar PIM — джоулево тепло чтения/программирования (Aguirre et al. 2024, Nat. Commun. 15) |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

Тепловой баланс: все 5 дочерних частей оснащены реальными значениями тепловыделения (ранее — заглушки по 1 Вт, что давало Σ=5 Вт для чипа 12×12 мм — ~35 Вт/см², нереалистично). Оценка согласована с литературой по memristor-ускорителям: доминирующий вклад — джоулево тепло crossbar-массива при чтении/программировании (токи ~мкА–мА на ячейку, Aguirre et al. 2024), периферия (ADC/sense/drivers) — сотые-десятые доли ватта.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_memristornye_matritsy_crossbar` — кроссбар_матрица;
- `часть_memristornye_matritsy_word_drivers` — драйверы_строк;
- `часть_memristornye_matritsy_bit_sense` — sense_amplifiers;
- `часть_memristornye_matritsy_adc` — АЦП;
- `часть_memristornye_matritsy_controller` — контроллер.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `hfo2` (форма: high_k_затворная_диэлектрика) → [`hfo2`](../../../материалы/hfo2.md)
- `si` (форма: подложки_ис_и_мэмс) → [`si`](../../../материалы/si.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)

## Декомпозиция

```mermaid
graph TD
    izdelie_memristornye_matritsy["izdelie_memristornye_matritsy"]
    n1["часть_memristornye_matritsy_crossbar"]
    izdelie_memristornye_matritsy --> n1
    n2["часть_memristornye_matritsy_word_drivers"]
    izdelie_memristornye_matritsy --> n2
    n3["часть_memristornye_matritsy_bit_sense"]
    izdelie_memristornye_matritsy --> n3
    n4["часть_memristornye_matritsy_adc"]
    izdelie_memristornye_matritsy --> n4
    n5["часть_memristornye_matritsy_controller"]
    izdelie_memristornye_matritsy --> n5
```
