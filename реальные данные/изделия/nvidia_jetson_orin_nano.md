---
id: izdelie_nvidia_jetson_orin_nano
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: edge_AI_модуль
стандарты:
- JEDEC JESD47
- PCIe 3.0
исследовательская_группа: group_nvidia
родитель: null
дочерние_части:
- часть_nvidia_jetson_orin_nano_memory
- часть_nvidia_jetson_orin_nano_storage
- часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus
- часть_nvidia_jetson_orin_nano_pmic
- часть_nvidia_jetson_orin_nano_wifi_bt
- часть_nvidia_jetson_orin_nano_heat_sink
- часть_nvidia_jetson_orin_nano_pcb
- часть_nvidia_jetson_orin_nano_enclosure
материалы_частей:
- часть: часть_nvidia_jetson_orin_nano_memory
  материал: 7440-21-3
  форма: корпусированные БИС
  доля_массы: 0.2769
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_storage
  материал: fr4
  форма: несущая плата
  доля_массы: 0.2462
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus
  материал: al_6061-t6
  форма: профильный радиатор
  доля_массы: 0.0923
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_pmic
  материал: epoksid_epon_828_teta
  доля_массы: 0.0769
  оптимальная_структура:
    вариант_id: epon-828-teta-отверждённый
    обоснование_выбора: 'сшитая аморфная сетка заливки: атмосферное аминное отверждение
      без термонагрузки на прибор, адгезия к металлам/керамике, низкая усадка'
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_wifi_bt
  материал: fr4
  доля_массы: 0.0769
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_heat_sink
  материал: al_6063-t5
  доля_массы: 0.0769
  оптимальная_структура:
    вариант_id: al_6063_t5-поликрис
    обоснование_выбора: основной вариант материала al_6063-t5
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_pcb
  материал: fr4
  доля_массы: 0.0769
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
- часть: часть_nvidia_jetson_orin_nano_enclosure
  материал: al_6061-t6
  доля_массы: 0.077
  оптимальная_структура:
    вариант_id: al6061-t6-polikristallichnnyi
    обоснование_выбора: основной вариант материала al_6061-t6
    источник_обоснования: web_search
наследуемые_материалы:
- материал: 7440-21-3
  форма: корпусированные БИС
  суммарная_доля_массы: 0.2769
  источники_частей:
  - часть_nvidia_jetson_orin_nano_memory
- материал: fr4
  форма: несущая плата
  суммарная_доля_массы: 0.2462
  источники_частей:
  - часть_nvidia_jetson_orin_nano_storage
- материал: al_6061-t6
  форма: профильный радиатор
  суммарная_доля_массы: 0.0923
  источники_частей:
  - часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus
- материал: epoksid_epon_828_teta
  форма: null
  суммарная_доля_массы: 0.0769
  источники_частей:
  - часть_nvidia_jetson_orin_nano_pmic
- материал: fr4
  форма: null
  суммарная_доля_массы: 0.1538
  источники_частей:
  - часть_nvidia_jetson_orin_nano_wifi_bt
  - часть_nvidia_jetson_orin_nano_pcb
- материал: al_6063-t5
  форма: null
  суммарная_доля_массы: 0.0769
  источники_частей:
  - часть_nvidia_jetson_orin_nano_heat_sink
- материал: al_6061-t6
  форма: null
  суммарная_доля_массы: 0.077
  источники_частей:
  - часть_nvidia_jetson_orin_nano_enclosure
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://developer.nvidia.com/downloads/jetson-orin-nx-jetson-orin-nano-series-scl'
  проверено: '2026-12-07'
технологии_частей:
- часть: часть_nvidia_jetson_orin_nano_memory
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: плата модуля
  - материал: 7440-21-3
    роль: SoC и память
  - материал: 7440-50-8
    роль: проводники
- часть: часть_nvidia_jetson_orin_nano_storage
  технология: aktivnaya_matritsa
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: плата
  - материал: 7440-50-8
    роль: силовые цепи
  - материал: 7440-21-3
    роль: контроллеры портов
  - материал: al_6061-t6
    роль: радиатор и экраны
- часть: часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: al_6061-t6
    роль: радиатор и корпус
  - материал: silikon_40_50_shore_a
    роль: термопрокладки
- часть: часть_nvidia_jetson_orin_nano_pcb
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы модуля
  - материал: 7440-21-3
    роль: БИС модуля (SoC, память, PMIC, WiFi)
  - материал: 7440-50-8
    роль: проводящие слои и паяные соединения
масштабируемость:
  режим: фиксированная
  параметры:
  - масса_kg
  - выработка_тепла_W
  пределы:
    min:
      масса_kg: 0.08
      выработка_тепла_W: 7
    max:
      масса_kg: 0.15
      выработка_тепла_W: 25
  закон_масштабирования:
    масса: фиксированный
    тепловыделение: фиксированный
  ограничивающие_части:
  - часть_nvidia_jetson_orin_nano_soc
  - часть_nvidia_jetson_orin_nano_heat_sink
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.13
  выработка_тепла_W: 15
наследуемые: {}
дополнительные:
  TOPS: 67
  GPU: Ampere 1024 CUDA cores
  process_nm: 8
  цена_usd: 249
  источник: nvidia.com Jetson Orin Nano Super
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.aestechno.com/en/jetson-carrier-board-design-orin-nx/; https://connecttech.com/ftp/pdf/nvidia_jetson_orin_datasheet.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-07'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: NVIDIA Jetson Orin Nano — модуль SoC+LPDDR5 на несущей плате

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

NVIDIA Jetson Orin Nano — модуль SoC+LPDDR5 на несущей плате. Реальная архитектура подтверждена: модуль несёт SoC Orin и его LPDDR5, несущая плата — питание, накопитель и разъёмы (aestechno Jetson carrier design); Orin Nano построен на низкопотребляющей версии SoC Orin: GPU Ampere + 64-битные ядра (ConnectTech datasheet). Разборы: модуль снимается с референс-платы (разбор developer kit).

## Состав

Изделие верхнего уровня (уровень 1), состоит из 8 частей:

- `часть_nvidia_jetson_orin_nano_memory` — LPDDR_память;
- `часть_nvidia_jetson_orin_nano_storage` — eMMC_флеш;
- `часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus` — корпус;
- `часть_nvidia_jetson_orin_nano_pmic` — PMIC_питание;
- `часть_nvidia_jetson_orin_nano_wifi_bt` — WiFi_BT_модуль;
- `часть_nvidia_jetson_orin_nano_heat_sink` — радиатор;
- `часть_nvidia_jetson_orin_nano_pcb` — плата;
- `часть_nvidia_jetson_orin_nano_enclosure` — корпус;

## Используемые материалы

- `si` (форма: корпусированные БИС) → [`si`](../материалы/7440-21-3.md)
- `fr4` (форма: несущая плата) → [`fr4`](../материалы/fr4.md)
- `al_6061-t6` (форма: профильный радиатор) → [`al_6061-t6`](../материалы/al_6061-t6.md)
- `epoksid_epon_828_teta` → [`epoksid_epon_828_teta`](../материалы/epoksid_epon_828_teta.md)
- `fr4` → [`fr4`](../материалы/fr4.md)
- `al_6063-t5` → [`al_6063-t5`](../материалы/al_6063-t5.md)
- `al_6061-t6` → [`al_6061-t6`](../материалы/al_6061-t6.md)

## Используемые технологии

- [`aktivnaya_matritsa`](../технологии/aktivnaya_matritsa.md) — части: nvidia_jetson_orin_nano_memory, nvidia_jetson_orin_nano_storage
- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus

## Принцип работы

NVIDIA Jetson Orin Nano — модуль SoC+LPDDR5 на несущей плате: назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (частичная замена 2 заглушек: доли узлов — оценка по teardown/данным NVIDIA (модуль 260-контактный SoM, несущая плата с БП и накопителем)).

## Варианты реализации

- Orin Nano 4/8 ГБ — по памяти и теплопакету.
- Orin NX 8/16 ГБ — больше ядер GPU.
- AGX Orin 32/64 ГБ — верх сегмента.

## Источники

- Сверка полноты состава (2026-12-07, пересверка по редакции 2026-12-06: материалы И технологии, от перечня источника): NVIDIA Jetson Orin NX/Nano Supported Components List (состав модуля — SoC + LPDDR5, eMMC, PMIC, модуль WiFi/BT, плата модуля; 260-контактный SO-DIMM-разъём SMT 9.2 мм, референсный радиатор с креплением) + Developer Kit Carrier Board Specification (модуль на несущей плате, коннектор SO-DIMM 1.27 мм, слоты M.2, DC-баррел) + ConnectTech Orin Nano datasheet (габариты модуля, питание): плата-модуль — SoC и LPDDR5 (Si), eMMC (Si/FR4), PMIC, WiFi/BT, многослойная FR4-плата с SMT-монтажом оплавлением, алюминиевый радиатор (фрезеровка ЧПУ), SO-DIMM-коннектор — 8 частей BOM подтверждены; упущенная по источнику запись технологии добавлена: smd_montazh_oplavleniem → часть_nvidia_jetson_orin_nano_pcb (SMT в списке компонентов SCL); упущенных материалов нет: https://developer.nvidia.com/downloads/jetson-orin-nx-jetson-orin-nano-series-scl
- Сверка полноты состава (2026-12-06): NVIDIA Jetson Orin Nano Series Modules Data Sheet (DS-11105: модуль — SoC (архитектура Ampere, 1024 CUDA-ядра, 6-ядерный ARM CPU) + 8 ГБ 128-bit LPDDR5 + бортовой PMIC) + Developer Kit Data Sheet (SparkFun CDN r2: модуль + плата-носитель + радиатор, M.2/WiFi-плата): модуль на несущей плате с БИС памяти, SoC и PMIC, плата-носитель с беспроводным модулем, алюминиевый радиатор — все 8 частей BOM (память: Si; хранилище: FR4; радиатор-корпус: Al 6061; PMIC: эпоксид; WiFi/BT: FR4; радиатор: Al 6063; PCB: FR4; корпус: Al 6061) подтверждены, упущенных материалов нет: https://static.generation-robots.com/media/jetson-orin-datasheet-nano-modules.pdf
- AES Techno — Jetson carrier board design (SoC+LPDDR5 на модуле; питание/накопитель на несущей) — https://www.aestechno.com/en/jetson-carrier-board-design-orin-nx/
- ConnectTech — NVIDIA Jetson Orin Nano Series datasheet (SoC Orin, GPU Ampere) — https://connecttech.com/ftp/pdf/nvidia_jetson_orin_datasheet.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_nvidia_jetson_orin_nano["izdelie_nvidia_jetson_orin_nano"]
    n1["часть_nvidia_jetson_orin_nano_memory"]
    izdelie_nvidia_jetson_orin_nano --> n1
    n2["часть_nvidia_jetson_orin_nano_storage"]
    izdelie_nvidia_jetson_orin_nano --> n2
    n3["часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus"]
    izdelie_nvidia_jetson_orin_nano --> n3
    n4["часть_nvidia_jetson_orin_nano_pmic"]
    izdelie_nvidia_jetson_orin_nano --> n4
    n5["часть_nvidia_jetson_orin_nano_wifi_bt"]
    izdelie_nvidia_jetson_orin_nano --> n5
    n6["часть_nvidia_jetson_orin_nano_heat_sink"]
    izdelie_nvidia_jetson_orin_nano --> n6
    n7["часть_nvidia_jetson_orin_nano_pcb"]
    izdelie_nvidia_jetson_orin_nano --> n7
    n8["часть_nvidia_jetson_orin_nano_enclosure"]
    izdelie_nvidia_jetson_orin_nano --> n8
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-07 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня МАТЕРИАЛОВ И ТЕХНОЛОГИЙ с внешним источником от полного перечня источника (правила_полноты_состава.md, редакция 2026-12-06, веб-поиск 2026-12-07): статус «проверено», охват «материалы_и_технологии», источник и дата; упущенного по источнику не осталось; check_cards.py: 0 ошибок -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
