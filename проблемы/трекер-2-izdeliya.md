<!-- skynet-tracker:2 — полный список проблемных файлов -->

# Трекер 2 — полный состав изделий: декомпозиция на части, материалы частей, доли массы, наследуемые материалы

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-07 02:22:47 UTC

## Сводка

| Показатель | Значение |
|---|---|
| Изделий (реальные данные/изделия) | 190 |
| С декомпозицией (есть дочерние_части) | 115 |
| Без декомпозиции — настоящие (не компоненты) | 0 |
| Без декомпозиции — компоненты (штатно) | 75 |
| Сборки (промежуточные узлы) | 5 |
| Части | 556 |

## Декомпозиция по подсистемам

| Подсистема | Изделий | С декомпозицией |
|---|---|---|
| встроенное_оружие | 4 | 4 |
| вычислительная | 14 | 14 |
| каркас | 3 | 3 |
| компоненты | 75 | 0 |
| навигация | 1 | 1 |
| приводная_система | 21 | 21 |
| сенсоры | 30 | 30 |
| система_охлаждения | 5 | 5 |
| система_передвижения | 1 | 1 |
| система_питания | 8 | 8 |
| система_связи | 8 | 8 |
| энергетическая | 20 | 20 |

## Изделия без декомпозиции (требуют разбора на части)

Все настоящие изделия разобраны на части.

## Части без массы (основные.масса_kg)

Масса указана у всех частей.

## Сумма долей массы материалов (норма ≈ 1.0)

Недоучёт массы (< 0.95): **0**; переучёт (> 1.05): **0** (шаблон изделия: «сумма долей частей ≈ 1.0»).

## Связь «часть → структурный вариант материала» (F62)

Записей `материалы_частей` без `оптимальная_структура.вариант_id`: **1 из 574** в 1 изделиях — без неё связь «применение → структура материала» (P062, порог 0.90) невозможна.

- `izdelie_asrg` — 1 из 8 записей

## вариант_id резолвится в варианты материала (F62, висячие)

Висячих вариант_id: **0**.

Все вариант_id указывают на существующие варианты.

## доля_массы — числом (не молча выпадает из суммы)

Нечисловых долей: **0**.

Все доли массы — числа.

## Изделия с материалами частей, но без наследуемых

Агрегаты наследуемых_материалов заполнены везде.

## Изделия с частями, но без технологий обработки

Технологии частей указаны везде.

## Глубина декомпозиции (уровень_номер узлов)

уровень 2 — 543, уровень 3 — 18.

## Неделимость (v11.1): материалы — только у неделимых частей

Листьев-частей с меткой «промежуточный»: **0** (лист без дочерних_частей помечается «неделимый»).

Все листья помечены «неделимый».

Записей `материалы_частей` о промежуточных узлах: **0** (запись «узел → один материал» — упрощение, противоречащее BOM самого узла).

Все записи BOM указывают на неделимые части.

## Отбрасывание при интеграции (v11.1) — очередь заполнения

Неделимых частей без поля: **553**.

- `часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie` — `реальные данные/изделия/3d-pechatnye_dea_часть_3d-pechatnyi_korpus_napryavlenie.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_case` — `реальные данные/изделия/3d_sic-mikropillarnyi_tritii-betavoltaik_часть_case.md`
- `часть_4h-sic_betavoltaik_case` — `реальные данные/изделия/4h-sic_betavoltaik_часть_case.md`
- `часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_powerbackpack_korpus_s_termoregulirovaniem.md`
- `часть_ads-b_priemnik_ads_b_antennyi_blok_korpus` — `реальные данные/изделия/ads-b_priemnik_часть_ads_b_antennyi_blok_korpus.md`
- `часть_aesa_radar_aesa_korpus_ohlazhdenie` — `реальные данные/изделия/aesa_radar_часть_aesa_korpus_ohlazhdenie.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy_часть_al_air_korpus_s_vozduhoprovodami.md`
- `часть_asrg_korpus_izolyaciya` — `реальные данные/изделия/asrg_часть_korpus_izolyaciya.md`
- `часть_bldc_enkoder_korpus` — `реальные данные/изделия/bldc_enkoder_часть_korpus.md`
- `часть_bldc_korpus_podshipniki` — `реальные данные/изделия/bldc_часть_korpus_podshipniki.md`
- `часть_cw-lazer_cw_lazer_korpus` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_korpus.md`
- `часть_dvs_dvs240_korpus_polikarbonat` — `реальные данные/изделия/dvs_часть_dvs240_korpus_polikarbonat.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza_часть_poroshkovye_mufty_korpus_magnitoprovod.md`
- `часть_emi-generator_emi_generator_ekranirovannyy_korpus` — `реальные данные/изделия/emi-generator_часть_emi_generator_ekranirovannyy_korpus.md`
- `часть_eo_ir_kamera_korpus` — `реальные данные/изделия/eo_ir_kamera_часть_korpus.md`
- `часть_event_cameras_evk4_korpus_alyuminievogo_splava` — `реальные данные/изделия/event_cameras_часть_evk4_korpus_alyuminievogo_splava.md`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka` — `реальные данные/изделия/ferritovye_klinya_na_kabelyah_sensorov_часть_ferritovye_klinya_korpus_zashchelka.md`
- `часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo` — `реальные данные/изделия/flat-face_couplings_iso_16028_часть_flat_face_korpus_gnezdo.md`
- `часть_flir_boson_640_boson_640_korpus` — `реальные данные/изделия/flir_boson_640_часть_boson_640_korpus.md`
- `часть_flir_lwir_2_vue_tz20_korpus_pn` — `реальные данные/изделия/flir_lwir_2_часть_vue_tz20_korpus_pn.md`
- `часть_flir_tau2_korpus` — `реальные данные/изделия/flir_часть_tau2_korpus.md`
- `часть_granatomet_m320_korpus` — `реальные данные/изделия/granatomet_m320_часть_korpus.md`
- `часть_ibm_northpole_package` — `реальные данные/изделия/ibm_northpole_часть_package.md`
- `часть_iridium_sbd_ekranirovannyi_korpus` — `реальные данные/изделия/iridium_sbd_часть_ekranirovannyi_korpus.md`
- `часть_lidar_os1_korpus` — `реальные данные/изделия/lidar_часть_os1_korpus.md`
- `часть_lidar_robosense_ac1_korpus` — `реальные данные/изделия/lidar_robosense_ac1_часть_korpus.md`
- `часть_litii-tionilhloridnye_batarei_case` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_case.md`
- `часть_lwir_boson_1024_boson_sx8_korpus` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_korpus.md`
- `часть_mems-imu_mems_imu_korpus` — `реальные данные/изделия/mems-imu_часть_mems_imu_korpus.md`
- `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` — `реальные данные/изделия/mems-mikrofonov_часть_mems_mikrofon_korpus_lga.md`
- `часть_minigun_m134_korpus` — `реальные данные/изделия/minigun_m134_часть_korpus.md`
- `часть_mmrtg_korpus_radiator` — `реальные данные/изделия/mmrtg_часть_korpus_radiator.md`
- `часть_mptm_korpus_s_izolyaciei` — `реальные данные/изделия/mptm_часть_korpus_s_izolyaciei.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom` — `реальные данные/изделия/multispektralnye_cmos-matritsy_s_ik-diapazonom_часть_cmos_matrica_korpus_s_oknom.md`
- `часть_mwir_2_korpus` — `реальные данные/изделия/mwir_2_часть_korpus.md`
- `часть_mwir_nbn_640_korpus` — `реальные данные/изделия/mwir_nbn_640_часть_korpus.md`
- `часть_ni-63_betavoltaik_4h-sic_case` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic_часть_case.md`
- `часть_nvidia_jetson_orin_nano_enclosure` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_enclosure.md`
- `часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_jetson_orin_nano_radiator_korpus.md`
- `часть_obd-ii_obd_ii_korpus_kabel` — `реальные данные/изделия/obd-ii_часть_obd_ii_korpus_kabel.md`
- `часть_pezo-mems_pezo_mems_korpus` — `реальные данные/изделия/pezo-mems_часть_pezo_mems_korpus.md`
- `часть_pezo-sensor_pezo_sensor_korpus_316l` — `реальные данные/изделия/pezo-sensor_часть_pezo_sensor_korpus_316l.md`
- `часть_pezoelektricheskie_mems_korpus_lga` — `реальные данные/изделия/pezoelektricheskie_mems_часть_korpus_lga.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator` — `реальные данные/изделия/pezoelektricheskii_gromkogovoritel_часть_pezogromkogovoritel_korpus_rezonator.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory` — `реальные данные/изделия/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_часть_planetarnye_rolikovintovye_korpus_opory.md`
- `часть_pmut_korpus_chip` — `реальные данные/изделия/pmut_часть_korpus_chip.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus` — `реальные данные/изделия/poristyi_gazovyi_podshipnik_iz_sic_часть_poristyi_gazovyi_podshipnik_korpus.md`
- `часть_povorotnoe_uplotnenie_korpus` — `реальные данные/изделия/povorotnoe_uplotnenie_часть_korpus.md`
- `часть_quantum_cascade_laser_qcl_hhl_korpus` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_hhl_korpus.md`
- `часть_quantum_cascade_laser_qcl_radiatornyy_korpus` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_radiatornyy_korpus.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie` — `реальные данные/изделия/radiatsionno-stoikii_neiromorfnyi_tmr_часть_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami` — `реальные данные/изделия/razryvnye_mufty_iso_16028_часть_razryvnye_mufty_polukorpusa_s_klapanami.md`
- `часть_sensora_volnovogo_fronta_wfs40_korpus` — `реальные данные/изделия/sensora_volnovogo_fronta_часть_wfs40_korpus.md`
- `часть_superkondensatory_case` — `реальные данные/изделия/superkondensatory_часть_case.md`
- `часть_svintsovo-kislotnye_akb_case` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_case.md`
- `часть_tpv_korpus_teplovoy_uzel` — `реальные данные/изделия/tpv_часть_korpus_teplovoy_uzel.md`
- `часть_tverdotelnye_akkumulyatory_case` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_case.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_korpus` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_korpus.md`
- `часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana` — `реальные данные/изделия/3d-pechatnye_dea_часть_3d-pechatnaya_silikonovaya_membrana.md`
- `часть_3d-pechatnye_dea_3d-pechatnye_elektrody` — `реальные данные/изделия/3d-pechatnye_dea_часть_3d-pechatnye_elektrody.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_isotope` — `реальные данные/изделия/3d_sic-mikropillarnyi_tritii-betavoltaik_часть_isotope.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_micropillars` — `реальные данные/изделия/3d_sic-mikropillarnyi_tritii-betavoltaik_часть_micropillars.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_substrate` — `реальные данные/изделия/3d_sic-mikropillarnyi_tritii-betavoltaik_часть_substrate.md`
- `часть_4h-sic_betavoltaik_encapsulant` — `реальные данные/изделия/4h-sic_betavoltaik_часть_encapsulant.md`
- `часть_4h-sic_betavoltaik_isotope` — `реальные данные/изделия/4h-sic_betavoltaik_часть_isotope.md`
- `часть_4h-sic_betavoltaik_sic_diode` — `реальные данные/изделия/4h-sic_betavoltaik_часть_sic_diode.md`
- `часть_4h-sic_betavoltaik_substrate` — `реальные данные/изделия/4h-sic_betavoltaik_часть_substrate.md`
- `часть_SkyNet-LegActuator_ankle_двигатель` — `реальные данные/изделия/SkyNet-LegActuator_часть_ankle_двигатель.md`
- `часть_SkyNet-LegActuator_ankle_дифференциал` — `реальные данные/изделия/SkyNet-LegActuator_часть_ankle_дифференциал.md`
- `часть_SkyNet-LegActuator_ankle_пружина` — `реальные данные/изделия/SkyNet-LegActuator_часть_ankle_пружина.md`
- `часть_SkyNet-LegActuator_ankle_энкодер` — `реальные данные/изделия/SkyNet-LegActuator_часть_ankle_энкодер.md`
- `часть_SkyNet-LegActuator_hip_двигатель` — `реальные данные/изделия/SkyNet-LegActuator_часть_hip_двигатель.md`
- `часть_SkyNet-LegActuator_hip_редуктор` — `реальные данные/изделия/SkyNet-LegActuator_часть_hip_редуктор.md`
- `часть_SkyNet-LegActuator_hip_тормоз` — `реальные данные/изделия/SkyNet-LegActuator_часть_hip_тормоз.md`
- `часть_SkyNet-LegActuator_hip_энкодер` — `реальные данные/изделия/SkyNet-LegActuator_часть_hip_энкодер.md`
- `часть_SkyNet-LegActuator_knee_двигатель` — `реальные данные/изделия/SkyNet-LegActuator_часть_knee_двигатель.md`
- `часть_SkyNet-LegActuator_knee_редуктор` — `реальные данные/изделия/SkyNet-LegActuator_часть_knee_редуктор.md`
- `часть_SkyNet-LegActuator_knee_тормоз` — `реальные данные/изделия/SkyNet-LegActuator_часть_knee_тормоз.md`
- `часть_SkyNet-LegActuator_knee_энкодер` — `реальные данные/изделия/SkyNet-LegActuator_часть_knee_энкодер.md`
- `часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom` — `реальные данные/изделия/SkyNet-LegActuator_часть_legactuator_nesushchaya_opyora_s_podshipnikom.md`
- `часть_SkyNet-PowerBackpack_bms_плата` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_bms_плата.md`
- `часть_SkyNet-PowerBackpack_bms_теплоотвод` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_bms_теплоотвод.md`
- `часть_SkyNet-PowerBackpack_bms_шины` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_bms_шины.md`
- `часть_SkyNet-PowerBackpack_cells_термопрокладки` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_cells_термопрокладки.md`
- `часть_SkyNet-PowerBackpack_cells_шины` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_cells_шины.md`
- `часть_SkyNet-PowerBackpack_cells_ячейки` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_cells_ячейки.md`
- `часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama` — `реальные данные/изделия/SkyNet-PowerBackpack_часть_powerbackpack_nesushchaya_rama.md`
- `часть_ads-b_priemnik_ads_b_plata_usb` — `реальные данные/изделия/ads-b_priemnik_часть_ads_b_plata_usb.md`
- `часть_ads-b_priemnik_ads_b_tuner_front_sdr` — `реальные данные/изделия/ads-b_priemnik_часть_ads_b_tuner_front_sdr.md`
- `часть_aesa_radar_aesa_antennaya_reshetka` — `реальные данные/изделия/aesa_radar_часть_aesa_antennaya_reshetka.md`
- `часть_aesa_radar_aesa_cifrovaya_plata` — `реальные данные/изделия/aesa_radar_часть_aesa_cifrovaya_plata.md`
- `часть_aesa_radar_aesa_montazhnyi_uzel` — `реальные данные/изделия/aesa_radar_часть_aesa_montazhnyi_uzel.md`
- `часть_aesa_radar_aesa_svch_trakt` — `реальные данные/изделия/aesa_radar_часть_aesa_svch_trakt.md`
- `часть_aesa_radar_aesa_tr_moduli` — `реальные данные/изделия/aesa_radar_часть_aesa_tr_moduli.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy_часть_air_electrode.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy_часть_al_air_elektrolit_shelochnoi.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy_часть_al_air_vozdushnyi_katod_gde.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_anode` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy_часть_anode.md`
- `часть_apa_deformiruemaya_obolochka` — `реальные данные/изделия/apa_часть_deformiruemaya_obolochka.md`
- `часть_apa_piezostek_mla` — `реальные данные/изделия/apa_часть_piezostek_mla.md`
- `часть_apa_vyvody_krepezh` — `реальные данные/изделия/apa_часть_vyvody_krepezh.md`
- `часть_asrg_alternator` — `реальные данные/изделия/asrg_часть_alternator.md`
- `часть_asrg_heater_head` — `реальные данные/изделия/asrg_часть_heater_head.md`
- `часть_asrg_isotope` — `реальные данные/изделия/asrg_часть_isotope.md`
- `часть_asrg_piston` — `реальные данные/изделия/asrg_часть_piston.md`
- `часть_asrg_rabochee_telo` — `реальные данные/изделия/asrg_часть_rabochee_telo.md`
- `часть_asrg_regenerator` — `реальные данные/изделия/asrg_часть_regenerator.md`
- `часть_asrg_uzly_upravleniya` — `реальные данные/изделия/asrg_часть_uzly_upravleniya.md`
- `часть_betavoltaiki_encapsulant` — `реальные данные/изделия/betavoltaiki_часть_encapsulant.md`
- `часть_betavoltaiki_isotope` — `реальные данные/изделия/betavoltaiki_часть_isotope.md`
- `часть_betavoltaiki_semiconductor` — `реальные данные/изделия/betavoltaiki_часть_semiconductor.md`
- `часть_betavoltaiki_terminal` — `реальные данные/изделия/betavoltaiki_часть_terminal.md`
- `часть_bldc_datchiki_holla` — `реальные данные/изделия/bldc_часть_datchiki_holla.md`
- `часть_bldc_enkoder_multipolyusnoe_koltso` — `реальные данные/изделия/bldc_enkoder_часть_multipolyusnoe_koltso.md`
- `часть_bldc_enkoder_plata_s_chteniem` — `реальные данные/изделия/bldc_enkoder_часть_plata_s_chteniem.md`
- `часть_bldc_enkoder_sensornyi_chip` — `реальные данные/изделия/bldc_enkoder_часть_sensornyi_chip.md`
- `часть_bldc_rotor_s_magnitami` — `реальные данные/изделия/bldc_часть_rotor_s_magnitami.md`
- `часть_bldc_stator_s_obmotkami` — `реальные данные/изделия/bldc_часть_stator_s_obmotkami.md`
- `часть_brainchip_akida_2_capacitors` — `реальные данные/изделия/brainchip_akida_2_часть_capacitors.md`
- `часть_brainchip_akida_2_die` — `реальные данные/изделия/brainchip_akida_2_часть_die.md`
- `часть_brainchip_akida_2_encapsulant` — `реальные данные/изделия/brainchip_akida_2_часть_encapsulant.md`
- `часть_brainchip_akida_2_pcb` — `реальные данные/изделия/brainchip_akida_2_часть_pcb.md`
- `часть_brainchip_akida_2_pins_balls` — `реальные данные/изделия/brainchip_akida_2_часть_pins_balls.md`
- `часть_brainchip_akida_2_substrate` — `реальные данные/изделия/brainchip_akida_2_часть_substrate.md`
- `часть_brainchip_akida_2_thermal_spreader` — `реальные данные/изделия/brainchip_akida_2_часть_thermal_spreader.md`
- `часть_coilgun_barrel` — `реальные данные/изделия/coilgun_часть_barrel.md`
- `часть_coilgun_capacitor_bank` — `реальные данные/изделия/coilgun_часть_capacitor_bank.md`
- `часть_coilgun_coil` — `реальные данные/изделия/coilgun_часть_coil.md`
- `часть_coilgun_projectile` — `реальные данные/изделия/coilgun_часть_projectile.md`
- `часть_coilgun_silovaya_konstruktsiya` — `реальные данные/изделия/coilgun_часть_silovaya_konstruktsiya.md`
- `часть_coilgun_switch` — `реальные данные/изделия/coilgun_часть_switch.md`
- `часть_copv_gorlovina_shutcer` — `реальные данные/изделия/copv_часть_gorlovina_shutcer.md`
- `часть_copv_lainer_6061` — `реальные данные/изделия/copv_часть_lainer_6061.md`
- `часть_copv_uglevolokonnaya_namotka` — `реальные данные/изделия/copv_часть_uglevolokonnaya_namotka.md`
- `часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_kristall_nd_yvo4_ktp.md`
- `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_nasosnyy_diod_808nm.md`
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_plata_upravleniya.md`
- `часть_cw-lazer_cw_lazer_rezonatornaya_optika` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_rezonatornaya_optika.md`
- `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` — `реальные данные/изделия/cw-lazer_часть_cw_lazer_termoelektricheskiy_modul.md`
- `часть_dea_elastomernaya_membrana` — `реальные данные/изделия/dea_часть_elastomernaya_membrana.md`
- `часть_dea_podatlivye_elektrody` — `реальные данные/изделия/dea_часть_podatlivye_elektrody.md`
- `часть_dea_vysokovoltnye_vyvody` — `реальные данные/изделия/dea_часть_vysokovoltnye_vyvody.md`
- `часть_dea_zhestkaya_rama` — `реальные данные/изделия/dea_часть_zhestkaya_rama.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana` — `реальные данные/изделия/dielektricheskie_elastomernye_datchiki_часть_de_datchiki_elastomernaya_membrana.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody` — `реальные данные/изделия/dielektricheskie_elastomernye_datchiki_часть_de_datchiki_podatlivye_elektrody.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami` — `реальные данные/изделия/dielektricheskie_elastomernye_datchiki_часть_de_datchiki_rama_s_kontaktami.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` — `реальные данные/изделия/dvoinaya_sshitaya_magnitnaya_myshtsa_unist_часть_coil.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets` — `реальные данные/изделия/dvoinaya_sshitaya_magnitnaya_myshtsa_unist_часть_magnets.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka` — `реальные данные/изделия/dvoinaya_sshitaya_magnitnaya_myshtsa_unist_часть_magnitokompositnaya_obolochka.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring` — `реальные данные/изделия/dvoinaya_sshitaya_magnitnaya_myshtsa_unist_часть_spring.md`
- `часть_dvs_dvs240_opticheskii_uzel_cs` — `реальные данные/изделия/dvs_часть_dvs240_opticheskii_uzel_cs.md`
- `часть_dvs_dvs240_plata_elektroniki_imu` — `реальные данные/изделия/dvs_часть_dvs240_plata_elektroniki_imu.md`
- `часть_dvs_dvs240_razemnyi_uzel_usb` — `реальные данные/изделия/dvs_часть_dvs240_razemnyi_uzel_usb.md`
- `часть_dvs_dvs240_sensornyi_chip_dvs` — `реальные данные/изделия/dvs_часть_dvs240_sensornyi_chip_dvs.md`
- `часть_elastomernyh_dempferah_elastomernyi_massiv` — `реальные данные/изделия/elastomernyh_dempferah_часть_elastomernyi_massiv.md`
- `часть_elastomernyh_dempferah_krepiozh_i_regulirovki` — `реальные данные/изделия/elastomernyh_dempferah_часть_krepiozh_i_regulirovki.md`
- `часть_elastomernyh_dempferah_metallicheskie_armatury` — `реальные данные/изделия/elastomernyh_dempferah_часть_metallicheskie_armatury.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` — `реальные данные/изделия/elektroflyuidnye_volokna_mit_часть_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka` — `реальные данные/изделия/elektroflyuidnye_volokna_mit_часть_elektroflyuidnye_volokna_zashchitnaya_opletka.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zhidkostnyi_kontur` — `реальные данные/изделия/elektroflyuidnye_volokna_mit_часть_elektroflyuidnye_volokna_zhidkostnyi_kontur.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza_часть_coil.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza_часть_poroshkovye_mufty_poroshkovyi_zazor.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza_часть_rotor.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza_часть_stator.md`
- `часть_emi-generator_antenna` — `реальные данные/изделия/emi-generator_часть_antenna.md`
- `часть_emi-generator_capacitor_bank` — `реальные данные/изделия/emi-generator_часть_capacitor_bank.md`
- `часть_emi-generator_source` — `реальные данные/изделия/emi-generator_часть_source.md`
- `часть_emi-generator_switch` — `реальные данные/изделия/emi-generator_часть_switch.md`
- `часть_emi-generator_waveguide` — `реальные данные/изделия/emi-generator_часть_waveguide.md`
- `часть_eo_ir_kamera_eo_kanal_4k` — `реальные данные/изделия/eo_ir_kamera_часть_eo_kanal_4k.md`
- `часть_eo_ir_kamera_modul_datchikov` — `реальные данные/изделия/eo_ir_kamera_часть_modul_datchikov.md`
- `часть_eo_ir_kamera_processornyi_blok` — `реальные данные/изделия/eo_ir_kamera_часть_processornyi_blok.md`
- `часть_eo_ir_kamera_teplvizionnyi_kanal` — `реальные данные/изделия/eo_ir_kamera_часть_teplvizionnyi_kanal.md`
- `часть_event_cameras_evk4_plata_interfeisa_usb` — `реальные данные/изделия/event_cameras_часть_evk4_plata_interfeisa_usb.md`
- `часть_event_cameras_evk4_sensornyi_modul_imx636` — `реальные данные/изделия/event_cameras_часть_evk4_sensornyi_modul_imx636.md`
- `часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta` — `реальные данные/изделия/event_cameras_часть_evk4_uzel_krepleniya_i_bayoneta.md`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso` — `реальные данные/изделия/ferritovye_klinya_na_kabelyah_sensorov_часть_ferritovye_klinya_ferritovoe_koltso.md`
- `часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki` — `реальные данные/изделия/flat-face_couplings_iso_16028_часть_flat_face_pylezashchitnye_kryshki.md`
- `часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa` — `реальные данные/изделия/flat-face_couplings_iso_16028_часть_flat_face_shtucer_papa.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh` — `реальные данные/изделия/fleksury_8_diskov_po_0_15_mm_часть_fleksury_8_diskov_krepezh.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov` — `реальные данные/изделия/fleksury_8_diskov_po_0_15_mm_часть_fleksury_8_diskov_paket_diskov.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy` — `реальные данные/изделия/fleksury_8_diskov_po_0_15_mm_часть_fleksury_8_diskov_stupicy.md`
- `часть_flir_boson_640_boson_640_fpa` — `реальные данные/изделия/flir_boson_640_часть_boson_640_fpa.md`
- `часть_flir_boson_640_boson_640_obektiv` — `реальные данные/изделия/flir_boson_640_часть_boson_640_obektiv.md`
- `часть_flir_boson_640_boson_640_plata_obrabotki` — `реальные данные/изделия/flir_boson_640_часть_boson_640_plata_obrabotki.md`
- `часть_flir_boson_640_boson_640_razemy` — `реальные данные/изделия/flir_boson_640_часть_boson_640_razemy.md`
- `часть_flir_boson_640_boson_640_zatvor_ffc` — `реальные данные/изделия/flir_boson_640_часть_boson_640_zatvor_ffc.md`
- `часть_flir_lwir_2_vue_tz20_kreplenie` — `реальные данные/изделия/flir_lwir_2_часть_vue_tz20_kreplenie.md`
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — `реальные данные/изделия/flir_lwir_2_часть_vue_tz20_plata_upravleniya.md`
- `часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal` — `реальные данные/изделия/flir_lwir_2_часть_vue_tz20_shirokougolnyi_kanal.md`
- `часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal` — `реальные данные/изделия/flir_lwir_2_часть_vue_tz20_uzkougolnyi_kanal.md`
- `часть_flir_tau2_fpu` — `реальные данные/изделия/flir_часть_tau2_fpu.md`
- `часть_flir_tau2_montazhnyi_flanec` — `реальные данные/изделия/flir_часть_tau2_montazhnyi_flanec.md`
- `часть_flir_tau2_obektiv` — `реальные данные/изделия/flir_часть_tau2_obektiv.md`
- `часть_flir_tau2_plata_elektroniki` — `реальные данные/изделия/flir_часть_tau2_plata_elektroniki.md`
- `часть_flir_tau2_razemy` — `реальные данные/изделия/flir_часть_tau2_razemy.md`
- `часть_flir_tau2_zatvor_ffc` — `реальные данные/изделия/flir_часть_tau2_zatvor_ffc.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr` — `реальные данные/изделия/gidravlicheskie_iskusstvennye_myshtsy_makkibbena_часть_elastomernyi_puzyr.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi` — `реальные данные/изделия/gidravlicheskie_iskusstvennye_myshtsy_makkibbena_часть_fittingi.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka` — `реальные данные/изделия/gidravlicheskie_iskusstvennye_myshtsy_makkibbena_часть_pletenaya_obolochka.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi` — `реальные данные/изделия/gidrostaticheskie_gazovye_podshipniki_na_gelii_часть_gidrostaticheskie_gazovye_sistema_podachi.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val` — `реальные данные/изделия/gidrostaticheskie_gazovye_podshipniki_na_gelii_часть_gidrostaticheskie_gazovye_val.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami` — `реальные данные/изделия/gidrostaticheskie_gazovye_podshipniki_na_gelii_часть_gidrostaticheskie_gazovye_vtulka_s_drosselyami.md`
- `часть_gr801_noel-v_risc-v_capacitors` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_capacitors.md`
- `часть_gr801_noel-v_risc-v_crystal_osc` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_crystal_osc.md`
- `часть_gr801_noel-v_risc-v_die` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_die.md`
- `часть_gr801_noel-v_risc-v_flash` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_flash.md`
- `часть_gr801_noel-v_risc-v_pcb` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_pcb.md`
- `часть_gr801_noel-v_risc-v_pins` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_pins.md`
- `часть_gr801_noel-v_risc-v_sram` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_sram.md`
- `часть_gr801_noel-v_risc-v_substrate` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_substrate.md`
- `часть_gr801_noel-v_risc-v_thermal_pad` — `реальные данные/изделия/gr801_noel-v_risc-v_часть_thermal_pad.md`
- `часть_granatomet_m320_kronshtein_picatinny` — `реальные данные/изделия/granatomet_m320_часть_kronshtein_picatinny.md`
- `часть_granatomet_m320_mehanicheskiy_pritsel` — `реальные данные/изделия/granatomet_m320_часть_mehanicheskiy_pritsel.md`
- `часть_granatomet_m320_perednyaya_rukoyatka` — `реальные данные/изделия/granatomet_m320_часть_perednyaya_rukoyatka.md`
- `часть_granatomet_m320_stvolnaya_gruppa` — `реальные данные/изделия/granatomet_m320_часть_stvolnaya_gruppa.md`
- `часть_granatomet_m320_usm` — `реальные данные/изделия/granatomet_m320_часть_usm.md`
- `часть_halve_capacitors` — `реальные данные/изделия/halve_часть_capacitors.md`
- `часть_halve_die` — `реальные данные/изделия/halve_часть_die.md`
- `часть_halve_encapsulant` — `реальные данные/изделия/halve_часть_encapsulant.md`
- `часть_halve_pcb` — `реальные данные/изделия/halve_часть_pcb.md`
- `часть_halve_pins_balls` — `реальные данные/изделия/halve_часть_pins_balls.md`
- `часть_halve_substrate` — `реальные данные/изделия/halve_часть_substrate.md`
- `часть_halve_thermal_spreader` — `реальные данные/изделия/halve_часть_thermal_spreader.md`
- `часть_hasel_elektrody` — `реальные данные/изделия/hasel_часть_elektrody.md`
- `часть_hasel_paket_meshochkov` — `реальные данные/изделия/hasel_часть_paket_meshochkov.md`
- `часть_hasel_vysokovoltnyi_istochnik_vyvody` — `реальные данные/изделия/hasel_часть_vysokovoltnyi_istochnik_vyvody.md`
- `часть_hasel_zhidkii_dielektrik` — `реальные данные/изделия/hasel_часть_zhidkii_dielektrik.md`
- `часть_ibm_northpole_capacitors` — `реальные данные/изделия/ibm_northpole_часть_capacitors.md`
- `часть_ibm_northpole_die` — `реальные данные/изделия/ibm_northpole_часть_die.md`
- `часть_ibm_northpole_hbm` — `реальные данные/изделия/ibm_northpole_часть_hbm.md`
- `часть_ibm_northpole_substrate` — `реальные данные/изделия/ibm_northpole_часть_substrate.md`
- `часть_ibm_northpole_thermal_spreader` — `реальные данные/изделия/ibm_northpole_часть_thermal_spreader.md`
- `часть_induktivnyi_nakopitel_coil` — `реальные данные/изделия/induktivnyi_nakopitel_часть_coil.md`
- `часть_induktivnyi_nakopitel_cooling` — `реальные данные/изделия/induktivnyi_nakopitel_часть_cooling.md`
- `часть_induktivnyi_nakopitel_kriostat` — `реальные данные/изделия/induktivnyi_nakopitel_часть_kriostat.md`
- `часть_induktivnyi_nakopitel_switch` — `реальные данные/изделия/induktivnyi_nakopitel_часть_switch.md`
- `часть_induktivnyi_nakopitel_tokovvody` — `реальные данные/изделия/induktivnyi_nakopitel_часть_tokovvody.md`
- `часть_intel_loihi_2_capacitors` — `реальные данные/изделия/intel_loihi_2_часть_capacitors.md`
- `часть_intel_loihi_2_die` — `реальные данные/изделия/intel_loihi_2_часть_die.md`
- `часть_intel_loihi_2_encapsulant` — `реальные данные/изделия/intel_loihi_2_часть_encapsulant.md`
- `часть_intel_loihi_2_pcb` — `реальные данные/изделия/intel_loihi_2_часть_pcb.md`
- `часть_intel_loihi_2_pins_balls` — `реальные данные/изделия/intel_loihi_2_часть_pins_balls.md`
- `часть_intel_loihi_2_substrate` — `реальные данные/изделия/intel_loihi_2_часть_substrate.md`
- `часть_intel_loihi_2_thermal_spreader` — `реальные данные/изделия/intel_loihi_2_часть_thermal_spreader.md`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_blok_pitaniya.md`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_blok_upravleniya.md`
- `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_nasosnye_diodnye_moduli.md`
- `часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_processnyy_opticheskiy_zhgut.md`
- `часть_ipg_yls-eco_ipg_yls_eco_shkaf` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_shkaf.md`
- `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_sistema_ohlazhdeniya.md`
- `часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator` — `реальные данные/изделия/ipg_yls-eco_часть_ipg_yls_eco_volokonnyy_rezonator.md`
- `часть_ipmc_elektrody_pt` — `реальные данные/изделия/ipmc_часть_elektrody_pt.md`
- `часть_ipmc_kontakty_kreplenie` — `реальные данные/изделия/ipmc_часть_kontakty_kreplenie.md`
- `часть_ipmc_membrana_nafion` — `реальные данные/изделия/ipmc_часть_membrana_nafion.md`
- `часть_iridium_sbd_bazovyi_processor` — `реальные данные/изделия/iridium_sbd_часть_bazovyi_processor.md`
- `часть_iridium_sbd_transformer_l_diapazona` — `реальные данные/изделия/iridium_sbd_часть_transformer_l_diapazona.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` — `реальные данные/изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_kryshki_zavarka.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` — `реальные данные/изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_obolochka_s_fitlem.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo` — `реальные данные/изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_rabochee_telo.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator` — `реальные данные/изделия/kaskadnyi_stirling-kriokuler_часть_stirling_kriokuler_displacer_regenerator.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` — `реальные данные/изделия/kaskadnyi_stirling-kriokuler_часть_stirling_kriokuler_lineinyi_kompressor.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya` — `реальные данные/изделия/kaskadnyi_stirling-kriokuler_часть_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya.md`
- `часть_kompensatory_koncevye_fittingi` — `реальные данные/изделия/kompensatory_часть_koncevye_fittingi.md`
- `часть_kompensatory_silfonnyi_paket` — `реальные данные/изделия/kompensatory_часть_silfonnyi_paket.md`
- `часть_kompensatory_zashchitnyi_kozhuh` — `реальные данные/изделия/kompensatory_часть_zashchitnyi_kozhuh.md`
- `часть_kondensatory_keramicheskie_ceramic_layers` — `реальные данные/изделия/kondensatory_keramicheskie_часть_ceramic_layers.md`
- `часть_kondensatory_keramicheskie_inner_electrodes` — `реальные данные/изделия/kondensatory_keramicheskie_часть_inner_electrodes.md`
- `часть_kondensatory_keramicheskie_outer_electrodes` — `реальные данные/изделия/kondensatory_keramicheskie_часть_outer_electrodes.md`
- `часть_kondensatory_keramicheskie_plating` — `реальные данные/изделия/kondensatory_keramicheskie_часть_plating.md`
- `часть_kondensatory_keramicheskie_termination` — `реальные данные/изделия/kondensatory_keramicheskie_часть_termination.md`
- `часть_lidar_os1_lazernyi_peredatchik` — `реальные данные/изделия/lidar_часть_os1_lazernyi_peredatchik.md`
- `часть_lidar_os1_montazhnaya_kryshka` — `реальные данные/изделия/lidar_часть_os1_montazhnaya_kryshka.md`
- `часть_lidar_os1_plata_upravleniya` — `реальные данные/изделия/lidar_часть_os1_plata_upravleniya.md`
- `часть_lidar_os1_priemnik_spad` — `реальные данные/изделия/lidar_часть_os1_priemnik_spad.md`
- `часть_lidar_os1_razemy` — `реальные данные/изделия/lidar_часть_os1_razemy.md`
- `часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel` — `реальные данные/изделия/lidar_часть_os1_vrashchayushiysya_skaniyushchiy_uzel.md`
- `часть_lidar_robosense_ac1_imu` — `реальные данные/изделия/lidar_robosense_ac1_часть_imu.md`
- `часть_lidar_robosense_ac1_kreplenie` — `реальные данные/изделия/lidar_robosense_ac1_часть_kreplenie.md`
- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — `реальные данные/изделия/lidar_robosense_ac1_часть_lazernaya_podsvetka.md`
- `часть_lidar_robosense_ac1_plata_fuzii` — `реальные данные/изделия/lidar_robosense_ac1_часть_plata_fuzii.md`
- `часть_lidar_robosense_ac1_priemnik_glubiny` — `реальные данные/изделия/lidar_robosense_ac1_часть_priemnik_glubiny.md`
- `часть_lidar_robosense_ac1_rgb_kamera` — `реальные данные/изделия/lidar_robosense_ac1_часть_rgb_kamera.md`
- `часть_litii-tionilhloridnye_batarei_anode` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_anode.md`
- `часть_litii-tionilhloridnye_batarei_cathode` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_cathode.md`
- `часть_litii-tionilhloridnye_batarei_electrolyte` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_electrolyte.md`
- `часть_litii-tionilhloridnye_batarei_separator` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_separator.md`
- `часть_litii-tionilhloridnye_batarei_terminal` — `реальные данные/изделия/litii-tionilhloridnye_batarei_часть_terminal.md`
- `часть_loop_heat_pipe_lhp_isparitel_s_fitlem` — `реальные данные/изделия/loop_heat_pipe_часть_lhp_isparitel_s_fitlem.md`
- `часть_loop_heat_pipe_lhp_kondensator` — `реальные данные/изделия/loop_heat_pipe_часть_lhp_kondensator.md`
- `часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii` — `реальные данные/изделия/loop_heat_pipe_часть_lhp_parovaya_i_zhidkostnaya_linii.md`
- `часть_loop_heat_pipe_lhp_rabochee_telo` — `реальные данные/изделия/loop_heat_pipe_часть_lhp_rabochee_telo.md`
- `часть_lt-sofc_anode` — `реальные данные/изделия/lt-sofc_часть_anode.md`
- `часть_lt-sofc_cathode` — `реальные данные/изделия/lt-sofc_часть_cathode.md`
- `часть_lt-sofc_electrolyte` — `реальные данные/изделия/lt-sofc_часть_electrolyte.md`
- `часть_lt-sofc_interconnect` — `реальные данные/изделия/lt-sofc_часть_interconnect.md`
- `часть_lt-sofc_manifold` — `реальные данные/изделия/lt-sofc_часть_manifold.md`
- `часть_lt-sofc_seal` — `реальные данные/изделия/lt-sofc_часть_seal.md`
- `часть_lwir_boson_1024_boson_sx8_fpa` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_fpa.md`
- `часть_lwir_boson_1024_boson_sx8_obektiv` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_obektiv.md`
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_plata_obrabotki.md`
- `часть_lwir_boson_1024_boson_sx8_razemy` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_razemy.md`
- `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` — `реальные данные/изделия/lwir_boson_1024_часть_boson_sx8_zatvor_ffc.md`
- `часть_marx_generator_bak_sf6` — `реальные данные/изделия/marx_generator_часть_bak_sf6.md`
- `часть_marx_generator_capacitors` — `реальные данные/изделия/marx_generator_часть_capacitors.md`
- `часть_marx_generator_insulator` — `реальные данные/изделия/marx_generator_часть_insulator.md`
- `часть_marx_generator_output_terminal` — `реальные данные/изделия/marx_generator_часть_output_terminal.md`
- `часть_marx_generator_resistors` — `реальные данные/изделия/marx_generator_часть_resistors.md`
- `часть_marx_generator_spark_gaps` — `реальные данные/изделия/marx_generator_часть_spark_gaps.md`
- `часть_mednyi_provod_izolyatsiya` — `реальные данные/изделия/mednyi_provod_часть_izolyatsiya.md`
- `часть_mednyi_provod_zhila` — `реальные данные/изделия/mednyi_provod_часть_zhila.md`
- `часть_memristornye_matritsy_adc` — `реальные данные/изделия/memristornye_matritsy_часть_adc.md`
- `часть_memristornye_matritsy_bit_sense` — `реальные данные/изделия/memristornye_matritsy_часть_bit_sense.md`
- `часть_memristornye_matritsy_controller` — `реальные данные/изделия/memristornye_matritsy_часть_controller.md`
- `часть_memristornye_matritsy_crossbar` — `реальные данные/изделия/memristornye_matritsy_часть_crossbar.md`
- `часть_memristornye_matritsy_word_drivers` — `реальные данные/изделия/memristornye_matritsy_часть_word_drivers.md`
- `часть_mems-imu_mems_imu_akselerometr_kristall` — `реальные данные/изделия/mems-imu_часть_mems_imu_akselerometr_kristall.md`
- `часть_mems-imu_mems_imu_asic` — `реальные данные/изделия/mems-imu_часть_mems_imu_asic.md`
- `часть_mems-imu_mems_imu_giroskop_kristall` — `реальные данные/изделия/mems-imu_часть_mems_imu_giroskop_kristall.md`
- `часть_mems-imu_mems_imu_podlozhka_lga` — `реальные данные/изделия/mems-imu_часть_mems_imu_podlozhka_lga.md`
- `часть_mems-mikrofonov_mems_mikrofon_asic` — `реальные данные/изделия/mems-mikrofonov_часть_mems_mikrofon_asic.md`
- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — `реальные данные/изделия/mems-mikrofonov_часть_mems_mikrofon_mems_chip.md`
- `часть_metalinza_metapoverhnostnyi_sloy` — `реальные данные/изделия/metalinza_часть_metapoverhnostnyi_sloy.md`
- `часть_metalinza_prosvetlyayushchee_pokrytie` — `реальные данные/изделия/metalinza_часть_prosvetlyayushchee_pokrytie.md`
- `часть_metalinza_steklyannaya_podlozhka` — `реальные данные/изделия/metalinza_часть_steklyannaya_podlozhka.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` — `реальные данные/изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_kryshka_kollektory.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` — `реальные данные/изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_plastina_s_kanalyami.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery` — `реальные данные/изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_shtucery.md`
- `часть_mikroreaktor_deleniya_control_rods` — `реальные данные/изделия/mikroreaktor_deleniya_часть_control_rods.md`
- `часть_mikroreaktor_deleniya_coolant` — `реальные данные/изделия/mikroreaktor_deleniya_часть_coolant.md`
- `часть_mikroreaktor_deleniya_fuel` — `реальные данные/изделия/mikroreaktor_deleniya_часть_fuel.md`
- `часть_mikroreaktor_deleniya_heat_exchanger` — `реальные данные/изделия/mikroreaktor_deleniya_часть_heat_exchanger.md`
- `часть_mikroreaktor_deleniya_moderator` — `реальные данные/изделия/mikroreaktor_deleniya_часть_moderator.md`
- `часть_mikroreaktor_deleniya_shielding` — `реальные данные/изделия/mikroreaktor_deleniya_часть_shielding.md`
- `часть_mikroreaktor_deleniya_vessel` — `реальные данные/изделия/mikroreaktor_deleniya_часть_vessel.md`
- `часть_minigun_m134_delinker_mau201` — `реальные данные/изделия/minigun_m134_часть_delinker_mau201.md`
- `часть_minigun_m134_elektroprivod` — `реальные данные/изделия/minigun_m134_часть_elektroprivod.md`
- `часть_minigun_m134_rotor_s_zatvorami` — `реальные данные/изделия/minigun_m134_часть_rotor_s_zatvorami.md`
- `часть_minigun_m134_stvolnyy_blok` — `реальные данные/изделия/minigun_m134_часть_stvolnyy_blok.md`
- `часть_mmrtg_cold_side` — `реальные данные/изделия/mmrtg_часть_cold_side.md`
- `часть_mmrtg_hot_side` — `реальные данные/изделия/mmrtg_часть_hot_side.md`
- `часть_mmrtg_isotope` — `реальные данные/изделия/mmrtg_часть_isotope.md`
- `часть_mmrtg_teploizolyaciya_i_upravlenie` — `реальные данные/изделия/mmrtg_часть_teploizolyaciya_i_upravlenie.md`
- `часть_mmrtg_thermal_insulation` — `реальные данные/изделия/mmrtg_часть_thermal_insulation.md`
- `часть_mmrtg_thermocouples` — `реальные данные/изделия/mmrtg_часть_thermocouples.md`
- `часть_mptm_engine` — `реальные данные/изделия/mptm_часть_engine.md`
- `часть_mptm_generator` — `реальные данные/изделия/mptm_часть_generator.md`
- `часть_mptm_heat_exchanger` — `реальные данные/изделия/mptm_часть_heat_exchanger.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas` — `реальные данные/изделия/multispektralnye_cmos-matritsy_s_ik-diapazonom_часть_cmos_matrica_fotopriemnyi_sloi_ingaas.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz` — `реальные данные/изделия/multispektralnye_cmos-matritsy_s_ik-diapazonom_часть_cmos_matrica_massiv_mikrolinz.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — `реальные данные/изделия/multispektralnye_cmos-matritsy_s_ik-diapazonom_часть_cmos_matrica_roic_kremnievyi.md`
- `часть_mwir_2_fpu_insb_krt` — `реальные данные/изделия/mwir_2_часть_fpu_insb_krt.md`
- `часть_mwir_2_germanievyi_obyektiv` — `реальные данные/изделия/mwir_2_часть_germanievyi_obyektiv.md`
- `часть_mwir_2_kriokuler_stirlinga` — `реальные данные/изделия/mwir_2_часть_kriokuler_stirlinga.md`
- `часть_mwir_2_kriostat_dewar` — `реальные данные/изделия/mwir_2_часть_kriostat_dewar.md`
- `часть_mwir_2_plata_obrabotki` — `реальные данные/изделия/mwir_2_часть_plata_obrabotki.md`
- `часть_mwir_nbn_640_fpu_nbn` — `реальные данные/изделия/mwir_nbn_640_часть_fpu_nbn.md`
- `часть_mwir_nbn_640_germanievyi_obyektiv` — `реальные данные/изделия/mwir_nbn_640_часть_germanievyi_obyektiv.md`
- `часть_mwir_nbn_640_kriostat` — `реальные данные/изделия/mwir_nbn_640_часть_kriostat.md`
- `часть_mwir_nbn_640_mikrokriokuler` — `реальные данные/изделия/mwir_nbn_640_часть_mikrokriokuler.md`
- `часть_mwir_nbn_640_plata_elektroniki` — `реальные данные/изделия/mwir_nbn_640_часть_plata_elektroniki.md`
- `часть_nasa_asc-e_srsc_alternator` — `реальные данные/изделия/nasa_asc-e_srsc_часть_alternator.md`
- `часть_nasa_asc-e_srsc_cooler` — `реальные данные/изделия/nasa_asc-e_srsc_часть_cooler.md`
- `часть_nasa_asc-e_srsc_displacer_piston` — `реальные данные/изделия/nasa_asc-e_srsc_часть_displacer_piston.md`
- `часть_nasa_asc-e_srsc_heater_head` — `реальные данные/изделия/nasa_asc-e_srsc_часть_heater_head.md`
- `часть_nasa_asc-e_srsc_power_piston` — `реальные данные/изделия/nasa_asc-e_srsc_часть_power_piston.md`
- `часть_nasa_asc-e_srsc_regenerator` — `реальные данные/изделия/nasa_asc-e_srsc_часть_regenerator.md`
- `часть_ni-63_betavoltaik_4h-sic_encapsulant` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic_часть_encapsulant.md`
- `часть_ni-63_betavoltaik_4h-sic_isotope` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic_часть_isotope.md`
- `часть_ni-63_betavoltaik_4h-sic_sic_diode` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic_часть_sic_diode.md`
- `часть_ni-63_betavoltaik_4h-sic_substrate` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic_часть_substrate.md`
- `часть_nvidia_jetson_orin_nano_heat_sink` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_heat_sink.md`
- `часть_nvidia_jetson_orin_nano_memory` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_memory.md`
- `часть_nvidia_jetson_orin_nano_pcb` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_pcb.md`
- `часть_nvidia_jetson_orin_nano_pmic` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_pmic.md`
- `часть_nvidia_jetson_orin_nano_storage` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_storage.md`
- `часть_nvidia_jetson_orin_nano_wifi_bt` — `реальные данные/изделия/nvidia_jetson_orin_nano_часть_wifi_bt.md`
- `часть_obd-ii_obd_ii_gnezdo_j1962` — `реальные данные/изделия/obd-ii_часть_obd_ii_gnezdo_j1962.md`
- `часть_obd-ii_obd_ii_plata_s_transformerom_can` — `реальные данные/изделия/obd-ii_часть_obd_ii_plata_s_transformerom_can.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` — `реальные данные/изделия/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_часть_opletku_izolyaciya_provodov.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` — `реальные данные/изделия/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_часть_opletku_mednaya_opletka.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki` — `реальные данные/изделия/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_часть_opletku_nakonechniki.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka` — `реальные данные/изделия/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_часть_opletku_zashchitnaya_obmotka.md`
- `часть_optovolokonnaya_shina_ekranirovannye_moduli` — `реальные данные/изделия/optovolokonnaya_shina_часть_ekranirovannye_moduli.md`
- `часть_optovolokonnaya_shina_fotopriemniki` — `реальные данные/изделия/optovolokonnaya_shina_часть_fotopriemniki.md`
- `часть_optovolokonnaya_shina_opticheskie_izluchateli` — `реальные данные/изделия/optovolokonnaya_shina_часть_opticheskie_izluchateli.md`
- `часть_optovolokonnaya_shina_volokonnyi_trakt` — `реальные данные/изделия/optovolokonnaya_shina_часть_volokonnyi_trakt.md`
- `часть_pcm_cell_array` — `реальные данные/изделия/pcm_часть_cell_array.md`
- `часть_pcm_controller` — `реальные данные/изделия/pcm_часть_controller.md`
- `часть_pcm_io_interface` — `реальные данные/изделия/pcm_часть_io_interface.md`
- `часть_pcm_periphery` — `реальные данные/изделия/pcm_часть_periphery.md`
- `часть_pcm_selector` — `реальные данные/изделия/pcm_часть_selector.md`
- `часть_perovskite_tandem_backsheet` — `реальные данные/изделия/perovskite_tandem_часть_backsheet.md`
- `часть_perovskite_tandem_cells` — `реальные данные/изделия/perovskite_tandem_часть_cells.md`
- `часть_perovskite_tandem_encapsulant` — `реальные данные/изделия/perovskite_tandem_часть_encapsulant.md`
- `часть_perovskite_tandem_frame` — `реальные данные/изделия/perovskite_tandem_часть_frame.md`
- `часть_perovskite_tandem_front_glass` — `реальные данные/изделия/perovskite_tandem_часть_front_glass.md`
- `часть_perovskite_tandem_junction_box` — `реальные данные/изделия/perovskite_tandem_часть_junction_box.md`
- `часть_pezo-mems_pezo_mems_elektrody` — `реальные данные/изделия/pezo-mems_часть_pezo_mems_elektrody.md`
- `часть_pezo-mems_pezo_mems_piezostruktura_aln` — `реальные данные/изделия/pezo-mems_часть_pezo_mems_piezostruktura_aln.md`
- `часть_pezo-mems_pezo_mems_podlozhka_si` — `реальные данные/изделия/pezo-mems_часть_pezo_mems_podlozhka_si.md`
- `часть_pezo-sensor_pezo_sensor_icp_predusilitel` — `реальные данные/изделия/pezo-sensor_часть_pezo_sensor_icp_predusilitel.md`
- `часть_pezo-sensor_pezo_sensor_kvarcevyi_element` — `реальные данные/изделия/pezo-sensor_часть_pezo_sensor_kvarcevyi_element.md`
- `часть_pezo-sensor_pezo_sensor_razem` — `реальные данные/изделия/pezo-sensor_часть_pezo_sensor_razem.md`
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — `реальные данные/изделия/pezoelektricheskie_mems_часть_kremnievye_membrany.md`
- `часть_pezoelektricheskie_mems_piezoplanka_pzt` — `реальные данные/изделия/pezoelektricheskie_mems_часть_piezoplanka_pzt.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana` — `реальные данные/изделия/pezoelektricheskii_gromkogovoritel_часть_pezogromkogovoritel_membrana.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk` — `реальные данные/изделия/pezoelektricheskii_gromkogovoritel_часть_pezogromkogovoritel_pzt_disk.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` — `реальные данные/изделия/pezoelektricheskii_gromkogovoritel_часть_pezogromkogovoritel_vyvody_generator.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut` — `реальные данные/изделия/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_часть_nut.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` — `реальные данные/изделия/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_часть_planetarnye_rolikovintovye_dvigatel_ndfeb.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw` — `реальные данные/изделия/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_часть_screw.md`
- `часть_pmut_massiv_membran` — `реальные данные/изделия/pmut_часть_massiv_membran.md`
- `часть_pmut_podlozhka_si` — `реальные данные/изделия/pmut_часть_podlozhka_si.md`
- `часть_polyimide_fpc_base_filmy` — `реальные данные/изделия/polyimide_fpc_часть_base_filmy.md`
- `часть_polyimide_fpc_coverlay` — `реальные данные/изделия/polyimide_fpc_часть_coverlay.md`
- `часть_polyimide_fpc_kontakty_usiliteli` — `реальные данные/изделия/polyimide_fpc_часть_kontakty_usiliteli.md`
- `часть_polyimide_fpc_mednye_sloi` — `реальные данные/изделия/polyimide_fpc_часть_mednye_sloi.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka` — `реальные данные/изделия/poristyi_gazovyi_podshipnik_iz_sic_часть_poristyi_gazovyi_podshipnik_obvyazka.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic` — `реальные данные/изделия/poristyi_gazovyi_podshipnik_iz_sic_часть_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic.md`
- `часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya` — `реальные данные/изделия/povorotnoe_uplotnenie_часть_mehanicheskie_uplotneniya.md`
- `часть_povorotnoe_uplotnenie_podshipniki` — `реальные данные/изделия/povorotnoe_uplotnenie_часть_podshipniki.md`
- `часть_povorotnoe_uplotnenie_val` — `реальные данные/изделия/povorotnoe_uplotnenie_часть_val.md`
- `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_kollimacionnaya_optika.md`
- `часть_quantum_cascade_laser_qcl_lazernyy_chip` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_lazernyy_chip.md`
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_plata_drayvera.md`
- `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` — `реальные данные/изделия/quantum_cascade_laser_часть_qcl_termoelektricheskiy_modul.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — `реальные данные/изделия/radiatsionno-stoikii_neiromorfnyi_tmr_часть_neiromorfnyi_tmr_kremnievaya_shina.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek` — `реальные данные/изделия/radiatsionno-stoikii_neiromorfnyi_tmr_часть_neiromorfnyi_tmr_mtj_stek.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel` — `реальные данные/изделия/razryvnye_mufty_iso_16028_часть_razryvnye_mufty_razryvnoi_uzel.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata` — `реальные данные/изделия/razryvnye_mufty_iso_16028_часть_razryvnye_mufty_trosy_vozvrata.md`
- `часть_reshetchatyi_karkas_obshivka` — `реальные данные/изделия/reshetchatyi_karkas_часть_obshivka.md`
- `часть_reshetchatyi_karkas_reshetka_reber` — `реальные данные/изделия/reshetchatyi_karkas_часть_reshetka_reber.md`
- `часть_reshetchatyi_karkas_uzly_soedineniya` — `реальные данные/изделия/reshetchatyi_karkas_часть_uzly_soedineniya.md`
- `часть_reversivnye_pelte_ceramic_top` — `реальные данные/изделия/reversivnye_pelte_часть_ceramic_top.md`
- `часть_reversivnye_pelte_electrodes` — `реальные данные/изделия/reversivnye_pelte_часть_electrodes.md`
- `часть_reversivnye_pelte_peltier_couples` — `реальные данные/изделия/reversivnye_pelte_часть_peltier_couples.md`
- `часть_reversivnye_pelte_solder` — `реальные данные/изделия/reversivnye_pelte_часть_solder.md`
- `часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount` — `реальные данные/изделия/sensora_volnovogo_fronta_часть_wfs40_adapter_c_mount.md`
- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — `реальные данные/изделия/sensora_volnovogo_fronta_часть_wfs40_matrica_cmos.md`
- `часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka` — `реальные данные/изделия/sensora_volnovogo_fronta_часть_wfs40_mikrolinzovaya_reshotka.md`
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — `реальные данные/изделия/sensora_volnovogo_fronta_часть_wfs40_plata_interfeisa_usb.md`
- `часть_sic_mosfet_die` — `реальные данные/изделия/sic_mosfet_часть_die.md`
- `часть_sic_mosfet_encapsulant` — `реальные данные/изделия/sic_mosfet_часть_encapsulant.md`
- `часть_sic_mosfet_gate_terminal` — `реальные данные/изделия/sic_mosfet_часть_gate_terminal.md`
- `часть_sic_mosfet_lead_frame` — `реальные данные/изделия/sic_mosfet_часть_lead_frame.md`
- `часть_sic_mosfet_solder` — `реальные данные/изделия/sic_mosfet_часть_solder.md`
- `часть_sic_mosfet_wire_bonds` — `реальные данные/изделия/sic_mosfet_часть_wire_bonds.md`
- `часть_sot-mram_cell_array` — `реальные данные/изделия/sot-mram_часть_cell_array.md`
- `часть_sot-mram_io_interface` — `реальные данные/изделия/sot-mram_часть_io_interface.md`
- `часть_sot-mram_periphery` — `реальные данные/изделия/sot-mram_часть_periphery.md`
- `часть_sot-mram_row_decoders` — `реальные данные/изделия/sot-mram_часть_row_decoders.md`
- `часть_sot-mram_sense_amplifiers` — `реальные данные/изделия/sot-mram_часть_sense_amplifiers.md`
- `часть_starlink_mini_fazirovannaya_reshetka` — `реальные данные/изделия/starlink_mini_часть_fazirovannaya_reshetka.md`
- `часть_starlink_mini_modul_wifi_i_bpp` — `реальные данные/изделия/starlink_mini_часть_modul_wifi_i_bpp.md`
- `часть_starlink_mini_sbc_catapult` — `реальные данные/изделия/starlink_mini_часть_sbc_catapult.md`
- `часть_stm32_bond_provoda` — `реальные данные/изделия/stm32_часть_bond_provoda.md`
- `часть_stm32_epoksidnyi_kompauend` — `реальные данные/изделия/stm32_часть_epoksidnyi_kompauend.md`
- `часть_stm32_kremnievyi_kristall` — `реальные данные/изделия/stm32_часть_kremnievyi_kristall.md`
- `часть_stm32_ledfreim` — `реальные данные/изделия/stm32_часть_ledfreim.md`
- `часть_stm32h743_bond_mezhsoedineniya` — `реальные данные/изделия/stm32h743_часть_bond_mezhsoedineniya.md`
- `часть_stm32h743_kompauend_termo` — `реальные данные/изделия/stm32h743_часть_kompauend_termo.md`
- `часть_stm32h743_kristall_h7` — `реальные данные/изделия/stm32h743_часть_kristall_h7.md`
- `часть_stm32h743_nositel_ledfreim_podlozhka` — `реальные данные/изделия/stm32h743_часть_nositel_ledfreim_podlozhka.md`
- `часть_superkondensatory_current_collector` — `реальные данные/изделия/superkondensatory_часть_current_collector.md`
- `часть_superkondensatory_electrode_pos` — `реальные данные/изделия/superkondensatory_часть_electrode_pos.md`
- `часть_superkondensatory_electrolyte` — `реальные данные/изделия/superkondensatory_часть_electrolyte.md`
- `часть_superkondensatory_separator` — `реальные данные/изделия/superkondensatory_часть_separator.md`
- `часть_superkondensatory_terminal` — `реальные данные/изделия/superkondensatory_часть_terminal.md`
- `часть_svintsovo-kislotnye_akb_anode` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_anode.md`
- `часть_svintsovo-kislotnye_akb_cathode` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_cathode.md`
- `часть_svintsovo-kislotnye_akb_electrolyte` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_electrolyte.md`
- `часть_svintsovo-kislotnye_akb_grid_pos` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_grid_pos.md`
- `часть_svintsovo-kislotnye_akb_separator` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_separator.md`
- `часть_svintsovo-kislotnye_akb_terminal` — `реальные данные/изделия/svintsovo-kislotnye_akb_часть_terminal.md`
- `часть_svobodnoporshnevoi_stirling_alternator` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_alternator.md`
- `часть_svobodnoporshnevoi_stirling_cooler` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_cooler.md`
- `часть_svobodnoporshnevoi_stirling_gas_spring` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_gas_spring.md`
- `часть_svobodnoporshnevoi_stirling_heater` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_heater.md`
- `часть_svobodnoporshnevoi_stirling_piston` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_piston.md`
- `часть_svobodnoporshnevoi_stirling_regenerator` — `реальные данные/изделия/svobodnoporshnevoi_stirling_часть_regenerator.md`
- `часть_tcp_kontsevye_uzly` — `реальные данные/изделия/tcp_часть_kontsevye_uzly.md`
- `часть_tcp_polimernaya_nit` — `реальные данные/изделия/tcp_часть_polimernaya_nit.md`
- `часть_tcp_provodnik_podogreva` — `реальные данные/изделия/tcp_часть_provodnik_podogreva.md`
- `часть_termoelektricheskii_postoyannyi_magnit_clamping` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit_часть_clamping.md`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit_часть_heat_sink_cold.md`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit_часть_heat_sink_hot.md`
- `часть_termoelektricheskii_postoyannyi_magnit_insulation` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit_часть_insulation.md`
- `часть_termoelektricheskii_postoyannyi_magnit_teg_modules` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit_часть_teg_modules.md`
- `часть_termomoduli_pelte_ceramic_top` — `реальные данные/изделия/termomoduli_pelte_часть_ceramic_top.md`
- `часть_termomoduli_pelte_electrodes` — `реальные данные/изделия/termomoduli_pelte_часть_electrodes.md`
- `часть_termomoduli_pelte_peltier_couples` — `реальные данные/изделия/termomoduli_pelte_часть_peltier_couples.md`
- `часть_termomoduli_pelte_solder` — `реальные данные/изделия/termomoduli_pelte_часть_solder.md`
- `часть_termomoduli_pelte_wires` — `реальные данные/изделия/termomoduli_pelte_часть_wires.md`
- `часть_tpv-lenty_cooling` — `реальные данные/изделия/tpv-lenty_часть_cooling.md`
- `часть_tpv-lenty_emitter_ribbon` — `реальные данные/изделия/tpv-lenty_часть_emitter_ribbon.md`
- `часть_tpv-lenty_pv_cells` — `реальные данные/изделия/tpv-lenty_часть_pv_cells.md`
- `часть_tpv-lenty_reflector` — `реальные данные/изделия/tpv-lenty_часть_reflector.md`
- `часть_tpv_filter` — `реальные данные/изделия/tpv_часть_filter.md`
- `часть_tpv_opticheskii_filtr` — `реальные данные/изделия/tpv_часть_opticheskii_filtr.md`
- `часть_tpv_pv_cell` — `реальные данные/изделия/tpv_часть_pv_cell.md`
- `часть_tsa_motor_maxon` — `реальные данные/изделия/tsa_часть_motor_maxon.md`
- `часть_tsa_napryavlyayushchii_uzel` — `реальные данные/изделия/tsa_часть_napryavlyayushchii_uzel.md`
- `часть_tsa_strunnyi_paket_uhmwpe` — `реальные данные/изделия/tsa_часть_strunnyi_paket_uhmwpe.md`
- `часть_tverdooksidnyi_toplivnyi_element_anode` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_anode.md`
- `часть_tverdooksidnyi_toplivnyi_element_cathode` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_cathode.md`
- `часть_tverdooksidnyi_toplivnyi_element_electrolyte` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_electrolyte.md`
- `часть_tverdooksidnyi_toplivnyi_element_interconnect` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_interconnect.md`
- `часть_tverdooksidnyi_toplivnyi_element_manifold` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_manifold.md`
- `часть_tverdooksidnyi_toplivnyi_element_seal` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element_часть_seal.md`
- `часть_tverdotelnye_akkumulyatory_anode` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_anode.md`
- `часть_tverdotelnye_akkumulyatory_cathode` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_cathode.md`
- `часть_tverdotelnye_akkumulyatory_current_collector_al` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_current_collector_al.md`
- `часть_tverdotelnye_akkumulyatory_current_collector_cu` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_current_collector_cu.md`
- `часть_tverdotelnye_akkumulyatory_electrolyte` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_electrolyte.md`
- `часть_tverdotelnye_akkumulyatory_separator` — `реальные данные/изделия/tverdotelnye_akkumulyatory_часть_separator.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_kreplenie` — `реальные данные/изделия/tverdotelnyi_mmwave_radar_часть_ars408_kreplenie.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom` — `реальные данные/изделия/tverdotelnyi_mmwave_radar_часть_ars408_perednyaya_kryshka_radom.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — `реальные данные/изделия/tverdotelnyi_mmwave_radar_часть_ars408_plata_obrabotki.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — `реальные данные/изделия/tverdotelnyi_mmwave_radar_часть_ars408_rf_plata_s_antennami.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom` — `реальные данные/изделия/tverdotelnyi_mmwave_radar_часть_ars408_zadnyaya_kryshka_s_razemom.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_kristall_yb_kgw.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_nasosnyy_diod.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_plata_upravleniya.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_rezonatornaya_optika_sesam.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery_часть_uspl_termoelektricheskaya_stabilizatsiya.md`
- `часть_usb-c_usb_c_krepiozh_lapy` — `реальные данные/изделия/usb-c_часть_usb_c_krepiozh_lapy.md`
- `часть_usb-c_usb_c_metallicheskie_shell` — `реальные данные/изделия/usb-c_часть_usb_c_metallicheskie_shell.md`
- `часть_usb-c_usb_c_nesushchaya_izolyaciya` — `реальные данные/изделия/usb-c_часть_usb_c_nesushchaya_izolyaciya.md`
- `часть_usb-c_usb_c_yazychok_s_kontaktami` — `реальные данные/изделия/usb-c_часть_usb_c_yazychok_s_kontaktami.md`
- `часть_vodorodnye_toplivnye_elementy_bipolar_plate` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_bipolar_plate.md`
- `часть_vodorodnye_toplivnye_elementy_catalyst_anode` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_catalyst_anode.md`
- `часть_vodorodnye_toplivnye_elementy_catalyst_cathode` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_catalyst_cathode.md`
- `часть_vodorodnye_toplivnye_elementy_end_plate` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_end_plate.md`
- `часть_vodorodnye_toplivnye_elementy_gasket` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_gasket.md`
- `часть_vodorodnye_toplivnye_elementy_gdl_anode` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_gdl_anode.md`
- `часть_vodorodnye_toplivnye_elementy_gdl_cathode` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_gdl_cathode.md`
- `часть_vodorodnye_toplivnye_elementy_membrane` — `реальные данные/изделия/vodorodnye_toplivnye_elementy_часть_membrane.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_cryostat.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_hts_element.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_magnet.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_shaft.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_vsp_podshipnik_aksialnaya_podveska.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_vsp_podshipnik_kriostat_ybco.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik_часть_vsp_podshipnik_magnitnyi_rotor.md`
- `часть_zeno_power_am-241_isotope` — `реальные данные/изделия/zeno_power_am-241_часть_isotope.md`
- `часть_zeno_power_am-241_shielding` — `реальные данные/изделия/zeno_power_am-241_часть_shielding.md`
- `часть_zeno_power_am-241_thermocouples` — `реальные данные/изделия/zeno_power_am-241_часть_thermocouples.md`
- `часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom` — `реальные данные/изделия/zeno_power_am-241_часть_zeno_power_konstrukciya_s_teplootvodom.md`
- `часть_zubchataya_mufta_krepezh` — `реальные данные/изделия/zubchataya_mufta_часть_krepezh.md`
- `часть_zubchataya_mufta_oboima` — `реальные данные/изделия/zubchataya_mufta_часть_oboima.md`
- `часть_zubchataya_mufta_uplotneniya` — `реальные данные/изделия/zubchataya_mufta_часть_uplotneniya.md`
- `часть_zubchataya_mufta_vtulki` — `реальные данные/изделия/zubchataya_mufta_часть_vtulki.md`

## Полнота состава (v11.1, доп. 2026-12-06) — очередь сверки с источником

Изделий с декомпозицией без поля: **79** (приоритет — изделия с публичными teardown/спецификациями); сверены только по материалам (охват «материалы» или без поля — редакция до 2026-12-06): **33** — пересверка по текущей редакции (материалы и технологии, от перечня источника).

- `izdelie_3d-pechatnye_dea` — `реальные данные/изделия/3d-pechatnye_dea.md`
- `izdelie_3d_sic-mikropillarnyi_tritii-betavoltaik` — `реальные данные/изделия/3d_sic-mikropillarnyi_tritii-betavoltaik.md`
- `izdelie_4h-sic_betavoltaik` — `реальные данные/изделия/4h-sic_betavoltaik.md`
- `izdelie_aesa_radar` — `реальные данные/изделия/aesa_radar.md`
- `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` — `реальные данные/изделия/alyuminievo-vozdushnye_toplivnye_elementy.md`
- `izdelie_betavoltaiki` — `реальные данные/изделия/betavoltaiki.md`
- `izdelie_bldc_enkoder` — `реальные данные/изделия/bldc_enkoder.md`
- `izdelie_brainchip_akida_2` — `реальные данные/изделия/brainchip_akida_2.md`
- `izdelie_coilgun` — `реальные данные/изделия/coilgun.md`
- `izdelie_cw-lazer` — `реальные данные/изделия/cw-lazer.md`
- `izdelie_dea` — `реальные данные/изделия/dea.md`
- `izdelie_dielektricheskie_elastomernye_datchiki` — `реальные данные/изделия/dielektricheskie_elastomernye_datchiki.md`
- `izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist` — `реальные данные/изделия/dvoinaya_sshitaya_magnitnaya_myshtsa_unist.md`
- `izdelie_elastomernyh_dempferah` — `реальные данные/изделия/elastomernyh_dempferah.md`
- `izdelie_emi-generator` — `реальные данные/изделия/emi-generator.md`
- `izdelie_eo_ir_kamera` — `реальные данные/изделия/eo_ir_kamera.md`
- `izdelie_ferritovye_klinya_na_kabelyah_sensorov` — `реальные данные/изделия/ferritovye_klinya_na_kabelyah_sensorov.md`
- `izdelie_flir_boson_640` — `реальные данные/изделия/flir_boson_640.md`
- `izdelie_flir_lwir_2` — `реальные данные/изделия/flir_lwir_2.md`
- `izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena` — `реальные данные/изделия/gidravlicheskie_iskusstvennye_myshtsy_makkibbena.md`
- `izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii` — `реальные данные/изделия/gidrostaticheskie_gazovye_podshipniki_na_gelii.md`
- `izdelie_gr801_noel-v_risc-v` — `реальные данные/изделия/gr801_noel-v_risc-v.md`
- `izdelie_granatomet_m320` — `реальные данные/изделия/granatomet_m320.md`
- `izdelie_ibm_northpole` — `реальные данные/изделия/ibm_northpole.md`
- `izdelie_induktivnyi_nakopitel` — `реальные данные/изделия/induktivnyi_nakopitel.md`
- `izdelie_intel_loihi_2` — `реальные данные/изделия/intel_loihi_2.md`
- `izdelie_ipg_yls-eco` — `реальные данные/изделия/ipg_yls-eco.md`
- `izdelie_ipmc` — `реальные данные/изделия/ipmc.md`
- `izdelie_kaskadnyi_stirling-kriokuler` — `реальные данные/изделия/kaskadnyi_stirling-kriokuler.md`
- `izdelie_kompensatory` — `реальные данные/изделия/kompensatory.md`
- `izdelie_lidar` — `реальные данные/изделия/lidar.md`
- `izdelie_litii-tionilhloridnye_batarei` — `реальные данные/изделия/litii-tionilhloridnye_batarei.md`
- `izdelie_lt-sofc` — `реальные данные/изделия/lt-sofc.md`
- `izdelie_lwir_boson_1024` — `реальные данные/изделия/lwir_boson_1024.md`
- `izdelie_marx_generator` — `реальные данные/изделия/marx_generator.md`
- `izdelie_mednyi_provod` — `реальные данные/изделия/mednyi_provod.md`
- `izdelie_memristornye_matritsy` — `реальные данные/изделия/memristornye_matritsy.md`
- `izdelie_mems-imu` — `реальные данные/изделия/mems-imu.md`
- `izdelie_mems-mikrofonov` — `реальные данные/изделия/mems-mikrofonov.md`
- `izdelie_mikroreaktor_deleniya` — `реальные данные/изделия/mikroreaktor_deleniya.md`
- `izdelie_minigun_m134` — `реальные данные/изделия/minigun_m134.md`
- `izdelie_mptm` — `реальные данные/изделия/mptm.md`
- `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` — `реальные данные/изделия/multispektralnye_cmos-matritsy_s_ik-diapazonom.md`
- `izdelie_mwir_2` — `реальные данные/изделия/mwir_2.md`
- `izdelie_ni-63_betavoltaik_4h-sic` — `реальные данные/изделия/ni-63_betavoltaik_4h-sic.md`
- `izdelie_obd-ii` — `реальные данные/изделия/obd-ii.md`
- `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov` — `реальные данные/изделия/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov.md`
- `izdelie_optovolokonnaya_shina` — `реальные данные/изделия/optovolokonnaya_shina.md`
- `izdelie_pcm` — `реальные данные/изделия/pcm.md`
- `izdelie_perovskite_tandem` — `реальные данные/изделия/perovskite_tandem.md`
- `izdelie_pezo-mems` — `реальные данные/изделия/pezo-mems.md`
- `izdelie_pezo-sensor` — `реальные данные/изделия/pezo-sensor.md`
- `izdelie_pezoelektricheskie_mems` — `реальные данные/изделия/pezoelektricheskie_mems.md`
- `izdelie_pezoelektricheskii_gromkogovoritel` — `реальные данные/изделия/pezoelektricheskii_gromkogovoritel.md`
- `izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami` — `реальные данные/изделия/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami.md`
- `izdelie_pmut` — `реальные данные/изделия/pmut.md`
- `izdelie_polyimide_fpc` — `реальные данные/изделия/polyimide_fpc.md`
- `izdelie_poristyi_gazovyi_podshipnik_iz_sic` — `реальные данные/изделия/poristyi_gazovyi_podshipnik_iz_sic.md`
- `izdelie_quantum_cascade_laser` — `реальные данные/изделия/quantum_cascade_laser.md`
- `izdelie_reversivnye_pelte` — `реальные данные/изделия/reversivnye_pelte.md`
- `izdelie_sensora_volnovogo_fronta` — `реальные данные/изделия/sensora_volnovogo_fronta.md`
- `izdelie_sot-mram` — `реальные данные/изделия/sot-mram.md`
- `izdelie_stm32` — `реальные данные/изделия/stm32.md`
- `izdelie_svintsovo-kislotnye_akb` — `реальные данные/изделия/svintsovo-kislotnye_akb.md`
- `izdelie_svobodnoporshnevoi_stirling` — `реальные данные/изделия/svobodnoporshnevoi_stirling.md`
- `izdelie_tcp` — `реальные данные/изделия/tcp.md`
- `izdelie_termoelektricheskii_postoyannyi_magnit` — `реальные данные/изделия/termoelektricheskii_postoyannyi_magnit.md`
- `izdelie_termomoduli_pelte` — `реальные данные/изделия/termomoduli_pelte.md`
- `izdelie_tpv` — `реальные данные/изделия/tpv.md`
- `izdelie_tpv-lenty` — `реальные данные/изделия/tpv-lenty.md`
- `izdelie_tsa` — `реальные данные/изделия/tsa.md`
- `izdelie_tverdotelnye_akkumulyatory` — `реальные данные/изделия/tverdotelnye_akkumulyatory.md`
- `izdelie_tverdotelnyi_mmwave_radar` — `реальные данные/изделия/tverdotelnyi_mmwave_radar.md`
- `izdelie_ultrakorotkoimpulsnye_lazery` — `реальные данные/изделия/ultrakorotkoimpulsnye_lazery.md`
- `izdelie_usb-c` — `реальные данные/изделия/usb-c.md`
- `izdelie_vodorodnye_toplivnye_elementy` — `реальные данные/изделия/vodorodnye_toplivnye_elementy.md`
- `izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik` — `реальные данные/изделия/vysokotemperaturnyi_sverhprovodyaschii_podshipnik.md`
- `izdelie_zeno_power_am-241` — `реальные данные/изделия/zeno_power_am-241.md`
- `izdelie_zubchataya_mufta` — `реальные данные/изделия/zubchataya_mufta.md`

Пересверка (охват «материалы» / без поля):

- `izdelie_ads-b_priemnik` — `реальные данные/изделия/ads-b_priemnik.md`
- `izdelie_apa` — `реальные данные/изделия/apa.md`
- `izdelie_asrg` — `реальные данные/изделия/asrg.md`
- `izdelie_bldc` — `реальные данные/изделия/bldc.md`
- `izdelie_copv` — `реальные данные/изделия/copv.md`
- `izdelie_dvs` — `реальные данные/изделия/dvs.md`
- `izdelie_elektroflyuidnye_volokna_mit` — `реальные данные/изделия/elektroflyuidnye_volokna_mit.md`
- `izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza` — `реальные данные/изделия/elektromagnitnye_poroshkovye_mufty_i_tormoza.md`
- `izdelie_event_cameras` — `реальные данные/изделия/event_cameras.md`
- `izdelie_flat-face_couplings_iso_16028` — `реальные данные/изделия/flat-face_couplings_iso_16028.md`
- `izdelie_fleksury_8_diskov_po_0_15_mm` — `реальные данные/изделия/fleksury_8_diskov_po_0_15_mm.md`
- `izdelie_flir` — `реальные данные/изделия/flir.md`
- `izdelie_hasel` — `реальные данные/изделия/hasel.md`
- `izdelie_iridium_sbd` — `реальные данные/изделия/iridium_sbd.md`
- `izdelie_kapillyarnaya_teplovaya_trubka` — `реальные данные/изделия/kapillyarnaya_teplovaya_trubka.md`
- `izdelie_kondensatory_keramicheskie` — `реальные данные/изделия/kondensatory_keramicheskie.md`
- `izdelie_lidar_robosense_ac1` — `реальные данные/изделия/lidar_robosense_ac1.md`
- `izdelie_loop_heat_pipe` — `реальные данные/изделия/loop_heat_pipe.md`
- `izdelie_metalinza` — `реальные данные/изделия/metalinza.md`
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` — `реальные данные/изделия/mikrokanalnye_ohlazhdayuschie_plastiny.md`
- `izdelie_mmrtg` — `реальные данные/изделия/mmrtg.md`
- `izdelie_mwir_nbn_640` — `реальные данные/изделия/mwir_nbn_640.md`
- `izdelie_nasa_asc-e_srsc` — `реальные данные/изделия/nasa_asc-e_srsc.md`
- `izdelie_nvidia_jetson_orin_nano` — `реальные данные/изделия/nvidia_jetson_orin_nano.md`
- `izdelie_povorotnoe_uplotnenie` — `реальные данные/изделия/povorotnoe_uplotnenie.md`
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` — `реальные данные/изделия/radiatsionno-stoikii_neiromorfnyi_tmr.md`
- `izdelie_razryvnye_mufty_iso_16028` — `реальные данные/изделия/razryvnye_mufty_iso_16028.md`
- `izdelie_reshetchatyi_karkas` — `реальные данные/изделия/reshetchatyi_karkas.md`
- `izdelie_sic_mosfet` — `реальные данные/изделия/sic_mosfet.md`
- `izdelie_starlink_mini` — `реальные данные/изделия/starlink_mini.md`
- `izdelie_stm32h743` — `реальные данные/изделия/stm32h743.md`
- `izdelie_superkondensatory` — `реальные данные/изделия/superkondensatory.md`
- `izdelie_tverdooksidnyi_toplivnyi_element` — `реальные данные/изделия/tverdooksidnyi_toplivnyi_element.md`

## Зеркала в реализациях моделей (информативно)

- копий изделий в «реальная реализация»: 0; карточек в «доработанная ии реализация»: 86 — составы моделей наследуют BOM реальных изделий (повторы id — штатный механизм, см. Трекер 0).
