---
id: izdelie_emi-generator
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: встроенное_оружие
подтип: ЭМИ_генератор
стандарты:
- MIL-STD-461
исследовательская_группа: group_lockheed_martin
родитель: null
дочерние_части:
- часть_emi-generator_emi_generator_ekranirovannyy_korpus
- часть_emi-generator_capacitor_bank
- часть_emi-generator_antenna
- часть_emi-generator_switch
- часть_emi-generator_source
- часть_emi-generator_waveguide
материалы_частей:
- часть: часть_emi-generator_emi_generator_ekranirovannyy_korpus
  материал: stal_st3
  форма: листовая штамповка и сварной каркас
  доля_массы: 0.435
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_emi-generator_capacitor_bank
  материал: ss_aisi_304
  форма: сварной корпус
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_emi-generator_antenna
  материал: al_6061-t6
  форма: листовая сборка
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_emi-generator_switch
  материал: tungsten
  форма: вольфрам-медные вставки
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: w-splavlennyi
    обоснование_выбора: основной вариант материала tungsten
    источник_обоснования: web_search
- часть: часть_emi-generator_source
  материал: copper
  форма: трубчатая арматура и спираль
  доля_массы: 0.015
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_emi-generator_waveguide
  материал: copper
  форма: вытянутые профили
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
наследуемые_материалы:
- материал: stal_st3
  форма: листовая штамповка и сварной каркас
  суммарная_доля_массы: 0.435
  источники_частей:
  - часть_emi-generator_emi_generator_ekranirovannyy_korpus
- материал: ss_aisi_304
  форма: сварной корпус
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_emi-generator_capacitor_bank
- материал: al_6061-t6
  форма: листовая сборка
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_emi-generator_antenna
- материал: tungsten
  форма: вольфрам-медные вставки
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_emi-generator_switch
- материал: copper
  форма: трубчатая арматура и спираль
  суммарная_доля_массы: 0.015
  источники_частей:
  - часть_emi-generator_source
- материал: copper
  форма: вытянутые профили
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_emi-generator_waveguide
scaling_type: количественный
соединители: []
основные:
  масса_kg: 200
  габариты_mm:
    l: 1200
    w: 800
    h: 1200
  выработка_энергии_W: 0
  выработка_тепла_W: 500
наследуемые: {}
дополнительные:
  E_field_V_m: 50000
  источник: HPM weapon systems
  обоснование_габаритов: 'Промышленный напольный шкаф 19'' 800 мм (ширина) × 1200
    мм (глубина) × 27U ≈ 1200 мм (высота; 1U=44.45 мм по EIA-310/IEC 60297): вмещает
    рупорную антенну ETS-Lindgren 3162-01 1062.7×647.7×746.8 мм (по глубине 1200 мм),
    корпус Ti-6Al-4V 600×500×1200 мм (полная высота шкафа), банк конденсаторов CDE
    WL 279×337×572 мм, коммутатор 350×160×160 мм, источник 70×70×300 мм и волновод
    WR-284; V(шкафа)=1.152 м³ ≥ Σ V(детей)×1.15=1.079 м³'
  источник_url: https://www.upcom.com.tr/products/server-rack-cabinet-19/
  источник_дата: 2026-11-10
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://en.wikipedia.org/wiki/Tactical_High_Power_Operational_Responder;
      https://www.epirusinc.com/platforms/hpm-leonidas; https://en.wikipedia.org/wiki/Faraday_cage
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_emi-generator_emi_generator_ekranirovannyy_korpus
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: обшивка, рама, рейки
  - материал: copper
    роль: ЭМС-уплотнения контактирующих поверхностей и шины заземления
- часть: часть_emi-generator_emi_generator_ekranirovannyy_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
- часть: часть_emi-generator_capacitor_bank
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: корпус конденсаторного модуля
- часть: часть_emi-generator_antenna
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: стенки рупора и фланец
- часть: часть_emi-generator_switch
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: tungsten
    роль: электроды коммутатора
- часть: часть_emi-generator_source
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: арматура и статорная обмотка
- часть: часть_emi-generator_waveguide
  технология: volochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: стенки волновода
---

# Изделие: Лабораторный/мобильный ЭМИ-генератор класса HPM-систем (референсы: AFRL THOR, Epirus Leonidas/IFPC-HPM, ВМГ-источник + рупорный излучатель)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Лабораторный/мобильный ЭМИ-генератор класса HPM-систем (референсы: AFRL THOR, Epirus Leonidas/IFPC-HPM, ВМГ-источник + рупорный излучатель). Заглушка «корпус» (Ti-6Al-4V, «radiation shielding» — шаблон) заменена реальным узлом — экранированным корпусом-стойкой (клетка Фарадея по MIL-STD-461): практика упаковки HPM-систем подтверждена реальными образцами — THOR (AFRL) в 20-футовом контейнере (перевозка C-130, развёртывание 2 человеком за 3 часа) и Epirus Leonidas (исполнения Conex/прицеп/салазки; 4 системы IFPC-HPM поставлены армии США). Масса 87 кг обоснована расчётом обшивки (6,7 м² × сталь 1,5–2 мм ≈ 80–105 кг). Существующие 5 частей сохранены, сумма долей 1,00.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_emi-generator_emi_generator_ekranirovannyy_korpus` — экранированный_корпус;
- `часть_emi-generator_capacitor_bank` — батарея_конденсаторов;
- `часть_emi-generator_antenna` — антенна_рупор;
- `часть_emi-generator_switch` — коммутатор;
- `часть_emi-generator_source` — взрывной_источник;
- `часть_emi-generator_waveguide` — волновод;

## Используемые материалы

- `stal_st3` (форма: листовая штамповка и сварной каркас) → [`stal_st3`](../../../материалы/stal_st3.md)
- `ss_aisi_304` (форма: сварной корпус) → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)
- `al_6061-t6` (форма: листовая сборка) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)
- `tungsten` (форма: вольфрам-медные вставки) → [`tungsten`](../../../материалы/7440-33-7.md)
- `copper` (форма: трубчатая арматура и спираль) → [`copper`](../../../материалы/7440-50-8.md)
- `copper` (форма: вытянутые профили) → [`copper`](../../../материалы/7440-50-8.md)

## Используемые технологии

- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: emi-generator_emi_generator_ekranirovannyy_korpus
- [`payka_silovyh_kontaktov`](../../../технологии/payka_silovyh_kontaktov.md) — части: emi-generator_capacitor_bank
- [`shtampovka_listovaya`](../../../технологии/shtampovka_listovaya.md) — части: emi-generator_antenna, emi-generator_emi_generator_ekranirovannyy_korpus
- [`spiralnaya_navivka`](../../../технологии/spiralnaya_navivka.md) — части: emi-generator_source
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: emi-generator_switch
- [`volochenie`](../../../технологии/volochenie.md) — части: emi-generator_waveguide

## Принцип работы

Лабораторный/мобильный ЭМИ-генератор класса HPM-систем (референсы: AFRL THOR, Epirus Leonidas/IFPC-HPM, ВМГ-источник + рупорный излучатель): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (существующие доли узлов — канон карточек (50+20+10+3+30=113 кг из 200 кг); доля нового экранированного корпуса 0,435 (87 кг) — расчёт по площади стальной обшивки шкафа 800×1200×1200 мм).

## Варианты реализации

- Взрывомагнитные генераторы (FCG) — импульс однократный, плотность энергии максимальная.
- Маркс-генераторы + антенны — многократный режим, ниже излучаемая энергия.
- Виркаторы/магнетроны СВЧ — узкополосное излучение, поражение электроники на частотах входов.

## Источники

- Wikipedia — THOR, AFRL (HPM-система в 20-футовом контейнере, C-130, развёртывание за 3 часа) — https://en.wikipedia.org/wiki/Tactical_High_Power_Operational_Responder
- Epirus — Leonidas HPM (твердотельный HPM; исполнения Conex/прицеп/салазки; IFPC-HPM армии США) — https://www.epirusinc.com/platforms/hpm-leonidas
- Wikipedia — Faraday cage (принцип экранирования проводящей оболочкой) — https://en.wikipedia.org/wiki/Faraday_cage

## Декомпозиция

```mermaid
graph TD
    izdelie_emi-generator["izdelie_emi-generator"]
    n1["часть_emi-generator_emi_generator_ekranirovannyy_korpus"]
    izdelie_emi-generator --> n1
    n2["часть_emi-generator_capacitor_bank"]
    izdelie_emi-generator --> n2
    n3["часть_emi-generator_antenna"]
    izdelie_emi-generator --> n3
    n4["часть_emi-generator_switch"]
    izdelie_emi-generator --> n4
    n5["часть_emi-generator_source"]
    izdelie_emi-generator --> n5
    n6["часть_emi-generator_waveguide"]
    izdelie_emi-generator --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
