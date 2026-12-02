---
id: izdelie_SkyNet-HKAerial
тип: реализация_модели
базовая_модель: SkyNet-HKAerial
используемые_технологии: [ebw, investement_casting_superalloy, frezervanie_chpu]
используемые_материалы: [ti-6al-4v, inconel_718, tungsten_alloy, al_6061-t6]
основные:
  масса_kg: 10000.0
  размах_m: 27.0
наследуемые: {}
дополнительные:
  соответствующая_модель: SkyNet-HKAerial
  канон_источник: фантастические данные/модели/hk_aerial.md
предок: material_ti-6al-4v
улучшения:
- тип: замена_материала
  что: 'листовой/прутковый прокат Ti-6Al-4V Grade 5 (ASTM B265/AMS 4911) → фюзеляж
    HK-Aerial (высотный штурмовик Skynet, размах 25-30 m, масса 8-12 т): 7 сегментов
    — фюзеляж (ti-6al-4v), 2× двигатель (inconel_718), сенсоры, плазма-пушка (tungsten_alloy),
    навигация, связь, крылья'
  причина: 'canon: HK-Aerial — Hunter-Killer Aerial, тяжёлый боевой корабль Skynet
    (Terminator Salvation, 2009); реальный прототип Boeing AH-64 Apache (8.2 т, размах
    14.6 m) + Northrop Grumman RQ-4 Global Hawk (14.6 т, размах 39.9 m); ti-6al-4v
    для аэрокосмического фюзеляжа (Boeing 787), inconel_718 для газотурбинных двигателей
    (GE Aviation), tungsten_alloy для плазма-пушки (canon)'
  источник: web_search
- тип: добавление_технологии
  что: 'плазма-пушка (часть_hk_aerial_плазма_пушка, tungsten_alloy, доля 0.0469) —
    встроенное оружие под фюзеляжем; реальный аналог: Boeing HELWS 10 kW лазер (2024)'
  причина: 'canon: HK-Aerial вооружён плазменной пушкой для уничтожения наземных целей
    (terminator.fandom.com/wiki/HK-Aerial); tungsten_alloy (W-Ni-Fe, ρ=18.5 g/cm³,
    ASTM B777) — реальный радиационный/тепловой экран'
  источник: web_search
real_check:
  статус: требует_проверки
  метод: 'canon-спецификации HK-Aerial (Terminator franchise, результаты/модели/hk_aerial/фантастическая
    реализация/_index.md, terminator.fandom.com/wiki/HK-Aerial): Hunter-Killer Aerial,
    тяжёлый боевой корабль Skynet, размах 25-30 m, масса 8-12 т, ti-6al-4v фюзеляж,
    inconel_718 двигатели, tungsten_alloy плазма-пушка; real-верификация: ti-6al-4v
    (Boeing 787 фюзеляж, ASTM B265), inconel_718 (GE Aviation GEnx турбины, AMS 5662),
    tungsten_alloy (ASTM B777); реальный прототип Boeing AH-64 Apache + Northrop Grumman
    RQ-4 Global Hawk; плазма-пушка — canon-декларация, real_check требует_проверки'
  физические_пределы_соблюдены:
  - 'Масса HK-Aerial 10 т реалистична для боевого БПЛА: фюзеляж ti-6al-4v 4000 kg
    (40%) + двигатели inconel_718 1596 kg (16%) + плазма-пушка 469 kg (4.7%) + остальные
    ~4000 kg (40%)'
  - Удельная прочность ti-6al-4v (214 кН·м/кг) — стандарт для аэрокосмических фюзеляжей
    (Boeing 787, Airbus A350)
  - inconel_718 (AMS 5662, T_плав=1260 °C) — реальный суперсплав для газотурбинных
    двигателей (GE GEnx, Rolls-Royce Trent XWB)
  - tungsten_alloy W-Ni-Fe (ρ=18.5 g/cm³, ASTM B777) — реальный материал для баллистических
    пенетраторов и радиационной защиты
  - 'Плазма-пушка на борту БПЛА — real_check требует_проверки: реальный Boeing HELWS
    (10 kW лазер, 2024) требует 30+ kW электрической мощности, что сложно для воздушного
    носителя'
  - Размах 25-30 m и масса 10 т — близко к Global Hawk (14.6 т, 39.9 m размах), но
    канон-декларация Skynet более компактна
метаданные:
  версия_схемы: 11.0
  версия: ии-улучшенная
  статус_реальности: real
  доступность: ии_проект
  статус: извлечено
  ии_перепроектирован: да
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/HK-Aerial
    дата: '2026-11-11'
  создано: '2026-11-03'
  обновлено: '2026-11-11'
---



# Изделие-обёртка: SkyNet-HKAerial

## Описание

Wrapper-изделие для модели `SkyNet-HKAerial` (тип: воздушный, подсистема: каркас).

Создано для поддержки декомпозиции: дочерние части (часть_*) ссылаются на
этот id как на родителя. Сама модель остаётся в фантастические данные/модели/.

## Декомпозиция

```mermaid
graph TD
    HKAerial["SkyNet-HKAerial"]
    hk_aerial_фюзеляж["часть_hk_aerial_фюзеляж"]
    HKAerial --> hk_aerial_фюзеляж
    hk_aerial_двигатель_левый["часть_hk_aerial_двигатель_левый"]
    HKAerial --> hk_aerial_двигатель_левый
    HKAerial --> hk_aerial_двигатель_правы
    hk_aerial_сенсоры["часть_hk_aerial_сенсоры"]
    HKAerial --> hk_aerial_сенсоры
    hk_aerial_плазма_пушка["часть_hk_aerial_плазма_пушка"]
    HKAerial --> hk_aerial_плазма_пушка
    hk_aerial_навигация["часть_hk_aerial_навигация"]
    HKAerial --> hk_aerial_навигация
    hk_aerial_связь["часть_hk_aerial_связь"]
    HKAerial --> hk_aerial_связь
    hk_aerial_крылья["часть_hk_aerial_крылья"]
    HKAerial --> hk_aerial_крылья
```

## Состав

Дочерние части:
- `часть_hk_aerial_фюзеляж`
- `часть_hk_aerial_двигатель_левый`
- `часть_hk_aerial_сенсоры`
- `часть_hk_aerial_плазма_пушка`
- `часть_hk_aerial_навигация`
- `часть_hk_aerial_связь`
- `часть_hk_aerial_крылья`

## Связанная модель

- [`SkyNet-HKAerial`](../../../../фантастические данные/модели/hk_aerial.md) — модель SkyNet

## Источники

- Wrapper-изделие создано автоматически (2026-11-03) для поддержки декомпозиции
