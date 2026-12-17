---
id: izdelie_pezoelektricheskii_gromkogovoritel
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
стандарты:
- IEC 60034
- ISO 1940
исследовательская_группа: maxon_faulhaber
родитель: null
дочерние_части:
- часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk
- часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana
- часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator
- часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator
материалы_частей:
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk
  материал: 12047-27-7
  форма: керамический диск
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: batio3-poli-ortonnnyi
    обоснование_выбора: основной вариант материала batio3
    источник_обоснования: web_search
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana
  материал: latun_c36000
  форма: штампованный диск
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: c36000-free-cutting
    обоснование_выбора: основной вариант материала latun_c36000
    источник_обоснования: web_search
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator
  материал: 32131-17-2
  форма: литьё под давлением
  доля_массы: 0.38
  оптимальная_структура:
    вариант_id: pa66-polikristallichesnyi
    обоснование_выбора: основной вариант материала neilon_6_66
    источник_обоснования: web_search
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator
  материал: 7440-50-8
  форма: проволока
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
технологии_частей:
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 12047-27-7
    роль: пьезокерамика PZT-класса
  - материал: 7440-22-4
    роль: электроды
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: latun_c36000
    роль: мембрана
  - материал: 25068-38-6
    роль: склейка с PZT-диском
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 32131-17-2
    роль: корпус
- часть: часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: выводы
  - материал: fr4
    роль: подложка генератора
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 100
    w: 50
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: 12047-27-7
  форма: керамический диск
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk
- материал: latun_c36000
  форма: штампованный диск
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana
- материал: 32131-17-2
  форма: литьё под давлением
  суммарная_доля_массы: 0.38
  источники_частей:
  - часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator
- материал: 7440-50-8
  форма: проволока
  суммарная_доля_массы: 0.07
  источники_частей:
  - часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator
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
    - 0.1
    единица: kg
  - имя: резонансная_частота
    диапазон:
    - 1
    - 20
    единица: kHz
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.005
    max_массы: 0.1
    min_частоты: 1
    max_частоты: 20
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы (без overhead);
    типовая установка: Murata 7BB-35-3L0 (35mm dia, 2.8kHz, 30nF); KSN1090A (33g,
    50W, 450Hz-20kHz)'
  ограничивающие_части:
  - часть_pezoelektricheskii_gromkogovoritel_core (piezo ceramic disc + brass diaphragm
    — критическая точность производства)
  - часть_pezoelektricheskii_gromkogovoritel_housing (al_6061-t6 + anodizing — стандартное
    производство)
полнота_состава:
  статус: не_проверено
  причина: 'класс пьезоэлектрических громкоговорителей/зуммеров (PZT-диск на металлической мембране): APC/bestartech — компонентные референсы; карточка — типовой узел из карточек базы — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.bestartech.com/product-category/piezo-elements/; https://www.americanpiezo.com/products-services/buzzers;
      http://m.piezoelements.com/piezo-ceramic/piezo-disc/piezo-disk.html
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Пьезоэлектрический громкоговоритель/зуммер (PZT-диск на металлической мембране, класс APC/bestartech)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Пьезоэлектрический громкоговоритель/зуммер (PZT-диск на металлической мембране, класс APC/bestartech). Реальная конструкция подтверждена: пьезоэлемент = PZT-керамический диск с электродами, склеенный с металлической мембраной (латунь/нерж. сталь/никелевый сплав, <0,5 мм — bestartech); корпус с резонансной камерой и выводы; рабочее напряжение 3–250 В (APC International).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk` — пьезоэлемент;
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana` — мембрана;
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator` — корпус;
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` — электроника;

## Используемые материалы

- `batio3` (форма: керамический диск) → [`batio3`](../материалы/12047-27-7.md)
- `latun_c36000` (форма: штампованный диск) → [`latun_c36000`](../материалы/latun_c36000.md)
- `neilon_6_66` (форма: литьё под давлением) → [`neilon_6_66`](../материалы/32131-17-2.md)
- `copper` (форма: проволока) → [`copper`](../материалы/7440-50-8.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator
- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana

## Принцип работы

Пьезоэлектрический громкоговоритель/зуммер (PZT-диск на металлической мембране, класс APC/bestartech): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от типовой массы пьезоэлемента зуммера Ø20–27 мм (~2–3 г): PZT-диск, латунная мембрана, корпус с резонатором, выводы).

## Варианты реализации

- Пьезоизлучатели разных диаметров и резонансных частот.
- Со встроенным генератором (самозвон) и без.

## Источники

- Bestar Tech — Piezo Elements (PZT-диск + латунная мембрана <0,5 мм) — https://www.bestartech.com/product-category/piezo-elements/
- APC International — Piezoelectric Buzzers (3–250 В, варианты генераторов) — https://www.americanpiezo.com/products-services/buzzers
- Piezo Disk Manufacturers — конструкция (керамика + металлическая пластина) — http://m.piezoelements.com/piezo-ceramic/piezo-disc/piezo-disk.html

## Декомпозиция

```mermaid
graph TD
    izdelie_pezoelektricheskii_gromkogovoritel["izdelie_pezoelektricheskii_gromkogovoritel"]
    n1["часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk"]
    izdelie_pezoelektricheskii_gromkogovoritel --> n1
    n2["часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana"]
    izdelie_pezoelektricheskii_gromkogovoritel --> n2
    n3["часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator"]
    izdelie_pezoelektricheskii_gromkogovoritel --> n3
    n4["часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator"]
    izdelie_pezoelektricheskii_gromkogovoritel --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (полный подбор — директива 2026-12-16, issue №3375): свежесть против шаблона зоны после правки алгоритма (§3.1 этап 4 / §4.8 этап 2 — конвенция заполнения поля «альтернативы» и отбора кандидатов С7; структура и поля шаблонов не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-16 — волна соизменений С0 (равные даты после fix CI алгоритма, issue №3375): свежесть против шаблона зоны (правка алгоритма — конвенция ссылок «§»→«раздел N.N», содержание и конвейеры не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 2 «аудит дублей-заглушек», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.5 и 2.2 п. 3: сборщик фонда Б2, ALIASES, повторяющийся аудит; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 4 «вещества без CAS», issue №3375): свежесть против шаблона зоны (правка алгоритма — разделы 1.2 и 1.5: очередь веществ без CAS и единый хелпер CAS фонда Б2; конвейеры и структура карточек не менялись); структура этой карточки соответствует, соизменений полей не требуется -->
