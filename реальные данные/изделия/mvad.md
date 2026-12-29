---
id: izdelie_mvad
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
использование: не_используется_в_реализации
альтернативы: [heartmate_3, hvad]   # (опц. поле, запись 2 2026-12-22) изделия-аналоги: стемы карточек; полный подбор — сравнение альтернатив и подбор наилучшего изделия (алгоритм 4.4 С6 / 4.5 С4)
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_mvad_osovoi_rotor_impeller
- часть_mvad_korpus_kamera
- часть_mvad_elektromagnity_i_elektronika
материалы_частей:
- часть: часть_mvad_osovoi_rotor_impeller
  материал: ti-6al-4v
  форма: осевой импеллер
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: ti64-ototzhzhennyi
    обоснование_выбора: 'основной вариант материала ti-6al-4v (имплантируемый Ti)'
    источник_обоснования: web_search
- часть: часть_mvad_osovoi_rotor_impeller
  материал: ndfeb
  форма: магниты ротора
  доля_массы: 0.04
  оптимальная_структура:
    вариант_id: ndfeb-sintered
    обоснование_выбора: 'постоянные магниты ротора осевого насоса'
    источник_обоснования: web_search
- часть: часть_mvad_korpus_kamera
  материал: ti-6al-4v
  форма: корпус-камера
  доля_массы: 0.56
  оптимальная_структура:
    вариант_id: ti64-ototzhzhennyi
    обоснование_выбора: 'основной вариант материала ti-6al-4v (титановый корпус насоса)'
    источник_обоснования: web_search
- часть: часть_mvad_elektromagnity_i_elektronika
  материал: 7440-50-8
  форма: обмотки
  доля_массы: 0.18
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: 'основной вариант материала cu (обмотки электромагнитов)'
    источник_обоснования: web_search
- часть: часть_mvad_elektromagnity_i_elektronika
  материал: 7440-21-3
  форма: БИС контроллера
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: 'основной вариант материала si (БИС)'
    источник_обоснования: web_search
- часть: часть_mvad_elektromagnity_i_elektronika
  материал: 25036-53-7
  форма: изоляция
  доля_массы: 0.06
  оптимальная_структура:
    вариант_id: pi-amorfnyi-plenka
    обоснование_выбора: 'полиимидная изоляция обмоток'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: ti-6al-4v
  форма: титановые детали
  суммарная_доля_массы: 0.66
  источники_частей:
  - часть_mvad_osovoi_rotor_impeller
  - часть_mvad_korpus_kamera
- материал: ndfeb
  форма: магниты ротора
  суммарная_доля_массы: 0.04
  источники_частей:
  - часть_mvad_osovoi_rotor_impeller
- материал: 7440-50-8
  форма: обмотки
  суммарная_доля_массы: 0.18
  источники_частей:
  - часть_mvad_elektromagnity_i_elektronika
- материал: 7440-21-3
  форма: БИС контроллера
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_mvad_elektromagnity_i_elektronika
- материал: 25036-53-7
  форма: изоляция
  суммарная_доля_массы: 0.06
  источники_частей:
  - часть_mvad_elektromagnity_i_elektronika
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.078
  габариты_mm:
    l: null   # не заполняется по причине: в источниках публикуется вытесняемый объём 22 cc и масса 78 г, габаритные размеры насоса не публикуются; долг поиска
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
  доступность: ограниченный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: 'https://www.prnewswire.com/news-releases/heartware-international-announces-first-human-implants-of-the-mvad-system-in-ce-mark-international-clinical-trial-300115392.html'
    дата: '2026-12-24'
  создано: '2026-12-24'
  обновлено: '2026-12-29'
полнота_состава:
  статус: не_проверено
  охват: материалы_и_технологии
  источник: 'https://www.prnewswire.com/news-releases/heartware-international-announces-first-human-implants-of-the-mvad-system-in-ce-mark-international-clinical-trial-300115392.html'
  проверено: '2026-12-29'
  причина: 'сверка полного перечня от источника не выполнена: полный BOM имплантируемого насоса производителем (HeartWare/Medtronic) не публикуется — терминальное "не нашёл" с перечнем запросов (§4 п. 7–8 правил полноты); пробованные запросы: "HeartWare MVAD ventricular assist device pump construction impeller housing components", "HeartWare MVAD system 22cc pump design details", "HeartWare MVAD pump teardown BOM" (2026-12-29) + источники прежних сессий (PRNewswire 2026-12-24, PMC2676537, Fierce Biotech, MassDevice); дизайн-статья PMC4511683 (Cheung 2015) подтверждает класс конструкции: миниатюрный осевой насос со встроенной входной канюлей, ротор-крыльчатка оптимизирована (радиальная жёсткость, минимизация сдвига); состав деталей BOM (ротор/корпус/электроника) — класс-оценки, перечень производителя не раскрыт'
технологии_частей:
- часть: часть_mvad_osovoi_rotor_impeller
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ti-6al-4v
    роль: импеллер
  - материал: ndfeb
    роль: магниты
- часть: часть_mvad_korpus_kamera
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: ti-6al-4v
    роль: корпус
- часть: часть_mvad_elektromagnity_i_elektronika
  технология: fotolitografiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: БИС
  - материал: 7440-50-8
    роль: обмотки
  - материал: 25036-53-7
    роль: изоляция
---


# Изделие: Миниатюрный осевой насос HeartWare MVAD

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

HeartWare MVAD — миниатюрный осевой насос вспомогательного кровообращения: **78 г, вытесняемый объём 22 cc** (PRNewswire, cardiovascularnews — первые человеческие имплантаты в CE-mark trial 2016), поток до 10 л/мин (Slaughter 2009, PMC2676537); менее половины размера HVAD (fiercebiotech); управляемое приточное кольцо (steerable sewing ring). Программа CE-mark trial испытывалась, серийно устройство не выпускалось (massdevice: программа приостановлена) — доступность ограниченный. Габариты не публикуются (долг поиска); потребление/тепло в собранных источниках не документированы.

Создано партией Z (2026-12-24) из очереди С4-устройств переноса ранних репозиториев (tec126 T_new — связка закрыта).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_mvad_osovoi_rotor_impeller` — осевой ротор-импеллер;
- `часть_mvad_korpus_kamera` — корпус-камера;
- `часть_mvad_elektromagnity_i_elektronika` — электромагниты и электроника;

## Декомпозиция

```mermaid
graph TD
    izdelie_mvad["izdelie_mvad"]
    n1["часть_mvad_osovoi_rotor_impeller"]
    izdelie_mvad --> n1
    n2["часть_mvad_korpus_kamera"]
    izdelie_mvad --> n2
    n3["часть_mvad_elektromagnity_i_elektronika"]
    izdelie_mvad --> n3
```

## Используемые материалы

- `ti-6al-4v` (форма: титановые детали) → [`ti-6al-4v`](../материалы/ti-6al-4v.md)
- `ndfeb` (форма: магниты ротора) → [`ndfeb`](../материалы/ndfeb.md)
- `cu` (форма: обмотки) → [`cu`](../материалы/7440-50-8.md)
- `si` (форма: БИС контроллера) → [`si`](../материалы/7440-21-3.md)
- `pi` (форма: изоляция) → [`pi`](../материалы/25036-53-7.md)

## Используемые технологии

- `lite_pod_davleniem` — часть: osovoi_rotor_impeller
- `tokarnaya_obrabotka_chpu` — часть: korpus_kamera
- `fotolitografiya` — часть: elektromagnity_i_elektronika

## Принцип работы

Осевая (axial-flow) архитекутура: кровь проходит вдоль оси ротора-импеллера; электромагнитный привод разгоняет ротор; поток до 10 л/мин при малом вытесняемом объёме 22 cc (Slaughter 2009).

## Варианты реализации

- Первые человеческие имплантаты CE-mark trial (2016); серийная версия не выпускалась.

## Аналоги и заменители

- `heartmate_3` — Abbott HeartMate 3: центробежный с полной магнитной левитацией, FDA/серийный. Выбор: доказанная длительная поддержка — HeartMate 3; сверхминиатюризация 78 г — MVAD (не коммерциализирован).
- `hvad` — HeartWare HVAD: серийный центробежный предшественник 160 г. Выбор: MVAD — менее половины его размера.

## Источники

- PRNewswire — первые человеческие имплантаты MVAD в CE Mark trial (насос 78 г, 22 cc, steerable sewing ring) — https://www.prnewswire.com/news-releases/heartware-international-announces-first-human-implants-of-the-mvad-system-in-ce-mark-international-clinical-trial-300115392.html
- Slaughter MS. 2009 — HeartWare Miniature Axial-Flow VAD, до 10 L/min (PMC2676537) — https://pmc.ncbi.nlm.nih.gov/articles/PMC2676537
- Fierce Biotech — HeartWare to commence CE mark trial of the world's smallest blood pump (78 г, <½ HVAD) — https://www.fiercebiotech.com/medical-devices/heartware-to-commence-ce-mark-trial-world-s-smallest-blood-pump
- MassDevice — HeartWare looks to get MVAD program back on track — https://www.massdevice.com/heartware-looks-to-get-mvad-program-back-on-track-next-month
- Cheung A. et al., 2015 — Design Concepts and Preclinical Results of a Miniaturized HeartWare pump (PMC4511683): осевой поток, встроенная входная канюля, оптимизация крыльчатки — https://pmc.ncbi.nlm.nih.gov/articles/PMC4511683 (проверено 2026-12-29)
- BioSpace — HeartWare Announces First Human Implants Of The MVAD System (78 г, 22 cc, steerable sewing ring) — https://www.biospace.com/heartware-announces-first-human-implants-of-the-mvad-system-in-ce-mark-international-clinical-trial (проверено 2026-12-29)


## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8; классификатор — поле подсистема).
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части; лист дерева помечен «неделимый» (v11.1).
- [ ] материалы_частей — записи только о неделимых частях (v11.1); сумма долей ≈ 1.0 (лист под узлом — доля узла × доля внутри узла).
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Полнота состава сверена с внешним источником (веб-поиск teardown/BOM) или честно «не_проверено» (правила — требования к ии/правила_полноты_состава.md).

<!-- AI review: 2026-12-26 — стадия С4 (текстовый долг тел, Трекер 7 §4 → С4 по зонам, директива 2026-12-17): раздел «Декомпозиция» заполнен — mermaid-граф построен программно из YAML-поля «дочерние_части» (данные базы, без новых фактов); состав и параметры карточки — без изменений; метаданные.обновлено — 2026-12-26; проверка: net_razdely_kartochki после правки и check_cards.py — см. коммит партии -->
