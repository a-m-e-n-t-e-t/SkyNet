---
id: material_sio2_amorphous
тип: материал
класс: керамика
химический_состав: 'SiO₂ (аморфный, некристаллический)'
структурные_варианты:
- id: sio2-amorfnyi
  вариант: аморфный
  основной: да
  существует: да
  описание: 'Аморфный диоксид кремния SiO₂: стекло/плёнка; диэлектрик (ε 3.9), барьер диффузии в полупроводниковой технологии'
  механические:
    плотность_кг_м3: 2200
    предел_прочности_МПа: null
    предел_текучести_МПа: null
    модуль_юна_ГПа: null
    коэффициент_пуассона: null
    относительное_удлинение_pct: null
    ударная_вязкость_Дж_см2: null
    усталостная_прочность_МПа: null
    твердость_hv: null
    твердость_hrc: null
    твердость_мооса: null
    коэффициент_демпфирования: null
  термические:
    температура_плавления_C: null
    теплопроводность_вт_м_к: null
    теплоёмкость_Дж_кг_К: null
    ктр_1_К: null
    минимальная_рабочая_температура_C: null
    максимальная_рабочая_температура_C: null
  электрические_магнитные:
    электропроводность_S_м: null
    магнитная_проницаемость: null
  прочее:
    пористость_pct: null
  химическая_стойкость:
    вода_и_влажность: null
    кислоты: null
    щёлочи: null
    солевой_туман: null
    растворители_и_топливо: null
    высокотемпературное_окисление: null
    уф_излучение: null
    радиация: null
    биоповреждения: null
    скорость_коррозии_мм_год: null
  экономика:
    цена_usd_kg: 1.1
    форма_поставки: 'плавленый кварц (труба/пруток)'
    условия_цены: 'порошок плавленого кварца: ~1100 USD/т (Chemanalyst, III кв. 2025 — источник карточки quartz); осаждённые плёнки SiO2 — технологический слой'
  источник_url: 'https://en.wikipedia.org/wiki/Silicon_dioxide'

применения_структур:
  'hybrid_agm':
    вариант_id: 'sio2-amorfnyi'
    описание: ''
  'микростекловолокно_eglass':
    вариант_id: 'sio2-amorfnyi'
    описание: ''
  'пирогенный_aerosil':
    вариант_id: 'sio2-amorfnyi'
    описание: ''
  'аэрогель_основа':
    вариант_id: 'sio2-amorfnyi'
    описание: ''
  'кварцевое_стекло':
    вариант_id: 'sio2-amorfnyi'
    описание: ''
сравнение_структур: {}
исследовательская_группа: null
стандарты: []
метаданные:
  версия_схемы: 10.3
  версия_данных: 'реальная'
  реальность: реальный
  доступность_tlr: 9
  статус: 'верифицировано'
  ии_перепроектирован: нет
  источник:
    тип: 'веб_поиск'
    разбор: 'v9.61 canonical'
    url: 'https://en.wikipedia.org/wiki/Fused_quartz'
    проверено: '2026-12-02'
  создано: '2026-11-09'
  обновлено: '2026-12-02'
---
# sio2_amorphous

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Цена (`экономика.цена_usd_kg`) указывается для каждого структурного варианта отдельно —
> моно- и поликристаллические формы, волокно/плёнка/порошок одного материала стоят по-разному.

## Описание

Аморфный SiO₂ — диоксид кремния без кристаллической решётки. Основа для аэрогелей (Aspen Pyrogel, Spaceloft), стекловолокна (E-glass), кварцевого стекла. Canonical sio2_amorphous описывает вещество; бренды аэрогелей и стёкол — закупочные sub-assemblies.

## Структура и варианты

| Вариант | `id` | Основной? | Когда выбирать |
|---|---|---|---|
| аморфный | `sio2-amorfnyi` | да | Аморфный диоксид кремния SiO₂: стекло/плёнка; диэлектрик (ε 3.9), барьер диффузии в полупроводниковой технолог… |

Числовые свойства и цены вариантов — в front matter (`структурные_варианты`); выбор для конкретного узла — в карточке изделия (`оптимальная_структура`, F62).


## Эксплуатационные особенности

- Рабочий диапазон температур: не задан числом в front matter — см. источники карточки.
- Химическая стойкость: среды не классифицированы — см. front matter.
- Обработка/переработка: промышленная форма поставки — плавленый кварц (труба/пруток); техпроцессы — в карточках технологий (обратные ссылки).
## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | материал | — | canon |


## Технологии получения

Термическое окисление Si (сухое/влажное) для подзатворных окислов; PECVD/PECVD-плёнки — из силана; TEOS-CVD;CMP-планаризация [cmp](../технологии/cmp.md).

## Применение в изделиях

**Используется в частях/изделиях (по BOM):**
- `izdelie_metalinza` — `часть_metalinza_prosvetlyayushchee_pokrytie` (доля 0.01), `(агрегат)`
- `izdelie_mmrtg` — `часть_mmrtg_thermal_insulation` (доля 0.1), `(агрегат)`
- `izdelie_svintsovo-kislotnye_akb` — `часть_svintsovo-kislotnye_akb_separator` (доля 0.02), `(агрегат)`
- `izdelie_termoelektricheskii_postoyannyi_magnit` — `часть_termoelektricheskii_postoyannyi_magnit_insulation` (доля 0.1), `(агрегат)`
- `izdelie_tpv` — `часть_tpv_opticheskii_filtr` (доля 0.0964), `(агрегат)`
- `часть_cw-lazer_cw_lazer_rezonatornaya_optika` — `часть_cw-lazer_cw_lazer_rezonatornaya_optika` (доля 0.3)
- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — `часть_mems-mikrofonov_mems_mikrofon_mems_chip` (доля 0.1)
- `часть_metalinza_prosvetlyayushchee_pokrytie` — `часть_metalinza_prosvetlyayushchee_pokrytie` (доля 0.6)
- `часть_mmrtg_thermal_insulation` — `часть_mmrtg_thermal_insulation` (доля 1.0)
- `часть_pezo-mems_pezo_mems_podlozhka_si` — `часть_pezo-mems_pezo_mems_podlozhka_si` (доля 0.05)
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — `часть_pezoelektricheskie_mems_kremnievye_membrany` (доля 0.05)
- `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` — `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` (доля 0.2)
- `часть_svintsovo-kislotnye_akb_separator` — `часть_svintsovo-kislotnye_akb_separator` (доля 1.0)
- `часть_termoelektricheskii_postoyannyi_magnit_insulation` — `часть_termoelektricheskii_postoyannyi_magnit_insulation` (доля 1.0)
- `часть_tpv_opticheskii_filtr` — `часть_tpv_opticheskii_filtr` (доля 0.5)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` — `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` (доля 0.2)

Полный список обратных ссылок ведёт CI в `_список_материалов.md`.

## Аналоги и заменители

- HfO₂-хай-к — замена подзатворного окисла.
- SiN — барьер/травильная маска.
- Low-k (SiOC) — межуровневый диэлектрик.

## Источники

- https://en.wikipedia.org/wiki/Silicon_dioxide

## Химический состав

SiO₂ (аморфный, некристаллический)

## Кристаллическая структура

аморфный (стекловидный)

<!-- AI review: confirmed template freshness -->

<!-- AI review: confirmed template freshness -->
