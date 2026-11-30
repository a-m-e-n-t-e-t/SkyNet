---
id: izdelie_polyimide_fpc
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: прочее
стандарты:
- ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_polyimide_fpc_base_filmy
- часть_polyimide_fpc_mednye_sloi
- часть_polyimide_fpc_coverlay
- часть_polyimide_fpc_kontakty_usiliteli
материалы_частей:
- часть: часть_polyimide_fpc_base_filmy
  материал: poliimid
  форма: плёнка
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: pi-amorfnyi-plenka
    обоснование_выбора: основной вариант материала poliimid
    источник_обоснования: web_search
- часть: часть_polyimide_fpc_mednye_sloi
  материал: copper
  форма: фольга
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_polyimide_fpc_coverlay
  материал: poliimid
  форма: плёнка
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: pi-amorfnyi-plenka
    обоснование_выбора: основной вариант материала poliimid
    источник_обоснования: web_search
- часть: часть_polyimide_fpc_kontakty_usiliteli
  материал: fr4
  форма: листовые вставки
  доля_массы: 0.07
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
технологии_частей:
- часть: часть_polyimide_fpc_base_filmy
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: poliimid
    роль: базовые плёнки
- часть: часть_polyimide_fpc_mednye_sloi
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: дорожки
  - материал: epoksid_epon_828_teta
    роль: акриловый/эпоксидный адгезив
- часть: часть_polyimide_fpc_coverlay
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: poliimid
    роль: слой
  - материал: silikon_20_30_shore_a
    роль: гибкий адгезив
- часть: часть_polyimide_fpc_kontakty_usiliteli
  технология: galvanika
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: усилители
  - материал: silver
    роль: покрытие контактов (серебро/золото класс)
наследуемые_материалы:
- материал: poliimid
  форма: плёнка
  суммарная_доля_массы: 0.53
  источники_частей:
  - часть_polyimide_fpc_base_filmy
  - часть_polyimide_fpc_coverlay
- материал: copper
  форма: фольга
  суммарная_доля_массы: 0.4
  источники_частей:
  - часть_polyimide_fpc_mednye_sloi
- материал: fr4
  форма: листовые вставки
  суммарная_доля_массы: 0.07
  источники_частей:
  - часть_polyimide_fpc_kontakty_usiliteli
масштабируемость:
  режим: масштабируемая
  параметры:
  - масса_kg
  - габариты_l_mm
  пределы:
    min:
      масса_kg: 0.1
      габариты_l_mm: 30
    max:
      масса_kg: 100
      габариты_l_mm: 500
  закон_масштабирования:
    масса: линейный по размеру платы и числу слоёв стека (контур платы + припуск корпуса
      ~15 %)
    габариты: контур платы масштабируется, габарит корпуса = габарит ядра + припуск
      ~15 % на стенки и крепёж
  ограничивающие_части:
  - часть: часть_polyimide_fpc_core
    предел: 'размер и число слоёв гибкой платы: слой PI+Cu ≈ 0.15–0.35 мм, стек 2–4
      слоя'
  - часть: часть_polyimide_fpc_housing
    предел: габарит корпуса = габарит ядра + припуск ~15 % на стенки и крепёж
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
  масса_kg: 5
  габариты_mm:
    l: 200
    w: 200
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 1
наследуемые: {}
дополнительные:
  цена_usd: null
дата_создания: &id001 2026-11-03
дата_обновления: 2026-11-30
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
источник_url: https://www.protoexpress.com/blog/how-to-pick-the-right-flex-pcb-materials;
  https://jlcpcb.com/blog/polyimide-flexible-pcb-fabrication; https://blog.epectec.com/designing-flexible-circuits-for-high-temperature-applications
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://www.protoexpress.com/blog/how-to-pick-the-right-flex-pcb-materials;
      https://jlcpcb.com/blog/polyimide-flexible-pcb-fabrication; https://blog.epectec.com/designing-flexible-circuits-for-high-temperature-applications
    дата: '2026-11-29'
  создано: *id001
  обновлено: 2026-11-30
---

# Изделие: Полиимидный гибкий печатный кабель (polyimide FPC)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Полиимидный гибкий печатный кабель (polyimide FPC). Реальная конструкция подтверждена: полиимидная базовая плёнка с медной фольгой (FCCL, адгезивные и безадгезивные варианты — JLCPCB: adhesiveless = прямое соединение меди с полиимидом); защитный coverlay из полиимида с гибким адгезивом ламинируется под давлением и температурой (Epectec).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_polyimide_fpc_base_filmy` — базовая_плёнка;
- `часть_polyimide_fpc_mednye_sloi` — проводящий_слой;
- `часть_polyimide_fpc_coverlay` — покрытие;
- `часть_polyimide_fpc_kontakty_usiliteli` — контакты;

## Используемые материалы

- `poliimid` (форма: плёнка) → [`poliimid`](../../../материалы/poliimid.md)
- `copper` (форма: фольга) → [`copper`](../../../материалы/copper.md)
- `fr4` (форма: листовые вставки) → [`fr4`](../../../материалы/fr4.md)

## Принцип работы

Полиимидный гибкий печатный кабель (polyimide FPC): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции FPC (protoexpress: полиимидная плёнка + медная фольга + адгезив + coverlay): доминируют полиимидные слои и медь).

## Источники

- ProtoExpress — Flex PCB materials (polyimide base, copper foil, adhesive, coverlay) — https://www.protoexpress.com/blog/how-to-pick-the-right-flex-pcb-materials
- JLCPCB — Polyimide FPC fabrication (adhesiveless FCCL) — https://jlcpcb.com/blog/polyimide-flexible-pcb-fabrication
- Epec — Coverlays (polyimide + adhesive, lamination) — https://blog.epectec.com/designing-flexible-circuits-for-high-temperature-applications

## Декомпозиция

```mermaid
graph TD
    izdelie_polyimide_fpc["izdelie_polyimide_fpc"]
    n1["часть_polyimide_fpc_base_filmy"]
    izdelie_polyimide_fpc --> n1
    n2["часть_polyimide_fpc_mednye_sloi"]
    izdelie_polyimide_fpc --> n2
    n3["часть_polyimide_fpc_coverlay"]
    izdelie_polyimide_fpc --> n3
    n4["часть_polyimide_fpc_kontakty_usiliteli"]
    izdelie_polyimide_fpc --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).
