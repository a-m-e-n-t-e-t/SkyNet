---
id: izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: планетарный_роликовинт
использование: не_используется_в_реализации
стандарты:
- DIN 69051
альтернативы: [mit_mini_cheetah_qdd_aktuator, apa, gidravlicheskie_iskusstvennye_myshtsy_makkibbena, tcp]   # (опц. поле, запись 2 2026-12-22) изделия-аналоги: стемы карточек; полный подбор — сравнение альтернатив и подбор наилучшего изделия (алгоритм 4.4 С6 / 4.5 С4)
исследовательская_группа: gsk_rollvis
родитель: null
дочерние_части:
- часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
- часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut
- часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb
- часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory
материалы_частей:
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
  материал: 100cr6
  форма: калиброванный пруток с резьбой
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: 100cr6-ototzhzhennyi
    обоснование_выбора: основной вариант материала 100cr6
    источник_обоснования: web_search
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut
  материал: 100cr6
  форма: прецизионные резьбовые ролики
  доля_массы: 0.28
  оптимальная_структура:
    вариант_id: 100cr6-ototzhzhennyi
    обоснование_выбора: основной вариант материала 100cr6
    источник_обоснования: web_search
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb
  материал: ndfeb
  форма: сегменты
  доля_массы: 0.22
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: основной вариант материала ndfeb
    источник_обоснования: web_search
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory
  материал: al_6061-t6
  форма: фрезерованный корпус
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
технологии_частей:
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: винт
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut
  технология: honing_plateau_finish
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 100cr6
    роль: ролики и гайка (подшипниковая сталь)
  - материал: stal_st3
    роль: корпус гайки
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ndfeb
    роль: магниты ротора
  - материал: electrical_steel
    роль: магнитопровод статора
  - материал: 7440-50-8
    роль: обмотки
- часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус
  - материал: 100cr6
    роль: опорные подшипники
  - материал: fkm-silikon
    роль: уплотнения
наследуемые_материалы:
- материал: 100cr6
  форма: калиброванный пруток с резьбой
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
- материал: 100cr6
  форма: прецизионные резьбовые ролики
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut
- материал: ndfeb
  форма: сегменты
  суммарная_доля_массы: 0.22
  источники_частей:
  - часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb
- материал: al_6061-t6
  форма: фрезерованный корпус
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory
scaling_type: количественный
соединители: []
основные:
  масса_kg: 5
  габариты_mm:
    l: 420
    w: 100
    h: 470
  выработка_энергии_W: 0
  выработка_тепла_W: 20
наследуемые: {}
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.5
      выработка_тепла_W: 1
    max:
      масса_kg: 50
      выработка_тепла_W: 100
  шаг: {}
  закон_масштабирования:
    масса_kg: 'масштабирование по типоразмеру винта DIN 69051 (d 10–120 мм, L 100–2000
      мм): масса ∝ d²·L — номинал 5 кг (винт 400×20×20 мм + гайка + корпус-гильза
      90×90×450 мм); max 50 кг — крупный привод (винт 120 мм × 2000 мм)'
    выработка_тепла_W: 'P_тепло = P_мех·(1−η)/η при КПД роликовинтовой пары 85–95
      % (DIN 69051): номинал 20 Вт при M_ном 100 Нм и V_линейная 1000 мм/с в режиме
      20 % ПВ; min 1 Вт — микроприводы (d винта 10 мм, эпизодический режим); max 100
      Вт — непрерывный режим крупного типоразмера'
  ограничивающие_части:
  - часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
    предел: 'винт 400×20×20 мм из закалённой стали 60–64 HRC: контактная усталость
      дорожек качения (Hertz >2 ГПа) лимитирует осевую силу и линейную скорость; типоразмеры
      DIN 69051 d 10–120 мм'
  - часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut
    предел: 'гайка 60×60×40 мм с планетарной группой роликов: соосность и трение группы
      задают КПД 85–95 % и тепловой баланс привода; перегрев гайки >80 °C снижает
      ресурс смазки'
  - часть: часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_bearings
    предел: 'подшипниковый узел 25×52×15 мм: осевая preload и dn-лимит (диаметр×частота
      вращения) ограничивают скорость вращения винта и осевую жёсткость'
дополнительные:
  M_ном_Нм: 100
  V_линейная_мм_с: 1000
  обоснование_габаритов: 'огибающая привода: корпус-гильза housing 90×90×450 мм (вертикальная
    компоновка по DIN 69051) — внутри винт screw 400×20×20 мм с профилем резьбы качения,
    гайка 60×60×40 мм, ролики 45×15×15 мм (планетарная группа), подшипниковый узел
    25×52×15 мм, уплотнения 30×30×5 мм; по каждой оси огибающая = max(дети) + 20 мм
    монтажного зазора на крепёжные лапы, торцевые крышки и кабельный ввод датчика
    положения; V=420×100×470=19 740 000 мм³ ≥ ΣV детей×1.15=4 580 594 мм³ (ΣV=3 983
    125 мм³ — housing 3 645 000 + screw 160 000 + nut 144 000 + bearings 19 500 +
    rollers 10 125 + seals 4 500), запас ×4.31; оси: l 420≥400 (screw), w 100≥90 (housing),
    h 470≥450 (housing)'
  источник: GSK / Rollvis planetary roller screw
полнота_состава:
  статус: не_проверено
  причина: 'класс планетарных роликовинтовых электроприводов (planetary roller screw + BLDC): Rollvis RV — класс-референс; карточка — типовой привод из карточек базы, не конкретная модель — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://en.wikipedia.org/wiki/Roller_screw; https://rollvis.com/rv-planetary-roller-screws/;
      http://www.korta.com/wp-content/uploads/2021/09/ROLLVIS_ROLLED_SCREWS_ENGLISH.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Планетарный роликовинтовой электропривод с NdFeB-магнитами (planetary roller screw + BLDC, класс Rollvis RV)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Планетарный роликовинтовой электропривод с NdFeB-магнитами (planetary roller screw + BLDC, класс Rollvis RV). Реальный состав подтверждён: три главных элемента планетарной роликовинтовой передачи — винт, гайка и планетарные ролики (Wikipedia: многозаходный V-профиль винта, ролики вокруг, гайка с резьбой); Rollvis RV — прецизионные передачи с 1970 г., преобразуют вращение в линейное перемещение (Korta). Привод — BLDC с NdFeB-магнитами.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw` — винт;
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut` — гайка;
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` — электродвигатель;
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory` — корпус;

## Используемые материалы

- `100cr6` (форма: калиброванный пруток с резьбой) → [`100cr6`](../материалы/100cr6.md)
- `100cr6` (форма: прецизионные резьбовые ролики) → [`100cr6`](../материалы/100cr6.md)
- `ndfeb` (форма: сегменты) → [`ndfeb`](../материалы/ndfeb.md)
- `al_6061-t6` (форма: фрезерованный корпус) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory
- [`honing_plateau_finish`](../технологии/honing_plateau_finish.md) — части: planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut, planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw
- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb

## Принцип работы

Планетарный роликовинтовой электропривод с NdFeB-магнитами (planetary roller screw + BLDC, класс Rollvis RV): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 4 заглушек: существующие доли узлов пересчитаны по реальному составу (Wikipedia: screw shaft + nut + planetary rollers; Korta: threaded rollers between screw and nut)).

## Варианты реализации

- Планетарные роликовинтовые передачи (RPC) разных диаметров.
- Линейные приводы с RPC и BLDC — интегрированные классы.

## Аналоги и заменители

Изделия-аналоги — сильные/слабые стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

- `mit_mini_cheetah_qdd_aktuator` — QDD-модуль Mini Cheetah (карточка: BLDC + планетарий 6:1): вращательный сустав 17 Н·м; ролико-винтовой привод даёт линейную силу с большой грузоподъёмностью (ролики против шариков — больше точек контакта, ресурс в разы выше шарико-винтовых). Выбор: вращение — QDD; линейная сила — ролико-винтовой.
- `apa` — пьезо-актуатор (карточка: CEDRAT): микроход с быстродействием против силовой линейной механики. Выбор: см. QDD-пункт.
- `gidravlicheskie_iskusstvennye_myshtsy_makkibbena` — гидро-мышцы МакКиббена (карточка: класс PAM): мягкая тяга с большим удлинением против жёсткой точной механики ролико-винта. Выбор: мягкий силовой ход — PAM; точное позиционирование — ролико-винт.
- `tcp` — скрученно-витые полимерные мышцы (карточка: класс TCP): лёгкая тяга при нагреве против электромеханики с полной обратной связью. Выбор: вес и цена — TCP; точность и жёсткость — ролико-винт.

## Источники

- Wikipedia — Roller screw (screw shaft, nut, planetary rollers) — https://en.wikipedia.org/wiki/Roller_screw
- Rollvis — Planetary Roller Screws (RV, с 1970) — https://rollvis.com/rv-planetary-roller-screws/
- Korta — ROLLVIS satellite roller screws (threaded rollers) — http://www.korta.com/wp-content/uploads/2021/09/ROLLVIS_ROLLED_SCREWS_ENGLISH.pdf

- Machine Design — Roller vs Ball Screws (роликовые: больше точек контакта, ресурс в несколько раз дольше): https://www.machinedesign.com/mechanical-motion-systems/article/21175536/whats-the-difference-between-roller-and-ball-screws (проверено 2026-12-23)
- Tolomatic — roller-screw vs ball-screw (меньше точек контакта шариков — ниже ресурс; roller — высший DLR): https://www.tolomatic.com/info-center/resource-details/how-roller-screw-and-ball-screw-actuators-compare-in-high-force-applications (проверено 2026-12-23)
- PatSnap Eureka — planetary roller vs ball screw (40–60 % длиннее ресурс под ударными нагрузками): https://eureka.patsnap.com/report-how-to-compare-planetary-roller-screw-vs-ball-screw-shock-load (проверено 2026-12-23)

## Декомпозиция

```mermaid
graph TD
    izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami["izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami"]
    n1["часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw"]
    izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami --> n1
    n2["часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut"]
    izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami --> n2
    n3["часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb"]
    izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami --> n3
    n4["часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory"]
    izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami --> n4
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

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375): свежесть против шаблона зоны после правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->

<!-- AI review: 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375): свежесть против шаблона зоны после правок партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
