---
id: izdelie_event_cameras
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
- часть_event_cameras_evk4_sensornyi_modul_imx636
- часть_event_cameras_evk4_plata_interfeisa_usb
- часть_event_cameras_evk4_korpus_alyuminievogo_splava
- часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta
материалы_частей:
- часть: часть_event_cameras_evk4_sensornyi_modul_imx636
  материал: 7440-21-3
  форма: полупроводниковые кристаллы
  доля_массы: 0.1
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_event_cameras_evk4_plata_interfeisa_usb
  материал: fr4
  форма: многослойные печатные платы
  доля_массы: 0.22
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_event_cameras_evk4_korpus_alyuminievogo_splava
  материал: al_6061-t6
  форма: фрезерованные корпусные детали
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta
  материал: latun_c36000
  форма: точёные кольца
  доля_массы: 0.13
  оптимальная_структура:
    вариант_id: c36000-free-cutting
    обоснование_выбора: основной вариант материала latun_c36000
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: полупроводниковые кристаллы
  суммарная_доля_массы: 0.1
  источники_частей:
  - часть_event_cameras_evk4_sensornyi_modul_imx636
- материал: fr4
  форма: многослойные печатные платы
  суммарная_доля_массы: 0.22
  источники_частей:
  - часть_event_cameras_evk4_plata_interfeisa_usb
- материал: al_6061-t6
  форма: фрезерованные корпусные детали
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_event_cameras_evk4_korpus_alyuminievogo_splava
- материал: latun_c36000
  форма: точёные кольца
  суммарная_доля_массы: 0.13
  источники_частей:
  - часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta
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
    url: https://www.prophesee.ai/event-camera-evk4; https://www.prophesee.ai/wp-content/uploads/2026/03/EVK4-HD-Prophesee-Evaluation-Kit-Brief-2026.pdf;
      https://www.prophesee.ai/wp-content/uploads/2024/05/IMX636-Product-Brief-2024-v3.0.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://www.prophesee.ai/event-camera-evk4'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_event_cameras_evk4_sensornyi_modul_imx636
  технология: event-driven_arhitektura
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: кристаллы пиксельной матрицы и логики
  - материал: bt_resin
    роль: подложка корпуса сенсора
  - материал: 7440-50-8
    роль: металлизация, выводы
- часть: часть_event_cameras_evk4_sensornyi_modul_imx636
  технология: 3d-stacking_tsv
  доля_использования: 1.0
- часть: часть_event_cameras_evk4_plata_interfeisa_usb
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-50-8
    роль: проводящие слои, пайка
  - материал: 7440-21-3
    роль: контроллер USB, микросхемы
- часть: часть_event_cameras_evk4_korpus_alyuminievogo_splava
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: фрезерованный корпус (марка сплава — оценка)
  - материал: ss_aisi_304
    роль: крепёж
- часть: часть_event_cameras_evk4_korpus_alyuminievogo_splava
  технология: anodirovanie
  доля_использования: 1.0
- часть: часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta
  технология: tokarnaya_obrabotka_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: latun_c36000
    роль: кольцо байонета
  - материал: al_6061-t6
    роль: адаптационные детали узла
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Prophesee Metavision EVK4 HD — событийная USB-камера на стековом сенсоре Sony IMX636

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Prophesee Metavision EVK4 HD — событийная USB-камера на стековом сенсоре Sony IMX636. Изделие в CSV обезличено («event cameras, DVS»); в качестве типового представителя взят Prophesee EVK4 HD. Каноническая масса базы 0,5 кг не менялась, доли посчитаны от реальной массы 40 г. Состав узлов: стековый сенсор Sony IMX636 (1280×720, пиксель 4,86 мкм — минимальный в отрасли на момент выпуска), плата USB 3.0, фрезерованный алюминиевый корпус 30×30×36 мм, байонет C/CS-mount; массовые доли узлов — оценка (разборок не найдено).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 4 частей:

- `часть_event_cameras_evk4_sensornyi_modul_imx636` — фотоприёмник;
- `часть_event_cameras_evk4_plata_interfeisa_usb` — электронная_плата;
- `часть_event_cameras_evk4_korpus_alyuminievogo_splava` — корпус;
- `часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta` — оптический_байонет;

## Используемые материалы

- `si` (форма: полупроводниковые кристаллы) → [`si`](../материалы/7440-21-3.md)
- `fr4` (форма: многослойные печатные платы) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: фрезерованные корпусные детали) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `latun_c36000` (форма: точёные кольца) → [`latun_c36000`](../материалы/latun_c36000.md)

## Используемые технологии

- [`3d-stacking_tsv`](../технологии/3d-stacking_tsv.md) — части: event_cameras_evk4_sensornyi_modul_imx636
- [`anodirovanie`](../технологии/anodirovanie.md) — части: event_cameras_evk4_korpus_alyuminievogo_splava
- [`event-driven_arhitektura`](../технологии/event-driven_arhitektura.md) — части: event_cameras_evk4_sensornyi_modul_imx636
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: event_cameras_evk4_korpus_alyuminievogo_splava
- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — части: event_cameras_evk4_plata_interfeisa_usb
- [`tokarnaya_obrabotka_chpu`](../технологии/tokarnaya_obrabotka_chpu.md) — части: event_cameras_evk4_uzel_krepleniya_i_bayoneta

## Принцип работы

Prophesee Metavision EVK4 HD — событийная USB-камера на стековом сенсоре Sony IMX636: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (полная масса EVK4 HD — 40 г без объектива, корпус из алюминиевого сплава (бриф Prophesee EVK4 2026); разбивку по узлам производитель не публикует — инженерная оценка от 40 г; сенсорный модуль для сравнения: модуль CenturyArks на IMX636 целиком весит ≈12 г).

## Варианты реализации

- Событийные камеры (DAVIS/DVX) разных разрешений.
- С APS-слоем (гибрид) и чисто DVS-варианты.

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Prophesee EVK4 HD (официальная страница + Manual 1.1 + Brief 2026): полный перечень по пунктам — stacked event-сенсор IMX636 (Sony+Prophesee, Si, пиксельный интеллект на кристалле), USB3-плата интерфейса (FR4), алюминиевый корпус, узел крепления с байонетом объектива (CS-mount): сопоставление обеих сторон — сенсорный модуль IMX636, плата интерфейса USB, корпус алюминиевого сплава, узел крепления/байонета — все 4 части BOM подтверждены; упущенных узлов нет; материалы (Si stacked-кристалл, FR4, Al) — класс по источникам; технологии источника (кремниевый фронтенд stacked-сенсора, SMT-монтаж платы, фрезеровка корпуса) имеют записи — https://www.prophesee.ai/event-camera-evk4
- Prophesee EVK4 HD — страница продукта (40 г, алюминиевый корпус, C/CS-mount) — https://www.prophesee.ai/event-camera-evk4
- PROPHESEE EVALUATION KIT 4 — HD, бриф 2026 (30×30×36 мм, 40 г, IMX636, aluminum alloy casing) — https://www.prophesee.ai/wp-content/uploads/2026/03/EVK4-HD-Prophesee-Evaluation-Kit-Brief-2026.pdf
- Sony IMX636-AAMR-C Product Brief (1280×720, 1/2,5", 3,0 В) — https://www.prophesee.ai/wp-content/uploads/2024/05/IMX636-Product-Brief-2024-v3.0.pdf
- Sony Semiconductor — выпуск стековых событийных сенсоров с пикселем 4,86 мкм — https://www.sony-semicon.com/en/news/2021/2021090901.html
- Prophesee/Sony — разработка стекового событийного сенсора — https://www.prophesee.ai/2020/02/19/prophesee-sony-stacked-event-based-vision-sensor
- EVK4 HD Evaluation Kit Camera Manual 1.1 (USB Type-C, USB 3.0) — https://www.prophesee.ai/wp-content/uploads/2023/01/EVK4-HD-Prophesee-Evaluation-Kit-Camera-Manual-1.1.pdf
- 1st Vision — Prophesee Metavision EVK4 HD (40 г, алюминиевый корпус, варианты крепления) — https://www.1stvision.com/cameras/EVK4-HD-USB-event-camera-evaluation-kit
- CenturyArks — первый коммерческий MIPI-модуль на IMX636 (28,5×31×35 мм, ≈12 г без объектива) — https://www.prophesee.ai/2025/10/28/centuryarks-launches-first-commercial-event-based-vision-camera-module-with-mipi-interface

## Декомпозиция

```mermaid
graph TD
    izdelie_event_cameras["izdelie_event_cameras"]
    n1["часть_event_cameras_evk4_sensornyi_modul_imx636"]
    izdelie_event_cameras --> n1
    n2["часть_event_cameras_evk4_plata_interfeisa_usb"]
    izdelie_event_cameras --> n2
    n3["часть_event_cameras_evk4_korpus_alyuminievogo_splava"]
    izdelie_event_cameras --> n3
    n4["часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta"]
    izdelie_event_cameras --> n4
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — стадия С5 (Трекер 12): пересверка по текущей редакции правил (2026-12-06): охват расширен с «материалы» до «материалы_и_технологии», сверка от полного перечня источника (анти-циркулярность, п. 1/4.6); прежние результаты сверки материалов не потеряны; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
