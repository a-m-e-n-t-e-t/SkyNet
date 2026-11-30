---
id: izdelie_intel_loihi_2
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: вычислительная
подтип: нейроморфный_процессор
стандарты:
- Intel 4 process
исследовательская_группа: group_intel_labs
родитель: null
дочерние_части:
- часть_intel_loihi_2_die
- часть_intel_loihi_2_substrate
- часть_intel_loihi_2_pins_balls
- часть_intel_loihi_2_thermal_spreader
- часть_intel_loihi_2_encapsulant
- часть_intel_loihi_2_capacitors
- часть_intel_loihi_2_pcb
материалы_частей:
- часть: часть_intel_loihi_2_die
  материал: si
  доля_массы: 0.0036
  оптимальная_структура:
    вариант_id: si-monokristallicheskaia-plastina
    обоснование_выбора: основной вариант материала si
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_substrate
  материал: ptfe
  доля_массы: 0.0132
  оптимальная_структура:
    вариант_id: ptfe-sintered
    обоснование_выбора: основной вариант материала ptfe
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_pins_balls
  материал: splav_sn-pb
  доля_массы: 0.0034
  оптимальная_структура:
    вариант_id: sn-pb-eutectichesnnyi
    обоснование_выбора: основной вариант материала splav_sn-pb
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_thermal_spreader
  материал: copper
  доля_массы: 0.0145
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_encapsulant
  материал: epoksid_epon_828_teta
  доля_массы: 0.25
  оптимальная_структура:
    вариант_id: epon-828-teta-отверждённый
    обоснование_выбора: 'сшитая аморфная сетка заливки: атмосферное аминное отверждение
      без термонагрузки на прибор, адгезия к металлам/керамике, низкая усадка'
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_capacitors
  материал: batio3
  доля_массы: 0.05
  оптимальная_структура:
    вариант_id: batio3-poli-ortonnnyi
    обоснование_выбора: основной вариант материала batio3
    источник_обоснования: web_search
- часть: часть_intel_loihi_2_pcb
  материал: fr4
  доля_массы: 0.6653
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'плоская несущая диэлектрическая подложка платы: стеклоткань
      E-стекла стабилизирует КТР в плоскости XY, бромированная эпоксидная матрица
      держит огнестойкость'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: si
  суммарная_доля_массы: 0.0036
  источники_частей:
  - часть_intel_loihi_2_die
- материал: ptfe
  суммарная_доля_массы: 0.0132
  источники_частей:
  - часть_intel_loihi_2_substrate
- материал: splav_sn-pb
  суммарная_доля_массы: 0.0034
  источники_частей:
  - часть_intel_loihi_2_pins_balls
- материал: copper
  суммарная_доля_массы: 0.0145
  источники_частей:
  - часть_intel_loihi_2_thermal_spreader
- материал: epoksid_epon_828_teta
  суммарная_доля_массы: 0.25
  источники_частей:
  - часть_intel_loihi_2_encapsulant
- материал: batio3
  суммарная_доля_массы: 0.05
  источники_частей:
  - часть_intel_loihi_2_capacitors
- материал: fr4
  суммарная_доля_массы: 0.6653
  источники_частей:
  - часть_intel_loihi_2_pcb
технологии_частей:
- часть: часть_intel_loihi_2_die
  технология: ion_implantation_si
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: si
    роль: обрабатываемый
- часть: часть_intel_loihi_2_substrate
  технология: bare-die_integration
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: bt_resin
    роль: обрабатываемый
- часть: часть_intel_loihi_2_pins_balls
  технология: galvanika
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper_alloy
    роль: обрабатываемый
- часть: часть_intel_loihi_2_thermal_spreader
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: copper
    роль: обрабатываемый
- часть: часть_intel_loihi_2_encapsulant
  технология: anderfill
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epoxy
    роль: обрабатываемый
- часть: часть_intel_loihi_2_capacitors
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: batio3
    роль: обрабатываемый
- часть: часть_intel_loihi_2_pcb
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: epoxy
    роль: обрабатываемый
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
основные:
  масса_kg:
    min: 0.005
    max: 0.05
    nominal: 0.01
  выработка_тепла_W:
    min: 0.5
    max: 1.5
    nominal: 1.0
наследуемые: {}
дополнительные:
  нейроны: 1000000
  синапсы: 120000000
  ядро_нейронов: 128
  процесс: Intel 4 (7nm EUV)
  источник: open-neuromorphic.org/hardware/loihi-2-intel
дата_создания: 2026-11-03
дата_обновления: 2026-11-30
источник: web_search
источник_разбора: веб-верификация
источник_url: https://www.intel.com/content/www/us/en/research/neuromorphic-computing-loihi-2-technology
источник_дата: 2026-11-09
---
# Изделие: Intel Loihi 2

## Описание

Intel Loihi 2 — нейроморфный исследовательский процессор второго поколения (Intel Labs, 2021): 128 полностью асинхронных нейронных ядер, до 1 млн нейронов и 120 млн синапсов на чип, программируемые динамики LIF-нейронов, асинхронный NoC (network-on-chip); техпроцесс Intel 4 (EUV). Пакет — BGA с BT-подложкой (bismaleimide triazine), Cu-теплосъёмником и MLCC-развязкой питания.

## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| подсистема | вычислительная | — | classify_subsystem |
| категория | электроника | — | синхронизировано с YAML |
| нейронные ядра | 128 (полностью асинхронные) | шт | Intel Loihi 2 brief (intel.com) |
| нейроны | до 1 000 000 | шт | Intel Loihi 2 / open-neuromorphic.org |
| синапсы | 120 000 000 | шт | open-neuromorphic.org |
| техпроцесс | Intel 4 (EUV) | — | Intel Loihi 2 brief |
| масса | 0.01 | kg | канон |
| выработка тепла | 1.0 (0.5–1.5) | W | канон |

## Состав

Изделие верхнего уровня (уровень 1), состоит из 7 частей:

- `часть_intel_loihi_2_die` — кремниевый_кристалл;
- `часть_intel_loihi_2_substrate` — подложка_FR5_BT;
- `часть_intel_loihi_2_pins_balls` — пины_BGA;
- `часть_intel_loihi_2_thermal_spreader` — теплораспределитель;
- `часть_intel_loihi_2_encapsulant` — инкапсулянт;
- `часть_intel_loihi_2_capacitors` — блокировка_питания;
- `часть_intel_loihi_2_pcb` — плата_носитель.

## Используемые технологии

(Ссылки на реальные_данные/технологии/ добавляются после связывания)

## Используемые материалы

- `si` → [`si`](../../../материалы/si.md)
- `ptfe` → [`ptfe`](../../../материалы/ptfe.md)
- `splav_sn-pb` → [`splav_sn-pb`](../../../материалы/splav_sn-pb.md)
- `copper` → [`copper`](../../../материалы/copper.md)
- `epoksid_epon_828_teta` → [`epoksid_epon_828_teta`](../../../материалы/epoksid_epon_828_teta.md)
- `batio3` → [`batio3`](../../../материалы/batio3.md)
- `fr4` → [`fr4`](../../../материалы/fr4.md)

## Принцип работы

Каждое из 128 ядер содержит генераторы спайков LIF-нейронов с программируемыми динамиками и синаптическую память; ядра соединены асинхронным NoC (network-on-chip) с 6-кратным иерархическим сжатием трафика. Событийная (event-driven) передача: нейрон выдаёт спайк только при превышении порога мембранного потенциала, питание расходуется пропорционально активности — отсюда низкое тепловыделение (1 Вт) против GPU. Кристалл смонтирован на BT-подложке (bare-die), теплосъём через Cu-крышку, питание фильтруется MLCC-блоком; BGA-выводы обеспечивают монтажную посадку на несущую плату.

## Источники

- CSV: `начальные данные_final.csv` (пользовательский ввод)
- Intel Labs — Next-Level Neuromorphic Computing: Intel Lab's Loihi 2 Chip: https://www.intel.com/content/www/us/en/research/neuromorphic-computing-loihi-2-technology (проверено 2026-11-09)
- Open Neuromorphic — A Look at Loihi 2 (128 ядер, 1 млн нейронов, 120 млн синапсов): https://open-neuromorphic.org/neuromorphic-computing/hardware/loihi-2-intel (проверено 2026-11-09)

---


## Декомпозиция

```mermaid
graph TD
    izdelie_intel_loihi_2["izdelie_intel_loihi_2"]
    n1["часть_intel_loihi_2_die"]
    izdelie_intel_loihi_2 --> n1
    n2["часть_intel_loihi_2_substrate"]
    izdelie_intel_loihi_2 --> n2
    n3["часть_intel_loihi_2_pins_balls"]
    izdelie_intel_loihi_2 --> n3
    n4["часть_intel_loihi_2_thermal_spreader"]
    izdelie_intel_loihi_2 --> n4
    n5["часть_intel_loihi_2_encapsulant"]
    izdelie_intel_loihi_2 --> n5
    n6["часть_intel_loihi_2_capacitors"]
    izdelie_intel_loihi_2 --> n6
    n7["часть_intel_loihi_2_pcb"]
    izdelie_intel_loihi_2 --> n7
```
