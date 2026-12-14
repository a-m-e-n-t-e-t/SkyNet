---
id: izdelie_lidar_robosense_ac1
тип: реализация_модели
базовая_модель: SkyNet-T1000
используемые_изделия:
- izdelie_lidar_robosense_ac1
подсистемы_покрыты:
- сенсоры
покрытие_функций_pct: 10
основные:
  масса_kg: 0.87
  габариты_mm:
    l: 150
    w: 150
    h: 100
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые:
  lifetime_years:
    computed_from: SkyNet-T1000
дополнительные:
  цена_usd: 2784
  время_сборки_ч: 1.5
  уникальные_особенности: 'назначение модели SkyNet-T1000: копия закрывает подсистему «сенсоры» (ведомость
    реализаций, Трекер 0); состав и параметры — карточка-оригинал'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://robosense-wiki-en.readthedocs.io/en/latest/product/sensor.html; https://www.robosense.ai/en/news-show-1884;
      https://store.robosense.ai/products/ac1
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-14'
  вариант: промышленный
используемые_технологии:
- anodirovanie
- bare-die_integration
- frezervanie_chpu
- kmos_spad_matritsa
- mems_tehnologia
- mocvd_epitaksiya
- obzhim_kontaktov
- smd_montazh_oplavleniem
используемые_материалы:
- 7440-21-3
- al_6061-t6
- algaas
- fr4
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---


# Изделие: RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense

> **Единый источник данных.** Итоговые значения реализации — в YAML front matter (`основные`, `дополнительные`); тело — повествование, ссылки и методика расчёта; повторять итоговые значения запрещено (F26).

## Целевая модель

- **Базовая модель:** `SkyNet-T1000` → [t1000](../../../../../фантастические данные/модели/t1000.md)

## Соответствие канону

- **Канон:** `SkyNet-T1000` — Terminator 2: Judgment Day (1991).
- **Покрытие этой карточкой:** 1 из 10 — `сенсоры`.
- **Не покрыто карточкой:** 9 подсистем: `вычислительная`, `энергетическая`, `каркас`, `броня`, `приводная_система`, `система_связи`, `навигация`, `система_питания`, `система_передвижения` — закрываются соседними реализациями модели.
- Карточка — копия изделия-оригинала (ведомость реализаций, Трекер 0): обоснование канон-назначения изделия — в оригинале.
- Числовые итоговые значения — в front matter (F26); здесь — свод соответствия.

## Состав реализации

**Изделия:**
- `izdelie_lidar_robosense_ac1` → [_index](../../../../../реальные данные/изделия/lidar_robosense_ac1.md)

**Технологии:**
- `anodirovanie`
- `bare-die_integration`
- `frezervanie_chpu`
- `kmos_spad_matritsa`
- `mems_tehnologia`
- `mocvd_epitaksiya`
- `obzhim_kontaktov`
- `smd_montazh_oplavleniem`

**Материалы:**
- `7440-21-3`
- `al_6061-t6`
- `algaas`
- `fr4`

## Расчёт параметров

Значения реализации — в front matter (`основные`, `дополнительные`); карточка — копия изделия-оригинала (штатный механизм ведомости реализаций, Трекер 0), детальный BOM — в оригинале.

| Параметр | Источник значения |
|---|---|
| масса_kg | front matter (скопировано из карточки-оригинала изделия) |
| габариты_mm | front matter (скопировано из карточки-оригинала изделия) |
| выработка_энергии_W | front matter (скопировано из карточки-оригинала изделия) |
| выработка_тепла_W | front matter (скопировано из карточки-оригинала изделия) |
| подсистемы_покрыты | front matter: 1 подсистем(ы) |
| покрытие_функций_pct | оценка ИИ (алгоритм 14, этап 5): 1 подсистема из {n} expected ≈ {dolya}% функций модели — пропорция подсистем; полная оценка — по совокупности реализаций модели |

## Описание

RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense. AC1 — первый продукт серии Active Camera: три аппаратно синхронизированных сенсора (ToF-лидар 940 нм класса 1, RGB-камера 144°×78° до 4 Мп, IMU) слиты в одном корпусе с полем восприятия глубины 120°×60° и дальностью до 70 м при точности 3 см@1σ; питание 12 В / 12,6 Вт. Каноническая масса базы 0,87 кг вдвое превышает реальную массу датчика (0,4 кг) — вероятно, включает монтаж и кабели; доли посчитаны от реальных 400 г и являются оценкой.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — лазерный_излучатель;
- `часть_lidar_robosense_ac1_priemnik_glubiny` — фотоприёмник;
- `часть_lidar_robosense_ac1_rgb_kamera` — камера;
- `часть_lidar_robosense_ac1_imu` — инерциальный_датчик;
- `часть_lidar_robosense_ac1_plata_fuzii` — электронная_плата;
- `часть_lidar_robosense_ac1_korpus` — корпус;
- `часть_lidar_robosense_ac1_kreplenie` — крепление;

## Используемые материалы

- `algaas` (форма: полупроводниковые лазерные кристаллы) → [`algaas`](../../../../../реальные данные/материалы/algaas.md)
- `si` (форма: полупроводниковые кристаллы) → [`si`](../../../../../реальные данные/материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../../../../../реальные данные/материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../../../../../реальные данные/материалы/al_6061-t6.md)
- `al_6061-t6` (форма: фрезерованные монтажные детали) → [`al_6061-t6`](../../../../../реальные данные/материалы/al_6061-t6.md)

## Используемые технологии

- [`anodirovanie`](../../../../../реальные данные/технологии/anodirovanie.md) — части: lidar_robosense_ac1_korpus
- [`bare-die_integration`](../../../../../реальные данные/технологии/bare-die_integration.md) — части: lidar_robosense_ac1_lazernaya_podsvetka
- [`frezervanie_chpu`](../../../../../реальные данные/технологии/frezervanie_chpu.md) — части: lidar_robosense_ac1_korpus, lidar_robosense_ac1_kreplenie
- [`kmos_spad_matritsa`](../../../../../реальные данные/технологии/kmos_spad_matritsa.md) — части: lidar_robosense_ac1_priemnik_glubiny
- [`mems_tehnologia`](../../../../../реальные данные/технологии/mems_tehnologia.md) — части: lidar_robosense_ac1_imu
- [`mocvd_epitaksiya`](../../../../../реальные данные/технологии/mocvd_epitaksiya.md) — части: lidar_robosense_ac1_lazernaya_podsvetka
- [`obzhim_kontaktov`](../../../../../реальные данные/технологии/obzhim_kontaktov.md) — части: lidar_robosense_ac1_plata_fuzii
- [`smd_montazh_oplavleniem`](../../../../../реальные данные/технологии/smd_montazh_oplavleniem.md) — части: lidar_robosense_ac1_plata_fuzii, lidar_robosense_ac1_rgb_kamera

## Принцип работы

RoboSense AC1 Active Camera — активная камера (твердотельный ToF-лидар 940 нм + RGB-камера + IMU с аппаратным слиянием), RoboSense: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (полная масса 400 г ±10 % и габариты 95×80×42,6 мм (wiki RoboSense и мануал дилера); доли узлов — инженерная оценка от 400 г (RoboSense массы узлов не публикует); состав узлов — спецификации RoboSense и дилеров).

## Ограничения

- Покрытие канона этой карточкой — 1 из 10 подсистем; полная реализация модели — совокупность карточек `результаты/модели/t1000/`.
- Карточка-копия: детальные ограничения (допуски, режимы, среды эксплуатации) — в карточке-оригинале изделия; здесь — только состав реализации.
- Статус реальности `real`: действуют ограничения реальных материалов и технологий — см. карточки используемых изделий/материалов/технологий.

## Пути улучшения

- Кандидат-предок для ии-улучшения по §12.7 (замена материала / параметра / добавление технологии): вариант промышленный, доступность `промышленный`.
- Направления расширения покрытия канона — непокрытые подсистемы базовой модели (см. «Соответствие канону»).
- Улучшения конкретных узлов — от карточки-оригинала изделия (эта карточка — копия состава).

## Источники

- RoboSense wiki — Sensors (спецификации AC1: TOF, 940 нм, 400 г) — https://robosense-wiki-en.readthedocs.io/en/latest/product/sensor.html
- RoboSense Launches AC1: The All-in-One AI-Powered Robotic Vision Platform — https://www.robosense.ai/en/news-show-1884
- RoboSense AC1 Active Camera — официальный магазин — https://store.robosense.ai/products/ac1
- Robosense AC1 Active Camera Product Manual (openelab wiki: 400 г ±10 %, Class 1) — https://wiki.openelab.io/robotics/robosense/robosense-ac1-active-camera-product-manual
- RoboSense Active Camera AC1 — Roboticscenter (0,4 кг, 12 В, 12,6 Вт) — https://www.roboticscenter.ai/store/product/robosense-ac1
- RoboSense Active Camera AC1 — Integri Robotics (4 Мп, >120 дБ) — https://www.integrirobotics.com/products/robosense/products/robosense-active-camera-ac1
- RoboSense AC1 Camera — aifitlab (FOV, слепая зона, точность) — https://aifitlab.com/products/robosense-ac1-camera
- RoboSense wiki — FAQ (−20…+60 °C) — https://robosense-wiki-en.readthedocs.io/en/latest/FAQ/FAQ.html
- RoboSense AC1 — EcoLeap Solutions (120°×60°, 144°×78°) — https://www.ecoleapsolutions.com/products/lidar-sensors/robosense-ac1

## Декомпозиция

```mermaid
graph TD
    izdelie_lidar_robosense_ac1["izdelie_lidar_robosense_ac1"]
    n1["часть_lidar_robosense_ac1_lazernaya_podsvetka"]
    izdelie_lidar_robosense_ac1 --> n1
    n2["часть_lidar_robosense_ac1_priemnik_glubiny"]
    izdelie_lidar_robosense_ac1 --> n2
    n3["часть_lidar_robosense_ac1_rgb_kamera"]
    izdelie_lidar_robosense_ac1 --> n3
    n4["часть_lidar_robosense_ac1_imu"]
    izdelie_lidar_robosense_ac1 --> n4
    n5["часть_lidar_robosense_ac1_plata_fuzii"]
    izdelie_lidar_robosense_ac1 --> n5
    n6["часть_lidar_robosense_ac1_korpus"]
    izdelie_lidar_robosense_ac1 --> n6
    n7["часть_lidar_robosense_ac1_kreplenie"]
    izdelie_lidar_robosense_ac1 --> n7
```

## Чек-лист (только неавтоматизируемое; остальное — CI)

- [ ] базовая_модель существует; обратная ссылка проставлена в карточке модели.
- [ ] подсистемы_покрыты ⊆ expected_subsystems базовой модели; покрытие_функций_pct обосновано.
- [ ] используемые_* ссылаются на существующие карточки.
- [ ] Для ии-улучшенного варианта — блок §12.7 (предок, улучшения, real_check).
<!-- AI review: 2026-12-06 — стадия С6 (Трекер 12, алгоритм 14 этап 5): копия изделия-оригинала назначена модели для покрытия подсистемы «сенсоры» (подбор — «сначала база», этап 4.1: существующая карточка изделия по подсистеме); подсистемы_покрыты ⊆ expected_subsystems; используемые_* резолвятся в реальные карточки; обратная ссылка — реализация_промышленная карточки модели -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — ворота Т01–Т12 (низкий), Трекер 11 §5, партия 9т «цена и время сборки» (t1000 — реальная реализация): Т09 — дополнительные.цена_usd: 2784 — переиспользована из партий 9б–9к (RoboSense AC1 — $2,784.00, sonnyrobotics, веб-поиск 2026-12-14); Т10 — дополнительные.время_сборки_ч — интеграция сенсора (ToF+RGB+IMU), калибровка; F26 — число в теле не дублируется; прогон check_cards.py по зоне — см. коммит партии -->
