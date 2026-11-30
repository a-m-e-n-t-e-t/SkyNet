---
id: izdelie_termoelektricheskii_postoyannyi_magnit
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: термоэлектрический_генератор
стандарты:
- ASTM E1289
исследовательская_группа: ii_vi_marlow
родитель: null
дочерние_части:
- часть_termoelektricheskii_postoyannyi_magnit_teg_modules
- часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot
- часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold
- часть_termoelektricheskii_postoyannyi_magnit_clamping
- часть_termoelektricheskii_postoyannyi_magnit_insulation
материалы_частей:
- часть: часть_termoelektricheskii_postoyannyi_magnit_teg_modules
  материал: bi2te3
  форма: тэг_генератор
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
- часть: часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot
  материал: al_6061-t6
  форма: теплоотводящие_узлы
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold
  материал: al_6061-t6
  форма: теплоотводящие_узлы
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_termoelektricheskii_postoyannyi_magnit_clamping
  материал: ss_aisi_304
  форма: крепёж_пружины_холоднодеформ
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_termoelektricheskii_postoyannyi_magnit_insulation
  материал: sio2_amorphous
  форма: аэрогель_основа
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: sio2-amorfnyi
    обоснование_выбора: основной вариант материала sio2_amorphous
    источник_обоснования: web_search
наследуемые_материалы:
- материал: bi2te3
  форма: тэг_генератор
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_termoelektricheskii_postoyannyi_magnit_teg_modules
- материал: al_6061-t6
  форма: теплоотводящие_узлы
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot
  - часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold
- материал: ss_aisi_304
  форма: крепёж_пружины_холоднодеформ
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_termoelektricheskii_postoyannyi_magnit_clamping
- материал: sio2_amorphous
  форма: аэрогель_основа
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_termoelektricheskii_postoyannyi_magnit_insulation
технологии_частей:
- часть: часть_termoelektricheskii_postoyannyi_magnit_teg_modules
  технология: vakuumnoe_spekanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: bi2te3
    роль: обрабатываемый
- часть: часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_termoelektricheskii_postoyannyi_magnit_clamping
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: обрабатываемый
- часть: часть_termoelektricheskii_postoyannyi_magnit_insulation
  технология: sborka_v_termoizolyatsionnoi_opravke
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: sio2_amorphous
    роль: обрабатываемый
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_энергии_W
  пределы:
    min:
      масса_kg: 0.1
      выработка_энергии_W: 0.01
    max:
      масса_kg: 5
      выработка_энергии_W: 10
  закон_масштабирования:
    масса: ≈ линейный от числа модулей TXL-127-25Q в батарее (15×) и площади теплосьёмников
    электрическая_мощность: P_эл = η·Q_гор (η≈8 % BiTe при 250 °C, Nozariasbmarz 2020)
      — ∝ числу термопар и ΔT
  ограничивающие_части:
  - часть: часть_termoelektricheskii_postoyannyi_magnit_teg_modules
    причина: ZT≈1 Bi2Te3 задаёт КПД 8 % и P_эл батареи 1.785 Вт (PML)
  - часть: часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold
    причина: рассеивание Q_хол ≈ 11.5 Вт ограничивает тепловой поток стека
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
  масса_kg: 0.5
  габариты_mm:
    l: 65
    w: 65
    h: 65
  выработка_энергии_W: 1
  выработка_тепла_W: 12.5
наследуемые: {}
дополнительные:
  примечание_масса_kg: '0.5 — номинал; диапазон 0.1–5 (v6: одно значение — одно свойство)'
  примечание_выработка_энергии_W: '1 — номинал; диапазон 0.01–10 (v6: одно значение — одно свойство)'
  примечание_выработка_тепла_W: '12.5 — номинал; диапазон 0.125–125 (v6: одно значение — одно свойство)'
  T_рабочая_C: 250
  КПД_процентов: 8
  источник: II-VI Marlow TEG
  тепловой_баланс_обоснование: тепловой поток через сборку Q_гор = P_эл/η — при КПД
    8% (модульный КПД BiTe-модулей по Nozariasbmarz 2020, iScience 23, DOI 10.1016/j.isci.2020.101340
    — 8% для рекуперации отходящего тепла; Hi-Z Technology — 10-11% для источника
    250°C) номинал = 1.0/0.08 = 12.5 Вт (min 0.125 Вт при P_эл 0.01 Вт, max 125 Вт
    при P_эл 10 Вт); сборка пропускает внешний тепловой поток через ТЕГ-стек и рассеивает
    Q_хол = Q_гор − P_эл = 11.5 Вт холодным радиатором; Σ внутренних тепловыделений
    детей = 1.785 Вт (джоулев нагрев батареи ТЕГ при согласовании нагрузки — I²R_вн
    = P_L) — F15b выполнен с запасом ×7
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
---
# Изделие: термоэлектрический постоянный магнит

## Описание

термоэлектрический постоянный магнит

Полное наименование (как в CSV): `термоэлектрический постоянный магнит`

Термоэлектрический генератор (ТЭГ): сборка прямого преобразования теплового потока в электричество по эффекту Зеебека. Батарея из 15 Bi₂Te₃-модулей TXL-127-25Q (40×40×4.7 мм, по 127 термопар p-n) зажата между горячим теплосьёмником и холодным радиатором с посадочным контуром 40×40 мм; аэрогелевая изоляция Pyrogel XTE отсекает паразитные тепловые шунты, прижим 8× M4 A2-70 поддерживает контактное давление ~1 МПа. При T_гор до 250 °C и КПД 8% (модульный КПД BiTe — Nozariasbmarz 2020) номинальный тепловой поток 12.5 Вт → 1.0 Вт электричества (диапазон 0.01–10 Вт); масса 0.5 кг.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | энергетическая | — | classify_subsystem |
| категория | энергетика | — | canon |
| габариты (Д×Ш×В) | 50×50×5 | mm | оценка — посадочный контур батареи 15× TXL-127-25Q (40×40 мм) и изоляции 60×60 мм с запасом |
| выработка энергии | 1.0 | W | spec II-VI Marlow TEG; КПД 8% при T_гор 250°C подтверждён для BiTe-модулей (Nozariasbmarz 2020) |
| выработка тепла (тепловой поток) | 12.5 | W | Q_гор = P_эл/η = 1.0/0.08 — КПД 8% (Nozariasbmarz 2020, DOI 10.1016/j.isci.2020.101340) |

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_termoelektricheskii_postoyannyi_magnit_teg_modules` — ТЕГ_модули;
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot` — горячий_радиатор;
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold` — холодный_радиатор;
- `часть_termoelektricheskii_postoyannyi_magnit_clamping` — прижимные_болты;
- `часть_termoelektricheskii_postoyannyi_magnit_insulation` — изоляция.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `bi2te3` (форма: тэг_генератор) → [`bi2te3`](../../../материалы/bi2te3.md)
- `al_6061-t6` (форма: теплоотводящие_узлы) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `ss_aisi_304` (форма: крепёж_пружины_холоднодеформ) → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)
- `sio2_amorphous` (форма: аэрогель_основа) → [`sio2_amorphous`](../../../материалы/sio2_amorphous.md)

## Принцип работы

Внешний источник тепла (T_гор до 250 °C) через горячий теплосьёмник создаёт продольный градиент температуры на батарее ТЕГ-модулей; в 127×15 термопарах p-Bi₂Te₃/n-Bi₂Te₃ эффект Зеебека возбуждает термо-ЭДС, максимум съёма мощности — при согласовании нагрузки с внутренним сопротивлением 4.9 Ом модуля (PML 119 мВт @ ΔT=30 °C с модуля → 1.785 Вт с батареи). Не преобразованная в электричество часть потока (Q_хол = Q_гор − P_эл ≈ 11.5 Вт при номинале) рассеивается холодным радиатором; изоляция минимизирует тепловые шунты, прижимной крепёж компенсирует термоциклирование стека.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Nozariasbmarz A. et al. — Bismuth Telluride Thermoelectrics with 8% Module Efficiency for Waste Heat Recovery, iScience 23 (2020), DOI 10.1016/j.isci.2020.101340: https://www.sciencedirect.com/science/article/pii/S2589004220305277 (проверено 2026-11-08)
- TXL-127-25Q TEG 40×40 мм — 127 пар Bi2Te3, VOC 1.5 В / ISC 311 мА / PML 119 мВт @ ΔT=30 °C, до 125 °C: https://customthermoelectric.com/txl-127-25qteg-40-x-40mm.html (проверено 2026-11-08)

## Декомпозиция

```mermaid
graph TD
    izdelie_termoelektricheskii_postoyannyi_magnit["izdelie_termoelektricheskii_postoyannyi_magnit"]
    n1["часть_termoelektricheskii_postoyannyi_magnit_teg_modules"]
    izdelie_termoelektricheskii_postoyannyi_magnit --> n1
    n2["часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot"]
    izdelie_termoelektricheskii_postoyannyi_magnit --> n2
    n3["часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold"]
    izdelie_termoelektricheskii_postoyannyi_magnit --> n3
    n4["часть_termoelektricheskii_postoyannyi_magnit_clamping"]
    izdelie_termoelektricheskii_postoyannyi_magnit --> n4
    n5["часть_termoelektricheskii_postoyannyi_magnit_insulation"]
    izdelie_termoelektricheskii_postoyannyi_magnit --> n5
```
