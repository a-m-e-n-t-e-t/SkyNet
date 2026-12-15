---
id: izdelie_legkaya_gusenichnaya_platforma_talon
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_передвижения
подтип: прочее
стандарты: []
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
- часть_legkaya_gusenichnaya_platforma_talon_akkumulyatornyi_blok
- часть_legkaya_gusenichnaya_platforma_talon_rama_korpus
- часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya
материалы_частей:
- часть: часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
  материал: steel_track
  форма: траки двух обводов
  доля_массы: 0.4444
  оптимальная_структура:
    вариант_id: steel_track-поликристаллический
    обоснование_выбора: 'траки гусеничного обвода: бор-микролегированная траковая сталь (штатный материал траков базы — прецедент трака T158 M1 Abrams)'
    источник_обоснования: web_search
- часть: часть_legkaya_gusenichnaya_platforma_talon_akkumulyatornyi_blok
  материал: 7439-92-1
  форма: пластины и решётки батарей
  доля_массы: 0.3778
  оптимальная_структура:
    вариант_id: spongy_lead-поликрис
    обоснование_выбора: 'пластины свинцово-кислотной АКБ: губчатый свинец решёток и активной массы — штатная химия SLA-батареи'
    источник_обоснования: web_search
- часть: часть_legkaya_gusenichnaya_platforma_talon_rama_korpus
  материал: al_6061-t6
  форма: рама и обшивки платформы
  доля_массы: 0.1111
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: 'лёгкие настилы/обшивки и коррозионностойкие узлы: термоупрочняемый алюминиевый сплав 6061-T6 — штатный класс авиационно-транспортных конструкций'
    источник_обоснования: web_search
- часть: часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya
  материал: fr4
  форма: платы управления и связи
  доля_массы: 0.0667
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'вычислительные и интерфейсные платы: стеклотекстолитовый ламинат FR4 — штатное основание печатных плат'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: steel_track
  форма: траки двух обводов
  суммарная_доля_массы: 0.4444
  источники_частей:
  - часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
- материал: 7439-92-1
  форма: пластины и решётки батарей
  суммарная_доля_массы: 0.3778
  источники_частей:
  - часть_legkaya_gusenichnaya_platforma_talon_akkumulyatornyi_blok
- материал: al_6061-t6
  форма: рама и обшивки платформы
  суммарная_доля_массы: 0.1111
  источники_частей:
  - часть_legkaya_gusenichnaya_platforma_talon_rama_korpus
- материал: fr4
  форма: платы управления и связи
  суммарная_доля_массы: 0.0667
  источники_частей:
  - часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya
технологии_частей:
- часть: часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_track
    роль: траки обводов
- часть: часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_4340
    роль: катки и валы
- часть: часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel
  технология: zubofrezerovanie
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: steel_4340
    роль: шестерни редукторов
- часть: часть_legkaya_gusenichnaya_platforma_talon_rama_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: рама и посадочные модулей
- часть: часть_legkaya_gusenichnaya_platforma_talon_rama_korpus
  технология: shtampovka_listovaya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: листовые обшивки
- часть: часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: монтаж компонентов плат
количество: 1
scaling_type: количественный
соединители: []
основные:
  масса_kg: 45
  габариты_mm:
    l: 864
    w: 572
    h: 279
  выработка_энергии_W: 0
  выработка_тепла_W: 0
дополнительные:
  класс_компонента: механические
  цена_usd: null
  примечание_цены_usd: 'B2B-оборонный продукт — прайс QinetiQ North America не публикуется; по запросу производителя'
  полезная_нагрузка_kg: 45
  скорость_макс_км_ч: 8.37
  питание: 'две свинцово-кислотные аккумуляторные батареи по 300 Вт·ч (опционально Q-Tray с 6× BB-2590/U); время работы ~3 ч'
  тип_движителя: 'гусеничный (лёгкий тактический робот; разведывательная версия 27 кг)'
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.army-technology.com/projects/talon-tracked-military-robot/; https://en.wikipedia.org/wiki/Foster-Miller_TALON; https://repository.library.northeastern.edu/downloads/neu:377470?datastream_id=content; https://www.qinetiq.com/en/what-we-do/research-and-development/autonomous-systems/robotics/robotic-products/talon-medium-sized-tactical-robot'
  проверено: '2026-12-14'
метаданные:
  версия_схемы: 11.1
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'web_search'
    url: 'https://www.army-technology.com/projects/talon-tracked-military-robot/; https://en.wikipedia.org/wiki/Foster-Miller_TALON; https://www.qinetiq.com/en/what-we-do/research-and-development/autonomous-systems/robotics/robotic-products/talon-medium-sized-tactical-robot'
    дата: '2026-12-13'
  создано: '2026-12-13'
  обновлено: '2026-12-14'
проверка_на_галлюцинации: 2026-12-13   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Лёгкая гусеничная платформа TALON (Foster-Miller/QinetiQ)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter. Тело — повествование и ссылки (F26).

## Описание

Лёгкий гусеничный тактический робот TALON (Foster-Miller, QinetiQ North America): базовая версия менее 45 кг (разведывательная — 27 кг, Wikipedia), габариты 864×572×279 мм, скорость до 8,37 км/ч, полезная нагрузка до 45 кг (Army Technology). Питание — две свинцово-кислотные батареи по 300 Вт·ч (опция Q-Tray с шестью BB-2590/U), время работы около 3 часов. Семейство модификаций: разведка/прослушивание (SOTALON), обезвреживание (EOD), HAZMAT-сенсоры, C-TALON (наземно-водная версия с сонаром), вооружённый SWORDS (M16/M249/M240/M82 Barrett/40-мм гранатомёт — Wikipedia). Эксплуатация — от Ground Zero (2001) до Ирака/Афганистана и охраны массовых мероприятий (QinetiQ).

Полное наименование (как в CSV): `лёгкая гусеничная платформа TALON`

## Классификация

- **Тип**: изделие (серийная платформа — сборка из 4 частей)
- **Подсистема**: система_передвижения (лёгкий гусеничный движитель)

## Состав

Декомпозиция 2026-12-14 (партия 10 С5, issue №3375) — 4 неделимых части (уровень 2):

- `часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel` — Гусеничный движитель с бортовыми приводами;
- `часть_legkaya_gusenichnaya_platforma_talon_akkumulyatornyi_blok` — Аккумуляторный блок (2 свинцово-кислотные АКБ по 300 Вт·ч);
- `часть_legkaya_gusenichnaya_platforma_talon_rama_korpus` — Рама-платформа с модульным креплением нагрузки;
- `часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya` — Электроника управления и связь;

Материалы у частей — в front matter (v11.1, F62); промежуточных узлов нет.

## Принцип работы

Гусеничный движитель с электрическими приводами от аккумуляторных батарей: низкое удельное давление на грунт даёт проходимость по завалам и лестницам; управление — операторское (проводное/радио), модульные варианты нагрузки ставятся на стыковочную палубу без переделки платформы.

## Ограничения

- Скорость и запас хода лимитированы батареями (3 ч / пара свинцово-кислотных 300 Вт·ч); на холоде ёмкость падает.
- Гусеницы малого шага чувствительны к мокрой глине и обледенению (рекомендации производителя по эксплуатации).
- Полезная нагрузка 45 кг — верхняя граница; тяжёлые манипуляторы сокращают автономию.

## Источники

- Army Technology — TALON Tracked Military Robot (габариты 864×572×279 мм; 8,37 км/ч; нагрузка 45 кг; 2×300 Вт·ч свинцово-кислотные; Q-Tray BB-2590/U): https://www.army-technology.com/projects/talon-tracked-military-robot/ (проверено 2026-12-13)
- Wikipedia — Foster-Miller TALON (масса <45 кг / 27 кг разведывательная; варианты SWORDS: M16, M249, M240, M82, 40-мм MGL, M202A1 FLASH): https://en.wikipedia.org/wiki/Foster-Miller_TALON (проверено 2026-12-13)
- QinetiQ — TALON Medium-Sized Tactical Robot (эксплуатация, модификации, комплекты): https://www.qinetiq.com/en/what-we-do/research-and-development/autonomous-systems/robotics/robotic-products/talon-medium-sized-tactical-robot (проверено 2026-12-13)

**Строка сверки полноты состава (2026-12-14, охват: материалы и технологии).** Перечень источников по пунктам разборки: (1) гусеничный движитель с бортовыми приводами — «gusenichnyi_dvizhitel» (Army Technology — 8,37 км/ч, клиренс 7 см; обзор демонстрации EOD TALON — heavy-duty tracks и sprockets; Wikipedia — проходимость песок/вода/снег/лестницы); (2) аккумуляторный блок — «akkumulyatornyi_blok» (Wikipedia — two standard lead batteries; Northeastern — each providing 300 W-hrs; опция Q-Tray 6 × BB-2590/U — отдельная конфигурация); (3) рама-платформа с модульным креплением нагрузки — «rama_korpus» (Army Technology — modular design, sensor packages, payload-to-weight ratio); (4) электроника управления и связь — «elektronika_upravleniya» (Wikipedia — управление до ~1200 м, видео цвет/ЧБ/ИК/ночной, дезактивация). Осознанные решения: поэлементная ведомость массы производителя не публикуется — доли масс — честные оценки по классу узлов (основа_массы каждой части; масса АКБ — по удельной энергии SLA ~30–35 Вт·ч/кг при 300 Вт·ч); метод крепления узлов не детализирован — крепёж отдельной частью не включается. Упущенных материалов/технологий источника нет.

## Декомпозиция

```mermaid
graph TD
    izdelie_legkaya_gusenichnaya_platforma_talon["izdelie_legkaya_gusenichnaya_platforma_talon"]
    n1["часть_legkaya_gusenichnaya_platforma_talon_gusenichnyi_dvizhitel"]
    izdelie_legkaya_gusenichnaya_platforma_talon --> n1
    n2["часть_legkaya_gusenichnaya_platforma_talon_akkumulyatornyi_blok"]
    izdelie_legkaya_gusenichnaya_platforma_talon --> n2
    n3["часть_legkaya_gusenichnaya_platforma_talon_rama_korpus"]
    izdelie_legkaya_gusenichnaya_platforma_talon --> n3
    n4["часть_legkaya_gusenichnaya_platforma_talon_elektronika_upravleniya"]
    izdelie_legkaya_gusenichnaya_platforma_talon --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI)

- [ ] подсистема и подтип заполнены (F8; классификатор — поле подсистема).
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части; лист дерева помечен «неделимый» (v11.1).
- [ ] материалы_частей — записи только о неделимых частях (v11.1); сумма долей ≈ 1.0.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Полнота состава сверена с внешними источниками — охват материалы_и_технологии; массы частей — честные оценки по классу узлов (основа_массы частей).
<!-- AI review: 2026-12-13 — стадия С6 (Трекер 10 §2, партия F2 «веб-поиск носителей»): изделие-носитель подсистемы «система_передвижения» для SkyNet-T200 (канон «лёгкий гусеничный дрон — серия 200») создано по итогам веб-поиска (Army Technology/Wikipedia/QinetiQ); все параметры — из источников карточки -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — стадия С5 (Трекер 2 «Изделия без декомпозиции», партия 10, issue №3375): серийная платформа разобрана на 4 неделимых части (gusenichnyi_dvizhitel, akkumulyatornyi_blok, rama_korpus, elektronika_upravleniya) по источникам карточки и веб-поиску 2026-12-14 (состав и режимы гибрида/питания — Milrem/EDR Magazine/Wikipedia/Northeastern); материалы частей — существующие карточки базы с F62-выбором варианта; технологии — существующие карточки; массы частей — честные оценки по классу узлов (Σ масс частей = масса родителя, сумма долей = 1.0); полнота_состава: проверено (охват материалы_и_технологии); причина «серийный неделимый в карточке продукт» (маскировка недоделки по директиве 2026-12-14) снята -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->
