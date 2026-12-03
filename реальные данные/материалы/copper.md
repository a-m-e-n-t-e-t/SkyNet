---
id: material_copper
тип: материал
класс: металл
химический_состав: 'Cu ≥99.9% (электролитическая медь C11000/ETP)'
структурные_варианты:
- id: cu-etp-polikristallichesnnyi
  вариант: поликристаллический
  основной: да
  существует: да
  описание: 'Электролитическая медь Cu-ETP (C11000, ≥99.9 % Cu): ГЦК, рекуперированный отожжённый поликристалл; электропроводность 100 % IACS, теплопроводность 391 Вт/(м·К)'
  механические:
    плотность_кг_м3: 8940
    предел_прочности_МПа: 220   # 300 — номинал; диапазон 220–395 (v6: одно значение — одно свойство)
    предел_текучести_МПа: 69   # 150 — номинал; диапазон 70–310 (v6: одно значение — одно свойство)
    модуль_юна_ГПа: 117
    коэффициент_пуассона: 0.34
    относительное_удлинение_pct: 45
    ударная_вязкость_Дж_см2: 'не заполняется по причине: в источниках карточки числа нет; отожжённая медь предельно вязкая — Шарпи зависит от состояния поставки'
    усталостная_прочность_МПа: 90   # 90 — номинал; диапазон null–null (v6: одно значение — одно свойство)
    твердость_hv: 50
    твердость_hrc: 'не заполняется по причине: мягкий металл: 50 HV ≈ 0 HRC — шкала HRC неприменима (нормируется HRB/HRF)'
    твердость_мооса: 3
    коэффициент_демпфирования: 'не заполняется по причине: в источниках карточки числа нет (для металлов ~1e-4–1e-3, зависит от частоты/амплитуды)'
  термические:
    температура_плавления_C: 1085
    теплопроводность_вт_м_к: 391
    теплоёмкость_Дж_кг_К: 385
    ктр_1_К: 1.7e-05
    минимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет; ГЦК без хладноломкости — от криогенных'
    максимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет; ограничена отжигом холодной деформации (~150–250 °C) и окислением'
  электрические_магнитные:
    электропроводность_S_м: 58000000   # 5.8e7 — legacy карточки; IACS 100 % = 58 МСм/м (OFHC >100 % IACS, ESA)
    магнитная_проницаемость: 1.0   # диамагнетик (μr ≈ 1)
  прочее:
    пористость_pct: 'не заполняется по причине: катод/прокат — плотный металл'
  химическая_стойкость:
    вода_и_влажность: 3   # темнеет во влажной атмосфере (патина)
    кислоты: 2   # неокисляющие разбавленные — медленно; окисляющие (HNO₃) — быстро
    щёлочи: 4   # стоек к щелочам
    солевой_туман: 2   # солевая коррозия без защиты
    растворители_и_топливо: 5   # инертен
    высокотемпературное_окисление: 2   # оксидная плёнка CuO при нагреве на воздухе
    уф_излучение: 5   # металл
    радиация: 4   # радиационно стоек
    биоповреждения: 5   # медь биоцидна — контактная гибель микроорганизмов
    скорость_коррозии_мм_год: 'не заполняется по причине: в источниках карточки числа нет (атмосферная коррозия ~0.001–0.01 мм/год, патина стабилизирует)'
  экономика:
    цена_usd_kg: 6.0
    форма_поставки: проволока/катод/пруток
    условия_цены: 'Wikipedia, Prices of chemical elements: 6.00 USD/kg (LME-среднее, 2019)'
  источник_url: 'https://en.wikipedia.org/wiki/Copper'

  # legacy: примечание_верификация: отожжённое состояние OS050 (makeitfrom); ранее 300/150 без указания состояния
  # legacy: цена_usd_kg: 9.5
- id: copper-монокристаллический
  вариант: монокристаллический
  основной: нет
  существует: да
  описание: 'Монокристаллы Cu (ГЦК; анизотропия модуля Юнга: минимум ⟨100⟩, максимум ⟨111⟩ —
    номинал блока по ⟨110⟩): модельный объект физики пластичности, монохроматоры нейтронов,
    электроды поверхностной физики; поставляются исследовательскими фирмами (MaTecK: Au, Cu,
    Fe, Ni, W)'
  кристаллография:
    сингония: кубическая
    структурный_тип: ГЦК(FCC)
    пространственная_группа: Fm-3m
    размер_зерна_мкм: null
    текстура: нет
  механические:
    плотность_кг_м3: 8940   # инвариант ({W} Copper: 8.94 г/см³)
    предел_прочности_МПа: 'не заполняется по причине: зависит от ориентации и чистоты моно; в источниках карточки (mateck) чисел нет'
    предел_текучести_МПа: 'не заполняется по причине: зависит от ориентации; в источниках карточки чисел нет'
    модуль_юна_ГПа: 130
    коэффициент_пуассона: 0.34   # инвариант, как у поли-варианта карточки ({W} Copper)
    относительное_удлинение_pct: 'не заполняется по причине: зависит от ориентации моно; в источниках карточки чисел нет'
    ударная_вязкость_Дж_см2: 'не заполняется по причине: в источниках карточки чисел нет'
    усталостная_прочность_МПа: 'не заполняется по причине: в источниках карточки чисел нет'
    твердость_hv: 'не заполняется по причине: в источниках карточки чисел нет (близко к отожжённому поли: ~50 HV)'
    твердость_hrc: 'не заполняется по причине: мягкий металл — шкала HRC неприменима, как у поли-варианта'
    твердость_мооса: 3   # инвариант ({W} Copper: Mohs 3.0)
    коэффициент_демпфирования: 'не заполняется по причине: в источниках карточки чисел нет'
  термические:
    температура_плавления_C: 1085   # инвариант, как у поли-варианта карточки
    теплопроводность_вт_м_к: 391   # инвариант, как у поли-варианта карточки ({W} Copper)
    теплоёмкость_Дж_кг_К: 385   # инвариант, как у поли-варианта карточки
    ктр_1_К: 1.7e-05   # инвариант, как у поли-варианта карточки
    минимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки чисел нет; ГЦК — от криогенных'
    максимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки чисел нет'
  химическая_стойкость:
    вода_и_влажность: 3
    кислоты: 3
    щёлочи: 4
    солевой_туман: 1
    растворители_и_топливо: 4
    высокотемпературное_окисление: 3
    уф_излучение: 4
    радиация: 4
    биоповреждения: 3
  экономика:
    цена_usd_kg: 'не заполняется по причине: исследовательские монокристаллы (mateck, источник карточки) — цена за штуку, за кг не публикуется'
    форма_поставки: исследовательские цилиндры/диски
    условия_цены: единичные поставки исследовательского сортамента
  источник_url: https://www.mateck.com/material/metal-single-crystals
применения_структур:
  'обмотки_электрических_машин':
    вариант_id: 'cu-etp-polikristallichesnnyi'
    описание: 'трёхфазные обмотки BLDC/PMSM/асинхронных двигателей из эмаль-провода (ПЭТ-155, класс изоляции H 180 °C): витки в открытых пазах шихтованного магнитопровода, звезда/треугольник; медь ETP обеспечивает минимальные I²R-потери | свойства: удельная_проводимость_S_m=5.8e7; класс_изоляции=H (180 °C)'
    применение: 'обмотки статоров электродвигателей, трансформаторы, соленоиды'
  'внешние_электроды_и_терминация_MLCC':
    вариант_id: 'cu-etp-polikristallichesnnyi'
    описание: 'Базовый материал терминации MLCC (BME-конструкция): спечённый Cu-слой торцевых электродов, Ni-барьер 1–3 мкм и Sn-покрытие 3–10 мкм наносятся поверх (веб-верификация doeeet/TDK) | базовый слой торцевой терминации MLCC BME-конструкции: спечённая Cu-паста на торцах керамического блока, поверх Ni-барьер 1–3 мкм и Sn-покрытие 3–10 мкм | свойства: электропроводность_S_m=5.8e7; теплопроводность_W_mK=391'
    применение: 'низкоомная терминация MLCC (в т.ч. soft-termination серии TDK)'
  'шины_и_заземление':
    вариант_id: 'cu-etp-polikristallichesnnyi'
    описание: 'шины (bus bar), заземляющие проводники, коммутирующие и токоведущие детали, аноды, оснастка для сварки — классические применения Cu-ETP | свойства: IACS=100 %; плотность_kg_m3=8940'
    применение: 'электротехнические шины, заземление, токоподводы'
  'теплосъём_и_экранирование':
    вариант_id: 'cu-etp-polikristallichesnnyi'
    описание: 'радиаторы и тепловые трубки за счёт максимальной среди технических металлов теплопроводности, ЭМС-экраны и шасси | свойства: теплопроводность_W_mK=391; CTE=17 ppm/K'
    применение: 'теплоотводы, экраны, основания силовой электроники'
  'фольга_токосъёмника_анода':
    вариант_id: 'cu-etp-polikristallichesnnyi'
    описание: 'электролитическая Cu-фольга (Cu-ETP C11000) анодного токосъёмника Li-ion и твердотельных ячеек: классы толщин 4.5/6/8/9/10/12 мкм, равномерность ±1 мкм для 8–12 мкм; медь не образует интерметаллидов с литием и работает при низком потенциале LiC₆-анода (~0.1 В vs Li/Li⁺) — при потенциалах выше ~3.5 В окисляется, поэтому катодный токосъёмник выполняется из Al | свойства: электропроводность_S_m=5.8e7; толщина_мкм=4.5–12 (типовая 8); чистота=Cu ≥99.9 %'
    применение: 'анодные токосъёмники Li-ion и твердотельных аккумуляторов (MCMB/NMC-покрытие на фольге)'
исследовательская_группа: null
стандарты:
  - ASTM B152 (лист, полоса, плита и катаный пруток C11000)
  - ГОСТ 859-2014 (марки меди, М1)
  - UNS C11000 (EN CW004A / JIS C110)
сравнение_структур:
  отожжённая_мягкая:
    описание: 'Cu-ETP после рекристаллизационного отжига (температура 550–650 °C): мягкое состояние, максимальная пластичность и проводимость'
    свойства: {прочность_МПа: '220–250', предел_текучести_МПа: '~70', удлинение: '~45 %', твердость_HV: '~50'}
    применение: 'глубокая вытяжка, гибка, паяные термообменные детали'
  твёрдодеформированная:
    описание: 'холоднодеформированное состояние (твёрдотянутая/полутвёрдая прокатка): прочность растёт ценой пластичности и небольшого падения проводимости'
    свойства: {прочность_МПа: '340–395', предел_текучести_МПа: '280–310', удлинение: '8–10 %', твердость_HV: '90–110'}
    применение: 'шины, пружинящие токоведущие контакты, провода'
  спечённый_слой_терминации:
    описание: 'рабочее применение в этом контексте: Cu-паста, напечатанная на торцы MLCC и спечённая в восстановительной атмосфере N2/H2 — пористый поликристаллический слой, совместимый с Ni-барьером и керамикой'
    свойства: {толщина: '10–25 мкм (после спекания)'}
    применение: 'торцевые электроды BME-MLCC'
  бескислородная_OFE_C10200:
    описание: 'замена: бескислородная медь Cu-OFE (UNS C10200, Cu ≥ 99.99 %) — устойчива к водородному охрупчиванию при пайке в восстановительной атмосфере, где ETP с содержанием O2 ~0.02–0.04 % растрескивается'
    свойства: {Cu: '≥99.99 %', IACS: '101 %'}
    применение: 'высоконадёжная пайка, вакуумная техника, криогеника'
метаданные:
  версия_схемы: 10.3
  версия_данных: 'реальная'
  реальность: реальный
  доступность_tlr: 9
  статус: 'верифицировано'
  ии_перепроектирован: нет
  источник:
    тип: 'веб_поиск'
    разбор: 'веб-верификация'
    url: 'https://www.makeitfrom.com/material-properties/Annealed-OS050-C10100-Copper'
    проверено: '2026-12-02'
  создано: '2026-11-05'
  обновлено: '2026-12-02'
---
# copper

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Цена (`экономика.цена_usd_kg`) указывается для каждого структурного варианта отдельно —
> моно- и поликристаллические формы, волокно/плёнка/порошок одного материала стоят по-разному.

## Описание

Технически чистая электролитическая медь (Cu ≥99.9%, марка C11000/ETP, эквивалент M1): базовый конструкционный и электротехнический металл с удельной проводимостью 58 МСм/м (100% IACS), теплопроводностью 391 Вт/(м·К) и температурой плавления 1085 °C. В многослойных керамических конденсаторах (MLCC) BME-конструкции медь служит материалом базового слоя торцевой терминации: спечённая Cu-паста наносится на торцы керамического блока, поверх гальванически осаждаются Ni-барьер (1–3 мкм) и финишное Sn-покрытие (3–10 мкм). Поставляется в виде листов, прутков, проволоки и паст; полностью рециклируема.

## Структура и варианты

| Вариант | `id` | Основной? | Когда выбирать |
|---|---|---|---|
| поликристаллический | `cu-etp-polikristallichesnnyi` | да | Электролитическая медь Cu-ETP (C11000, ≥99.9 % Cu): ГЦК, рекуперированный отожжённый поликристалл; электропров… |
| монокристаллический | `copper-монокристаллический` | нет | Монокристаллы Cu (ГЦК; анизотропия модуля Юнга: минимум ⟨100⟩, максимум ⟨111⟩ — номинал блока по ⟨110⟩): модел… |

Числовые свойства и цены вариантов — в front matter (`структурные_варианты`); выбор для конкретного узла — в карточке изделия (`оптимальная_структура`, F62).


## Эксплуатационные особенности

- Рабочий диапазон температур: не задан числом в front matter — см. источники карточки.
- Химическая стойкость: среды не классифицированы — см. front matter.
- Обработка/переработка: промышленная форма поставки — проволока/катод/пруток; техпроцессы — в карточках технологий (обратные ссылки).
## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | материал | — | canon |


## Технологии получения

Пиро- и гидрометаллургия, электрорафинирование (катоды), переплав с непрерывным литьём, прокат и волочение [volochenie](../технологии/volochenie.md). Для плёнок — [galvanika](../технологии/galvanika.md).

## Применение в изделиях

**Используется в частях/изделиях (по BOM):**
- `izdelie_SkyNet-LegActuator` — `часть_SkyNet-LegActuator_knee` (доля 0.1667), `часть_SkyNet-LegActuator_ankle` (доля 0.1666), `(агрегат)`
- `izdelie_aesa_radar` — `часть_aesa_radar_aesa_antennaya_reshetka` (доля 0.12), `часть_aesa_radar_aesa_svch_trakt` (доля 0.12), `(агрегат)`, `(агрегат)`
- `izdelie_apa` — `часть_apa_vyvody_krepezh` (доля 0.15), `(агрегат)`
- `izdelie_asrg__ii` — `часть_asrg_regenerator__ii` (доля 0.012), `(агрегат)`
- `izdelie_brainchip_akida_2` — `часть_brainchip_akida_2_thermal_spreader` (доля 0.1), `(агрегат)`
- `izdelie_coilgun` — `часть_coilgun_coil` (доля 0.18), `часть_coilgun_switch` (доля 0.05), `(агрегат)`, `(агрегат)`
- `izdelie_dea` — `часть_dea_vysokovoltnye_vyvody` (доля 0.07), `(агрегат)`
- `izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist` — `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` (доля 0.3), `(агрегат)`
- `izdelie_elektroflyuidnye_volokna_mit` — `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` (доля 0.2), `(агрегат)`
- `izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza` — `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` (доля 0.15), `(агрегат)`
- `izdelie_emi-generator` — `часть_emi-generator_source` (доля 0.015), `часть_emi-generator_waveguide` (доля 0.15), `(агрегат)`, `(агрегат)`
- `izdelie_halve` — `часть_halve_thermal_spreader` (доля 0.064), `(агрегат)`
- `izdelie_hasel` — `часть_hasel_vysokovoltnyi_istochnik_vyvody` (доля 0.25), `(агрегат)`
- `izdelie_ibm_northpole` — `часть_ibm_northpole_thermal_spreader` (доля 0.24), `(агрегат)`
- `izdelie_induktivnyi_nakopitel` — `часть_induktivnyi_nakopitel_tokovvody` (доля 0.043), `часть_induktivnyi_nakopitel_switch` (доля 0.005), `часть_induktivnyi_nakopitel_cooling` (доля 0.072), `(агрегат)`, `(агрегат)`, `(агрегат)`
- `izdelie_intel_loihi_2` — `часть_intel_loihi_2_thermal_spreader` (доля 0.0145), `(агрегат)`
- `izdelie_ipg_yls-eco` — `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` (доля 0.18), `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` (доля 0.15), `(агрегат)`, `(агрегат)`
- `izdelie_kapillyarnaya_teplovaya_trubka` — `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` (доля 0.75), `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` (доля 0.1), `(агрегат)`, `(агрегат)`
- `izdelie_kondensatory_keramicheskie` — `часть_kondensatory_keramicheskie_outer_electrodes` (доля 0.0833), `часть_kondensatory_keramicheskie_termination` (доля 0.0938), `(агрегат)`
- `izdelie_marx_generator` — `часть_marx_generator_output_terminal` (доля 0.0202), `(агрегат)`
- `izdelie_mednyi_provod` — `часть_mednyi_provod_zhila` (доля 0.88), `(агрегат)`
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` — `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` (доля 0.6), `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` (доля 0.3), `(агрегат)`, `(агрегат)`
- `izdelie_minigun_m134` — `часть_minigun_m134_elektroprivod` (доля 0.13), `(агрегат)`
- `izdelie_mptm` — `часть_mptm_generator` (доля 0.22), `(агрегат)`
- `izdelie_nasa_asc-e_srsc` — `часть_nasa_asc-e_srsc_alternator` (доля 0.18), `(агрегат)`
- `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov` — `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` (доля 0.55), `(агрегат)`
- `izdelie_pezoelektricheskii_gromkogovoritel` — `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` (доля 0.07), `(агрегат)`
- `izdelie_polyimide_fpc` — `часть_polyimide_fpc_mednye_sloi` (доля 0.4), `(агрегат)`
- `izdelie_reversivnye_pelte` — `часть_reversivnye_pelte_electrodes` (доля 0.16), `(агрегат)`
- `izdelie_sic_mosfet` — `часть_sic_mosfet_lead_frame` (доля 0.3), `(агрегат)`
- `izdelie_termomoduli_pelte` — `часть_termomoduli_pelte_electrodes` (доля 0.1), `часть_termomoduli_pelte_wires` (доля 0.05), `(агрегат)`
- `izdelie_tpv-lenty` — `часть_tpv-lenty_cooling` (доля 0.2), `(агрегат)`
- `izdelie_tsa` — `часть_tsa_motor_maxon` (доля 0.55), `(агрегат)`
- `izdelie_tverdotelnye_akkumulyatory` — `часть_tverdotelnye_akkumulyatory_current_collector_cu` (доля 0.08), `(агрегат)`
- `часть_SkyNet-LegActuator_ankle` — `часть_SkyNet-LegActuator_ankle_двигатель` (доля 0.5257), `(агрегат)`
- `часть_SkyNet-LegActuator_ankle_двигатель` — `часть_SkyNet-LegActuator_ankle_двигатель` (доля 1.0)
- `часть_SkyNet-LegActuator_hip` — `часть_SkyNet-LegActuator_hip_двигатель` (доля 0.4636), `(агрегат)`
- `часть_SkyNet-LegActuator_hip_двигатель` — `часть_SkyNet-LegActuator_hip_двигатель` (доля 1.0)
- `часть_SkyNet-LegActuator_knee` — `часть_SkyNet-LegActuator_knee_двигатель` (доля 0.4616), `(агрегат)`
- `часть_SkyNet-LegActuator_knee_двигатель` — `часть_SkyNet-LegActuator_knee_двигатель` (доля 1.0)
- `часть_SkyNet-PowerBackpack_bms` — `часть_SkyNet-PowerBackpack_bms_шины` (доля 0.0778), `(агрегат)`
- `часть_SkyNet-PowerBackpack_bms_шины` — `часть_SkyNet-PowerBackpack_bms_шины` (доля 1.0)
- `часть_ads-b_priemnik_ads_b_plata_usb` — `часть_ads-b_priemnik_ads_b_plata_usb` (доля 0.4)
- `часть_ads-b_priemnik_ads_b_tuner_front_sdr` — `часть_ads-b_priemnik_ads_b_tuner_front_sdr` (доля 0.3)
- `часть_aesa_radar_aesa_antennaya_reshetka` — `часть_aesa_radar_aesa_antennaya_reshetka` (доля 0.45)
- `часть_aesa_radar_aesa_cifrovaya_plata` — `часть_aesa_radar_aesa_cifrovaya_plata` (доля 0.2)
- `часть_aesa_radar_aesa_svch_trakt` — `часть_aesa_radar_aesa_svch_trakt` (доля 0.6)
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` — `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` (доля 0.25)
- `часть_apa_vyvody_krepezh` — `часть_apa_vyvody_krepezh` (доля 0.6)
- `часть_asrg_regenerator__ii` — `часть_asrg_regenerator__ii` (доля 1.0)
- `часть_bldc_datchiki_holla` — `часть_bldc_datchiki_holla` (доля 0.2)
- `часть_bldc_enkoder_plata_s_chteniem` — `часть_bldc_enkoder_plata_s_chteniem` (доля 0.3)
- `часть_bldc_stator_s_obmotkami` — `часть_bldc_stator_s_obmotkami` (доля 0.4)
- `часть_brainchip_akida_2_thermal_spreader` — `часть_brainchip_akida_2_thermal_spreader` (доля 1.0)
- `часть_coilgun_coil` — `часть_coilgun_coil` (доля 1.0)
- `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` — `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` (доля 0.35)
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — `часть_cw-lazer_cw_lazer_plata_upravleniya` (доля 0.25)
- `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` — `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` (доля 0.1)
- `часть_dea_vysokovoltnye_vyvody` — `часть_dea_vysokovoltnye_vyvody` (доля 0.7)
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` — `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` (доля 1.0)
- `часть_dvs_dvs240_plata_elektroniki_imu` — `часть_dvs_dvs240_plata_elektroniki_imu` (доля 0.2)
- `часть_dvs_dvs240_razemnyi_uzel_usb` — `часть_dvs_dvs240_razemnyi_uzel_usb` (доля 0.4)
- `часть_dvs_dvs240_sensornyi_chip_dvs` — `часть_dvs_dvs240_sensornyi_chip_dvs` (доля 0.1)
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` — `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` (доля 0.6)
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` (доля 1.0)
- `часть_emi-generator_emi_generator_ekranirovannyy_korpus` — `часть_emi-generator_emi_generator_ekranirovannyy_korpus` (доля 0.08)
- `часть_emi-generator_source` — `часть_emi-generator_source` (доля 1.0)
- `часть_emi-generator_waveguide` — `часть_emi-generator_waveguide` (доля 1.0)
- `часть_event_cameras_evk4_plata_interfeisa_usb` — `часть_event_cameras_evk4_plata_interfeisa_usb` (доля 0.25)
- `часть_event_cameras_evk4_sensornyi_modul_imx636` — `часть_event_cameras_evk4_sensornyi_modul_imx636` (доля 0.1)
- `часть_flir_boson_640_boson_640_plata_obrabotki` — `часть_flir_boson_640_boson_640_plata_obrabotki` (доля 0.15)
- `часть_flir_boson_640_boson_640_zatvor_ffc` — `часть_flir_boson_640_boson_640_zatvor_ffc` (доля 0.35)
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — `часть_flir_lwir_2_vue_tz20_plata_upravleniya` (доля 0.25)
- `часть_flir_tau2_plata_elektroniki` — `часть_flir_tau2_plata_elektroniki` (доля 0.15)
- `часть_flir_tau2_zatvor_ffc` — `часть_flir_tau2_zatvor_ffc` (доля 0.35)
- `часть_halve_thermal_spreader` — `часть_halve_thermal_spreader` (доля 1.0)
- `часть_hasel_vysokovoltnyi_istochnik_vyvody` — `часть_hasel_vysokovoltnyi_istochnik_vyvody` (доля 0.6)
- `часть_ibm_northpole_thermal_spreader` — `часть_ibm_northpole_thermal_spreader` (доля 1.0)
- `часть_induktivnyi_nakopitel_cooling` — `часть_induktivnyi_nakopitel_cooling` (доля 1.0)
- `часть_induktivnyi_nakopitel_kriostat` — `часть_induktivnyi_nakopitel_kriostat` (доля 0.12)
- `часть_induktivnyi_nakopitel_switch` — `часть_induktivnyi_nakopitel_switch` (доля 1.0)
- `часть_induktivnyi_nakopitel_tokovvody` — `часть_induktivnyi_nakopitel_tokovvody` (доля 0.6)
- `часть_intel_loihi_2_thermal_spreader` — `часть_intel_loihi_2_thermal_spreader` (доля 1.0)
- `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` — `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` (доля 0.35)
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` (доля 0.25)
- `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` — `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` (доля 0.5)
- `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` — `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` (доля 0.45)
- `часть_iridium_sbd_transformer_l_diapazona` — `часть_iridium_sbd_transformer_l_diapazona` (доля 0.3)
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` — `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` (доля 1.0)
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` — `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` (доля 1.0)
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` — `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` (доля 0.3)
- `часть_kondensatory_keramicheskie_outer_electrodes` — `часть_kondensatory_keramicheskie_outer_electrodes` (доля 1.0)
- `часть_kondensatory_keramicheskie_termination` — `часть_kondensatory_keramicheskie_termination` (доля 1.0)
- `часть_lidar_os1_korpus` — `часть_lidar_os1_korpus` (доля 0.05)
- `часть_lidar_os1_lazernyi_peredatchik` — `часть_lidar_os1_lazernyi_peredatchik` (доля 0.3)
- `часть_lidar_os1_plata_upravleniya` — `часть_lidar_os1_plata_upravleniya` (доля 0.2)
- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — `часть_lidar_robosense_ac1_lazernaya_podsvetka` (доля 0.3)
- `часть_lidar_robosense_ac1_plata_fuzii` — `часть_lidar_robosense_ac1_plata_fuzii` (доля 0.2)
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` (доля 0.15)
- `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` — `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` (доля 0.35)
- `часть_marx_generator_bak_sf6` — `часть_marx_generator_bak_sf6` (доля 0.11)
- `часть_marx_generator_output_terminal` — `часть_marx_generator_output_terminal` (доля 1.0)
- `часть_mednyi_provod_zhila` — `часть_mednyi_provod_zhila` (доля 1.0)
- `часть_mems-imu_mems_imu_podlozhka_lga` — `часть_mems-imu_mems_imu_podlozhka_lga` (доля 0.3)
- `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` — `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` (доля 0.2)
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` — `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` (доля 0.7)
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` — `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` (доля 0.7)
- `часть_minigun_m134_elektroprivod` — `часть_minigun_m134_elektroprivod` (доля 0.4)
- `часть_mptm_generator` — `часть_mptm_generator` (доля 1.0)
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` (доля 0.02)
- `часть_mwir_2_kriokuler_stirlinga` — `часть_mwir_2_kriokuler_stirlinga` (доля 0.25)
- `часть_mwir_nbn_640_mikrokriokuler` — `часть_mwir_nbn_640_mikrokriokuler` (доля 0.25)
- `часть_nasa_asc-e_srsc_alternator` — `часть_nasa_asc-e_srsc_alternator` (доля 1.0)
- `часть_obd-ii_obd_ii_korpus_kabel` — `часть_obd-ii_obd_ii_korpus_kabel` (доля 0.3)
- `часть_obd-ii_obd_ii_plata_s_transformerom_can` — `часть_obd-ii_obd_ii_plata_s_transformerom_can` (доля 0.2)
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` — `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` (доля 0.9)
- `часть_pezo-mems_pezo_mems_korpus` — `часть_pezo-mems_pezo_mems_korpus` (доля 0.2)
- `часть_pezoelektricheskie_mems_korpus_lga` — `часть_pezoelektricheskie_mems_korpus_lga` (доля 0.2)
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` — `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` (доля 0.7)
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` — `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` (доля 0.35)
- `часть_pmut_korpus_chip` — `часть_pmut_korpus_chip` (доля 0.2)
- `часть_polyimide_fpc_mednye_sloi` — `часть_polyimide_fpc_mednye_sloi` (доля 0.9)
- `часть_quantum_cascade_laser_qcl_lazernyy_chip` — `часть_quantum_cascade_laser_qcl_lazernyy_chip` (доля 0.2)
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — `часть_quantum_cascade_laser_qcl_plata_drayvera` (доля 0.25)
- `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` — `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` (доля 0.1)
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` (доля 0.15)
- `часть_reversivnye_pelte_electrodes` — `часть_reversivnye_pelte_electrodes` (доля 1.0)
- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` (доля 0.1)
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` (доля 0.2)
- `часть_sic_mosfet_lead_frame` — `часть_sic_mosfet_lead_frame` (доля 1.0)
- `часть_starlink_mini_fazirovannaya_reshetka` — `часть_starlink_mini_fazirovannaya_reshetka` (доля 0.35)
- `часть_starlink_mini_sbc_catapult` — `часть_starlink_mini_sbc_catapult` (доля 0.1)
- `часть_termomoduli_pelte_electrodes` — `часть_termomoduli_pelte_electrodes` (доля 1.0)
- `часть_termomoduli_pelte_wires` — `часть_termomoduli_pelte_wires` (доля 1.0)
- `часть_tpv-lenty_cooling` — `часть_tpv-lenty_cooling` (доля 1.0)
- `часть_tpv_korpus_teplovoy_uzel` — `часть_tpv_korpus_teplovoy_uzel` (доля 0.25)
- `часть_tsa_motor_maxon` — `часть_tsa_motor_maxon` (доля 0.35)
- `часть_tverdotelnye_akkumulyatory_current_collector_cu` — `часть_tverdotelnye_akkumulyatory_current_collector_cu` (доля 1.0)
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` (доля 0.2)
- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` (доля 0.35)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` — `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` (доля 0.3)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` — `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` (доля 0.3)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` (доля 0.25)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` — `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` (доля 0.1)

Полный список обратных ссылок ведёт CI в `_список_материалов.md`.

## Аналоги и заменители

- Al — легче и дешевле, ~60 % проводимости меди.
- Латуни/бронзы — прочность и обрабатываемость, ниже проводимость.
- Cu-CFRP — жёсткость проводов, дороже.

## Источники

- [DOEEET: MLCC manufacturing process — Cu termination base, Ni barrier 1–3 µm, Sn plating 3–10 µm](https://www.doeeet.com/content/eee-components/passive-components/mlcc-manufacturing-process)
- [TDK: MLCC soft termination — base electrodes Cu, two-layer Ni-Sn plating](https://www.tdk-electronics.tdk.com/en/374108/tech-library/articles/products-technologies/products-technologies/tdk-expands-mlcc-lineup-with-new-state-of-the-art-low-resistance-soft-termination-types/3181946)
- [ASTM B152/B152M — Standard Specification for Copper Sheet, Strip, Plate, and Rolled Bar (включая UNS C11000)](https://www.astm.org/b0152_b0152m-19.html)
- [Aurubis: C11000 (Cu-ETP) datasheet — эквиваленты EN CW004A, JIS C110](https://www.aurubis.com/en/dam/jcr:ec116d17-1541-419a-a897-ad31b4fa6c93/c11000-cu-etp-us.2023-12-19-.pdf)
- [Aviva Metals: C11000 ETP — применения (bus bar, ground straps, commutators, welding fixtures)](https://www.avivametals.com/collections/copper-alloys/beryllium-copper/c11000-cda-110-cu-etp-electro)
- MaTecK, «Metal Single Crystals»: монокристаллы Au/Cu/Fe/Ni/W, точность ориентации <0,1°: <https://www.mateck.com/material/metal-single-crystals> (проверено 2026-12-01)

<!-- AI review: confirmed template freshness -->

<!-- AI review: confirmed template freshness -->
