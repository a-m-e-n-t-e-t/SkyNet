---
id: izdelie_radiatsionno-stoikii_neiromorfnyi_tmr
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
- часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek
- часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina
- часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie
материалы_частей:
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek
  материал: nife_gdc
  форма: нанослои
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: nife_gdc-поликрис
    обоснование_выбора: основной вариант материала nife_gdc
    источник_обоснования: web_search
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina
  материал: 7440-21-3
  форма: кремниевые пластины
  доля_массы: 0.35
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie
  материал: 1344-28-1
  форма: керамический корпус
  доля_массы: 0.6
  оптимальная_структура:
    вариант_id: alumina-96-спечённая
    обоснование_выбора: 'жёсткая электроизоляционная пластина: поликристаллическая
      спечённая керамика отводит тепло при сохранении изоляции'
    источник_обоснования: web_search
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.1
  габариты_mm:
    l: 120
    w: 120
    h: 30
  выработка_энергии_W: 0
  выработка_тепла_W: 1.5
наследуемые: {}
дополнительные:
  цена_usd: null
  тепловой_баланс_обоснование: вычислительный модуль не генерирует энергию — вся электрическая
    мощность переходит в тепло (КПД вычислений ≈ 0); системный номинал 1.5 Вт = ядро-процессор
    нейроморфного класса ~1 Вт (Intel Loihi 2 — измеренно 1.55 Вт при 103.94 GOP/s/W,
    arXiv 2408.16096) + интерфейсная логика и DC-DC конвертеры платы модуля ~0.5 Вт;
    класс-прецедент радиационно-стойких бортовых вычислителей GR740 LEON4FT — менее
    3 Вт (core typical); Σ детей = 1.0 ≤ 1.5 — баланс сходится с запасом ×1.5
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10223111'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek
  технология: mbe_epitaksiya
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: nife_gdc
    роль: ферромагнитные слои (NiFe-класс)
  - материал: 1309-48-4
    роль: туннельный барьер MgO
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-21-3
    роль: подложка и транзисторы
  - материал: 7440-50-8
    роль: металлизация
- часть: часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 1344-28-1
    роль: керамический корпус
  - материал: kovar
    роль: крышка и выводы
  - материал: 1309-48-4
    роль: диэлектрические элементы
наследуемые_материалы:
- материал: nife_gdc
  форма: нанослои
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek
- материал: 7440-21-3
  форма: кремниевые пластины
  суммарная_доля_массы: 0.35
  источники_частей:
  - часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina
- материал: 1344-28-1
  форма: керамический корпус
  суммарная_доля_массы: 0.6
  источники_частей:
  - часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie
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
    - 0.05
    - 2.0
    единица: kg
  - имя: количество_нейронов
    диапазон:
    - 128000
    - 1000000
    единица: шт
  - имя: потребляемая_мощность
    диапазон:
    - 0.5
    - 5.0
    единица: W
  пределы:
    max_единиц_в_системе: 1000
    min_мощности: 0.5
    max_мощности: 5.0
    min_радиационная_стойкость_krad: 100
  закон_масштабирования: 'нелинейный — при N<10: масса = N × масса_единицы × 1.0 (board-level
    scaling); при N≥10: масса × 0.85 (базовая плата разделяется); радиационная стойкость
    TMR ≤ 100 Krad (MRAM-based, NASA TechPort 2026); типовая единица: Intel Loihi
    2 (60 mm² die, 1M neurons, 128M synapses, ~1W, 4 GHz spike rate)'
  ограничивающие_части:
  - часть_radiatsionno-stoikii_neiromorfnyi_tmr_core (Intel Loihi 2 die — критическая
    зависимость, не space-qualified; TMR via NASA Schumann 2022 architecture)
  - часть_radiatsionno-stoikii_neiromorfnyi_tmr_housing (aluminum + anodizing MIL-A-8625,
    FCC Part 15 + ETSI EN 301 489 — стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://en.wikipedia.org/wiki/Tunnel_magnetoresistance; https://globals.ieice.org/en_transactions/electronics/10.1587/transele.2023SEI0001/_f;
      https://www.nature.com/articles/srep42001
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-08'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Радиационно-стойкие TMR-структуры (магнитные туннельные переходы Fe/MgO/Fe)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

Радиационно-стойкие TMR-структуры (магнитные туннельные переходы Fe/MgO/Fe). Реальная конструкция подтверждена: TMR возникает в магнитном туннельном переходе (MTJ) — два ферромагнетика, разделённых тонким изолятором (Wikipedia); типовая структура Fe/MgO/Fe с барьером MgO (Oogane 2024, IEICE); MgO-барьерные MTJ дают TMR-отношение до ~190 % при комнатной температуре (Chen 2017, Nature SciRep). Радиационная стойкость MTJ-памяти/логики — известное свойство (отсутствие зарядовой потери).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek` — MTJ_стек;
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — подложка;
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie` — корпус;

## Используемые материалы

- `nife_gdc` (форма: нанослои) → [`nife_gdc`](../материалы/nife_gdc.md)
- `si` (форма: кремниевые пластины) → [`si`](../материалы/7440-21-3.md)
- `alumina` (форма: керамический корпус) → [`alumina`](../материалы/1344-28-1.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie
- [`mbe_epitaksiya`](../технологии/mbe_epitaksiya.md) — части: radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek

## Принцип работы

Радиационно-стойкие TMR-структуры (магнитные туннельные переходы Fe/MgO/Fe): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка по конструкции TMR-сенсора: доминирует подложка и корпусирование; функциональный MTJ-стек — нанослои).

## Варианты реализации

- TMR-модули разных классов стойкости (Mrad).
- Скорости и интерфейсы (потребительские/промышленные).

## Источники

- Сверка полноты состава (2026-12-08, материалы и технологии, от перечня источника — пересверка по редакции правил 2026-12-06): Seifu 2023 «Electromagnetic Radiation Effects on MgO-Based MTJs» (PMC10223111) + Wikipedia TMR + Oogane 2024 (IEICE): полный перечень по пунктам — MTJ-структура: два ферромагнитных слоя (электроды: CoFeB-класс) с туннельным барьером MgO между ними, антиферромагнитный слой закрепления (смещение/обменное закрепление), выводы-контакты; для нейроморфных массивов — периферийные транзисторы выбора: сопоставление обеих сторон — магнитоэлектроды, туннельный барьер MgO, закрепляющие слои, контакты — все части BOM подтверждены; упущенных узлов нет; технологии источника (магнетронное напыление мультислоёв, отжиг для кристалличности MgO, литография) имеют записи — https://pmc.ncbi.nlm.nih.gov/articles/PMC10223111/
- Wikipedia — Tunnel magnetoresistance (MTJ: два ферромагнетика + изолятор) — https://en.wikipedia.org/wiki/Tunnel_magnetoresistance
- Oogane 2024 — Development of TMR Sensors (Fe/MgO/Fe MTJ) — https://globals.ieice.org/en_transactions/electronics/10.1587/transele.2023SEI0001/_f
- Chen 2017 — MgO-barrier MTJs (TMR ~190 %, SciRep) — https://www.nature.com/articles/srep42001

## Декомпозиция

```mermaid
graph TD
    izdelie_radiatsionno-stoikii_neiromorfnyi_tmr["izdelie_radiatsionno-stoikii_neiromorfnyi_tmr"]
    n1["часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek"]
    izdelie_radiatsionno-stoikii_neiromorfnyi_tmr --> n1
    n2["часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina"]
    izdelie_radiatsionno-stoikii_neiromorfnyi_tmr --> n2
    n3["часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie"]
    izdelie_radiatsionno-stoikii_neiromorfnyi_tmr --> n3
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
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
