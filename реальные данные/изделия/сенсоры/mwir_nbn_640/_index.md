---
id: izdelie_mwir_nbn_640
тип: изделие
категория: оптика
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части:
- часть_mwir_nbn_640_fpu_nbn
- часть_mwir_nbn_640_kriostat
- часть_mwir_nbn_640_mikrokriokuler
- часть_mwir_nbn_640_plata_elektroniki
- часть_mwir_nbn_640_germanievyi_obyektiv
- часть_mwir_nbn_640_korpus
материалы_частей:
- часть: часть_mwir_nbn_640_fpu_nbn
  материал: 7440-21-3
  форма: кремниевые кристаллы
  доля_массы: 0.08
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_mwir_nbn_640_kriostat
  материал: ss_aisi_304
  форма: тонкостенные корпуса
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_mwir_nbn_640_mikrokriokuler
  материал: spring_steel
  форма: плоские пружины
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: spring-steel-ototzhzhennyi
    обоснование_выбора: основной вариант материала spring_steel
    источник_обоснования: web_search
- часть: часть_mwir_nbn_640_plata_elektroniki
  материал: fr4
  форма: многослойные платы
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_mwir_nbn_640_germanievyi_obyektiv
  материал: 7440-56-4
  форма: сферические и асферические линзы
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: germanii_монокристаллический
    обоснование_выбора: основной вариант материала germanii
    источник_обоснования: web_search
- часть: часть_mwir_nbn_640_korpus
  материал: al_6061-t6
  форма: фрезерованные корпуса
  доля_массы: 0.12
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: кремниевые кристаллы
  суммарная_доля_массы: 0.08
  источники_частей:
  - часть_mwir_nbn_640_fpu_nbn
- материал: ss_aisi_304
  форма: тонкостенные корпуса
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_mwir_nbn_640_kriostat
- материал: spring_steel
  форма: плоские пружины
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_mwir_nbn_640_mikrokriokuler
- материал: fr4
  форма: многослойные платы
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_mwir_nbn_640_plata_elektroniki
- материал: 7440-56-4
  форма: сферические и асферические линзы
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_mwir_nbn_640_germanievyi_obyektiv
- материал: al_6061-t6
  форма: фрезерованные корпуса
  суммарная_доля_массы: 0.12
  источники_частей:
  - часть_mwir_nbn_640_korpus
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 100
    w: 100
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 2
наследуемые: {}
дополнительные:
  цена_usd: null
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.scd-infrared.com/products/hot-pelican-d-640; https://scdusa-ir.com/wp-content/uploads/2021/11/Hot-Pelican-D.pdf;
      https://www.scd-infrared.com/wp-content/uploads/2019/07/Pelican-D.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_mwir_nbn_640_fpu_nbn
  технология: mbe_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: КМОП ROIC
  - материал: ingaassb
    роль: фотоприёмный слой InAsSb
  - материал: 12064-03-8
    роль: подложка гетероструктуры
- часть: часть_mwir_nbn_640_fpu_nbn
  технология: indievaya_gibridizatsiya
  доля_использования: 1.0
- часть: часть_mwir_nbn_640_kriostat
  технология: ebw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: корпус дьюара и холодный палец
  - материал: 7440-56-4
    роль: входное окно и холодный фильтр
  - материал: al_6061-t6
    роль: холодный экран
- часть: часть_mwir_nbn_640_mikrokriokuler
  технология: soglasovanie_ktr
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: spring_steel
    роль: упругие подвесы
  - материал: 7440-50-8
    роль: обмотки двигателя
  - материал: ndfeb
    роль: магниты привода
  - материал: ss_aisi_304
    роль: цилиндро-поршневая группа
- часть: часть_mwir_nbn_640_mikrokriokuler
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
- часть: часть_mwir_nbn_640_plata_elektroniki
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: печатная плата
  - материал: 7440-21-3
    роль: процессор, FPGA, АЦП
  - материал: ceramic_mlcc
    роль: конденсаторы
  - материал: lead_free_solder
    роль: пайка
- часть: часть_mwir_nbn_640_germanievyi_obyektiv
  технология: almaznoe_tochenie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-56-4
    роль: линзы
  - материал: al_6061-t6
    роль: оправа
- часть: часть_mwir_nbn_640_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: корпус и тепловые дорожки
  - материал: ss_316l
    роль: крепёж
- часть: часть_mwir_nbn_640_korpus
  технология: anodirovanie
  доля_использования: 1.0
---

# Изделие: MWIR-камера на барьерных nBn/XBn фотоприёмниках 640×512 (класс HOT; эталонный детектор — SCD Hot Pelican-D 640 на InAsSb XBn, 150 К)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

MWIR-камера на барьерных nBn/XBn фотоприёмниках 640×512 (класс HOT; эталонный детектор — SCD Hot Pelican-D 640 на InAsSb XBn, 150 К). «MWIR nBn 640» — камера/фотоприёмный модуль на барьерных nBn (XBn) фотодиодах InAsSb/GaSb формата 640×512, работающих при повышенной температуре 150 К (технология HOT): вместо глубокого охлаждения до 77 К достаточно маломощного микрокриокулера. Ключевой серийный аналог — SCD Hot Pelican-D 640; HOT-камеры такого класса выпускают Sierra-Olympic (Ventus HOT) и Teledyne FLIR (Neutrino, HOT FPA). Поэлементной разбивки массы в открытых источниках нет — доли инженерная оценка по паспортным данным SCD.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 6 частей:

- `часть_mwir_nbn_640_fpu_nbn` — фотоприёмник;
- `часть_mwir_nbn_640_kriostat` — криостат;
- `часть_mwir_nbn_640_mikrokriokuler` — криокулер;
- `часть_mwir_nbn_640_plata_elektroniki` — плата_обработки;
- `часть_mwir_nbn_640_germanievyi_obyektiv` — объектив;
- `часть_mwir_nbn_640_korpus` — корпус;

## Используемые материалы

- `si` (форма: кремниевые кристаллы) → [`si`](../../../материалы/7440-21-3.md)
- `ss_aisi_304` (форма: тонкостенные корпуса) → [`ss_aisi_304`](../../../материалы/ss_aisi_304.md)
- `spring_steel` (форма: плоские пружины) → [`spring_steel`](../../../материалы/spring_steel.md)
- `fr4` (форма: многослойные платы) → [`fr4`](../../../материалы/fr4.md)
- `germanii` (форма: сферические и асферические линзы) → [`germanii`](../../../материалы/7440-56-4.md)
- `al_6061-t6` (форма: фрезерованные корпуса) → [`al_6061-t6`](../../../материалы/al_6061-t6.md)

## Используемые технологии

- [`almaznoe_tochenie`](../../../технологии/almaznoe_tochenie.md) — части: mwir_nbn_640_germanievyi_obyektiv
- [`anodirovanie`](../../../технологии/anodirovanie.md) — части: mwir_nbn_640_korpus
- [`ebw`](../../../технологии/ebw.md) — части: mwir_nbn_640_kriostat
- [`frezervanie_chpu`](../../../технологии/frezervanie_chpu.md) — части: mwir_nbn_640_korpus
- [`indievaya_gibridizatsiya`](../../../технологии/indievaya_gibridizatsiya.md) — части: mwir_nbn_640_fpu_nbn
- [`mbe_epitaksiya`](../../../технологии/mbe_epitaksiya.md) — части: mwir_nbn_640_fpu_nbn
- [`smd_montazh_oplavleniem`](../../../технологии/smd_montazh_oplavleniem.md) — части: mwir_nbn_640_plata_elektroniki
- [`soglasovanie_ktr`](../../../технологии/soglasovanie_ktr.md) — части: mwir_nbn_640_mikrokriokuler
- [`tokarnaya_obrabotka_chpu`](../../../технологии/tokarnaya_obrabotka_chpu.md) — части: mwir_nbn_640_mikrokriokuler

## Принцип работы

MWIR-камера на барьерных nBn/XBn фотоприёмниках 640×512 (класс HOT; эталонный детектор — SCD Hot Pelican-D 640 на InAsSb XBn, 150 К): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по данным SCD Hot Pelican-D 640: IDCA 650 г, длина 140 мм, криокулер 6 Вт, proximity-электроника 1,7 Вт, вариант дьюара 280 г (datasheet SCD); пропорции пересчитаны на канонические 0,5 кг с учётом меньшего криокулера для 150 К).

## Варианты реализации

- MWIR NBn 640 (nBn-детекторы) разных FOV.
- С криокулером интегрированным (IDCA).

## Источники

- SCD HOT Pelican-D 640 — XBn 640×512, 150 К, 650 г, кулер 6 Вт, электроника 1,7 Вт — https://www.scd-infrared.com/products/hot-pelican-d-640
- SCD Hot Pelican-D datasheet — XBn InAsSb, 150 K (scdusa-ir.com) — https://scdusa-ir.com/wp-content/uploads/2021/11/Hot-Pelican-D.pdf
- SCD Pelican-D datasheet — варианты 650 г / 280 г, спектр 3,6–4,2 мкм — https://www.scd-infrared.com/wp-content/uploads/2019/07/Pelican-D.pdf
- Teledyne — High Operating Temperature MWIR Photodetectors — https://www.teledynevisionsolutions.com/learn/learning-center/scientific-imaging/high-operating-temperature-mwir-photodetectors
- Sierra-Olympic — серия HOT MWIR-камер 640×512 (AUVSI) — https://www.auvsi.org/news/sierra-olympic-technologies-launches-high-operating-temperature-mwir-camera-series
- Laser Components — тенденции ФПУ: барьерные nBn/xBn структуры — https://lasercomponents.ru/blog/sovremennye-tendenczii-tehnicheskogo-razvitiya-fotopriyomnyh-ustrojstv-fpu-razlichnyh-spektralnyh-diapazonov

## Декомпозиция

```mermaid
graph TD
    izdelie_mwir_nbn_640["izdelie_mwir_nbn_640"]
    n1["часть_mwir_nbn_640_fpu_nbn"]
    izdelie_mwir_nbn_640 --> n1
    n2["часть_mwir_nbn_640_kriostat"]
    izdelie_mwir_nbn_640 --> n2
    n3["часть_mwir_nbn_640_mikrokriokuler"]
    izdelie_mwir_nbn_640 --> n3
    n4["часть_mwir_nbn_640_plata_elektroniki"]
    izdelie_mwir_nbn_640 --> n4
    n5["часть_mwir_nbn_640_germanievyi_obyektiv"]
    izdelie_mwir_nbn_640 --> n5
    n6["часть_mwir_nbn_640_korpus"]
    izdelie_mwir_nbn_640 --> n6
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
