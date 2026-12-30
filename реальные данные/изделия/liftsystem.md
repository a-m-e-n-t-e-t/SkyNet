---
id: izdelie_liftsystem
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_передвижения
подтип: прочее
использование: не_используется_в_реализации
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_liftsystem_podiomnyi_ventilyator
- часть_liftsystem_lp_turbina_privoda
- часть_liftsystem_val_i_mekhanika
материалы_частей:
- часть: часть_liftsystem_podiomnyi_ventilyator
  материал: ti-6al-4v
  форма: лопатки вентилятора
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: ti64-ototzhzhennyi
    обоснование_выбора: 'основной вариант материала ti-6al-4v (лопатки вертикально-взлётного вентилятора)'
    источник_обоснования: web_search
- часть: часть_liftsystem_podiomnyi_ventilyator
  материал: al_7075-t6
  форма: картер/обод вентилятора
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: al7075-t6-polikristallichnnyi
    обоснование_выбора: 'высокопрочный алюминиевый сплав картера вентилятора (50-дюймовый диаметр)'
    источник_обоснования: web_search
- часть: часть_liftsystem_lp_turbina_privoda
  материал: inconel_718
  форма: турбинные лопатки/диски
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: in718-tverdonapovyi
    обоснование_выбора: 'жаропрочный никелевый сплав LP-турбины (газовая турбина привода)'
    источник_обоснования: web_search
- часть: часть_liftsystem_val_i_mekhanika
  материал: steel_4340
  форма: валы и силовые элементы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: steel_4340_поликристаллический
    обоснование_выбора: 'конструкционная легированная сталь валов/клина (материал driveshaft источником не назван — класс-оценка)'
    источник_обоснования: web_search
- часть: часть_liftsystem_val_i_mekhanika
  материал: cfrc
  форма: муфта сухого трения (карбон-карбоновые диски)
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: cfrc-polikristallicheskii
    обоснование_выбора: 'муфта включения вентилятора — «dry plate carbon–carbon technology originally derived from aircraft brakes» (Wikipedia LiftSystem); карточка базы cfrc'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: ti-6al-4v
  форма: лопатки вентилятора
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_liftsystem_podiomnyi_ventilyator
- материал: al_7075-t6
  форма: картер/обод вентилятора
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_liftsystem_podiomnyi_ventilyator
- материал: inconel_718
  форма: турбинные лопатки/диски
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_liftsystem_lp_turbina_privoda
- материал: steel_4340
  форма: валы и силовые элементы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_liftsystem_val_i_mekhanika
- материал: cfrc
  форма: муфта сухого трения (карбон-карбоновые диски)
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_liftsystem_val_i_mekhanika
scaling_type: количественный
соединители: []
основные:
  масса_kg: null   # не заполняется по причине: масса системы LiftSystem в открытых источниках не публикуется (составная часть ILFPS с F135; Rolls-Royce/Wikipedia публикуют тягу и мощность); долг поиска
  габариты_mm:
    l: null   # не заполняется по причине: габариты системы не публикуются целиком; в открытых источниках — только диаметр вентилятора 50 дюймов (1270 мм) и тяга 89 кН
    w: null   # см. l
    h: null   # см. l
  выработка_энергии_W: 0
  выработка_тепла_W: 0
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
    url: 'https://www.rolls-royce.com/products-and-services/defence/aerospace/combat-jets/rolls-royce-liftsystem.aspx'
    дата: '2026-12-24'
  создано: '2026-12-24'
  обновлено: '2026-12-30'
полнота_состава:
  статус: не_проверено
  охват: материалы_и_технологии
  источник: 'https://www.rolls-royce.com/~/media/Files/R/Rolls-Royce/documents/defence/VCOMB%203855%20LiftSystem%20July%202021%20v2.pdf; https://www.ingenia.org.uk/articles/a-flexible-jet-fighter; https://en.wikipedia.org/wiki/Rolls-Royce_LiftSystem; https://www.rolls-royce.com/products-and-services/defence/aerospace/combat-jets/rolls-royce-liftsystem.aspx'
  проверено: '2026-12-30'
  причина: 'частичная сверка от источника 2026-12-29 (Wikipedia — Rolls-Royce LiftSystem): LiftFan — полые лопаточные диски из титана (blisk): «hollow-bladed titanium blisks … achieved by super-plastic forming of the blades and linear friction welding to the blisk hub» — материал ti-6al-4v подтверждён классом (марка источником не названа), технологии внесены (заглушки sverhplasticheskoe_formirovanie и lineyno_frikcionnaya_svarka созданы по правилу 5.1 тем же коммитом); муфта — «dry plate carbon–carbon technology originally derived from aircraft brakes» — материал cfrc (существующая карточка базы «углерод-углеродный композит»; дубль-заглушка не создавалась — правило «одно имя — одна карточка») добавлен в BOM (доля 0.05 — пересборка: сталь вала 0.15 → 0.10, сумма 1.00); driveshaft — материал источником не назван (класс-оценка steel_4340); полный BOM системы в открытых источниках не публикуется — долг поиска (BOM); свежий запрос 2026-12-29: "Rolls-Royce LiftSystem LiftFan F-35B teardown materials titanium blisk shaft clutch construction"; сверка 2026-12-30 (раунд 56) — официальный PDF Rolls-Royce LiftSystem (2021): состав «The Rolls-Royce LiftSystem comprises the Rolls-Royce LiftFan, Driveshaft, 3 Bearing Swivel Module (3BSM) and Roll Posts» (LiftFan 50-inch; 3BSM — «swivelling jet pipe… rotate through 95 degrees»); Ingenia (RAE, статья программы): roll posts — «ducts, one in each wing, that direct 1,950 lb of thrust each»; материалы 3BSM — «ideal materials in the construction of the 3BSM, such as high temperature lubricant, ceramics, and titanium»; патент US8567713 — муфта многодисковая («multi-plate clutch… couple a drive shaft… with a driven shaft of a lift fan») — узлы 3BSM и roll posts носителя в декомпозиции 3 частей не имеют: части не создаются без разборки (осознанное решение, прецедент thawk 2026-12-29) — долг выделения; driveshaft — марка не названа ни в PDF RR, ни в Ingenia, ни в патенте (класс-оценка steel_4340 сохраняется); пробованные запросы 2026-12-30: «Rolls-Royce LiftSystem lift fan shaft clutch materials», «Rolls-Royce LiftSystem 3BSM roll posts F-35B materials construction», «F-35B lift fan driveshaft clutch carbon carbon brake derived material» — долг поиска (BOM)'
технологии_частей:
- часть: часть_liftsystem_podiomnyi_ventilyator
  технология: sverhplasticheskoe_formirovanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ti-6al-4v
    роль: полые лопатки блиска (сверхпластическое формование — Wikipedia LiftSystem)
- часть: часть_liftsystem_podiomnyi_ventilyator
  технология: lineyno_frikcionnaya_svarka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ti-6al-4v
    роль: приварка лопаток к ступице блиска (Wikipedia LiftSystem)
- часть: часть_liftsystem_podiomnyi_ventilyator
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_7075-t6
    роль: картер вентилятора (класс-оценка)
- часть: часть_liftsystem_lp_turbina_privoda
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: inconel_718
    роль: диски/лопатки
- часть: часть_liftsystem_val_i_mekhanika
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_4340
    роль: валы
---


# Изделие: Система вертикальной тяги Rolls-Royce LiftSystem (F-35B STOVL)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Rolls-Royce LiftSystem — система короткого взлёта/вертикальной посадки F-35B Lightning II: подъёмный вентилятор диаметром 50 дюймов (1270 мм) даёт более 20 000 lbf (**89 кН**) «холодной» тяги; LP-турбина двигателя F135 передаёт на вентилятор **29 000 л.с.** (Rolls-Royce product page; Wikipedia); вместе с F135 — Integrated Lift Fan Propulsion System, премия Collier Trophy 2001. Масса и полные габариты системы в открытых источниках не публикуются (долги поиска).

Создано партией AA (2026-12-24) из очереди С4-устройств переноса ранних репозиториев (tec025/tec144 T_new — ДУБЛИ, оба закрыты одной карточкой; формулировка архива «89 kN» подтверждена).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_liftsystem_podiomnyi_ventilyator` — подъёмный вентилятор;
- `часть_liftsystem_lp_turbina_privoda` — LP-турбина привода;
- `часть_liftsystem_val_i_mekhanika` — вал и механика;

## Декомпозиция

```mermaid
graph TD
    izdelie_liftsystem["izdelie_liftsystem"]
    n1["часть_liftsystem_podiomnyi_ventilyator"]
    izdelie_liftsystem --> n1
    n2["часть_liftsystem_lp_turbina_privoda"]
    izdelie_liftsystem --> n2
    n3["часть_liftsystem_val_i_mekhanika"]
    izdelie_liftsystem --> n3
```

## Используемые материалы

- `ti-6al-4v` (форма: лопатки вентилятора) → [`ti-6al-4v`](../материалы/ti-6al-4v.md)
- `al_7075-t6` (форма: картер/обод вентилятора) → [`al_7075-t6`](../материалы/al_7075-t6.md)
- `inconel_718` (форма: турбинные лопатки/диски) → [`inconel_718`](../материалы/inconel_718.md)
- `steel_4340` (форма: валы и силовые элементы) → [`steel_4340`](../материалы/steel_4340.md)
- `cfrc` (форма: муфта сухого трения (карбон-карбоновые диски)) → [`cfrc`](../материалы/cfrc.md)

## Используемые технологии

- `sverhplasticheskoe_formirovanie` — полые лопатки блиска вентилятора (Wikipedia LiftSystem)
- `lineyno_frikcionnaya_svarka` — приварка лопаток к ступице блиска (Wikipedia LiftSystem)
- `lite_pod_davleniem` — картер вентилятора, LP-турбина привода (класс-оценка)
- `tokarnaya_obrabotka_chpu` — часть: val_i_mekhanika

## Принцип работы

STOVL-режим: вал отбора мощности от F135 раскручивает LP-турбину, та — подъёмный вентилятор (Ø1270 мм); струя вентилятора + поворотное сопло двигателя суммарно дают вертикальную тягу (89 кН от вентилятора); цифровые системы управления (Rolls-Royce) синхронизируют переходы.

## Варианты реализации

- LiftSystem F-35B (серийный компонент ILFPS).

## Аналоги и заменители

Изделия-аналоги — сильные/слабые стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

Аналоги-заглушки не заведены (поле пусто) — полный подбор по правилам 5.1: прочие схемы STOVL-подъёма (класс — поворотное сопло, подъёмные двигатели, наклоняемые винты). Долг поиска С4.

## Источники

- Rolls-Royce — LiftSystem (F-35B, 40,000 hp-класс, 29,000 shp, 20,000 lbf cold thrust, 50 in fan) — https://www.rolls-royce.com/products-and-services/defence/aerospace/combat-jets/rolls-royce-liftsystem.aspx
- Rolls-Royce — официальный PDF «Rolls-Royce LiftSystem®» (2021): состав «LiftFan, Driveshaft, 3 Bearing Swivel Module (3BSM) and Roll Posts»; LiftFan 50-inch; 3BSM — поворотная насадка на 95° (сверка раунда 56): https://www.rolls-royce.com/~/media/Files/R/Rolls-Royce/documents/defence/VCOMB%203855%20LiftSystem%20July%202021%20v2.pdf (проверено 2026-12-30 — сниппет)
- Ingenia (RAE) — «A Flexible Jet Fighter» (программа LiftFan): roll posts — каналы по 1,950 lb тяги каждый; материалы 3BSM — высокотемпературная смазка, керамика, титан (сверка раунда 56): https://www.ingenia.org.uk/articles/a-flexible-jet-fighter (проверено 2026-12-30 — сниппет)
- Justia Patents — US8567713 «Lift fan clutch»: многодисковая муфта между валом ГТД и валом LiftFan (сверка раунда 56): https://patents.justia.com/patent/8567713 (проверено 2026-12-30 — сниппет)
- Wikipedia — Rolls-Royce LiftSystem (более 20,000 lbf = 89 кН; ILFPS с F135, Collier Trophy 2001) — https://en.wikipedia.org/wiki/Rolls-Royce_LiftSystem
- Wikipedia — Rolls-Royce LiftSystem, состав (сверка 2026-12-29): «The LiftFan uses hollow-bladed titanium blisks (a bladed disk or "blisk" achieved by super-plastic forming of the blades and linear friction welding to the blisk hub)»; «The clutch mechanism uses dry plate carbon–carbon technology originally derived from aircraft brakes. Friction is only used to engage the lift fan at low engine speeds. A mechanical lock-up is engaged before increasing to full power»: https://en.wikipedia.org/wiki/Rolls-Royce_LiftSystem (проверено 2026-12-29)
- Naval Technology — F-35B STOVL (LiftFan >20,000 lbf) — https://www.naval-technology.com/projects/f-35b-lightning-ii-joint-strike-fighter-stovl-variant


## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8; классификатор — поле подсистема).
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части; лист дерева помечен «неделимый» (v11.1).
- [ ] материалы_частей — записи только о неделимых частях (v11.1); сумма долей ≈ 1.0 (лист под узлом — доля узла × доля внутри узла).
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Полнота состава сверена с внешним источником (веб-поиск teardown/BOM) или честно «не_проверено» (правила — требования к ии/правила_полноты_состава.md).

<!-- AI review: 2026-12-26 — стадия С4 (текстовый долг тел, Трекер 7 §4 → С4 по зонам, директива 2026-12-17): раздел «Декомпозиция» заполнен — mermaid-граф построен программно из YAML-поля «дочерние_части» (данные базы, без новых фактов); состав и параметры карточки — без изменений; метаданные.обновлено — 2026-12-26; проверка: net_razdely_kartochki после правки и check_cards.py — см. коммит партии -->

<!-- AI review: 2026-12-26 — стадия С4 (текстовый долг тел, Трекер 7 §4 → С4 по зонам, директива 2026-12-17): раздел «Аналоги и заменители» заполнен — поле «альтернативы» пусто, полный подбор по правилам 5.1 отложен классами-обобщениями (текст без карточек) с маркером «долг поиска С4» (заглушки не создаются без верификации источником сессии — правило 5.1 п. 2); состав и параметры карточки — без изменений; проверка: net_razdely_kartochki после правки и check_cards.py — см. коммит партии -->

<!-- AI review: 2026-12-29 — очередь С5 «Долги сверки» (раунд 55, issue №3375): частичная сверка от источника Wikipedia LiftSystem — блиски LiftFan (титан, SPF + ЛФС) и карбон-карбоновая муфта подтверждены; технологии sverhplasticheskoe_formirovanie и lineyno_frikcionnaya_svarka созданы по правилу 5.1 тем же коммитом; муфта — на существующую карточку cfrc (дубль-заглушка не создавалась); доли пересобраны (сталь вала 0.15 → 0.10 + муфта 0.05, сумма 1.00); долг BOM (roll posts, 3BSM, РМУ) остаётся признанным; check_cards.py: 0 ошибок -->
<!-- AI review: 2026-12-30 — очередь С5 «Долги сверки» (раунд 56, issue №3375): сверка по официальному PDF Rolls-Royce LiftSystem (2021) — состав ILFPS верифицирован (LiftFan + Driveshaft + 3BSM + Roll Posts); материалы 3BSM (керамика, титан, ВТ-смазка — Ingenia) и roll posts — носителя в декомпозиции 3 частей не имеют (долг выделения, части без разборки не создаются); driveshaft — марка не названа ни одним источником (класс-оценка steel_4340 сохраняется); причина дополнена перечнем пробованных запросов; BOM не менялся (сумма 1.00); check_cards.py: 0 ошибок -->
