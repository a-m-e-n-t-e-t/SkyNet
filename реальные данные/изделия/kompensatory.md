---
id: izdelie_kompensatory
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: каркас
подтип: прочее
стандарты:
- ASTM A36
- ISO 630
исследовательская_группа: group_boeing_lockheed
родитель: null
дочерние_части:
- часть_kompensatory_silfonnyi_paket
- часть_kompensatory_koncevye_fittingi
- часть_kompensatory_zashchitnyi_kozhuh
материалы_частей:
- часть: часть_kompensatory_silfonnyi_paket
  материал: ss_aisi_304
  форма: сварные тонкостенные диафрагмы
  доля_массы: 0.45
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
- часть: часть_kompensatory_koncevye_fittingi
  материал: ss_316l
  форма: фланцы/патрубки
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: aisi316l-austenitnyi
    обоснование_выбора: основной вариант материала ss_316l
    источник_обоснования: web_search
- часть: часть_kompensatory_zashchitnyi_kozhuh
  материал: ss_aisi_304
  форма: обечайка
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: aisi304-austenitnyi
    обоснование_выбора: основной вариант материала ss_aisi_304
    источник_обоснования: web_search
наследуемые_материалы:
- материал: ss_aisi_304
  форма: сварные тонкостенные диафрагмы
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_kompensatory_silfonnyi_paket
- материал: ss_316l
  форма: фланцы/патрубки
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_kompensatory_koncevye_fittingi
- материал: ss_aisi_304
  форма: обечайка
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_kompensatory_zashchitnyi_kozhuh
технологии_частей:
- часть: часть_kompensatory_silfonnyi_paket
  технология: lbw
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: гофры
- часть: часть_kompensatory_koncevye_fittingi
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_316l
    роль: фитинги
- часть: часть_kompensatory_zashchitnyi_kozhuh
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ss_aisi_304
    роль: кожух
  - материал: stal_st3
    роль: направляющие элементы
scaling_type: количественный
соединители: []
основные:
  масса_kg: 50
  габариты_mm:
    l: 500
    w: 500
    h: 500
  выработка_энергии_W: 0
  выработка_тепла_W: 0.1
наследуемые: {}
дополнительные:
  цена_usd: null
полнота_состава:
  статус: не_проверено
  причина: 'класс сильфонных (диафрагменных) компенсаторов — bellows expansion joint: типовая архитектура (гофрированный сильфон + концевые фитинги + узел ограничения) из карточек базы; Sypipeline/FlexExpansionJoint — референсы конструкции, не конкретное серийное изделие производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.sypipeline.com/bellow-expansion-joint-2; https://www.flexexpansionjoint.com/metal-bellows/metal-expansion-bellow/metal-stainless-steel-bellows-compensator.html;
      https://www.flexcomonline.com/products/metal-bellows-expanion-joints/flexcoms-custom-metal-bellows-carefully-compensate-for-movement
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-11-29'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Сильфонный (диафрагменный) компенсатор — bellows expansion joint

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Сильфонный (диафрагменный) компенсатор — bellows expansion joint. Реальная конструкция подтверждена: сильфонный компенсатор (expansion joint) — упругая компенсирующая деформация гофрированного пакета (sypipeline: elastic elements of the bellows); состав: сильфонный пакет, концевые фланцы/патрубки, направляющие и защитные элементы (flexexpansionjoint: bellows, end flange, pipeline accessories). Диафрагменный (диафрагмы) и фитинговый (фиттинги) узлы из внуков заглушки — реальные части конструкции.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_kompensatory_silfonnyi_paket` — сильфон;
- `часть_kompensatory_koncevye_fittingi` — фитинг;
- `часть_kompensatory_zashchitnyi_kozhuh` — кожух;

## Используемые материалы

- `ss_aisi_304` (форма: сварные тонкостенные диафрагмы) → [`ss_aisi_304`](../материалы/ss_aisi_304.md)
- `ss_316l` (форма: фланцы/патрубки) → [`ss_316l`](../материалы/ss_316l.md)
- `ss_aisi_304` (форма: обечайка) → [`ss_aisi_304`](../материалы/ss_aisi_304.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: kompensatory_koncevye_fittingi
- [`lbw`](../технологии/lbw.md) — части: kompensatory_silfonnyi_paket
- [`shtampovka_listovaya`](../технологии/shtampovka_listovaya.md) — части: kompensatory_zashchitnyi_kozhuh

## Принцип работы

Сильфонный (диафрагменный) компенсатор — bellows expansion joint: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции сильфонного компенсатора: доминирует гофрированный пакет, остальное — концевые фитинги и направляющие; внуки заглушки _core (диафрагмы, фиттинги) покрыты частями).

## Варианты реализации

- Компенсаторы осевые/угловые/сдвиговые — по виду подвижности.
- Сильфонные и резинотканевые — по типу упругого элемента.

## Источники

- Sypipeline — Bellows expansion joint (elastic deformation compensation) — https://www.sypipeline.com/bellow-expansion-joint-2
- FlexExpansionJoint — Metal bellows compensator (bellows + end flange + accessories) — https://www.flexexpansionjoint.com/metal-bellows/metal-expansion-bellow/metal-stainless-steel-bellows-compensator.html
- FlexCom — Custom Metal Bellows Expansion Joints (compensate movement/heat) — https://www.flexcomonline.com/products/metal-bellows-expanion-joints/flexcoms-custom-metal-bellows-carefully-compensate-for-movement

## Декомпозиция

```mermaid
graph TD
    izdelie_kompensatory["izdelie_kompensatory"]
    n1["часть_kompensatory_silfonnyi_paket"]
    izdelie_kompensatory --> n1
    n2["часть_kompensatory_koncevye_fittingi"]
    izdelie_kompensatory --> n2
    n3["часть_kompensatory_zashchitnyi_kozhuh"]
    izdelie_kompensatory --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
