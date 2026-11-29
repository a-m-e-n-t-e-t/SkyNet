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
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors
- часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting
материалы_частей:
  - часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core
    материал: silicone-textile_composite
    форма: протезная_кожа_силиконовая
    доля_массы: 0.5
  - часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing
    материал: al_6061-t6
    форма: корпуса_электроники
    доля_массы: 0.38
  - часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.1
  - часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.02
технологии_частей:
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core
  технология: pletenie_opletki
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: uhmwpe
    роль: обрабатываемый
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: обрабатываемый
- часть: часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting
  технология: frezervanie_chpu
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
    min: 0.05
    max: 50
    nominal: 1
  габариты_mm:
    l: 292
    w: 36
    h: 38
  выработка_энергии_W:
    min: 0
    max: 0
    nominal: 0
  выработка_тепла_W:
    min: 0.1
    max: 50
    nominal: 5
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
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: web_search
источник_разбора: веб-верификация
источник_url: https://en.wikipedia.org/wiki/Pneumatic_artificial_muscle
источник_дата: '2026-11-11'
наследуемые_материалы:
  - материал: silicone-textile_composite
    форма: протезная_кожа_силиконовая
    суммарная_доля_массы: 0.5
    источники_частей:
      - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core
  - материал: al_6061-t6
    форма: корпуса_электроники
    суммарная_доля_массы: 0.38
    источники_частей:
      - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing
  - материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    суммарная_доля_массы: 0.12
    источники_частей:
      - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors
      - часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting
---

## Описание

Приводная сборка на основе гидравлической искусственной мышцы Мак-Киббена: эластичная камера в текстильной оплётке (активная длина 250 мм, Ø15 мм) в жёстком защитном кожухе (288 мм) с концевыми цанговыми фитингами и блоком разъёмов/манометрирования. Референс-класс — Fluidic Muscle Festo DMSP/MAS (размер 20: внутренний Ø20 мм, номинальная длина 250 мм, макс. сокращение 25 % номинальной длины, расширение до Ø40 мм при полном ходе). Габариты сборки 292×36×38 мм — конверт «мышца в кожухе + фланец разъёма 38999 (32.9×32.9×36)»; масса 0.05–50 кг, номинал 1 кг (кластерное исполнение из нескольких мышц на общем коллекторе).

Полное наименование (как в CSV): `гидравлические искусственные мышцы МакКиббена`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | приводная_система | — | canon |
| подтип | прочее | — | canon |
| масса | 1 | kg | canon |
| габариты (Д×Ш×В) | 292×36×38 | mm | canon |
| выработка энергии | 0 | W | canon |
| выработка тепла | 0.1–50 | W | canon |
| тип узла | изделие | — | canon |
| уровень_номер | 1 | — | canon |


## Принцип работы

Мышца Мак-Киббена — тянущий пневмо/гидропривод: эластичная внутренняя камера (силикон) в оплётке из высокопрочных волокон (Kevlar). При подаче рабочего давления (гидравлика/пневматика) камера расширяется, оплётка раскрывает угол плетения — мышца сокращается по длине (до 20–25 %) и наращивает тянущее усилие. Одностороннее действие; возврат — внешней пружиной/нагрузкой/антагонистом. Класс Festo DMSP/MAS: номинальная длина до 2250 мм, стандартная длина ≈ 10× внутреннего диаметра, макс. сокращение 25 % номинальной длины.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core` — основной_элемент;
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing` — корпус;
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors` — разъёмы;
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting` — крепёж.

## Используемые технологии

- `pletenie_opletki` (доля: 1.0)
- `frezervanie_chpu` (доля: 1.0)
- `tokarnaya_obrabotka_chpu` (доля: 1.0)
- `frezervanie_chpu` (доля: 1.0)


## Используемые материалы

- `silicone-textile_composite` (форма: протезная_кожа_силиконовая) → [`silicone-textile_composite`](../../../материалы/silicone-textile_composite.md)
- `al_6061-t6` (форма: корпуса_электроники) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: крепёж_и_монтажные_плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Festo Fluidic Muscle MAS-20 datasheet: https://ftp.festo.com/public/PNEUMATIC/SOFTWARE_SERVICE/DataSheet/EN_GB/534202.pdf
- Festo DMSP/MAS документация (nominal length, 25 % contraction, стандартная длина = 10×Ø): https://ftp.festo.com/public/pneumatic/SOFTWARE_SERVICE/Documentation/2020/US/MAS_ENUS.PDF
- Pneumatic artificial muscles (обзор принципа): https://en.wikipedia.org/wiki/Pneumatic_artificial_muscles

---

## Декомпозиция

```mermaid
graph TD
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena["izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena"]
    n1["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_core"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n1
    n2["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_housing"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n2
    n3["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_connectors"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n3
    n4["часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_mounting"]
    izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena --> n4
```
