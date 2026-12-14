---
id: izdelie_dielektricheskie_elastomernye_datchiki
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: сенсоры
подтип: прочее
стандарты:
- ISO 9001
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana
- часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody
- часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami
материалы_частей:
- часть: часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana
  материал: pdms_elastomer
  форма: предрастянутая плёнка
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: pdms-elastomer-аморфный
    обоснование_выбора: основной вариант материала elastomernaya_matritsa
    источник_обоснования: web_search
- часть: часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody
  материал: 1333-86-4
  форма: паста/композит
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: acetylene-black
    обоснование_выбора: основной вариант материала carbon_black
    источник_обоснования: web_search
- часть: часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami
  материал: al_6061-t6
  форма: фрезерованная рама
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: pdms_elastomer
  форма: предрастянутая плёнка
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana
- материал: 1333-86-4
  форма: паста/композит
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody
- материал: al_6061-t6
  форма: фрезерованная рама
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami
scaling_type: количественный
соединители: []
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
полнота_состава:
  статус: не_проверено
  причина: 'обобщённый класс DE-датчиков (обращённые DEA: эластомерная мембрана с податливыми электродами): типовая архитектура класса без конкретного производителя — внешняя сверка полного состава неприменима (правила_полноты_состава.md п. 2)'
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
    url: https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182; https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
технологии_частей:
- часть: часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody
  технология: gidrofobnoe_pokrytie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1333-86-4
    роль: проводящая фаза
- часть: часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: рама
  - материал: fr4
    роль: плата схемы
  - материал: cuchr1zr
    роль: контакты
проверка_на_галлюцинации: 2026-12-11   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Диэлектрические эластомерные датчики (DE-сенсоры: ёмкостные датчики деформации на эластомерных мембранах)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Диэлектрические эластомерные датчики (DE-сенсоры: ёмкостные датчики деформации на эластомерных мембранах). Реальная конструкция класса DE-датчиков — обращённые DEA: эластомерная мембрана с податливыми электродами, деформация меняет ёмкость (обратный DEA-принцип — SPE/Wiley: предрастянутая плёнка на раме с обкладками). Чувствительность определяется диэлектрической проницаемостью и геометрией мембраны.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana` — мембрана;
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody` — электроды;
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami` — рама;

## Используемые материалы

- `pdms_elastomer` (форма: предрастянутая плёнка) → [`pdms_elastomer`](../материалы/63148-62-9.md)
- `carbon_black` (форма: паста/композит) → [`carbon_black`](../материалы/1333-86-4.md)
- `al_6061-t6` (форма: фрезерованная рама) → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami
- [`gidrofobnoe_pokrytie`](../технологии/gidrofobnoe_pokrytie.md) — части: dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody

## Принцип работы

Диэлектрические эластомерные датчики (DE-сенсоры: ёмкостные датчики деформации на эластомерных мембранах): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции DE-датчика (мембрана с электродами в раме — класс DEA-конструкций SPE/Kofod): мембрана и рама — доминанты).

## Варианты реализации

- DE-датчики (режим генератора) разных площадей.
- Материалы: акрил/VHB-классы, силиконовые.

## Источники

- SPE Wiley — DEA system (membrane + compliant electrodes — базовая структура DE-датчика) — https://4spepublications.onlinelibrary.wiley.com/doi/10.1002/pen.70182
- Kofod 2001 — VHB DEA (Riso) — https://orbit.dtu.dk/files/174579101/ris_r_1286.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_dielektricheskie_elastomernye_datchiki["izdelie_dielektricheskie_elastomernye_datchiki"]
    n1["часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n1
    n2["часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n2
    n3["часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami"]
    izdelie_dielektricheskie_elastomernye_datchiki --> n3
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
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
