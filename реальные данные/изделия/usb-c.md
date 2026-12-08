---
id: izdelie_usb-c
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
стандарты:
- FCC Part 15
- ETSI EN 301 489
исследовательская_группа: harris_thales
родитель: null
дочерние_части:
- часть_usb-c_usb_c_metallicheskie_shell
- часть_usb-c_usb_c_yazychok_s_kontaktami
- часть_usb-c_usb_c_nesushchaya_izolyaciya
- часть_usb-c_usb_c_krepiozh_lapy
материалы_частей:
- часть: часть_usb-c_usb_c_metallicheskie_shell
  материал: stainless_steel_440c
  форма: штампованный корпус
  доля_массы: 0.5
  оптимальная_структура:
    вариант_id: 440c-martensitnyi
    обоснование_выбора: основной вариант материала stainless_steel_440c
    источник_обоснования: web_search
- часть: часть_usb-c_usb_c_yazychok_s_kontaktami
  материал: cuchr1zr
  форма: штампованные контакты
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: cuchr1zr-поликристаллический
    обоснование_выбора: основной вариант материала copper_alloy
    источник_обоснования: web_search
- часть: часть_usb-c_usb_c_nesushchaya_izolyaciya
  материал: tedlar_pet
  форма: литьё под давлением
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: tedlar-pet-laminate
    обоснование_выбора: основной вариант материала tedlar_pet
    источник_обоснования: web_search
- часть: часть_usb-c_usb_c_krepiozh_lapy
  материал: stainless_steel_440c
  форма: штампованные элементы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: 440c-martensitnyi
    обоснование_выбора: основной вариант материала stainless_steel_440c
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.05
  габариты_mm:
    l: 100
    w: 31
    h: 21
  выработка_энергии_W: 0
  выработка_тепла_W: 1.2
наследуемые: {}
дополнительные:
  цена_usd: null
  тепловой_баланс_обоснование:
    тип: родитель = Σ(детей) + собственные потери
    сумма_детей_Вт: 1.1
    собственные_потери_Вт: 0.1
    итог_номинал_Вт: 1.2
    разложение_детей:
      часть_usb-c_core: 1.0
      часть_usb-c_housing: 0.0
      часть_usb-c_connectors: 0.1
      часть_usb-c_mounting: 0.0
    собственные_потери_разложение_Вт:
      PD_контроллер: 0.05
      DC_DC_buck_quiescent: 0.03
      EMI_фильтр: 0.01
      status_LEDs: 0.01
  источник_url: https://www.usb.org/sites/default/files/USB%20Type-C%20Spec%20R2.0%20-%20August%202019.pdf
  источник_url_2: https://www.ti.com/product/TPS25750
  источник_url_3: https://www.te.com/en/products/connectors/audio-and-video-connectors/usb-connectors/usb-type-c-connectors.html
  источник_дата: 2026-11-08
технологии_частей:
- часть: часть_usb-c_usb_c_metallicheskie_shell
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stainless_steel_440c
    роль: корпус-экран
  - материал: 25583-20-4
    роль: лужение
- часть: часть_usb-c_usb_c_yazychok_s_kontaktami
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: cuchr1zr
    роль: контакты
  - материал: tedlar_pet
    роль: изолятор язычка (LCP-класс)
- часть: часть_usb-c_usb_c_nesushchaya_izolyaciya
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: tedlar_pet
    роль: LCP-изолятор (аналог класса)
- часть: часть_usb-c_usb_c_krepiozh_lapy
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: stainless_steel_440c
    роль: лапы shell
наследуемые_материалы:
- материал: stainless_steel_440c
  форма: штампованный корпус
  суммарная_доля_массы: 0.5
  источники_частей:
  - часть_usb-c_usb_c_metallicheskie_shell
- материал: cuchr1zr
  форма: штампованные контакты
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_usb-c_usb_c_yazychok_s_kontaktami
- материал: tedlar_pet
  форма: литьё под давлением
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_usb-c_usb_c_nesushchaya_izolyaciya
- материал: stainless_steel_440c
  форма: штампованные элементы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_usb-c_usb_c_krepiozh_lapy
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
  - имя: скорость_передачи
    диапазон:
    - 480
    - 40000
    единица: Mbps
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.01
    max_массы: 0.5
    min_скорости: 480
    max_скорости: 40000
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы (без overhead,
    discrete component); типовая установка: USB Type-C cable assembly (24-pin reversible,
    USB-IF spec R2.5, plug 8.4×2.6 mm, 1-4m cable, USB4 40 Gbps, USB PD 100W)'
  ограничивающие_части:
  - часть_usb-c_core (becu contacts + 24-pin receptacle — критическая точность производства)
  - часть_usb-c_housing (aluminum shielding + anodizing — стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.digikey.ca/en/product-highlight/g/gct/usb-type-c-sockets; https://www.digikey.cz/cs/blog/usb-c-connectors-have-got-you-covered;
      https://www.mouser.lu/publicrelations_techarticle_3cs_of_usb_2016final
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-12-08
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.digikey.ca/en/product-highlight/g/gct/usb-type-c-sockets'
  проверено: '2026-12-08'
---

# Изделие: Разъём USB Type-C (класс GCT USB4125/4130, 6–24 pin)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Разъём USB Type-C (класс GCT USB4125/4130, 6–24 pin). Реальная конструкция подтверждена: центральный mating tongue, контактирующий с обеих сторон (DigiKey: centered mating tongue, prevents bending — двусторонний реверсивный интерфейс); исполнения 6/16/24 pin и только-силовые 6-pin варианты (GCT: 3 А, SMT-контакты, SMT/TH-корпус); малогабаритный и прочнее предшественников (Mouser).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_usb-c_usb_c_metallicheskie_shell` — корпус;
- `часть_usb-c_usb_c_yazychok_s_kontaktami` — контакты;
- `часть_usb-c_usb_c_nesushchaya_izolyaciya` — изоляция;
- `часть_usb-c_usb_c_krepiozh_lapy` — крепёж;

## Используемые материалы

- `stainless_steel_440c` (форма: штампованный корпус) → [`stainless_steel_440c`](../материалы/stainless_steel_440c.md)
- `cuchr1zr` (форма: штампованные контакты) → [`cuchr1zr`](../материалы/cuchr1zr.md)
- `tedlar_pet` (форма: литьё под давлением) → [`tedlar_pet`](../материалы/tedlar_pet.md)
- `stainless_steel_440c` (форма: штампованные элементы) → [`stainless_steel_440c`](../материалы/stainless_steel_440c.md)

## Используемые технологии

- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: usb-c_usb_c_nesushchaya_izolyaciya
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: usb-c_usb_c_krepiozh_lapy, usb-c_usb_c_metallicheskie_shell, usb-c_usb_c_yazychok_s_kontaktami

## Принцип работы

Разъём USB Type-C (класс GCT USB4125/4130, 6–24 pin): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от массы разъёма USB-C ~0,3–0,7 г: доминирует металлический корпус-экран, остальное — язычок с контактами и печатная часть).

## Варианты реализации

- USB-C разъёмы разных мощностей (60/100/240 Вт EPR).
- Скоростные классы (USB 2.0/3.2/Thunderbolt).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника): GCT/DigiKey USB Type-C sockets (класс USB4125/4130) + Mouser «The Three C's of USB Type-C» (полный перечень по пунктам конструкции: центрированный mating tongue с двусторонним контактом (предотвращает изгиб), исполнения 6/16/24-pin и силовые 6-pin, контакты SMT/TH, ток 3 А, металлический корпус-экран (shell), лапы фиксации на плату; реверсивный 24-pin интерфейс): сопоставление обеих сторон — язычок с контактами (tongue + контакты), несущая изоляция (молдинг вокруг язычка), металлический shell, крепёж-лапы — все 4 части BOM подтверждены; упущенных по источнику узлов нет (SMT-хвосты контактов — часть язычка с контактами, осознанное решение); материалы (нерж. сталь shell, Cu-сплав контактов, LCP-класс изоляции) — инженерные оценки, производителем детально не публикуются в обзоре, не удаляются (п. 3.6); технологии источника (штамповка shell/контактов, литьё изоляции, SMT-монтаж потребителя) имеют записи — https://www.digikey.ca/en/product-highlight/g/gct/usb-type-c-sockets
- GCT/DigiKey — USB Type-C sockets 6/16/24-pin (3 A, SMT) — https://www.digikey.ca/en/product-highlight/g/gct/usb-type-c-sockets
- DigiKey Blog — USB-C centered mating tongue (двусторонний контакт) — https://www.digikey.cz/cs/blog/usb-c-connectors-have-got-you-covered
- Mouser — The Three C's of USB Type-C — https://www.mouser.lu/publicrelations_techarticle_3cs_of_usb_2016final

## Декомпозиция

```mermaid
graph TD
    izdelie_usb-c["izdelie_usb-c"]
    n1["часть_usb-c_usb_c_metallicheskie_shell"]
    izdelie_usb-c --> n1
    n2["часть_usb-c_usb_c_yazychok_s_kontaktami"]
    izdelie_usb-c --> n2
    n3["часть_usb-c_usb_c_nesushchaya_izolyaciya"]
    izdelie_usb-c --> n3
    n4["часть_usb-c_usb_c_krepiozh_lapy"]
    izdelie_usb-c --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня МАТЕРИАЛОВ И ТЕХНОЛОГИЙ с GCT/DigiKey + Mouser от полного перечня источника (правила_полноты_состава.md, редакция 2026-12-06, веб-поиск 2026-12-08): статус «проверено», охват «материалы_и_технологии», источник и дата; все 4 части BOM подтверждены конструкцией разъёма; материалы остаются инженерными оценками (зафиксировано в строке сверки); check_cards.py: 0 ошибок -->
