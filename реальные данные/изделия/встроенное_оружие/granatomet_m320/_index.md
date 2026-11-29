---
id: izdelie_granatomet_m320
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: встроенное_оружие
подтип: прочее
стандарты: 
  - MIL-STD-810
исследовательская_группа: general_dynamics
родитель: null
дочерние_части:
  - часть_granatomet_m320_core
  - часть_granatomet_m320_housing
  - часть_granatomet_m320_connectors
  - часть_granatomet_m320_mounting
материалы_частей:
  - часть: часть_granatomet_m320_core
    материал: al_6061-t6
    форма: силовые_элементы_конструкций
    доля_массы: 0.6
  - часть: часть_granatomet_m320_housing
    материал: al_6061-t6
    форма: корпуса_электроники
    доля_массы: 0.22
  - часть: часть_granatomet_m320_connectors
    материал: becu
    форма: разъёмы_и_контакты
    доля_массы: 0.03
  - часть: часть_granatomet_m320_mounting
    материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    доля_массы: 0.15
наследуемые_материалы:
  - материал: al_6061-t6
    форма: силовые_элементы_конструкций
    суммарная_доля_массы: 0.6
    источники_частей:
      - часть_granatomet_m320_core
  - материал: al_6061-t6
    форма: корпуса_электроники
    суммарная_доля_массы: 0.22
    источники_частей:
      - часть_granatomet_m320_housing
  - материал: becu
    форма: разъёмы_и_контакты
    суммарная_доля_массы: 0.03
    источники_частей:
      - часть_granatomet_m320_connectors
  - материал: al_6061-t6
    форма: крепёж_и_монтажные_плиты
    суммарная_доля_массы: 0.15
    источники_частей:
      - часть_granatomet_m320_mounting
технологии_частей:
  - часть: часть_granatomet_m320_core
    технология: frezervanie_chpu
    доля_использования: 1.0
    # v9.56: приёмник (ствольная коробка) M320 — фрезерование на ЧПУ из Al 6061-T6;
    # компактная однозарядная схема HK (перелом ствола, поворотное запирание)
    # предполагает механически обработанный алюминиевый приёмник, как у серийных
    # подствольных/автономных гранатомётов (Wikipedia M320 GLM; CAT-UXO M320).
    материалы_для_процесса:
      - материал: al_6061-t6
        роль: обрабатываемый
  - часть: часть_granatomet_m320_housing
    технология: anodirovanie
    доля_использования: 1.0
    # v9.56: алюминиевый корпус (trigger housing assembly) M320 — чёрное твёрдое
    # анодирование Al 6061-T6 по MIL-A-8625 Type III — стандарт защитной отделки
    # алюминиевых корпусов стрелкового/подствольного оружия (износо- и
    # коррозионная стойкость); после фрезерования ЧПУ корпус анодируется.
    материалы_для_процесса:
      - материал: al_6061-t6
        роль: обрабатываемый
  - часть: часть_granatomet_m320_connectors
    технология: frezervanie_chpu
    доля_использования: 1.0
    # v9.56: корпусные/базовые элементы разъёмов из BeCu C17200 — фрезерование
    # на ЧПУ (BeCu легко обрабатывается резанием; контактные гнёзда низкой/средней
    # серийности точат и фрезеруют из прутка ASTM B196) — AmTech BeCu stamping &
    # machining; Ditron BeCu C172 stampings.
    материалы_для_процесса:
      - материал: becu
        роль: обрабатываемый
  - часть: часть_granatomet_m320_connectors
    технология: galvanika
    доля_использования: 1.0
    # v9.56: контактное покрытие BeCu-контактов — гальваническое Sn/Au поверх Ni;
    # стандарт разъёмного производства: continuous electroplating stamped and
    # formed contacts (passive-components.eu; Samtec Connector Plating FAQs:
    # gold plating is common on Beryllium Copper contact systems).
    материалы_для_процесса:
      - материал: becu
        роль: покрываемый_контакт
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
    min: 1.5
    max: 3.2
    nominal: 1.62
  габариты_mm:
    l: 350
    w: 110
    h: 240
  выработка_энергии_W:
          min: 0
          max: 0
          nominal: 0
  выработка_тепла_W:
          min: 10
          max: 1000
          nominal: 100
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: 2026-11-03
дата_обновления: 2026-11-29
источник: web_search
источник_url: https://en.wikipedia.org/wiki/M320_Grenade_Launcher_Module
источник_дата: 2026-11-07
источник_разбора: веб-верификация
---
# Изделие: Гранатомёт M320

## Описание

M320 Grenade Launcher Module (GLM) — однозарядный 40×46mm SR навесной гранатомёт Heckler & Koch (производство H&K/Capco), заменивший M203 в ВС США с 2009 года. Модульная конструкция: устанавливается под ствол винтовок M4/M16 либо используется как самостоятельное оружие с выдвижным прикладом и встроенным красным точечным прицелом; существует версия с лазерным дальномером AN/PSQ-18A.

Полное наименование (как в CSV): `Гранатомёт M320`

## Технические характеристики

| Параметр | Значение | Источник |
|---|---|---|
| калибр | 40×46mm SR (LV) | Wikipedia M320 GLM |
| масса | 1.5 кг (infobox); 1.62 кг (базовая конфигурация); до 3.2 кг с прикладом/ПНВ | Wikipedia; обзор спецификаций 2024 |
| длина | 350 мм (ствол 280 мм) | Wikipedia |
| темп стрельбы | 5–7 выстр/мин | Warrior Lodge / SOFREP |
| начальная скорость гранаты | ~78 м/с (255 fps) | SOFREP |

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_granatomet_m320_core` — основной_элемент;
- `часть_granatomet_m320_housing` — корпус;
- `часть_granatomet_m320_connectors` — разъёмы;
- `часть_granatomet_m320_mounting` — крепёж.

## Используемые технологии

- `frezervanie_chpu` — фрезерование на ЧПУ: приёмник из Al 6061-T6, корпусные элементы разъёмов из BeCu C17200 (связь через `технологии_частей`)
- `anodirovanie` — чёрное твёрдое анодирование алюминиевого корпуса (MIL-A-8625 Type III) (связь через `технологии_частей`)
- `galvanika` — гальваническое покрытие BeCu-контактов (Sn/Au поверх Ni) (связь через `технологии_частей`)

## Используемые материалы

- `al_6061-t6` (форма: силовые_элементы_конструкций) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `al_6061-t6` (форма: корпуса_электроники) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `becu` (форма: разъёмы_и_контакты) → [`becu`](../../../материалы/becu.md)
- `al_6061-t6` (форма: крепёж_и_монтажные_плиты) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Принцип работы

Однозарядная схема с откидным стволом (перелом) и ударниковым УСМ двойного действия: граната 40×46mm SR подаётся вручную, пороховые газы метательного заряда разгоняют гранату до ~78 м/с; казённая часть запирается поворотом ствола относительно приёмника. Ручной/подствольный режимы реализуются съёмным прикладом и креплением на нижнюю планку винтовки.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Wikipedia: [M320 Grenade Launcher Module](https://en.wikipedia.org/wiki/M320_Grenade_Launcher_Module) — конструкция, масса/габариты, 40×46mm SR
- CAT-UXO: [M320 grenade launcher](https://cat-uxo.com/explosive-hazards/salw/m320-grenade-launcher) — состав: гранатомёт с нарезным стволом, прицел день/ночь, ЛДН
- Samtec Blog: [Connector Plating FAQs](https://blog.samtec.com/connector-plating-faqs) — gold plating is common on Beryllium Copper contact systems
- passive-components.eu: [Connector Materials and Processes](https://passive-components.eu/connector-materials-and-processes) — continuous electroplating of stamped and formed contacts (tin/silver/gold)
- AmTech: [Choosing Beryllium Copper for Metal Stamping: Springs & Connectors](https://www.amtech-amt.com/post/choosing-beryllium-copper-for-metal-stamping-springs-connectors) — BeCu contacts: stamping/machining, prototype through production
- Ditron: [Beryllium Copper Stamping Techniques for Components](https://ditroninc.com/beryllium-copper-stamping-electrical-connectors) — BeCu C172 формуемость и стойкость к релаксации напряжений

---


## Декомпозиция

```mermaid
graph TD
    izdelie_granatomet_m320["izdelie_granatomet_m320"]
    n1["часть_granatomet_m320_core"]
    izdelie_granatomet_m320 --> n1
    n2["часть_granatomet_m320_housing"]
    izdelie_granatomet_m320 --> n2
    n3["часть_granatomet_m320_connectors"]
    izdelie_granatomet_m320 --> n3
    n4["часть_granatomet_m320_mounting"]
    izdelie_granatomet_m320 --> n4
```
