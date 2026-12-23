---
id: izdelie_mit_mini_cheetah_qdd_aktuator
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: привод_конечности
использование: используется_в_реализации   # волна Т13 2026-12-21 (запись владельца «подобрать только реальные изделия для реальной реализации»): замена ИИ-сборки SkyNet-LegActuator в реальной реализации 21 модели — копии mit_mini_cheetah_qdd_aktuator
альтернативы: [bldc, maxon_dcx_32l, planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami, apa]   # (опц. поле, запись 2 2026-12-22) изделия-аналоги: стемы карточек; полный подбор — сравнение альтернатив и подбор наилучшего изделия (алгоритм 4.4 С6 / 4.5 С4)
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki
- часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity
- часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor
- часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya
- часть_mit_mini_cheetah_qdd_aktuator_korpus
материалы_частей:
- часть: часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki
  материал: 7440-50-8
  форма: обмотки_электрических_машин
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: 'статорные обмотки wide short-stack аутраннера — тянутая поликристаллическая медь ETP: максимальная электропроводность при короткой широкой геометрии пазов'
    источник_обоснования: web_search
- часть: часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity
  материал: ndfeb
  форма: магниты ротора
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: 'ротор аутраннера — спечённый NdFeB: максимальная коэрцитивность и остаточная индукция для плотности момента без редуктора'
    источник_обоснования: web_search
- часть: часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor
  материал: steel_1045
  форма: зубчатые узлы
  доля_массы: 0.20
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: 'одноступенчатый планетарный 6:1 (солнце на роторе, сателлиты на водиле-выходе, корона в корпусе) — маслоотпущенная сталь 1045: износостойкость зубьев при ударных нагрузках ходьбы'
    источник_обоснования: web_search
- часть: часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya
  материал: 100cr6
  форма: шарикоподшипники
  доля_массы: 0.10
  оптимальная_структура:
    вариант_id: 100cr6-ototzhzhennyi
    обоснование_выбора: 'подшипниковая опора выходного вала (ключевой признак QDD-класса) — маслоотпущенная 100Cr6: контактная выносливость при пиковых моментах 17 Н·м'
    источник_обоснования: web_search
- часть: часть_mit_mini_cheetah_qdd_aktuator_korpus
  материал: al_6061-t6
  форма: корпус
  доля_массы: 0.30
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: 'корпус с фиксированной короной планетарной передачи — катаный 6061-T6: жёсткость корпуса при минимальной массе (робот 9 кг)'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-50-8
  форма: обмотки_электрических_машин
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki
- материал: ndfeb
  форма: магниты ротора
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity
- материал: steel_1045
  форма: зубчатые узлы
  суммарная_доля_массы: 0.20
  источники_частей:
  - часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor
- материал: 100cr6
  форма: шарикоподшипники
  суммарная_доля_массы: 0.10
  источники_частей:
  - часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya
- материал: al_6061-t6
  форма: корпус
  суммарная_доля_массы: 0.30
  источники_частей:
  - часть_mit_mini_cheetah_qdd_aktuator_korpus
технологии_частей:
- часть: часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: обрабатываемый
  - материал: electrical_steel
    роль: магнитопроводы пазов
- часть: часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ndfeb
    роль: магниты ротора
  - материал: al_6061-t6
    роль: колокол аутраннера
- часть: часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_1045
    роль: обрабатываемый
- часть: часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 100cr6
    роль: обрабатываемый
- часть: часть_mit_mini_cheetah_qdd_aktuator_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
масштабируемость:
  режим: квантуемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 12
    единица: шт
  пределы:
    max_единиц_в_системе: 12
  закон_масштабирования: 'линейный — 12 идентичных модулей на роботе Mini Cheetah (4 ноги × 3 сочленения); масса_системы = N × масса_единицы'
  ограничивающие_части: []
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.48
  габариты_mm:
    l: 96
    w: 96
    h: 40
  выработка_энергии_W: 0
  выработка_тепла_W: null
наследуемые: {}
дополнительные:
  тепловыделение_причина: 'не заполняется по причине: тепловыделение не оценивается без подтверждённого потребления и массы — долг поиска'
  пиковый_момент_Нм: 17
  передаточное_число: 6
  тип_мотора: 'BLDC аутраннер (hobby-класса, wide short-stack)'
  масса_реплики_odrive_kg: 0.95
  масса_реплики_примечание: '0.95 кг — актуатор-реплика ODrive (та же схема QDD 6:1), не оригинал MIT'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: ограниченный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://humanoid.guide/quasi-direct-drive-actuators-humanoid-robots; https://discourse.odriverobotics.com/t/high-torque-actuator-for-legged-robots/776; https://dspace.mit.edu/entities/publication/b85069e2-f1cd-470e-a92a-9bf0dadfa7ee; https://modernrobotics.ru/en/lessons/6-5-apparatnaya-chast.html
    дата: '2026-12-18'
  создано: '2026-12-17'
  обновлено: '2026-12-18'
полнота_состава:
  статус: не_проверено
  охват: материалы_и_технологии
  причина: 'исследовательский прототип MIT (Biomimetic Robotics Lab): полный BOM не публикуется; состав — по разборам класса QDD (humanoid.guide, ODrive): аутраннер BLDC + одноступенчатый планетарный 6:1 + подшипниковая опора выходного вала; пробованные запросы: MIT Mini Cheetah actuator teardown / Mini Cheetah actuator mass / Mini Cheetah actuator BOM'
  проверено: '2026-12-17'
---
# Изделие: MIT Mini Cheetah QDD-актуатор (аутраннер BLDC + планетарный 6:1)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`, `дополнительные`).
> Тело — повествование и ссылки; повторять значения запрещено (F26).

## Описание

MIT Mini Cheetah QDD-актуатор — приводной модуль четырёхногого робота MIT Mini Cheetah (Katz, Di Carlo, Kim — 2019; Biomimetic Robotics Lab): крупный короткий аутраннер BLDC hobby-класса + одноступенчатый планетарный редуктор 6:1 (солнце на роторе, сателлиты на водиле-выходе, корона фиксирована в корпусе) + подшипниковая опора выходного вала. Схема quasi-direct-drive (QDD): низкое передаточное число сохраняет прозрачность момента (оценка момента по току мотора — без датчика момента) при высокой плотности момента. Пик момента модуля — 17 Н·м (humanoid.guide). На роботе — 12 идентичных модулей.

Роль в базе: карточка-предок реального изделия для ИИ-сборки [SkyNet LegActuator — модуль привода ноги](../../работа и и/изделия/SkyNet-LegActuator.md) (класс QDD: pancake BLDC + одноступенчатый планетарный + подшипниковая опора).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 частей:

- `часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki` — статор с обмотками (wide short-stack аутраннер);
- `часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity` — ротор с магнитами (аутраннер: колокол + NdFeB);
- `часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor` — одноступенчатый планетарный редуктор 6:1;
- `часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya` — подшипниковая опора выходного вала;
- `часть_mit_mini_cheetah_qdd_aktuator_korpus` — корпус с фиксированной короной.

## Используемые технологии

- [`spiralnaya_navivka`](../технологии/spiralnaya_navivka.md) — части: stator_obmotki
- [`tokarnaya_obrabotka_chpu`](../технологии/tokarnaya_obrabotka_chpu.md) — части: rotor_magnity, opora_podshipnikovaya
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: planetarnyi_reduktor, korpus

## Используемые материалы

- `7440-50-8` (форма: обмотки_электрических_машин) → [`copper`](../материалы/7440-50-8.md)
- `ndfeb` (форма: магниты ротора) → [`ndfeb`](../материалы/ndfeb.md)
- `steel_1045` (форма: зубчатые узлы) → [`steel_1045`](../материалы/steel_1045.md)
- `100cr6` (форма: шарикоподшипники) → [`100cr6`](../материалы/100cr6.md)
- `al_6061-t6` (форма: корпус) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Принцип работы

Полевое управление аутраннером создаёт вращающий момент ротора; солнечная шестерня на роторе передаёт момент на сателлиты, закреплённые на водиле-выходе (6:1). Низкое передаточное число сохраняет обратную приводимость (backdrivability) — момент на выходе оценивается по току статора без датчика момента; ударные нагрузки ходьбы и прыжков передаются через подшипниковую опору на корпус, а не на зубья редуктора.

## Варианты реализации

- Реплики QDD-актуаторов (ODrive: 8318-класс мотора Multistar 9235-100KV, 0.95 кг, 28 Н·м кратковременно; OpenQDD).
- Масштабирование схемы на гуманоидов (усиленные сочленения hip/knee/ankle).

## Аналоги и заменители

Изделия-аналоги — сильные/слабые стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

- `bldc` — BLDC-двигатель (карточка: класс): голый двигатель без редуктора — под собственный контроллер; QDD — BLDC с планетарием 6:1 и интегрированной опорой, 17 Н·м пика. Выбор: гибкость интеграции — BLDC; готовый моментный модуль — QDD.
- `maxon_dcx_32l` — щёточный DC-мотор (карточка: maxon DCX 32 L): прецизионный маленький момент (128 мН·м) без электроники коммутации; QDD-модуль на порядок силовее и с обратной связью по моменту (прозрачность QDD). Выбор: микро-сервопривод — DCX; роботизированный сустав — QDD.
- `planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami` — ролико-винтовой электропривод (карточка: Rollvis RV + BLDC): линейный выход с большой силой и жёсткостью вместо вращательного момента; QDD — вращательный сустав с ударной стойкостью (бэкфлипы). Выбор: линейное движение — ролико-винтовой; вращательный сустав — QDD.
- `apa` — пьезо-актуатор APA (карточка: CEDRAT): микроход (~10× усиления стека) с высоким быстродействием против силового вращательного момента; классы не пересекаются по масштабу силы. Выбор: точные микроперемещения — APA; силовой сустав — QDD.

## Источники

- Humanoid Guide — Quasi-Direct-Drive Actuators (аутраннер hobby-класса, планетарный 6:1, пик 17 Н·м на модуль, 12 идентичных модулей, оценка момента по току) — https://humanoid.guide/quasi-direct-drive-actuators-humanoid-robots (проверено 2026-12-17)
- ODrive Projects — High-torque actuator for legged robots (схема QDD MIT Cheetah; реплика: 0.95 кг, 6:1, Multistar 9235-100KV) — https://discourse.odriverobotics.com/t/high-torque-actuator-for-legged-robots/776 (проверено 2026-12-17)
- MIT DSpace — B. Katz, «A low cost modular actuator for dynamic robots» (2018; таблица 2.2: масса модуля 480 г, Ø96 мм × 40 мм осевой) — https://dspace.mit.edu/entities/publication/b85069e2-f1cd-470e-a92a-9bf0dadfa7ee (проверено 2026-12-18)
- Modern Robotics — 6.5 Humanoid hardware (актуатор Mini Cheetah весит 480 г; 17 Н·м пик / 6.9 Н·м непрерывно) — https://modernrobotics.ru/en/lessons/6-5-apparatnaya-chast.html (проверено 2026-12-18)
- Доли массы частей — оценка по классу конструкции QDD (аутраннер + планетарный + опора); полнота состава — не_проверено (причина — в front matter)

- Humanoid.guide — Quasi-Direct-Drive Actuators (Mini Cheetah 2019: планетарный 6:1, одноступенчатый, 17 Н·м на модуль, бэкфлипы, hobby-класс деталей): https://humanoid.guide/quasi-direct-drive-actuators-humanoid-robots (проверено 2026-12-23)
- Hackaday — бюджетный QDD-мотор по мотивам Mini Cheetah (BLDC + интегрированный редуктор): https://hackaday.com/2025/07/14/a-budget-quasi-direct-drive-motor-inpired-by-mits-mini-cheetah (проверено 2026-12-23)

## Декомпозиция

```mermaid
graph TD
    izdelie_mit_mini_cheetah_qdd_aktuator["izdelie_mit_mini_cheetah_qdd_aktuator"]
    n1["часть_mit_mini_cheetah_qdd_aktuator_stator_obmotki"]
    izdelie_mit_mini_cheetah_qdd_aktuator --> n1
    n2["часть_mit_mini_cheetah_qdd_aktuator_rotor_magnity"]
    izdelie_mit_mini_cheetah_qdd_aktuator --> n2
    n3["часть_mit_mini_cheetah_qdd_aktuator_planetarnyi_reduktor"]
    izdelie_mit_mini_cheetah_qdd_aktuator --> n3
    n4["часть_mit_mini_cheetah_qdd_aktuator_opora_podshipnikovaya"]
    izdelie_mit_mini_cheetah_qdd_aktuator --> n4
    n5["часть_mit_mini_cheetah_qdd_aktuator_korpus"]
    izdelie_mit_mini_cheetah_qdd_aktuator --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
