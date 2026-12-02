---
id: izdelie_coilgun
тип: изделие
категория: энергетика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: встроенное_оружие
подтип: электромагнитный_ускоритель
стандарты: []
исследовательская_группа: group_sandia_labs
родитель: null
дочерние_части:
- часть_coilgun_silovaya_konstruktsiya
- часть_coilgun_coil
- часть_coilgun_capacitor_bank
- часть_coilgun_barrel
- часть_coilgun_switch
- часть_coilgun_projectile
материалы_частей:
- часть: часть_coilgun_silovaya_konstruktsiya
  материал: stal_st3
  форма: прокат и сварные узлы
  доля_массы: 0.27
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
- часть: часть_coilgun_coil
  материал: copper
  форма: полый медный проводник
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_coilgun_capacitor_bank
  материал: aluminum_electrolytic
  форма: screw-terminal электролиты
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: screw-terminal-450v
    обоснование_выбора: основной вариант материала aluminum_electrolytic
    источник_обоснования: web_search
- часть: часть_coilgun_barrel
  материал: becu
  форма: профили из бериллиевой меди
  доля_массы: 0.09
  оптимальная_структура:
    вариант_id: becu-tb-polikristallichesnyi
    обоснование_выбора: основной вариант материала becu
    источник_обоснования: web_search
- часть: часть_coilgun_switch
  материал: copper
  форма: шинная сборка
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_coilgun_projectile
  материал: stal_st3
  форма: точёный цилиндр
  доля_массы: 0.01
  оптимальная_структура:
    вариант_id: st3-ferrito-perlitnyi
    обоснование_выбора: основной вариант материала stal_st3
    источник_обоснования: web_search
наследуемые_материалы:
- материал: stal_st3
  форма: прокат и сварные узлы
  суммарная_доля_массы: 0.27
  источники_частей:
  - часть_coilgun_silovaya_konstruktsiya
- материал: copper
  форма: полый медный проводник
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_coilgun_coil
- материал: aluminum_electrolytic
  форма: screw-terminal электролиты
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_coilgun_capacitor_bank
- материал: becu
  форма: профили из бериллиевой меди
  суммарная_доля_массы: 0.09
  источники_частей:
  - часть_coilgun_barrel
- материал: copper
  форма: шинная сборка
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_coilgun_switch
- материал: stal_st3
  форма: точёный цилиндр
  суммарная_доля_массы: 0.01
  источники_частей:
  - часть_coilgun_projectile
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1000
  габариты_mm:
    l: 5000
    w: 1000
    h: 1500
  выработка_энергии_W: 0
  выработка_тепла_W: 1000
наследуемые: {}
дополнительные:
  V_снаряд_км_с: 3
  источник: Sandia coilgun research
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.osti.gov/biblio/809122; https://www.osti.gov/biblio/918254; https://en.wikipedia.org/wiki/Railgun
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
технологии_частей:
- часть: часть_coilgun_silovaya_konstruktsiya
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: рама, опорные фланцы, стяжные шпильки
  - материал: fr4
    роль: изоляционные обоймы и диэлектрические фланцы катушек (G-10)
  - материал: epoxy
    роль: склейка пакетов и заливка зон крепления
- часть: часть_coilgun_silovaya_konstruktsiya
  технология: shtampovka_listovaya
  доля_использования: 1.0
- часть: часть_coilgun_coil
  технология: spiralnaya_navivka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обмотка ступени
- часть: часть_coilgun_capacitor_bank
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: aluminum_electrolytic
    роль: накопительные конденсаторы
- часть: часть_coilgun_barrel
  технология: volochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: becu
    роль: токопроводящие рельсы
- часть: часть_coilgun_switch
  технология: payka_silovyh_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: силовые шины и охладители
  - материал: al_6061-t6
    роль: корпус и изоляционные каркасы
- часть: часть_coilgun_projectile
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stal_st3
    роль: сердечник снаряда
---

# Изделие: Индукционный электромагнитный ускоритель класса Sandia coilgun (многоступенчатый coilgun); рельсовый референс — морская программа EMRG (NSWC Dahlgren, 8–32 МДж)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Индукционный электромагнитный ускоритель класса Sandia coilgun (многоступенчатый coilgun); рельсовый референс — морская программа EMRG (NSWC Dahlgren, 8–32 МДж). Заглушка «корпус» (Ti-6Al-4V, «radiation shielding» — шаблон без смысла для ускорителя) заменена реальным узлом — силовой несущей конструкцией ствола: по данным Sandia (код SLINGSHOT, OSTI) coilgun — последовательность катушек вокруг канала; по Kaye и Mann (OSTI, 2003) катушки 50-мм ускорителя испытываются нагрузками снаряда 236 г до 2 км/с; по Wikipedia Railgun рельсы при МА-токах расталкиваются и требуют жёсткого закрепления (EMRG Dahlgren: 8 МДж / снаряд 3,2 кг в 2006, прототип BAE 32 МДж в 2007, выстрел 10,64 МДж при 2520 м/с в 2008). Существующие 5 частей сохранены, доли пересчитаны и дают в сумме 1,00.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_coilgun_silovaya_konstruktsiya` — несущая_конструкция;
- `часть_coilgun_coil` — катушка;
- `часть_coilgun_capacitor_bank` — батарея_конденсаторов;
- `часть_coilgun_barrel` — ствол;
- `часть_coilgun_switch` — коммутатор;
- `часть_coilgun_projectile` — снаряд;

## Используемые материалы

- `stal_st3` (форма: прокат и сварные узлы) → [`stal_st3`](../../../материалы/stal_st3.md)
- `copper` (форма: полый медный проводник) → [`copper`](../../../материалы/copper.md)
- `aluminum_electrolytic` (форма: screw-terminal электролиты) → [`aluminum_electrolytic`](../../../материалы/aluminum_electrolytic.md)
- `becu` (форма: профили из бериллиевой меди) → [`becu`](../../../материалы/becu.md)
- `copper` (форма: шинная сборка) → [`copper`](../../../материалы/copper.md)
- `stal_st3` (форма: точёный цилиндр) → [`stal_st3`](../../../материалы/stal_st3.md)

## Используемые технологии

- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: coilgun_silovaya_konstruktsiya
- [`payka_silovyh_kontaktov`](../../../технологии/payka_silovyh_kontaktov.md) — части: coilgun_capacitor_bank, coilgun_switch
- [`shtampovka_listovaya`](../../../технологии/shtampovka_listovaya.md) — части: coilgun_silovaya_konstruktsiya
- [`spiralnaya_navivka`](../../../технологии/spiralnaya_navivka.md) — части: coilgun_coil
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: coilgun_projectile
- [`volochenie`](../../../технологии/volochenie.md) — части: coilgun_barrel

## Принцип работы

Индукционный электромагнитный ускоритель класса Sandia coilgun (многоступенчатый coilgun); рельсовый референс — морская программа EMRG (NSWC Dahlgren, 8–32 МДж): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (существующие доли узлов — канон карточек (сумма масс 730 кг из 1000 кг); доля новой силовой конструкции 0,27 — инженерная оценка рамы 5 м с обоймами (270 кг)).

## Источники

- OSTI — SLINGSHOT: A Coilgun Design Code (Sandia, Marder, 2001) — архитектура: последовательность катушек вокруг канала — https://www.osti.gov/biblio/809122
- OSTI — Reliability data to improve high magnetic field coil design for high velocity coilguns (Kaye, Mann, 2003) — https://www.osti.gov/biblio/918254
- Wikipedia — Railgun (EMRG: 8 МДж Dahlgren 2006, BAE 32 МДж 2007, 10,64 МДж @ 2520 м/с 2008; жёсткое закрепление рельсов) — https://en.wikipedia.org/wiki/Railgun

## Декомпозиция

```mermaid
graph TD
    izdelie_coilgun["izdelie_coilgun"]
    n1["часть_coilgun_silovaya_konstruktsiya"]
    izdelie_coilgun --> n1
    n2["часть_coilgun_coil"]
    izdelie_coilgun --> n2
    n3["часть_coilgun_capacitor_bank"]
    izdelie_coilgun --> n3
    n4["часть_coilgun_barrel"]
    izdelie_coilgun --> n4
    n5["часть_coilgun_switch"]
    izdelie_coilgun --> n5
    n6["часть_coilgun_projectile"]
    izdelie_coilgun --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
