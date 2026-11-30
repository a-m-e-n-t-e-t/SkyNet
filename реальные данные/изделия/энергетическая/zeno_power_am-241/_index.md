---
id: izdelie_zeno_power_am-241
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: энергетическая
подтип: радиоизотопный_генератор_Am241
стандарты:
- ISO 2919
исследовательская_группа: zeno_power
родитель: null
дочерние_части:
- часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom
- часть_zeno_power_am-241_isotope
- часть_zeno_power_am-241_thermocouples
- часть_zeno_power_am-241_shielding
материалы_частей:
- часть: часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom
  материал: al_6061-t6
  форма: несущие панели
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_zeno_power_am-241_isotope
  материал: pt
  форма: сварная капсула
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: pt-ototzhzhennyi
    обоснование_выбора: основной вариант материала pt
    источник_обоснования: web_search
- часть: часть_zeno_power_am-241_thermocouples
  материал: tungsten
  форма: прессованные блоки
  доля_массы: 0.28
  оптимальная_структура:
    вариант_id: w-splavlennyi
    обоснование_выбора: основной вариант материала tungsten
    источник_обоснования: web_search
- часть: часть_zeno_power_am-241_shielding
  материал: bi2te3
  форма: термоэлементы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: bi2te3-poli-kristallichesnyi
    обоснование_выбора: основной вариант материала bi2te3
    источник_обоснования: web_search
технологии_частей:
- часть: часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom
  технология: lbw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: радиатор и конструкция
  - материал: mo-pokrytie
    роль: тепловой тракт горячей зоны
  - материал: marm-247
    роль: высокотемпературная обвязка
- часть: часть_zeno_power_am-241_isotope
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: am-241
    роль: изотоп
  - материал: am241_oxide
    роль: окись AmO2-класс
  - материал: pt
    роль: капсула-барьер (Pt-класс (Pt-группа клэддинга) клэддинга)
- часть: часть_zeno_power_am-241_thermocouples
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: tungsten
    роль: гамма-экран
  - материал: rolled_homogeneous_armor
    роль: конструктивный экран
  - материал: b4c
    роль: нейтронный слой (B4C-класс)
- часть: часть_zeno_power_am-241_shielding
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: bi2te3
    роль: низкотемпературные ветви
  - материал: pbte_teg
    роль: высокотемпературные ветви
наследуемые_материалы:
- материал: al_6061-t6
  форма: несущие панели
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom
- материал: pt
  форма: сварная капсула
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_zeno_power_am-241_isotope
- материал: tungsten
  форма: прессованные блоки
  суммарная_доля_массы: 0.28
  источники_частей:
  - часть_zeno_power_am-241_thermocouples
- материал: bi2te3
  форма: термоэлементы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_zeno_power_am-241_shielding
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
  масса_kg: 2
  габариты_mm:
    l: 320
    w: 320
    h: 520
  выработка_энергии_W: 0.5
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  изотоп: Am-241
  T_жизни_лет: 432.2
  источник: Zeno Power Am-241 RRG
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://spacenews.com/zeno-power-secures-americium-241-supply-for-space-nuclear-batteries/;
  https://www.tricitiesbusinessnews.com/articles/4795-zeno-power; https://www.academia.edu/129839444/AMERICIUM_241_Radioisotope_Thermoelectric_Generator_Development_for_Space_Applications
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://spacenews.com/zeno-power-secures-americium-241-supply-for-space-nuclear-batteries/;
      https://www.tricitiesbusinessnews.com/articles/4795-zeno-power; https://www.academia.edu/129839444/AMERICIUM_241_Radioisotope_Thermoelectric_Generator_Development_for_Space_Applications
    дата: '2026-11-29'
  создано: *id001
  обновлено: '2026-11-29'
---

# Изделие: Zeno Power — коммерческий РИТЭГ на америции-241 (Am-241, T½ 432 года)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Zeno Power — коммерческий РИТЭГ на америции-241 (Am-241, T½ 432 года). Реальная разработка подтверждена: Zeno Power — первый коммерчески разработанный радиоизотопный тепловой источник (с PNNL — tricitiesbusinessnews); Am-241 поставляется Orano (spacenews), T½ 432 года для длительных миссий; Am-241-РИТЭГ ~0,75 Вт/кг для малых блоков (academia review). Заглушка «корпус» заменена конструкцией с теплоотводом — ключевой элемент энергетической установки.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom` — конструкция;
- `часть_zeno_power_am-241_isotope` — Am-241_источник;
- `часть_zeno_power_am-241_thermocouples` — термопары;
- `часть_zeno_power_am-241_shielding` — экранирование;

## Используемые материалы

- `al_6061-t6` (форма: несущие панели) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `pt` (форма: сварная капсула) → [`pt`](../../../материалы/pt.md)
- `tungsten` (форма: прессованные блоки) → [`tungsten`](../../../материалы/tungsten.md)
- `bi2te3` (форма: термоэлементы) → [`bi2te3`](../../../материалы/bi2te3.md)

## Принцип работы

Zeno Power — коммерческий РИТЭГ на америции-241 (Am-241, T½ 432 года): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 1 заглушки (корпус → теплоотводящий конструктив); существующие доли узлов (источник, экранирование, термопары) сохранены и сбалансированы).

## Источники

- SpaceNews — Zeno Power secures Am-241 supply (Orano) — https://spacenews.com/zeno-power-secures-americium-241-supply-for-space-nuclear-batteries/
- Tri-Cities — Zeno Power + PNNL: первый коммерческий radioisotope heat source — https://www.tricitiesbusinessnews.com/articles/4795-zeno-power
- Academia — Am-241 RTG Development (~0,75 Вт/кг малых блоков) — https://www.academia.edu/129839444/AMERICIUM_241_Radioisotope_Thermoelectric_Generator_Development_for_Space_Applications

## Декомпозиция

```mermaid
graph TD
    izdelie_zeno_power_am-241["izdelie_zeno_power_am-241"]
    n1["часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom"]
    izdelie_zeno_power_am-241 --> n1
    n2["часть_zeno_power_am-241_isotope"]
    izdelie_zeno_power_am-241 --> n2
    n3["часть_zeno_power_am-241_thermocouples"]
    izdelie_zeno_power_am-241 --> n3
    n4["часть_zeno_power_am-241_shielding"]
    izdelie_zeno_power_am-241 --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
