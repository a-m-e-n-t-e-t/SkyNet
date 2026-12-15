---
id: izdelie_optovolokonnaya_shina
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
стандарты:
- FCC Part 15
- ETSI EN 301 489
исследовательская_группа: harris_thales
родитель: null
дочерние_части:
- часть_optovolokonnaya_shina_opticheskie_izluchateli
- часть_optovolokonnaya_shina_fotopriemniki
- часть_optovolokonnaya_shina_ekranirovannye_moduli
- часть_optovolokonnaya_shina_volokonnyi_trakt
материалы_частей:
- часть: часть_optovolokonnaya_shina_opticheskie_izluchateli
  материал: 1303-00-0
  форма: лазерные чипы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: gaas_монокристаллический
    обоснование_выбора: основной вариант материала gaas
    источник_обоснования: web_search
- часть: часть_optovolokonnaya_shina_fotopriemniki
  материал: ingaas
  форма: чипы
  доля_массы: 0.13
  оптимальная_структура:
    вариант_id: ingaas_монокристаллический
    обоснование_выбора: основной вариант материала ingaas
    источник_обоснования: web_search
- часть: часть_optovolokonnaya_shina_ekranirovannye_moduli
  материал: stal_st3
  форма: штампованные корпуса
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_optovolokonnaya_shina_volokonnyi_trakt
  материал: 14808-60-7
  форма: оптическое волокно
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: kvarc-amorfnyi-fused
    обоснование_выбора: основной вариант материала quartz
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 200
    w: 117
    h: 46
  выработка_энергии_W: 0
  выработка_тепла_W: 1.2
наследуемые: {}
дополнительные:
  цена_usd: null
  обоснование_теплового_баланса: номинал 1.2 W >= СУММ(дочерних) 1.10 W (core 1 W
    — активные трансиверы коммутационного блока; connectors 0.1 W; housing/mounting
    0 W) + собственные пассивные потери волоконных трактов ~0.1 W (вставочные потери,
    микропоглощение). Оптические трансиверы рассеивают <=1 W (LINK-PP 10GBASE-T SFP
    power/heat guide; SFP+ Thermal and EMI Considerations 2013), максимум 5 W — верхняя
    граница многотерминальной конфигурации
  источник_url_тепла: https://www.link-pp.com/resources/technical-specs/10gbase-t-sfp-power-heat-management-guide
  источник_url_2_тепла: https://core.ac.uk/download/pdf/42812227.pdf
технологии_частей:
- часть: часть_optovolokonnaya_shina_opticheskie_izluchateli
  технология: mocvd_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1303-00-0
    роль: гетероструктуры VCSEL
  - материал: kovar
    роль: TO-корпуса
- часть: часть_optovolokonnaya_shina_fotopriemniki
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ingaas
    роль: фотодиоды
  - материал: 7440-21-3
    роль: TIA-усилители
- часть: часть_optovolokonnaya_shina_ekranirovannye_moduli
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: экраны-корпуса
  - материал: fr4
    роль: платы модулей
  - материал: cuchr1zr
    роль: разъёмы и контакты
- часть: часть_optovolokonnaya_shina_volokonnyi_trakt
  технология: splavlenie_opticheskih_volokon
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 14808-60-7
    роль: кварцевое волокно
  - материал: tedlar_pet
    роль: оболочка кабеля
  - материал: stal_st3
    роль: корпуса коннекторов
наследуемые_материалы:
- материал: 1303-00-0
  форма: лазерные чипы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_optovolokonnaya_shina_opticheskie_izluchateli
- материал: ingaas
  форма: чипы
  суммарная_доля_массы: 0.13
  источники_частей:
  - часть_optovolokonnaya_shina_fotopriemniki
- материал: stal_st3
  форма: штампованные корпуса
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_optovolokonnaya_shina_ekranirovannye_moduli
- материал: 14808-60-7
  форма: оптическое волокно
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_optovolokonnaya_shina_volokonnyi_trakt
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 100
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.1
    - 5.0
    единица: kg
  - имя: скорость_передачи
    диапазон:
    - 1
    - 1000
    единица: Mbps
  - имя: дальность
    диапазон:
    - 30
    - 2000
    единица: m
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.1
    max_массы: 5.0
    min_дальности: 30
    max_дальности: 2000
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10%
    overhead на terminators+couplers); типовая установка: MIL-STD-1553 FOE (fiber
    optic extender, 200×100×30 mm, 0.5 kg, 1 Mbps, 1+ km range); FO-1553 1.0625 Gbps
    (Avionics Interface Technologies, 1+ mile range)'
  ограничивающие_части:
  - часть_optovolokonnaya_shina_core (fiber optic transceiver + 1553 protocol chip
    — критическая зависимость от avionics suppliers)
  - часть_optovolokonnaya_shina_housing (aluminum + anodizing MIL-A-8625 — стандартное
    производство)
полнота_состава:
  статус: не_проверено
  причина: 'класс оптоволоконных шин (трансивер VCSEL+ФД в экранированном корпусе + волокно): Murata/Agiltron — класс-референсы модулей; карточка — типовая архитектура из карточек базы — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://corporate.murata.com/en-us/technology/techmag/metamorphosis20/productsmarket/module;
      https://www.weunionfiber.com/optical-module-working-principle-a-complete-technical-guide-for-sfp-transceivers;
      https://agiltron.com/category/fiber-optic-transceiver/
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Оптоволоконная шина (класс оптических модулей Murata/Agiltron: трансивер VCSEL+ФД в экранированном корпусе + волокно)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Оптоволоконная шина (класс оптических модулей Murata/Agiltron: трансивер VCSEL+ФД в экранированном корпусе + волокно). Реальная конструкция подтверждена: оптический трансивер — модуль в металлическом экранирующем корпусе, объединяющий оптические элементы (VCSEL 850 нм или лазерный диод + фотодиод) и электрический интерфейс (Murata); VCSEL 850 нм на многомодовом волокне — стандарт коротких линий (weunionfiber); выравнивание VCSEL/фотодиода с волокном — прецизионная сборка (Optica).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_optovolokonnaya_shina_opticheskie_izluchateli` — излучатель;
- `часть_optovolokonnaya_shina_fotopriemniki` — фотоприёмник;
- `часть_optovolokonnaya_shina_ekranirovannye_moduli` — корпус;
- `часть_optovolokonnaya_shina_volokonnyi_trakt` — волокно;

## Используемые материалы

- `gaas` (форма: лазерные чипы) → [`gaas`](../материалы/1303-00-0.md)
- `ingaas` (форма: чипы) → [`ingaas`](../материалы/ingaas.md)
- `stal_st3` (форма: штампованные корпуса) → [`stal_st3`](../материалы/stal_st3.md)
- `quartz` (форма: оптическое волокно) → [`quartz`](../материалы/14808-60-7.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: optovolokonnaya_shina_fotopriemniki
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: optovolokonnaya_shina_ekranirovannye_moduli
- [`mocvd_epitaksiya`](../технологии/mocvd_epitaksiya.md) — части: optovolokonnaya_shina_opticheskie_izluchateli
- [`splavlenie_opticheskih_volokon`](../технологии/splavlenie_opticheskih_volokon.md) — части: optovolokonnaya_shina_volokonnyi_trakt

## Принцип работы

Оптоволоконная шина (класс оптических модулей Murata/Agiltron: трансивер VCSEL+ФД в экранированном корпусе + волокно): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции оптического трансивера (Murata: металлический экран-модуль с VCSEL/фотодиодом) и волоконного тракта; доминируют волокно и корпус).

## Варианты реализации

- Оптоволоконные шины разных скоростей (Gbit/с-классы).
- Топологии (точка-точка/кольцо/звезда).

## Источники

- Murata — Fiber Optical Transceiver (metal cover-shielded module, VCSEL/photodiode) — https://corporate.murata.com/en-us/technology/techmag/metamorphosis20/productsmarket/module
- Weunionfiber — Optical Module (VCSEL 850 нм, MMF) — https://www.weunionfiber.com/optical-module-working-principle-a-complete-technical-guide-for-sfp-transceivers
- Agiltron — VCSEL Fiber Optic Transceiver — https://agiltron.com/category/fiber-optic-transceiver/

## Декомпозиция

```mermaid
graph TD
    izdelie_optovolokonnaya_shina["izdelie_optovolokonnaya_shina"]
    n1["часть_optovolokonnaya_shina_opticheskie_izluchateli"]
    izdelie_optovolokonnaya_shina --> n1
    n2["часть_optovolokonnaya_shina_fotopriemniki"]
    izdelie_optovolokonnaya_shina --> n2
    n3["часть_optovolokonnaya_shina_ekranirovannye_moduli"]
    izdelie_optovolokonnaya_shina --> n3
    n4["часть_optovolokonnaya_shina_volokonnyi_trakt"]
    izdelie_optovolokonnaya_shina --> n4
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
