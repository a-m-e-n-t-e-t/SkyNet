---
id: izdelie_kompensatory
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: каркас
подтип: прочее
стандарты: 
  - ASTM A36
  - ISO 630
исследовательская_группа: boeing_lockheed
родитель: null
дочерние_части:
  - часть_kompensatory_core
  - часть_kompensatory_housing
  - часть_kompensatory_connectors
  - часть_kompensatory_mounting
материалы_частей:
  - часть: часть_kompensatory_core
    материал: inconel_718
    форма: криогенная_техника
    доля_массы: 0.5
  - часть: часть_kompensatory_housing
    материал: al_6061-t6
    форма: корпуса_электроники
    доля_массы: 0.402
  - часть: часть_kompensatory_connectors
    материал: stal_st3
    форма: строительные_конструкции_и_крепёж
    доля_массы: 0.06
  - часть: часть_kompensatory_mounting
    материал: ss_aisi_304
    форма: крепёж_пружины_холоднодеформ
    доля_массы: 0.038
наследуемые_материалы:
  - материал: inconel_718
    форма: криогенная_техника
    суммарная_доля_массы: 0.5
    источники_частей:
      - часть_kompensatory_core
  - материал: al_6061-t6
    форма: корпуса_электроники
    суммарная_доля_массы: 0.402
    источники_частей:
      - часть_kompensatory_housing
  - материал: stal_st3
    форма: строительные_конструкции_и_крепёж
    суммарная_доля_массы: 0.06
    источники_частей:
      - часть_kompensatory_connectors
  - материал: ss_aisi_304
    форма: крепёж_пружины_холоднодеформ
    суммарная_доля_массы: 0.038
    источники_частей:
      - часть_kompensatory_mounting
технологии_частей:
  - часть: часть_kompensatory_core
    технология: ebw
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: inconel_718
        роль: обрабатываемый
  - часть: часть_kompensatory_housing
    технология: frezervanie_chpu
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: al_6061-t6
        роль: обрабатываемый
  - часть: часть_kompensatory_housing
    технология: anodirovanie
    доля_использования: 1.0
    материалы_для_процесса:
      - материал: al_6061-t6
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
  масса_kg:
          min: 1
          max: 1000
          nominal: 50
  габариты_mm:
          l: 500
          w: 500
          h: 500
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 0
          max: 0.2
          nominal: 0.1
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: user_input
источник_разбора: пользовательский ввод
источник_url: https://lectromec.com/blog/connector-contact-resistance
источник_дата: 2026-11-07
---
# Изделие: Компенсаторы

## Описание

Компенсаторы (compliant interposers)

Полное наименование (как в CSV): `Компенсаторы (compliant interposers)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | каркас | — | classify_subsystem |
| категория | прочее | — | — |

(Параметры требуют уточнения через веб-поиск и вычислений; см. fc_изделие_масса, fc_изделие_стандарты в _field_contracts.yaml)

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_kompensatory_core` — основной_элемент;
- `часть_kompensatory_housing` — корпус;
- `часть_kompensatory_connectors` — разъёмы;
- `часть_kompensatory_mounting` — крепёж.

## Используемые технологии

- `ebw` → [`ebw.md`](../../../технологии/ebw.md) — `часть_kompensatory_core`: электронно-лучевая сварка в вакууме гофр сильфона (edge-welded технология: штампованные диафрагмы из тонкого листа свариваются по внутренним кромкам в пары → сильфонные гофры; EBW Inconel 718 — глубокое проплавление и качественный шов)
- `frezervanie_chpu` → [`frezervanie_chpu.md`](../../../технологии/frezervanie_chpu.md) — `часть_kompensatory_housing`: фрезерование на ЧПУ торцевых фланцев и корпуса из 6061-T6
- `anodirovanie` → [`anodirovanie.md`](../../../технологии/anodirovanie.md) — `часть_kompensatory_housing`: анодирование корпуса — коррозионная стойкость и износостойкие посадочные поверхности

## Используемые материалы

- `inconel_718` (форма: криогенная_техника) → [`inconel_718`](../../../материалы/inconel_718.md)
- `al_6061-t6` (форма: корпуса_электроники) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `stal_st3` (форма: строительные_конструкции_и_крепёж) → [`stal_st3`](../../../материалы/stal_st3.md)
- `ss_aisi_304` (форма: крепёж_пружины_холоднодеформ) → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)

## Принцип работы

Требует описания на основе инженерного анализа.

## Тепловой баланс

Сборка — пассивный сильфонный компенсатор (compliant interposer): собственное тепловыделение конструкции равно нулю, тепло генерируют только электрически нагруженные контакты разъёмов (часть_kompensatory_connectors, подтип «разъёмы»).

Расчёт Σ детей (F15b):
- core — 0 Вт (пассивная гофрированная оболочка Inconel 718, источников тепла нет; ранее — шаблонные 1 Вт, сняты 2026-11-07; Bellows Systems/FlexCom — пассивность сильфонных компенсаторов);
- housing — 0 Вт (пассивный корпус);
- connectors — 0.1 Вт: ohmic-нагрев контактов, P = I²R (силовой контакт ~7.3 мОм @ 7.5 А → 0.41 Вт/контакт — Lectromec; для маломощного набора разъёмов с частично нагруженным силовым контактом Σ ≈ 0.1 Вт);
- mounting — 0 Вт (фланцевый крепёж).

Σ(детей) = 0.1 Вт ≤ номинал родителя 0.1 Вт → F15b PASS (собственное тепловыделение компенсатора 0, максимум 0.2 Вт — резерв на деградацию контактов ×2).

Ранее родитель имел 0 Вт при Σ детей 1.10 Вт (шаблонная 1 Вт у core + 0.1 Вт разъёмы) — нарушение F15b (issue #770).

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Metal Bellows: Bellows 101 — How are Edge-Welded Metal Bellows Manufactured? (штамповка диафрагм из тонкого листа, сварка пар в гофры precision laser/micro-TIG; материалы edge-welded сильфонов — Inconel 625/718, Hastelloy C-276, AM-350): http://www.metalbellows.com/bellows-101 (обращение 2026-11-08)
- Flexaseal: What are Edge Welded metal bellows? — микросварка внутренних кромок штампованных диафрагм в двухгофровые пары: https://www.flexaseal.com/what-are-edge-welded-metal-bellows (обращение 2026-11-08)
- Coupling Tips: The Technology behind Edge Welded Metal Bellows — сварка штампованных диафрагм в длинную гибкую сборку, ключ к характеристикам — параллельность гофр: http://www.couplingtips.com/bellows-couplings/the-technology-behind-edge-welded-metal-bellows (обращение 2026-11-08)
- ResearchGate: Electron Beam Welding of Inconel 718 (EBW IN718 — глубокое проплавление и высокое качество шва, aerospace): https://www.researchgate.net/publication/342401170_Electron_Beam_Welding_of_Inconel_718 (обращение 2026-11-08)
- Hy Nickel Alloy: Summary of commonly used metal materials for bellows expansion joints — материалы сильфонных компенсаторов, области применения (автоматика и КИП, вакуумная техника, машиностроение, энергетика): https://hynickelalloy.com/blog/summary-of-commonly-used-metal-materials-for-bellows-expansion-jointshy-technic (обращение 2026-11-08)
- Материал-вариант криогенной техники 718 (закалка 1066 °C + двойное старение, −253…+704 °C): High Temp Metals Inconel 718 data — https://www.hightempmetals.com/techdata/hitempInconel718data.php (см. реальные данные/материалы/inconel_718.md)
- Контактное сопротивление разъёмов и ohmic-нагрев (7.3 мОм @ 7.5 А → 0.41 Вт/контакт) — https://lectromec.com/blog/connector-contact-resistance (обращение 2026-11-07)
- Пассивность сильфонных компенсаторов — https://www.bellows-systems.com/metal-expansion-joints (обращение 2026-11-07)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_kompensatory["izdelie_kompensatory"]
    n1["часть_kompensatory_core"]
    izdelie_kompensatory --> n1
    n2["часть_kompensatory_housing"]
    izdelie_kompensatory --> n2
    n3["часть_kompensatory_connectors"]
    izdelie_kompensatory --> n3
    n4["часть_kompensatory_mounting"]
    izdelie_kompensatory --> n4
```
