---
id: izdelie_kanalnoventilyatornaya_platforma_thawk
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_передвижения
подтип: прочее
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus
- часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom
- часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema
- часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti
- часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka
количество: 1
материалы_частей:
- часть: часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus
  материал: karbon
  форма: 'обшивка канала и корпус'
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: cfrp-laminat
    обоснование_выбора: 'углепластик (CFRP-ламинат): малая масса кольцевого канала при высокой жёсткости'
    источник_обоснования: web_search
- часть: часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom
  материал: al_6061-t6
  форма: 'картер, головки цилиндров и импеллер'
  доля_массы: 0.4
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: 'литой алюминий — класс картеров/головок ДВС и лопаток импеллера (Smithsonian NASM: cast aluminum)'
    источник_обоснования: web_search
- часть: часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema
  материал: rubber
  форма: 'демпферы и уплотнения'
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: rubber-amorfnyi-vulkanizat
    обоснование_выбора: 'вулканизированный резиновый демпфер/уплотнение — класс амортизации ДВС'
    источник_обоснования: web_search
- часть: часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti
  материал: al_6061-t6
  форма: 'узлы и кронштейны'
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: 'лёгкие узлы и кронштейны сервоприводов'
    источник_обоснования: web_search
- часть: часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka
  материал: fr4
  форма: 'платы контроллера и связи'
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'стеклотекстолит FR4 — штатное основание плат управления и связи'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: karbon
  форма: 'агрегация доминирующих материалов частей'
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus
- материал: al_6061-t6
  форма: 'агрегация доминирующих материалов частей'
  суммарная_доля_массы: 0.45
  источники_частей:
  - часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom
  - часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti
- материал: rubber
  форма: 'агрегация доминирующих материалов частей'
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema
- материал: fr4
  форма: 'агрегация доминирующих материалов частей'
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka
технологии_частей:
- часть: часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus
  технология: autoclave_composite_curing
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: karbon
    роль: углепластиковые слои
  - материал: epoksid_epon_828_teta
    роль: связующее
- часть: часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: картер, головки
- часть: часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 32131-17-2
    роль: корпус бака и трубки
- часть: часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: кронштейны
- часть: часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы
  - материал: 7440-21-3
    роль: кристаллы
scaling_type: количественный
соединители: []
основные:
  масса_kg: 8.4
  габариты_mm:
    l: 630
    w: 510
    h: 380
  выработка_энергии_W: 0
  выработка_тепла_W: 0
дополнительные:
  класс_компонента: механические
  цена_usd: null
  тип_движителя: 'канальный (ducted) вентилятор с ДВС: 1 × 3W-Modellmotoren 3W-56 56cc Boxer Twin, 4 л.с. (3 кВт) — Wikipedia; диаметр аппарата 14″ (356 мм — Army Technology); висение и полёт (hover-and-stare)'
  скорость_макс_км_ч: 130   # Wikipedia: 81 mph (130 км/ч); designation-systems: 74 км/ч (крейсер) — расхождение источников, максимум по Wikipedia
  время_полёта_мин: 40
  потолок_м: 3200
  радиус_км: 11   # 6 nmi (Wikipedia, раздел Design)
  масса_топлива_kg: 0.95
  применение: 'VTOL БПЛА батарейного класса (micro air vehicle): разведка, осмотр маршрутов на СВУ, наблюдение с висения (hover-and-stare); перенос одним бойцом (backpack deployment)'
  примечание_массы: '8,4 кг — взлётная (gross weight 18,5 lb, Wikipedia; 8,39 кг); designation-systems приводит 11 кг (25 lb) — конфигурация с полным комплектом; Smithsonian — материалы корпуса: углепластик с полиэфирной смолой, литой алюминий'
полнота_состава:
  статус: не_проверено
  причина: 'декомпозиция С5 (2026-12-15) выполнена по открытым источникам (Wikipedia: 3W-56, топливо 0,95 кг; designation-systems: два под-обekта электроники; Smithsonian NASM: материалы — углепластик с полиэфирной смолой, литой алюминий, пена, резина); полный teardown-перечень материалов и технологий в открытых источниках не найден; массы частей — честные оценки по классу узлов (основа_массы)'
  проверено: '2026-12-13'
метаданные:
  версия_схемы: 11.1
  версия: 'реальная'
  статус_реальности: 'real'
  доступность: 'промышленный'
  статус: 'извлечено'
  ии_перепроектирован: нет
  источник:
    тип: 'web_search'
    url: 'https://en.wikipedia.org/wiki/Honeywell_RQ-16_T-Hawk; https://airandspace.si.edu/collection-objects/micro-uav-honeywell-rq-16-t-hawk/nasm_A20120319000; https://www.army-technology.com/projects/honeywell-thawk-mav-us-army; https://www.designation-systems.net/dusrm/app2/q-16.html'
    дата: '2026-12-13'
  создано: '2026-12-13'
  обновлено: '2026-12-15'
проверка_на_галлюцинации: 2026-12-13   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Канально-вентиляторная платформа T-Hawk (Honeywell RQ-16)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter. Тело — повествование и ссылки (F26).

## Описание

Канально-вентиляторная платформа T-Hawk (Honeywell RQ-16 T-Hawk, США) — серийный VTOL-мини-БПЛА с подъёмно-маршевым вентилятором в кольцевом канале (ducted fan): вентилятор с бензиновым ДВС 3W-56 занимает центр корпуса и обеспечивает вертикальный взлёт, висение (hover-and-stare — наблюдение с зависания) и горизонтальный полёт; переносится одним бойцом в рюкзаке, развёртывание ~10 минут. Взлётная масса 8,39 кг (18,5 lb; с полным комплектом — 11 кг по designation-systems), максимальная скорость 130 км/ч, время полёта 40 минут, потолок 3200 м, радиус 11 км. Носитель функции «движитель занимает большую часть корпуса; висение и полёт» — вентилятор в кольцевом канале с бортовым питанием (в каноне SkyNet — «турбовентиляторный двигатель»; реактивный микротурбовентилятор такого взлётного класса серийно не производится — честная пометка в карточке-копии).

Полное наименование (как в CSV): `Канально-вентиляторная платформа T-Hawk (Honeywell RQ-16)`

## Классификация

- **Тип**: изделие (серийная платформа верхнего уровня)
- **Подсистема**: система_передвижения

## Состав

Декомпозиция 2026-12-15 (партия 13 С5, issue №3375) — 5 неделимых частей (уровень 2):

- `часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus` — кольцевой канал с корпусом (углепластик);
- `часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom` — ДВС 3W-56 (56cc Boxer Twin) с канальным вентилятором;
- `часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema` — топливная система (бак 0,95 кг топлива, магистрали);
- `часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti` — управляющие поверхности и приводы;
- `часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka` — авионика и полезная нагрузка (камеры, GPS, радио).

Материалы у частей — в front matter (v11.1, F62); промежуточных узлов нет. Массы частей — честные оценки по классу узлов (основа_массы; поэлементная ведомость Honeywell не публикуется).

## Декомпозиция

```mermaid
graph TD
    izdelie_kanalnoventilyatornaya_platforma_thawk["izdelie_kanalnoventilyatornaya_platforma_thawk"]
    n1["часть_kanalnoventilyatornaya_platforma_thawk_kolcevoi_kanal_i_korpus"]
    izdelie_kanalnoventilyatornaya_platforma_thawk --> n1
    n2["часть_kanalnoventilyatornaya_platforma_thawk_dvs_3w56_s_ventilyatorom"]
    izdelie_kanalnoventilyatornaya_platforma_thawk --> n2
    n3["часть_kanalnoventilyatornaya_platforma_thawk_toplivnaya_sistema"]
    izdelie_kanalnoventilyatornaya_platforma_thawk --> n3
    n4["часть_kanalnoventilyatornaya_platforma_thawk_upravlyayuschie_poverhnosti"]
    izdelie_kanalnoventilyatornaya_platforma_thawk --> n4
    n5["часть_kanalnoventilyatornaya_platforma_thawk_avionika_i_nagruzka"]
    izdelie_kanalnoventilyatornaya_platforma_thawk --> n5
```

## Принцип работы

Работа платформы — в свойствах её движителя и управления (см. front matter `дополнительные` и «Описание»); состав — серийная сборка производителя.

## Ограничения

- Параметры — паспортные данные производителя/публикаций; конфигурации под конкретного заказчика меняют нагрузку и автономность.
- Точность соответствия канону модели SkyNet — в карточке-копии реализации (раздел «Ограничения» карточки-копии).

## Источники

- Smithsonian NASM — материалы T-Hawk: углепластик с полиэфирной смолой, литой алюминий, пена, резина, пластик — https://airandspace.si.edu/collection-objects/micro-uav-honeywell-rq-16-t-hawk/nasm_A20120319000 (проверено 2026-12-15)
- Wikipedia — Honeywell RQ-16 T-Hawk — взлётная масса 18,5 фунта (8,39 кг); топливо 0,95 кг; 3W-56 56cc Boxer Twin 4 л.с. (3 кВт); 40 мин; потолок 10 500 футов (3200 м); максимальная скорость 81 mph (130 км/ч); радиус 6 морских миль (11 км); канальный вентилятор VTOL: https://en.wikipedia.org/wiki/Honeywell_RQ-16_T-Hawk (проверено 2026-12-13)
- Smithsonian NASM — T-Hawk — габариты (порядок осей источника): 51×63×38 см; материалы: углепластик с полиэфирной смолой, литой алюминий, пена, резина: https://airandspace.si.edu/collection-objects/micro-uav-honeywell-rq-16-t-hawk/nasm_A20120319000 (проверено 2026-12-13)
- Army Technology — T-Hawk MAV — диаметр круглого аппарата 14 дюймов; масса ~17 фунтов; сборка и развёртывание ~10 минут; hover-and-stare наблюдение: https://www.army-technology.com/projects/honeywell-thawk-mav-us-army (проверено 2026-12-13)
- Designation Systems — RQ-16 — масса 11 кг (25 lb, полная конфигурация); скорость 74 км/ч (крейсер); 40 мин; потолок >1500 м; движитель 3W-56 56cc: https://www.designation-systems.net/dusrm/app2/q-16.html (проверено 2026-12-13)

## Чек-лист (только неавтоматизируемое; остальное — CI)

- [ ] подсистема и подтип заполнены (F8).
- [ ] полнота_состава: серийный неделимый продукт — причина указана.
<!-- AI review: 2026-12-13 — стадия С6 (Трекер 10 §2, партия F3-1 «веб-поиск носителей»): изделие-носитель подсистемы «система_передвижения» создано по итогам веб-поиска; параметры — из источников карточки; полнота состава — серийная сборка производителя (правила_полноты_состава.md п. 2) -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->
<!-- AI review: 2026-12-15 — стадия С5 (Трекер 2 «Изделия без декомпозиции», партия 13, issue №3375): серийная VTOL-платформа разобрана на 5 неделимых частей по источникам карточки и веб-поиску 2026-12-15 (Wikipedia: 3W-56, топливо 0,95 кг; designation-systems: два под-обekта электроники/камеры/GPS/радио; Smithsonian NASM: материалы — углепластик, алюминий, пена, резина); материалы частей — существующие карточки базы с F62-выбором варианта; технологии — существующие карточки; массы частей — честные оценки по классу узлов (Σ масс частей = масса родителя, сумма долей = 1.0); полнота состава — не_проверено с причиной (teardown-источник не найден); уровень «неделимый» у недекомпозированного настоящего изделия (маскировка недоделки — директива 2026-12-14) снят -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
