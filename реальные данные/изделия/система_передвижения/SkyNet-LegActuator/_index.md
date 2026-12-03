---
id: izdelie_SkyNet-LegActuator
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_передвижения
подтип: привод_конечности
стандарты:
- ISO 9283 (промышленные роботы — точность позы)
- IEC 60034-1 (вращающиеся машины)
исследовательская_группа: boston_dynamics
родитель: null
дочерние_части:
- часть_SkyNet-LegActuator_hip
- часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom
- часть_SkyNet-LegActuator_knee
- часть_SkyNet-LegActuator_ankle
материалы_частей:
- часть: часть_SkyNet-LegActuator_hip
  материал: steel_1045
  форма: зубчатые узлы
  доля_массы: 0.48
  оптимальная_структура:
    вариант_id: steel1045-ototzhzhennyi
    обоснование_выбора: основной вариант материала steel_1045
    источник_обоснования: web_search
- часть: часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom
  материал: al_6061-t6
  форма: фрезерованные корпуса
  доля_массы: 0.1867
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_SkyNet-LegActuator_knee
  материал: 7440-50-8
  форма: обмотки_электрических_машин
  доля_массы: 0.1667
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_SkyNet-LegActuator_ankle
  материал: 7440-50-8
  форма: обмотки_электрических_машин
  доля_массы: 0.1666
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 3.5
  габариты_mm:
    l: 380
    w: 180
    h: 120
  выработка_энергии_W:
    min: 0
    max: 0
  выработка_тепла_W:
    min: 50
    max: 800
наследуемые: {}
дополнительные:
  число_степеней_свободы: 6
  пиковый_момент_Нм: 220
  тип_привода: BLDC + harmonic drive
технологии_частей:
- часть: часть_SkyNet-LegActuator_hip
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ndfeb
    роль: магниты BLDC
  - материал: electrical_steel
    роль: магнитопроводы
  - материал: 7440-50-8
    роль: обмотки
  - материал: steel_1045
    роль: планетарные редукторы и валы
  - материал: 7440-21-3
    роль: энкодеры
- часть: часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпуса-картеры
  - материал: 100cr6
    роль: выходные подшипники
наследуемые_материалы:
- материал: steel_1045
  форма: зубчатые узлы
  суммарная_доля_массы: 0.48
  источники_частей:
  - часть_SkyNet-LegActuator_hip
- материал: al_6061-t6
  форма: фрезерованные корпуса
  суммарная_доля_массы: 0.1867
  источники_частей:
  - часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom
- материал: 7440-50-8
  форма: обмотки_электрических_машин
  суммарная_доля_массы: 0.3333
  источники_частей:
  - часть_SkyNet-LegActuator_knee
  - часть_SkyNet-LegActuator_ankle
масштабируемость:
  режим: квантуемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 4
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 2.0
    - 10.0
    единица: kg
  пределы:
    max_единиц_в_системе: 4
    min_массы: 2.0
    max_массы: 10.0
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    LegActuator для гуманоидного робота (hip+knee+ankle, Al/Ti/SS joints)'
  ограничивающие_части:
  - часть_SkyNet-LegActuator_hip (al_6061-t6 hip joint — критическая механика)
  - часть_SkyNet-LegActuator_knee (ti-6al-4v knee joint — high-strength)
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://humanoid.guide/quasi-direct-drive-actuators-humanoid-robots; https://discourse.odriverobotics.com/t/high-torque-actuator-for-legged-robots/776;
      https://en.bonsystems.com/newsletter/qdd-actuator
    дата: '2026-11-29'
  создано: '2026-11-05'
  обновлено: 2026-11-30
---

# Изделие: SkyNet LegActuator — модуль привода ноги (класс QDD: BLDC pancake + одноступенчатый планетарный редуктор)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

SkyNet LegActuator — модуль привода ноги (класс QDD: BLDC pancake + одноступенчатый планетарный редуктор). Канон: модуль из 3 сочленений (hip/knee/ankle) с BLDC-моторами. Заглушка «mounting» заменена реальным конструктивным узлом QDD-модуля: несущей опорой с подшипниковым узлом (основной несущий подшипник на выходе редуктора — ключевой признак QDD-актуаторов, MIT Mini Cheetah класс: pancake BLDC + одноступенчатый планетарный ≤10:1 + подшипниковая опора).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_SkyNet-LegActuator_hip` — привод_конечности;
- `часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom` — опора;
- `часть_SkyNet-LegActuator_knee` — привод_конечности;
- `часть_SkyNet-LegActuator_ankle` — привод_конечности;

## Используемые материалы

- `steel_1045` (форма: зубчатые узлы) → [`steel_1045`](../../../материалы/steel_1045.md)
- `al_6061-t6` (форма: фрезерованные корпуса) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `copper` (форма: обмотки_электрических_машин) → [`copper`](../../../материалы/7440-50-8.md)

## Используемые технологии

- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: SkyNet-LegActuator_hip, SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom

## Принцип работы

SkyNet LegActuator — модуль привода ноги (класс QDD: BLDC pancake + одноступенчатый планетарный редуктор): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 1 заглушки (mounting); существующие сочленения (hip, knee, ankle) сохранены; доли — по конструкции QDD-актуаторов (MIT Mini Cheetah класс)).

## Варианты реализации

- Сервоисполнительные модули ноги разных моментов и длин.
- С планетарными и cycloidal редукторами.

## Источники

- Humanoid Guide — Quasi-Direct-Drive Actuators (Mini Cheetah 9:1 planetary) — https://humanoid.guide/quasi-direct-drive-actuators-humanoid-robots
- ODrive — High-torque actuator for legged robots (MIT Cheetah схема) — https://discourse.odriverobotics.com/t/high-torque-actuator-for-legged-robots/776
- BonSystems — QDD actuator (планетарный редуктор в полом валу) — https://en.bonsystems.com/newsletter/qdd-actuator

## Декомпозиция

```mermaid
graph TD
    izdelie_SkyNet-LegActuator["izdelie_SkyNet-LegActuator"]
    n1["часть_SkyNet-LegActuator_hip"]
    izdelie_SkyNet-LegActuator --> n1
    n2["часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom"]
    izdelie_SkyNet-LegActuator --> n2
    n3["часть_SkyNet-LegActuator_knee"]
    izdelie_SkyNet-LegActuator --> n3
    n4["часть_SkyNet-LegActuator_ankle"]
    izdelie_SkyNet-LegActuator --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
