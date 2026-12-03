---
id: material_si
тип: материал
класс: полупроводник
химический_состав: 'Si (кремний); электронный сорт ≥99.9999999% (9N) для подложек ИС, солнечный ≥99.9999% (6N), металлургический ~98–99% (Si-Fe, Si-Ca примеси)'
структурные_варианты:
- id: si-monokristallicheskaia-plastina
  вариант: монокристаллический
  основной: да
  существует: да
  описание: 'Монокристаллический кремний (Czochralski, [100]-ориентация): пластины для полупроводниковых приборов, ИС, фотоэлементов; алмазная решётка, a = 5.431 Å'
  механические:
    плотность_кг_м3: 2329
    предел_прочности_МПа: 166   # 166 — номинал; диапазон 100–7000 (v6: одно значение — одно свойство)
    предел_текучести_МПа: 'не заполняется по причине: хрупкое разрушение при 20 °C — текучести нет (тело карточки: пластичность только выше ~600 °C)'
    модуль_юна_ГПа: 130
    коэффициент_пуассона: 0.28
    относительное_удлинение_pct: 'не заполняется по причине: хрупкий монокристалл — разрушение упругое, удлинение до разрыва ~0'
    ударная_вязкость_Дж_см2: 'не заполняется по причине: для хрупких монокристаллов Шарпи не нормируется; нормируется вязкость разрушения K1c ≈ 0.9–1.1 МПа·√м (тело карточки)'
    усталостная_прочность_МПа: 'не заполняется по причине: в источниках карточки числа нет; усталость нормируется на уровне пластин/МЭМС-балок, не материала'
    твердость_hv: 1150
    твердость_hrc: 'не заполняется по причине: 1150 HV выше верхней границы шкалы HRC (~70)'
    твердость_мооса: 7
    коэффициент_демпфирования: 'не заполняется по причине: в источниках карточки числа нет (для МЭМС-резонаторов задётся конструкцией)'
  термические:
    температура_плавления_C: 1414
    теплопроводность_вт_м_к: 148
    теплоёмкость_Дж_кг_К: 700
    ктр_1_К: 2.6e-06
    минимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет; алмазная решётка без хладноломкости — работает от криогенных'
    максимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет; ограничение накладывают узлы приборов (диффузия/пассивация), а не кристалл'
  электрические_магнитные:
    электропроводность_S_м: 0.00031
    магнитная_проницаемость: 1.0
  прочее:
    пористость_pct: 'не заполняется по причине: плотный монокристалл — пор нет'
  химическая_стойкость:
    вода_и_влажность: 4   # химия инвариантна — зеркально второму варианту карточки
    кислоты: 3   # химия инвариантна — зеркально второму варианту карточки
    щёлочи: 1   # химия инвариантна — зеркально второму варианту карточки (KOH травит Si)
    солевой_туман: 4   # химия инвариантна — зеркально второму варианту карточки
    растворители_и_топливо: 4   # химия инвариантна — зеркально второму варианту карточки
    высокотемпературное_окисление: 3   # химия инвариантна — зеркально второму варианту карточки (защитный SiO₂ выше ~900 °C)
    уф_излучение: 4   # химия инвариантна — зеркально второму варианту карточки
    радиация: 4   # химия инвариантна — зеркально второму варианту карточки
    биоповреждения: 4   # химия инвариантна — зеркально второму варианту карточки
    скорость_коррозии_мм_год: 'не заполняется по причине: полупроводник — металлургическая коррозия неприменима (травление HF/HNO₃ — техпроцесс, не коррозия)'
  экономика:
    цена_usd_kg: 8   # legacy карточки
    форма_поставки: 'пластина (вафер)'
    условия_цены: 'цена за пластину: полупроводниковая 300 мм и солнечная 210 мм различаются на порядки (прецедент подложек 4H-SiC)'
  источник_url: 'https://en.wikipedia.org/wiki/Silicon'

  # legacy: псевдонимы: ['material_silicon_wafer']
  # legacy: цена_usd_kg: 8
- id: si-поликристаллический
  вариант: поликристаллический
  основной: нет
  существует: да
  описание: 'Литой mc-Si направленной кристаллизации (ростовые тигли): зёрна мм–см, границы
    зёрен — центры рекомбинации, снижают КПД пластин относительно mono-CZ (подробности и цифры
    — в сравнение_структур карточки); кристаллография и инвариантные свойства совпадают с моно
    (шапка)'
  кристаллография:
    сингония: кубическая
    структурный_тип: алмазная
    пространственная_группа: Fd-3m
    размер_зерна_мкм: 3000   # номинал; зёрна мм–см по описанию варианта
    текстура: нет
  механические:
    плотность_кг_м3: 2329   # инвариант химической природы, как у моно-варианта карточки
    предел_прочности_МПа: 'не заполняется по причине: хрупкий, как моно, но прочность определяется дефектами литья и границами зёрен; одного числа в источниках карточки нет'
    предел_текучести_МПа: 'не заполняется по причине: хрупкое разрушение — текучести нет (как у моно-варианта)'
    модуль_юна_ГПа: 'не заполняется по причине: поликристалл изотропен в среднем; E зёрен между 130 и 188 ГПа по ориентациям (сравнение_структур карточки) — одного числа в источниках нет'
    коэффициент_пуассона: 'не заполняется по причине: изотропен в среднем; в источниках карточки одного числа нет'
    относительное_удлинение_pct: 'не заполняется по причине: хрупкий — разрушение упругое, как у моно'
    ударная_вязкость_Дж_см2: 'не заполняется по причине: хрупкий — Шарпи не нормируется (K1c ≈ 0.9–1.1 МПа·√м, как у моно)'
    усталостная_прочность_МПа: 'не заполняется по причине: в источниках карточки числа нет'
    твердость_hv: 1150   # инвариант химической природы, как у моно-варианта карточки
    твердость_hrc: 'не заполняется по причине: 1150 HV выше шкалы HRC (~70), как у моно'
    твердость_мооса: 7   # инвариант, как у моно-варианта карточки
    коэффициент_демпфирования: 'не заполняется по причине: в источниках карточки числа нет'
  термические:
    температура_плавления_C: 1414   # инвариант, как у моно-варианта карточки
    теплопроводность_вт_м_к: 133   # на 5–15 % ниже моно (148) — сравнение_структур карточки; номинал ~133
    теплоёмкость_Дж_кг_К: 700   # инвариант, как у моно-варианта карточки
    ктр_1_К: 2.6e-06   # инвариант, как у моно-варианта карточки
    минимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет; без хладноломкости — от криогенных'
    максимальная_рабочая_температура_C: 'не заполняется по причине: в источниках карточки числа нет'
  химическая_стойкость:
    вода_и_влажность: 4
    кислоты: 3
    щёлочи: 1
    солевой_туман: 4
    растворители_и_топливо: 4
    высокотемпературное_окисление: 3
    уф_излучение: 4
    радиация: 4
    биоповреждения: 4
  экономика:
    цена_usd_kg: 6   # на 20–30 % дешевле mono-CZ (условия_цены карточки); моно 8 (legacy)
    форма_поставки: слитки, пластины 150–200 мм (стандарты М10/М12)
    условия_цены: на 20–30 % дешевле mono-CZ (см. сравнение_структур)
  источник_url: https://www.pveducation.org/pvcdrom/manufacturing-si-cells/multi-crystalline-silicon
применения_структур:
  'подложки_ис_и_мэмс':
    вариант_id: 'si-monokristallicheskaia-plastina'
    описание: 'Подложки ИС/МЭМС требуют бездефектной монокристаллической решётки: однородные легирующие профили, предсказуемая плоскость спайки (100)/(111), изотропная оксидация; E⟨100⟩=130 ГПа, k=148 Вт/(м·К), ρи=3.2e5 Ω·см (300 K). Поликремний (cast) дешевле на 20–30% — годен для солнечных пластин; a-Si:H — для TFT-матриц и тонкоплёночного PV, где аморфная фаза даёт большой Eg≈1.7 эВ | Полированные монокристаллические пластины CZ 150–300 мм, ориентация (100), толщина 525–775 мкм, удельное сопротивление по легированию B (p) / P, As (n) от 0.0005 до 100 Ω·см; базовая подложка CMOS, памяти, МЭМС-мембран, балок и резонаторов'
    применение: 'топологические нормы 3–90 нм, МЭМС-акселерометры/гироскопы, ИК-микроболометрические мембраны'
  'солнечные_элементы':
    вариант_id: 'si-monokristallicheskaia-plastina'
    описание: 'Пластины mono-CZ или поликристаллические (cast mc-Si) 150–200 мм толщиной 150–200 мкм; mc-Si с границами зёрен мм–см масштаба дешевле, но ниже КПД'
    применение: 'фотоэлектрические модули, включая бортовое электропитание БПЛА и наземных систем'
  'тонкоплёночный_a_si_h':
    вариант_id: 'si-monokristallicheskaia-plastina'
    описание: 'Аморфный гидрогенизированный кремний a-Si:H, PECVD-осаждение плёнок 0.2–1 мкм на стекло/полимер при 200–350 °C; носители заряда в TFT-матрицах дисплеев и тонкоплёночных PV'
    применение: 'TFT-матрицы ЖК/ OLED-дисплеев, тонкоплёночные солнечные модули, рентген-детекторы'
сравнение_структур:
  mono_cz_100:
    описание: "Монокристалл Чохральского (CZ), ориентация (100): тигельное выращивание из расплава 1414 °C, кислород 5–20 ppma (упрочняет против сдвига дислокаций); стандарт подложек ИС"
    свойства: "E=130 ГПа ⟨100⟩ / 169 ⟨110⟩ / 188 ⟨111⟩ (анизотропия, Hopcroft JMEMS 2010); ν=0.28; k=148 Вт/(м·К); ρи=3.2e5 Ω·см; плотность 2329 кг/м³"
    применение: "CMOS/память, МЭМС, фотодетекторы, силовые приборы до 600 В"
    источник_url: "https://sites.engineering.ucsb.edu/~sumita/courses/Courses/ME141B/HopcroftJMEMS.pdf"
  mono_fz:
    описание: "Монокристалл бестигельной зонной плавки (Float Zone): не контактирует с расплавом тигля — минимальные O и C, чистота до 13N; максимально достижимое удельное сопротивление"
    свойства: "ρ до >10 kΩ·см (практический предел детектирования); кислород <1 ppma; механически более хрупок без O-упрочнения; k и E как у CZ"
    применение: "силовая электроника высокого напряжения (тиристоры, IGBT, диоды >1.7 кВ), детекторы ионизирующего излучения"
    источник_url: "https://www.el-cat.com/silicon-properties.htm"
  poly_cast_mc_si:
    описание: "Литой поликристаллический кремний (mc-Si, directional solidification): слитки до 1000 кг, зёрна мм–см; на 20–30% дешевле mono-CZ за счёт отсутствия затравочного вытягивания"
    свойства: "k ниже mono на 5–15% (рассеяние на границах зёрен); механически изотропен в среднем; Eg эффективный 1.12 эВ, рекомбинация на границах зёрен снижает КПД до 17–20%"
    применение: "солнечные пластины, слитки для резки, металлургический передел"
    источник_url: "https://waferpro.com/discover-the-silicon-substrate-thermal-conductivity/"
  a_si_h_аморфный:
    описание: "Аморфный гидрогенизированный кремний (a-Si:H), PECVD из SiH₄ при 200–350 °C: непрерывная случайная сетка с 5–15 ат.% H, пассивирующая оборванные связи"
    свойства: "Eg≈1.7 эВ; k≈1.5–2 Вт/(м·К); плотность ~2150–2200 кг/м³; подвижность носителей 0.5–1 см²/(В·с) — на 3 порядка ниже кристалла; большой optical absorption"
    применение: "TFT-матрицы дисплеев, тонкоплёночные PV, пассивные сенсорные слои"
    источник_url: "https://www.el-cat.com/silicon-properties.htm"
исследовательская_группа: null
стандарты:
  - SEMI M1 (полированные монокремниевые пластины 100–300 мм, ориентации/легирование/дефекты)
  - SEMI M8 (поликремний, сорта по содержанию доноров/акцепторов)
  - ГОСТ 19658-81 (кремний монокристаллический для изделий электронной техники)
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
    url: 'https://periodictable.com/Elements/014/data.html'
    проверено: '2026-12-01'
  создано: '2026-11-03'
  обновлено: '2026-12-01'
---
# si

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Цена (`экономика.цена_usd_kg`) указывается для каждого структурного варианта отдельно —
> моно- и поликристаллические формы, волокно/плёнка/порошок одного материала стоят по-разному.

## Описание

Кремний — базовый полупроводник микроэлектроники: алмазная кубическая решётка Fd-3m (a = 0.54311 нм при 300 K), непрямая запрещённая зона 1.12 эВ, собственное удельное сопротивление 3.2·10⁵ Ω·см при 300 K. Управляемое легирование B/P/As в диапазоне 10¹³–10²⁰ см⁻³ изменяет проводимость на 7 порядков — основа планарной технологии. Электронный сорт 9N получают последовательной дистилляцией хлорсиланов и зонной плавкой; монокристаллы выращивают методами Чохральского (CZ, подложки ИС) и бестигельной зонной плавки (FZ, силовая электроника высокого напряжения).

Полное наименование (как в CSV): `Si`

## Структура и варианты

| Вариант | `id` | Основной? | Когда выбирать |
|---|---|---|---|
| монокристаллический | `si-monokristallicheskaia-plastina` | да | Монокристаллический кремний (Czochralski, [100]-ориентация): пластины для полупроводниковых приборов, ИС, фото… |
| поликристаллический | `si-поликристаллический` | нет | Литой mc-Si направленной кристаллизации (ростовые тигли): зёрна мм–см, границы зёрен — центры рекомбинации, сн… |

Числовые свойства и цены вариантов — в front matter (`структурные_варианты`); выбор для конкретного узла — в карточке изделия (`оптимальная_структура`, F62).


## Эксплуатационные особенности

- Рабочий диапазон температур: не задан числом в front matter — см. источники карточки.
- Химическая стойкость: среды не классифицированы — см. front matter.
- Обработка/переработка: промышленная форма поставки — пластина (вафер); техпроцессы — в карточках технологий (обратные ссылки).
## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | материал | — | canon |


## Технологии получения

Поликремний: Сименс-процесс (SiHCl₃, водородное восстановление); монокристалл — [metod_chohralskogo](../технологии/metod_chohralskogo.md) (CZ) или зонная плавка (FZ); пластины — резка/шлифовка/полировка (CMP [cmp](../технологии/cmp.md)).

## Применение в изделиях

**Используется в частях/изделиях (по BOM):**
- `izdelie_ads-b_priemnik` — `часть_ads-b_priemnik_ads_b_tuner_front_sdr` (доля 0.2), `(агрегат)`
- `izdelie_bldc_enkoder` — `часть_bldc_enkoder_sensornyi_chip` (доля 0.05), `(агрегат)`
- `izdelie_brainchip_akida_2` — `часть_brainchip_akida_2_die` (доля 0.0057), `(агрегат)`
- `izdelie_dvs` — `часть_dvs_dvs240_sensornyi_chip_dvs` (доля 0.05), `(агрегат)`
- `izdelie_event_cameras` — `часть_event_cameras_evk4_sensornyi_modul_imx636` (доля 0.1), `(агрегат)`
- `izdelie_flir` — `часть_flir_tau2_fpu` (доля 0.17), `(агрегат)`
- `izdelie_flir_boson_640` — `часть_flir_boson_640_boson_640_fpa` (доля 0.07), `(агрегат)`
- `izdelie_gr801_noel-v_risc-v` — `часть_gr801_noel-v_risc-v_die` (доля 0.015), `часть_gr801_noel-v_risc-v_flash` (доля 0.008), `часть_gr801_noel-v_risc-v_sram` (доля 0.008), `(агрегат)`
- `izdelie_halve` — `часть_halve_die` (доля 0.0019), `(агрегат)`
- `izdelie_ibm_northpole` — `часть_ibm_northpole_die` (доля 0.13), `часть_ibm_northpole_hbm` (доля 0.1), `(агрегат)`
- `izdelie_intel_loihi_2` — `часть_intel_loihi_2_die` (доля 0.0036), `(агрегат)`
- `izdelie_iridium_sbd` — `часть_iridium_sbd_transformer_l_diapazona` (доля 0.3), `часть_iridium_sbd_bazovyi_processor` (доля 0.25), `(агрегат)`
- `izdelie_lidar` — `часть_lidar_os1_priemnik_spad` (доля 0.12), `(агрегат)`
- `izdelie_lidar_robosense_ac1` — `часть_lidar_robosense_ac1_priemnik_glubiny` (доля 0.11), `часть_lidar_robosense_ac1_rgb_kamera` (доля 0.07), `часть_lidar_robosense_ac1_imu` (доля 0.02), `(агрегат)`
- `izdelie_lwir_boson_1024` — `часть_lwir_boson_1024_boson_sx8_fpa` (доля 0.12), `(агрегат)`
- `izdelie_memristornye_matritsy` — `часть_memristornye_matritsy_word_drivers` (доля 0.2), `часть_memristornye_matritsy_bit_sense` (доля 0.2), `часть_memristornye_matritsy_adc` (доля 0.08), `часть_memristornye_matritsy_controller` (доля 0.06), `(агрегат)`
- `izdelie_mems-imu` — `часть_mems-imu_mems_imu_giroskop_kristall` (доля 0.12), `часть_mems-imu_mems_imu_akselerometr_kristall` (доля 0.08), `часть_mems-imu_mems_imu_asic` (доля 0.15), `(агрегат)`
- `izdelie_mems-mikrofonov` — `часть_mems-mikrofonov_mems_mikrofon_mems_chip` (доля 0.3), `часть_mems-mikrofonov_mems_mikrofon_asic` (доля 0.15), `(агрегат)`
- `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` — `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` (доля 0.03), `(агрегат)`
- `izdelie_mwir_2` — `часть_mwir_2_fpu_insb_krt` (доля 0.07), `(агрегат)`
- `izdelie_mwir_nbn_640` — `часть_mwir_nbn_640_fpu_nbn` (доля 0.08), `(агрегат)`
- `izdelie_nvidia_jetson_orin_nano` — `часть_nvidia_jetson_orin_nano_memory` (доля 0.2769), `(агрегат)`
- `izdelie_obd-ii` — `часть_obd-ii_obd_ii_plata_s_transformerom_can` (доля 0.3), `(агрегат)`
- `izdelie_pcm` — `часть_pcm_periphery` (доля 0.2), `часть_pcm_io_interface` (доля 0.2), `часть_pcm_controller` (доля 0.07), `(агрегат)`
- `izdelie_perovskite_tandem` — `часть_perovskite_tandem_cells` (доля 0.06), `(агрегат)`
- `izdelie_pezo-mems` — `часть_pezo-mems_pezo_mems_podlozhka_si` (доля 0.42), `(агрегат)`
- `izdelie_pezoelektricheskie_mems` — `часть_pezoelektricheskie_mems_kremnievye_membrany` (доля 0.35), `(агрегат)`
- `izdelie_pmut` — `часть_pmut_massiv_membran` (доля 0.35), `часть_pmut_podlozhka_si` (доля 0.25), `(агрегат)`
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` — `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` (доля 0.35), `(агрегат)`
- `izdelie_sensora_volnovogo_fronta` — `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` (доля 0.17), `(агрегат)`
- `izdelie_sot-mram` — `часть_sot-mram_periphery` (доля 0.2), `часть_sot-mram_sense_amplifiers` (доля 0.12), `часть_sot-mram_row_decoders` (доля 0.13), `часть_sot-mram_io_interface` (доля 0.2), `(агрегат)`
- `izdelie_starlink_mini` — `часть_starlink_mini_sbc_catapult` (доля 0.15), `(агрегат)`
- `izdelie_stm32` — `часть_stm32_kremnievyi_kristall` (доля 0.1), `(агрегат)`
- `izdelie_stm32h743` — `часть_stm32h743_kristall_h7` (доля 0.12), `(агрегат)`
- `часть_ads-b_priemnik_ads_b_tuner_front_sdr` — `часть_ads-b_priemnik_ads_b_tuner_front_sdr` (доля 0.6)
- `часть_aesa_radar_aesa_cifrovaya_plata` — `часть_aesa_radar_aesa_cifrovaya_plata` (доля 0.3)
- `часть_bldc_datchiki_holla` — `часть_bldc_datchiki_holla` (доля 0.3)
- `часть_bldc_enkoder_sensornyi_chip` — `часть_bldc_enkoder_sensornyi_chip` (доля 0.6)
- `часть_brainchip_akida_2_die` — `часть_brainchip_akida_2_die` (доля 1.0)
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — `часть_cw-lazer_cw_lazer_plata_upravleniya` (доля 0.2)
- `часть_dvs_dvs240_plata_elektroniki_imu` — `часть_dvs_dvs240_plata_elektroniki_imu` (доля 0.25)
- `часть_dvs_dvs240_sensornyi_chip_dvs` — `часть_dvs_dvs240_sensornyi_chip_dvs` (доля 0.75)
- `часть_eo_ir_kamera_eo_kanal_4k` — `часть_eo_ir_kamera_eo_kanal_4k` (доля 0.5)
- `часть_eo_ir_kamera_modul_datchikov` — `часть_eo_ir_kamera_modul_datchikov` (доля 0.3)
- `часть_eo_ir_kamera_processornyi_blok` — `часть_eo_ir_kamera_processornyi_blok` (доля 0.25)
- `часть_eo_ir_kamera_teplvizionnyi_kanal` — `часть_eo_ir_kamera_teplvizionnyi_kanal` (доля 0.3)
- `часть_event_cameras_evk4_plata_interfeisa_usb` — `часть_event_cameras_evk4_plata_interfeisa_usb` (доля 0.2)
- `часть_event_cameras_evk4_sensornyi_modul_imx636` — `часть_event_cameras_evk4_sensornyi_modul_imx636` (доля 0.7)
- `часть_flir_boson_640_boson_640_fpa` — `часть_flir_boson_640_boson_640_fpa` (доля 0.5)
- `часть_flir_boson_640_boson_640_plata_obrabotki` — `часть_flir_boson_640_boson_640_plata_obrabotki` (доля 0.25)
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — `часть_flir_lwir_2_vue_tz20_plata_upravleniya` (доля 0.15)
- `часть_flir_tau2_fpu` — `часть_flir_tau2_fpu` (доля 0.5)
- `часть_flir_tau2_plata_elektroniki` — `часть_flir_tau2_plata_elektroniki` (доля 0.25)
- `часть_gr801_noel-v_risc-v_die` — `часть_gr801_noel-v_risc-v_die` (доля 1.0)
- `часть_gr801_noel-v_risc-v_flash` — `часть_gr801_noel-v_risc-v_flash` (доля 1.0)
- `часть_gr801_noel-v_risc-v_sram` — `часть_gr801_noel-v_risc-v_sram` (доля 1.0)
- `часть_halve_die` — `часть_halve_die` (доля 1.0)
- `часть_ibm_northpole_die` — `часть_ibm_northpole_die` (доля 1.0)
- `часть_ibm_northpole_hbm` — `часть_ibm_northpole_hbm` (доля 1.0)
- `часть_intel_loihi_2_die` — `часть_intel_loihi_2_die` (доля 1.0)
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` (доля 0.2)
- `часть_iridium_sbd_bazovyi_processor` — `часть_iridium_sbd_bazovyi_processor` (доля 0.7)
- `часть_iridium_sbd_transformer_l_diapazona` — `часть_iridium_sbd_transformer_l_diapazona` (доля 0.5)
- `часть_lidar_os1_plata_upravleniya` — `часть_lidar_os1_plata_upravleniya` (доля 0.25)
- `часть_lidar_os1_priemnik_spad` — `часть_lidar_os1_priemnik_spad` (доля 0.75)
- `часть_lidar_robosense_ac1_imu` — `часть_lidar_robosense_ac1_imu` (доля 0.8)
- `часть_lidar_robosense_ac1_plata_fuzii` — `часть_lidar_robosense_ac1_plata_fuzii` (доля 0.25)
- `часть_lidar_robosense_ac1_priemnik_glubiny` — `часть_lidar_robosense_ac1_priemnik_glubiny` (доля 0.75)
- `часть_lidar_robosense_ac1_rgb_kamera` — `часть_lidar_robosense_ac1_rgb_kamera` (доля 0.6)
- `часть_lwir_boson_1024_boson_sx8_fpa` — `часть_lwir_boson_1024_boson_sx8_fpa` (доля 0.5)
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` (доля 0.25)
- `часть_memristornye_matritsy_adc` — `часть_memristornye_matritsy_adc` (доля 1.0)
- `часть_memristornye_matritsy_bit_sense` — `часть_memristornye_matritsy_bit_sense` (доля 1.0)
- `часть_memristornye_matritsy_controller` — `часть_memristornye_matritsy_controller` (доля 1.0)
- `часть_memristornye_matritsy_word_drivers` — `часть_memristornye_matritsy_word_drivers` (доля 1.0)
- `часть_mems-imu_mems_imu_akselerometr_kristall` — `часть_mems-imu_mems_imu_akselerometr_kristall` (доля 1.0)
- `часть_mems-imu_mems_imu_asic` — `часть_mems-imu_mems_imu_asic` (доля 0.7)
- `часть_mems-imu_mems_imu_giroskop_kristall` — `часть_mems-imu_mems_imu_giroskop_kristall` (доля 0.9)
- `часть_mems-mikrofonov_mems_mikrofon_asic` — `часть_mems-mikrofonov_mems_mikrofon_asic` (доля 1.0)
- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — `часть_mems-mikrofonov_mems_mikrofon_mems_chip` (доля 0.9)
- `часть_metalinza_metapoverhnostnyi_sloy` — `часть_metalinza_metapoverhnostnyi_sloy` (доля 0.35)
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` (доля 0.98)
- `часть_mwir_2_fpu_insb_krt` — `часть_mwir_2_fpu_insb_krt` (доля 0.5)
- `часть_mwir_2_plata_obrabotki` — `часть_mwir_2_plata_obrabotki` (доля 0.25)
- `часть_mwir_nbn_640_fpu_nbn` — `часть_mwir_nbn_640_fpu_nbn` (доля 0.4)
- `часть_mwir_nbn_640_plata_elektroniki` — `часть_mwir_nbn_640_plata_elektroniki` (доля 0.25)
- `часть_obd-ii_obd_ii_plata_s_transformerom_can` — `часть_obd-ii_obd_ii_plata_s_transformerom_can` (доля 0.45)
- `часть_optovolokonnaya_shina_fotopriemniki` — `часть_optovolokonnaya_shina_fotopriemniki` (доля 0.5)
- `часть_pcm_controller` — `часть_pcm_controller` (доля 1.0)
- `часть_pcm_io_interface` — `часть_pcm_io_interface` (доля 1.0)
- `часть_pcm_periphery` — `часть_pcm_periphery` (доля 1.0)
- `часть_perovskite_tandem_cells` — `часть_perovskite_tandem_cells` (доля 1.0)
- `часть_pezo-mems_pezo_mems_podlozhka_si` — `часть_pezo-mems_pezo_mems_podlozhka_si` (доля 0.95)
- `часть_pezo-sensor_pezo_sensor_icp_predusilitel` — `часть_pezo-sensor_pezo_sensor_icp_predusilitel` (доля 0.4)
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — `часть_pezoelektricheskie_mems_kremnievye_membrany` (доля 0.95)
- `часть_pmut_massiv_membran` — `часть_pmut_massiv_membran` (доля 0.55)
- `часть_pmut_podlozhka_si` — `часть_pmut_podlozhka_si` (доля 1.0)
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — `часть_quantum_cascade_laser_qcl_plata_drayvera` (доля 0.2)
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` (доля 0.85)
- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` (доля 0.75)
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` (доля 0.25)
- `часть_sot-mram_io_interface` — `часть_sot-mram_io_interface` (доля 1.0)
- `часть_sot-mram_periphery` — `часть_sot-mram_periphery` (доля 1.0)
- `часть_sot-mram_row_decoders` — `часть_sot-mram_row_decoders` (доля 1.0)
- `часть_sot-mram_sense_amplifiers` — `часть_sot-mram_sense_amplifiers` (доля 1.0)
- `часть_starlink_mini_modul_wifi_i_bpp` — `часть_starlink_mini_modul_wifi_i_bpp` (доля 0.3)
- `часть_starlink_mini_sbc_catapult` — `часть_starlink_mini_sbc_catapult` (доля 0.5)
- `часть_stm32_kremnievyi_kristall` — `часть_stm32_kremnievyi_kristall` (доля 1.0)
- `часть_stm32h743_kristall_h7` — `часть_stm32h743_kristall_h7` (доля 1.0)
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` (доля 0.25)
- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` (доля 0.25)
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` (доля 0.2)

Полный список обратных ссылок ведёт CI в `_список_материалов.md`.

## Аналоги и заменители

- SoI-пластины (FD-SOI) — [fd-soi_22_nm](../технологии/fd-soi_22_nm.md).
- SiC — силовая электроника, выше цена.
- Ge/GaAs — фотоприёмники и СВЧ.

## Источники

- Properties of Silicon (el-cat.com) — кристаллография, термические и электрические свойства, ρи = 3.2·10⁵ Ω·см: <https://www.el-cat.com/silicon-properties.htm> (проверено 2026-11-06)
- WaferPro, «Silicon Substrate Thermal Conductivity» — k = 148 Вт/(м·К) для bulk single-crystal Si при комнатной температуре: <https://waferpro.com/discover-the-silicon-substrate-thermal-conductivity/> (проверено 2026-11-06)
- M. Hopcroft, W. Nix, T. Kenny, «What is the Young's Modulus of Silicon?» (J. Microelectromech. Syst. 19, 2010) — анизотропия E: 130/169/188 ГПа: <https://sites.engineering.ucsb.edu/~sumita/courses/Courses/ME141B/HopcroftJMEMS.pdf> (проверено 2026-11-06)
- SEMI M1 / SEMI M8 / ГОСТ 19658-81 — стандарты пластин и поликремния
- pv education, «Multi Crystalline Silicon»: влияние границ зёрен на рекомбинацию: <https://www.pveducation.org/pvcdrom/manufacturing-si-cells/multi-crystalline-silicon> (проверено 2026-12-01)

## Свойства (300 K, монокристалл)

| Свойство | Значение | Примечание |
|---|---|---|
| Плотность | 2329 кг/м³ | 2.3290 г/см³ (el-cat) |
| Теплопроводность | 148 Вт/(м·К) | падает с T; сильное легирование снижает на 10–20% |
| Теплоёмкость | 700 Дж/(кг·К) | 0.7 Дж/(г·°C) |
| Температура плавления | 1414 °C | 1687 K |
| CTE (линейный) | 2.6·10⁻⁶ 1/K | согласован с SiO₂-пассивацией |
| Модуль Юнга | 130 ГПа ⟨100⟩ | анизотропия: 169 ⟨110⟩, 188 ⟨111⟩ (Hopcroft, JMEMS 2010) |
| Коэффициент Пуассона | 0.28 | для ⟨100⟩ в плоскости (100) |
| Прочность | 166 МПа (номинал) | растяжение объёмного кристалла с дефектами поверхности; min ~100 (as-cut); max до ~7 ГПа — изгиб полированных МЭМС-балочек (идеальная прочность когезии) |
| Твёрдость | ~1150 HV, Mohs 7 | хрупкое разрушение, K1c ≈ 0.9–1.1 МПа·√м |
| Электропроводность | 3.1·10⁻⁴ См/м | собственный, 300 K (ρи = 3.2·10⁵ Ω·см); легирование до ~10⁵ См/м |

Обоснованные null: предел текучести и относительное удлинение — при 20 °C кремний хрупкий, текучести нет (пластичность проявляется выше ~600 °C); ударная вязкость и усталостная прочность в стандартном смысле не нормируются для хрупких монокристаллов — используется вязкость разрушения K1c ≈ 0.9–1.1 МПа·√м.

## Применение

- Подложки ИС и МЭМС: CZ (100), 150–300 мм, легирование 0.0005–100 Ω·см
- Солнечные элементы: mono-CZ (КПД 21–26%) и литой mc-Si (17–20%)
- Тонкоплённый a-Si:H: TFT-матрицы дисплеев, тонкоплёночные PV, рентген-детекторы
- Силовая электроника FZ: тиристоры/IGBT/диоды >1.7 кВ, детекторы излучения

<!-- AI review: confirmed template freshness -->

<!-- AI review: confirmed template freshness -->
