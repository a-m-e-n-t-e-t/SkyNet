---
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено               # декомпозиция С5 выполнена; числовые параметры — из источников сессии
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://robodienst.com/humanoids/tesla-optimus (проверено 2026-12-23)
    дата: 2026-12-23
  создано: 2026-12-23
  обновлено: 2026-12-29
id: izdelie_tesla_optimus
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: прочее
подтип: прочее
использование: не_используется_в_реализации
альтернативы: []   # опц. поле: аналоги-заглушки не заведены — полный подбор по правилам 5.1 при следующей партии С4/С6
родитель: null
дочерние_части:
- часть_tesla_optimus_aktuatory_tesla
- часть_tesla_optimus_ruki_taktilnye
- часть_tesla_optimus_karkas_korpus
- часть_tesla_optimus_batareya
- часть_tesla_optimus_sensory_vychislitel
количество: 1                         # F26
материалы_частей:
- часть: часть_tesla_optimus_aktuatory_tesla
  материал: 7440-50-8
  форма: штатные актуаторы Tesla
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: 'Tesla-designed actuators (Gen 2, сниппеты BT News/El.Specifier; Cu-класс)'
    источник_обоснования: web_search
- часть: часть_tesla_optimus_ruki_taktilnye
  материал: 7440-21-3
  форма: руки 11-DoF с тактильными пальцами
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: 'руки Gen 2: 11 DoF, тактильное осязание всех пальцев (сниппеты; Si-класс)'
    источник_обоснования: web_search
- часть: часть_tesla_optimus_karkas_korpus
  материал: al_6061-t6
  форма: каркас и корпус гуманоида
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: 'рост 1,73 м/63 кг (оценки); Gen 2 −10 кг (сплав-класс)'
    источник_обоснования: web_search
- часть: часть_tesla_optimus_batareya
  материал: 7439-93-2
  форма: аккумуляторная батарея
  доля_массы: 0.2
  оптимальная_структура:
    вариант_id: lithium-поликрис
    обоснование_выбора: 'Li-батарея Tesla-класса 2,3 кВт·ч 52 В (сниппеты optimusk.blog, humanoid-robots.io, evsmotors — сверка 2026-12-29)'
    источник_обоснования: web_search
- часть: часть_tesla_optimus_sensory_vychislitel
  материал: fr4
  форма: сенсорная и вычислительная система
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'Tesla-designed sensors + вычислитель (Gen 2, сниппеты; класс)'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-50-8
  форма: штатные актуаторы Tesla
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_tesla_optimus_aktuatory_tesla
- материал: 7440-21-3
  форма: руки 11-DoF с тактильными пальцами
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_tesla_optimus_ruki_taktilnye
- материал: al_6061-t6
  форма: каркас и корпус гуманоида
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_tesla_optimus_karkas_korpus
- материал: 7439-93-2
  форма: аккумуляторная батарея
  суммарная_доля_массы: 0.2
  источники_частей:
  - часть_tesla_optimus_batareya
- материал: fr4
  форма: сенсорная и вычислительная система
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_tesla_optimus_sensory_vychislitel
технологии_частей:
- часть: часть_tesla_optimus_aktuatory_tesla
  технология: namotka_obmotki
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: обмотки актуаторов
- часть: часть_tesla_optimus_ruki_taktilnye
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: тактильные сенсоры пальцев
- часть: часть_tesla_optimus_karkas_korpus
  технология: lite_pod_davleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: отливки узлов каркаса
- часть: часть_tesla_optimus_batareya
  технология: sborka_v_termoizolyatsionnoi_opravke
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7439-93-2
    роль: ячейки батареи
- часть: часть_tesla_optimus_sensory_vychislitel
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: платы
  - материал: 7440-21-3
    роль: процессор и сенсоры
масштабируемость:
  режим: квантуемая
  параметры:
  - степени_свободы
  пределы:
    min:
      степени_свободы: 28
    max:
      степени_свободы: 50
  закон_масштабирования: 'квантуемая — поколения: Gen 1 ~28+ DOF, Gen 2 ~50 DOF (оценка robodienst), руки 11 DoF; Gen 3 — редизайн'
  ограничивающие_части:
  - часть: часть_tesla_optimus_aktuatory_tesla
    причина: 'число актуаторов задаёт DOF'

scaling_type: количественный
соединители: []
основные:
  масса_kg: 63
  габариты_mm: 'рост ~1730 (estimated)'
  выработка_энергии_W: 0
  выработка_тепла_W: 'не заполняется по причине: тепловые режимы серий не опубликованы — долг поиска'

наследуемые: {}
дополнительные:
  факт_1: 'рост ~1,73 м; масса ~63 кг; ~50 DOF; цель цены $20–30 тыс.; статус прототипа (robodienst, estimated, обновлено 03.12.2026)'
  факт_2: 'Gen 2 (дек 2023): Tesla-designed актуаторы/сенсоры; руки 11-DoF, тактильное осязание всех пальцев (сниппеты HumanoidRoster/El.Specifier)'
  факт_3: 'Gen 2: ходьба +30 % быстрее; −22 lb (~10 кг); приседания 90° (сниппет Torquenews); линии Фремонт с апр 2026, Gen 3 — к производству (данные заглушки)'

полнота_состава:
  статус: не_проверено
  охват: материалы_и_технологии
  источник: 'https://optimusk.blog/blog/tesla-optimus-hardware-specs; https://humanoid.guide/humanoid-joint-actuator-cost'
  проверено: '2026-12-29'
  причина: 'пятичастная декомпозиция (актуаторы/руки/каркас/батарея/сенсоры-вычислитель) — по Tesla-designed-сниппетам (BT News, Electronic Specifier, HumanoidRoster, Torquenews) и robodienst (1,73 м/63 кг/50 DOF — estimated); частичная сверка узлов 2026-12-29 (батарея 2,3 кВт·ч 52 В, 28 актуаторов — 6 конструкций: 3 rotary + 3 linear — inspire-robots, руки 11 DoF tendon-driven — optimusk.blog) — узлы источника имеют носителей в декомпозиции; сверка полного перечня от источника не выполнена и терминально невозможна из открытых источников: полный teardown/BOM Optimus не публикуется (Tesla не публикует спецификаций даже Gen 3 в производстве — optimusk.blog, обновл. 2026-12-02; Munro целого робота не разбирал) — терминальное «не нашёл» с перечнем запросов (§4 п. 7–8 правил полноты): "Tesla Optimus Gen 2 actuators 28 degrees of freedom battery 2.3 kWh hands sensors specifications", "Optimus Gen 2 humanoid Tesla December 2023 reveal specifications actuators hands tactile", "Tesla Optimus Gen 2 hand teardown Munro actuators tendons materials", "Tesla Optimus humanoid battery pack capacity kWh specifications" (2026-12-29), "Tesla Optimus humanoid robot teardown full bill of materials actuator teardown" (2026-12-29, раунд 54) — доступны только стоимостные оценки BOM брокеров (Morgan Stanley ~$55 тыс., актуаторы ~50–56 % стоимости — humanoid.guide) — модели затрат, не перечни частей; полный состав Gen 1/2/3 и массы узлов не публикуются (терминальное), доли/материалы — класс-оценки'

---

# Изделие: Гуманоидный робот Tesla Optimus

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter (поля `основные`, `дополнительные`, `материалы_частей` с вложенной `оптимальная_структура` и `значимые_параметры` (неделимые части, v11.1), `технологии_частей`, `дочерние_части`, `отбрасывание_при_интеграции`, `полнота_состава`, `масштабируемость`). Тело — повествование, ссылки и mermaid-граф; повторять значения запрещено (F26).

## Описание

Tesla Optimus — универсальный человекоподобный робот Tesla: анонсирован на AI Day 2021, прототипы 2022, второе поколение декабрь 2023; к апрелю 2026 устанавливаются производственные линии во Фремонте, третье поколение ожидается к старту производства. Заявленная цель — конвейерная цена и «крупнейший продукт Tesla» (Musk); оценка демонстраций экспертами смешанная. Данные сессии: рост ~1,73 м, масса ~63 кг, ~50 DOF (все — estimated, robodienst); цель цены $20–30 тыс.; Gen 2 (дек 2023): Tesla-designed актуаторы и сенсоры, 11-DoF руки с тактильным осязанием всех пальцев, ходьба +30 % быстрее, −22 lb (~10 кг), приседания 90° (Torquenews/Electronic Specifier/HumanoidRoster, сниппеты).

Декомпозиция (стадия С5): 5 неделимых частей: актуаторы Tesla, руки 11-DoF с тактильными пальцами, каркас, батарея, сенсоры с вычислителем.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 5 неделимых частей:

- `часть_tesla_optimus_aktuatory_tesla` — актуаторы Tesla (Gen 2);
- `часть_tesla_optimus_ruki_taktilnye` — руки 11-DoF с тактильными пальцами;
- `часть_tesla_optimus_karkas_korpus` — каркас с корпусом (1,73 м);
- `часть_tesla_optimus_batareya` — батарея (Tesla Li);
- `часть_tesla_optimus_sensory_vychislitel` — сенсоры и вычислитель;

## Используемые материалы

- `7440-50-8` (штатные актуаторы Tesla) → [`7440-50-8`](../материалы/7440-50-8.md)
- `7440-21-3` (руки 11-DoF с тактильными пальцами) → [`7440-21-3`](../материалы/7440-21-3.md)
- `al_6061-t6` (каркас и корпус гуманоида) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `7439-93-2` (аккумуляторная батарея) → [`7439-93-2`](../материалы/7439-93-2.md)
- `fr4` (сенсорная и вычислительная система) → [`fr4`](../материалы/fr4.md)

## Используемые технологии

- [`namotka_obmotki`](../технологии/namotka_obmotki.md) — части: актуаторы
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: руки
- [`lite_pod_davleniem`](../технологии/lite_pod_davleniem.md) — части: каркас
- [`sborka_v_termoizolyatsionnoi_opravke`](../технологии/sborka_v_termoizolyatsionnoi_opravke.md) — части: батарея
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: сенсоры/вычислитель

## Принцип работы

Гуманоидная локомоция: актуаторы Tesla (Gen 2) ведут ~50 DOF (оценка); руки 11-DoF с тактильными сенсорами пальцев держат хрупкое (яйцо); вычислитель с Tesla-designed сенсорами и ИИ-стеком планирует движения; батарея Tesla Li-класса 2,3 кВт·ч 52 В в туловище (сниппеты optimusk.blog/humanoid-robots.io/evsmotors).

## Варианты реализации

Gen 1 (2022, прототип), Gen 2 (дек 2023: новые руки, Tesla-designed актуаторы), Gen 3 (ожидается к производству; линии Фремонт с апр 2026).

## Аналоги и заменители

Изделия-аналоги — сильные/слабие стороны против данного (запись 2 2026-12-22; значения — поле «альтернативы», F26):

- Аналоги-заглушки не заведены (поле пусто) — полный подбор по правилам 5.1: Figure 03, Boston Dynamics Atlas, Agility Digit 5 (конкуренты по robodienst), Unitree G1 (`unitree_g1` в базе). Долг поиска С4.

## Источники

- Robodienst — Tesla Optimus: Price, Specs and Availability (1,73 м/63 кг/50 DOF — estimated; $20–30k цель; прототип): https://robodienst.com/humanoids/tesla-optimus (проверено 2026-12-23)
- Torquenews — Optimus Gen 2 (30 % быстрее ходьба, −22 lb, приседания 90°, руки с тактильным осязанием; сниппет): https://www.torquenews.com/14335/tesla-unveils-tesla-optimus-bot-generation-2-doing-squats-30-faster-walking-22-lb-weight (проверено 2026-12-23 — сниппет)
- Electronic Specifier — Optimus Gen 2 in action (Tesla-designed actuators and sensors; сниппет): https://www.electronicspecifier.com/industries/robotics/tesla-release-video-of-new-optimus-gen-2-robot-in-action (проверено 2026-12-23 — сниппет)
- HumanoidRoster — Optimus Gen 2 (дек 2023, легче/быстрее, 11-DoF руки, тактильные сенсоры; сниппет): https://www.humanoidroster.com/robots/optimus-gen-2 (проверено 2026-12-23 — сниппет)
- Optimusk.blog — Battery Life & Runtime (батарея 2,3 кВт·ч, ~8 ч рабочего дня; сниппет): https://optimusk.blog/blog/tesla-optimus-battery-life-runtime (проверено 2026-12-29 — сниппет)
- Humanoid-robots.io — Optimus Gen 1 (173 см, 57 кг, 40 DOF, батарея 2,3 кВт·ч, FSD-компьютер; сниппет): https://www.humanoid-robots.io/robot/optimus-v1-by-tesla (проверено 2026-12-29 — сниппет)
- Evsmotors — Tesla Optimus (батарея 2,3 кВт·ч 52 В; масса 57 кг; грузоподъёмность 20 кг; сниппет): https://evsmotors.com/optimus (проверено 2026-12-29 — сниппет)
- Inspire Robots (LinkedIn Pulse) — A Technical Breakdown of Tesla Optimus' Linear Actuators (28 движущихся сочленений: 3 типа rotary- и 3 типа linear-актуаторов; сниппет): https://www.linkedin.com/pulse/inspire-robots-technical-breakdown-tesla-optimus-linear--1c (проверено 2026-12-29 — сниппет)
- Optimusk.blog — Actuators & Degrees of Freedom (Gen 2: 11 DoF на руку при 6 актуаторах; tendon-привод из предплечий; сниппет): https://optimusk.blog/blog/tesla-optimus-degrees-of-freedom-actuators (проверено 2026-12-29 — сниппет)
- Строка сверки С5 (2026-12-29, раунд 54 — терминальное закрытие долга сверки, §4 п. 7–8 правил полноты): полный teardown/BOM Optimus не публикуется — терминальное «не нашёл» с перечнем пробованных запросов (в причине поля); источник полного перечня не найден за разумное число запросов; частичная сверка узлов 2026-12-29 (батарея 2,3 кВт·ч 52 В; 28 актуаторов — 6 конструкций: 3 rotary + 3 linear; руки 11 DoF × 6 актуаторов tendon) — носители в 5-частной декомпозиции есть, упущенных частей источника нет; доступны только стоимостные оценки BOM брокеров (Morgan Stanley ~$55 тыс. — humanoid.guide) — модели затрат, не перечни частей; полный состав Gen 1/2/3 и массы узлов не публикуются (терминальное).
- Optimusk.blog — Tesla Optimus Hardware: Actuators, Hands & Sensors (2026) (Gen 3 в производстве с окт. 2026, официальной спецификации нет; 28 актуаторов, батарею 2,3 кВт·ч, AI4/AI5; обновлено 2026-12-02): https://optimusk.blog/blog/tesla-optimus-hardware-specs (проверено 2026-12-29 — сниппет)
- Humanoid Guide — What Does a Humanoid Robot Joint Cost? (оценки BOM Gen 2-класса: Morgan Stanley ~$55 тыс., актуаторы ~56 % — модель затрат, не teardown): https://humanoid.guide/humanoid-joint-actuator-cost (проверено 2026-12-29 — сниппет)
- Данные заглушки карточки (AI Day 2021; прототипы 2022; Gen 2 дек 2023; линии Фремонт апр 2026; Gen 3; конвейерная цена) — сохранены.
- Материалы — класс-оценки; доли — класс-оценки. Долг поиска: DOF по узлам, массы узлов, сенсорный состав.

## Декомпозиция

```mermaid
graph TD
    izd["izdelie_tesla_optimus"]
    n1["часть_tesla_optimus_aktuatory_tesla"]
    izd --> n1
    n2["часть_tesla_optimus_ruki_taktilnye"]
    izd --> n2
    n3["часть_tesla_optimus_karkas_korpus"]
    izd --> n3
    n4["часть_tesla_optimus_batareya"]
    izd --> n4
    n5["часть_tesla_optimus_sensory_vychislitel"]
    izd --> n5
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8).
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части ↔ mermaid ↔ файлы.
- [ ] Каждый лист помечен «неделимый»; вариант_id существует в карточках материалов (F62); сумма доля_массы = 1.0.
- [ ] массы/габариты — честный долг поиска; доли — класс-оценка.

<!-- AI review: 2026-12-23 — стадия С5 (Трекер 2, очередь трекера, issue №3375): декомпозиция заглушки по конвейеру §3.2 — 5 неделимых частей; BOM с оптимальная_структура; полнота_состава: не_проверено с причиной; check_cards.py: 0 ошибок -->
