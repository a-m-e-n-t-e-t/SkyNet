---
id: izdelie_kapillyarnaya_teplovaya_trubka
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_охлаждения
подтип: прочее
стандарты:
- ASHRAE 15
исследовательская_группа: boyd_corp
родитель: null
дочерние_части:
- часть_kapillyarnaya_teplovaya_trubka_core
- часть_kapillyarnaya_teplovaya_trubka_housing
- часть_kapillyarnaya_teplovaya_trubka_connectors
- часть_kapillyarnaya_teplovaya_trubka_mounting
материалы_частей:
  - часть: часть_kapillyarnaya_teplovaya_trubka_core
    материал: copper
    форма: шины_и_заземление
    доля_массы: 0.7
  - часть: часть_kapillyarnaya_teplovaya_trubka_housing
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.1
  - часть: часть_kapillyarnaya_teplovaya_trubka_connectors
    материал: latun_c36000
    форма: пруток_автоматный_ASTM_B16
    доля_массы: 0.08
  - часть: часть_kapillyarnaya_teplovaya_trubka_mounting
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.12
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
    max: 5
    nominal: 0.5
  габариты_mm:
    l: 60
    w: 22
    h: 230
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
источник: web_search
источник_разбора: веб-верификация
технологии_частей:
- часть: часть_kapillyarnaya_teplovaya_trubka_core
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
- часть: часть_kapillyarnaya_teplovaya_trubka_housing
  технология: anodirovanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: aluminum
    роль: обрабатываемый
наследуемые_материалы:
  - материал: copper
    форма: шины_и_заземление
    суммарная_доля_массы: 0.7
    источники_частей:
      - часть_kapillyarnaya_teplovaya_trubka_core
  - материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    суммарная_доля_массы: 0.22
    источники_частей:
      - часть_kapillyarnaya_teplovaya_trubka_housing
      - часть_kapillyarnaya_teplovaya_trubka_mounting
  - материал: latun_c36000
    форма: пруток_автоматный_ASTM_B16
    суммарная_доля_массы: 0.08
    источники_частей:
      - часть_kapillyarnaya_teplovaya_trubka_connectors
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
    - 0.01
    - 0.5
    единица: kg
  - имя: диаметр
    диапазон:
    - 3
    - 12
    единица: mm
  - имя: длина
    диапазон:
    - 80
    - 600
    единица: mm
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.01
    max_массы: 0.5
    min_диаметра: 3
    max_диаметра: 12
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    copper/water heat pipe (ACT/Boyd, 3-12mm OD, 80-600mm length, 20-150°C, sintered
    wick)'
  ограничивающие_части:
  - часть_kapillyarnaya_teplovaya_trubka_core (copper tube + sintered wick + water
    — критическая герметизация)
  - часть_kapillyarnaya_teplovaya_trubka_housing (aluminum + anodizing — стандартное
    производство)
источник_url: https://www.1-act.com/thermal-solutions/passive/heat-pipes/heat-pipe-design-guide/
источник_дата: '2026-11-11'
---

# Изделие: капиллярная тепловая трубка

## Описание

Капиллярная тепловая трубка (heat pipe) — пассивное двухфазное устройство переноса тепла: герметичная медная трубка с капиллярным фитилём и водой как рабочим телом, без движущихся частей и без источника питания — «No power source (other than heat) is needed» (ACT, Heat Pipes 101). Референс — круглые sintered copper/water heat pipes Boyd (Round Heat Pipes 3–6 мм, рабочий диапазон −55…+180 °C): трубка Ø6×200 мм переносит до ~30 Вт при ΔT в единицы °C, эффективная теплопроводность до 100 000 Вт/(м·К). Сборка SkyNet-варианта: медное ядро Ø6×200 в защитном кожухе Ø9×230 (жёсткая оболочка с монтажными лапами), силовой разъём подогревателя M12 Power K-code (4 контакта, IEC 61076-2-111) и седловой прижим 60×20×3 (альюминиевая планка с сёдлами Ø6.2 мм по Celsius Design Guide). Полный конверт сборки — 60×22×230 мм (прижим 60 по l, фланец M12 22 по w, кожух 230 по h).

Полное наименование (как в CSV): `капиллярная тепловая трубка (heat pipe)`

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | система_охлаждения | — | classify_subsystem |
| габариты сборки (Д×Ш×В) | 60×22×230 | mm | bounding box: прижим 60×20×3 (Celsius), M12 22×22×48 (IEC 61076-2-111), кожух Ø9×230 |
| ядро (трубка) | Ø6×200 | mm | Boyd Copper Water Heat Pipes (round 3–6 мм), sintered Cu/water |
| переносимая мощность Qmax | ~30 | W | стандартная медно-водяная трубка Ø6×200 (Celsius/Boyd класс) |
| рабочий диапазон | −55…+180 | °C | Boyd Copper Water Heat Pipes datasheet |
| масса | 0.5 | kg | canon (Σ детей ≈ 0.1 кг) |
| выработка тепла | 0–0.2, номинал 0.1 | W | I²R контактов M12 (Lectromec) — см. Тепловой баланс (F15b) |
| выработка энергии | 0 | W | пассивное устройство (ACT Heat Pipes 101) |

## Тепловой баланс (F15b)

Капиллярная тепловая трубка — пассивное устройство переноса тепла: испарение рабочего тела в зоне нагрева, конденсация в зоне охлаждения, возврат жидкости капиллярной силой фитиля. Собственного источника питания нет — «No power source (other than heat) is needed» (ACT, Heat Pipes 101): трубка ПЕРЕНОСИТ тепло (до 30 Вт для Ø6×200), а не вырабатывает его; внутренние потери — перепады ΔT на стенке/фитиле/паровом канале, а не теплогенерация. Единственный реальный источник тепла в сборке — контактные I²R-потери разъёма нагревателя (M12 Power K-code): ~0.1 Вт при переходном сопротивлении мОм-диапазона (Lectromec).

| Часть | Тепло, Вт | Механизм |
|---|---|---|
| core (медная трубка с водой) | 0 | пассивный перенос тепла, не генератор |
| housing (алюминиевый кожух) | 0 | пассивная оболочка |
| connectors (M12) | 0.1 | I²R контактов (мОм-диапазон) |
| mounting (прижим) | 0 | пассивный крепёж |

Σ детей = 0.1 Вт ≤ номинала родителя 0.1 Вт — F15b выполнено; max 0.2 Вт — запас ×2 на деградацию контактов (Lectromec: рост переходного сопротивления с циклами сочленения).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_kapillyarnaya_teplovaya_trubka_core` — основной_элемент;
- `часть_kapillyarnaya_teplovaya_trubka_housing` — корпус;
- `часть_kapillyarnaya_teplovaya_trubka_connectors` — разъёмы;
- `часть_kapillyarnaya_teplovaya_trubka_mounting` — крепёж.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `copper` (форма: шины_и_заземление) → [`copper`](../../../материалы/copper.md)
- `al_6061-t6` (форма: крепёж_и_монтажные_плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `latun_c36000` (форма: пруток_автоматный_ASTM_B16) → [`latun_c36000`](../../../материалы/latun_c36000.md)

## Принцип работы

Замкнутый двухфазный цикл с капиллярной циркуляцией: тепло от горячего источника подводится к испарительной зоне трубки, вода испаряется, пар по паровому каналу движется к холодной (конденсаторной) зоне и отдаёт скрытую теплоту парообразования; конденсат возвращается в испаритель капиллярным напором фитиля (sintered copper powder). Кольцевой зазор между ядром Ø6 и кожухом Ø9 и седловой прижим с термопастой (50–100 µм) передают тепловой поток без пережатия парового канала. Устройство полностью пассивно: работает в любом ориентации при достаточном капиллярном напоре, не потребляет и не вырабатывает электроэнергию — вся электрическая часть ограничена цепями подогрева/датчика через M12 Power K-code (I²R-потери контактов ~0.1 Вт — см. Тепловой баланс F15b).

## Источники

- Boyd, Copper Water Heat Pipes datasheet (Round Heat Pipes 3–6 мм, −55…+180 °C, Qmax в W): https://www.mouser.com/datasheet/2/2/Boyd_Copper_Water_Heat_Pipes-1868466.pdf (обращение 2026-11-08)
- ACT (Advanced Cooling Technologies), Heat Pipes 101 — пассивный двухфазный перенос тепла без движущихся частей («No power source (other than heat) is needed»); эффективная теплопроводность до 100 000 Вт/(м·К); потери внутри — ΔT на участках, не теплогенерация: https://www.1-act.com/thermal-solutions/passive/heat-pipes/heat-pipes-101/ (обращение 2026-11-07)
- Celsius Design Guide, Heat Pipe Design Guide — типовая sintered Cu трубка Ø6×150 содержит ~1 cc воды; правило посадочного седла: https://celsiainc.com/heat-sink-blog/heat-pipe-design-guide (обращение 2026-11-05)
- Lectromec — Connector Contact Resistance (переходное сопротивление контактов мОм-диапазона; I²R-потери при протекании тока): https://lectromec.com/blog/connector-contact-resistance (обращение 2026-11-07)
- Heat Pipe — обзор принципов капиллярных тепловых трубок: https://en.wikipedia.org/wiki/Heat_pipe (обращение 2026-11-05)
- CSV: `начальные данные_final.csv` (пользовательский ввод)

---

## Декомпозиция

```mermaid
graph TD
    izdelie_kapillyarnaya_teplovaya_trubka["izdelie_kapillyarnaya_teplovaya_trubka"]
    n1["часть_kapillyarnaya_teplovaya_trubka_core"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n1
    n2["часть_kapillyarnaya_teplovaya_trubka_housing"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n2
    n3["часть_kapillyarnaya_teplovaya_trubka_connectors"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n3
    n4["часть_kapillyarnaya_teplovaya_trubka_mounting"]
    izdelie_kapillyarnaya_teplovaya_trubka --> n4
```
