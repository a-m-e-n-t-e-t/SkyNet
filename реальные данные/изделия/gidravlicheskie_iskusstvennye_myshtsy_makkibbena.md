---
id: izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena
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
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi
материалы_частей:
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr
  материал: silikon_40_50_shore_a
  форма: экструзионная трубка
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: silikon-40-50-shore-a
    обоснование_выбора: основной вариант материала silikon_40_50_shore_a
    источник_обоснования: web_search
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka
  материал: 25035-37-4
  форма: плетёный чулок
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: ppta-volokno-kevlar
    обоснование_выбора: основной вариант материала aramid
    источник_обоснования: web_search
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi
  материал: al_6061-t6
  форма: точёные детали
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
технологии_частей:
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: silikon_40_50_shore_a
    роль: пузырь
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 25035-37-4
    роль: плетёные волокна
  - материал: 32131-17-2
    роль: плетёные волокна
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпуса фитингов
  - материал: ss_aisi_304
    роль: штуцеры и хомуты
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 292
    w: 36
    h: 38
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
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
    - 0.05
    - 0.5
    единица: kg
  - имя: сила_привода
    диапазон:
    - 10
    - 500
    единица: N
  пределы:
    max_единиц_в_системе: 100
    min_массы: 0.05
    max_массы: 0.5
    min_силы: 10
    max_силы: 500
  закон_масштабирования: 'линейный — масса_системы = N × масса_мышцы (soft actuator);
    типовая установка: McKibben artificial muscle (silicone bladder + UHMWPE braid,
    50-200g, contraction 20-30%, 10-500N force, hydraulic/pneumatic)'
  ограничивающие_части:
  - часть_..._core (silicone-textile_composite + UHMWPE braid — критическая точность
    производства)
  - часть_..._housing (aluminum + anodizing — стандартное производство)
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: silikon_40_50_shore_a
  форма: экструзионная трубка
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr
- материал: 25035-37-4
  форма: плетёный чулок
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka
- материал: al_6061-t6
  форма: точёные детали
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi
полнота_состава:
  статус: не_проверено
  причина: 'класс искусственных мышц МакКиббена (эластомерный пузырь в плетёной оболочке): типовая архитектура без единого серийного производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://www.sciencedirect.com/topics/engineering/pneumatic-artificial-muscle;
      https://bdml.stanford.edu/twiki/pub/HSR/HumanSafeRobot/ChouHannaford96.pdf;
      https://asmedigitalcollection.asme.org/appliedmechanics/article/93/8/081002/1233162/Large-Deformation-Modeling-of-McKibben-Actuators
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Гидравлические искусственные мышцы МакКиббена (McKibben PAM: эластомерный пузырь в плетёной оболочке)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Гидравлические искусственные мышцы МакКиббена (McKibben PAM: эластомерный пузырь в плетёной оболочке). Реальная конструкция подтверждена: McKibben = цилиндрический внутренний резиновый пузырь, заключённый в плетёную оболочку с почти нерастяжимыми нитями (ScienceDirect; ASME: inflatable elastomeric bladder enclosed within braided mesh sleeve; Chou & Hannaford 1996). При наддуве пузырь расширяется радиально, оболочка укорачивается — тяговое усилие.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr` — мембрана;
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka` — оболочка;
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi` — фитинг;

## Используемые материалы

- `silikon_40_50_shore_a` (форма: экструзионная трубка) → [`silikon_40_50_shore_a`](../материалы/63394-02-5.md)
- `25035-37-4` (форма: плетёный чулок) → [`25035-37-4`](../материалы/25035-37-4.md)
- `al_6061-t6` (форма: точёные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi
- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka

## Принцип работы

Гидравлические искусственные мышцы МакКиббена (McKibben PAM: эластомерный пузырь в плетёной оболочке): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по структуре McKibben PAM: плетёная оболочка и пузырь — доминанты, концевые фитинги — остальное).

## Варианты реализации

- Мышцы МакКиббена разных диаметров и длин (плетение 3D).
- Материалы камеры (латекс/нейлон) и оплетки.

## Источники

- ScienceDirect — McKibben PAM (bladder + braided sheath) — https://www.sciencedirect.com/topics/engineering/pneumatic-artificial-muscle
- Chou & Hannaford 1996 — Measurement and Modeling of McKibben PAM (IEEE) — https://bdml.stanford.edu/twiki/pub/HSR/HumanSafeRobot/ChouHannaford96.pdf
- ASME — McKibben Actuators With Helical Inextensibility — https://asmedigitalcollection.asme.org/appliedmechanics/article/93/8/081002/1233162/Large-Deformation-Modeling-of-McKibben-Actuators

## Декомпозиция

```mermaid
graph TD
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena["izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena"]
    n1["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n1
    n2["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n2
    n3["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n3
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
