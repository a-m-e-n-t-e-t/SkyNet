<!-- skynet-tracker:2 — полный список проблемных файлов -->

# Трекер 2 — полный состав изделий: декомпозиция на части, материалы частей, доли массы, наследуемые материалы

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-04 05:33:48 UTC

## Сводка

| Показатель | Значение |
|---|---|
| Изделий (реальные данные/изделия) | 190 |
| С декомпозицией (есть дочерние_части) | 115 |
| Без декомпозиции — настоящие (не компоненты) | 0 |
| Без декомпозиции — компоненты (штатно) | 75 |
| Сборки (промежуточные узлы) | 5 |
| Части | 554 |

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

Записей `материалы_частей` без `оптимальная_структура.вариант_id`: **0 из 572** в 0 изделиях — без неё связь «применение → структура материала» (P062, порог 0.90) невозможна.

Все записи ссылаются на вариант структуры.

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

уровень 2 — 541, уровень 3 — 18.

## Неделимость (v11.1): материалы — только у неделимых частей

Листьев-частей с меткой «промежуточный»: **0** (лист без дочерних_частей помечается «неделимый»).

Все листья помечены «неделимый».

Записей `материалы_частей` о промежуточных узлах: **0** (запись «узел → один материал» — упрощение, противоречащее BOM самого узла).

Все записи BOM указывают на неделимые части.

## Отбрасывание при интеграции (v11.1) — очередь заполнения

Неделимых частей без поля: **551**.

- `часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie` — `реальные данные/изделия/приводная_система/3d-pechatnye_dea/часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie/_index.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_case` — `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/часть_3d_sic-mikropillarnyi_tritii-betavoltaik_case/_index.md`
- `часть_4h-sic_betavoltaik_case` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/часть_4h-sic_betavoltaik_case/_index.md`
- `часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem/_index.md`
- `часть_ads-b_priemnik_ads_b_antennyi_blok_korpus` — `реальные данные/изделия/навигация/ads-b_priemnik/часть_ads-b_priemnik_ads_b_antennyi_blok_korpus/_index.md`
- `часть_aesa_radar_aesa_korpus_ohlazhdenie` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_korpus_ohlazhdenie/_index.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami/_index.md`
- `часть_asrg_korpus_izolyaciya` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_korpus_izolyaciya/_index.md`
- `часть_bldc_enkoder_korpus` — `реальные данные/изделия/приводная_система/bldc_enkoder/часть_bldc_enkoder_korpus/_index.md`
- `часть_bldc_korpus_podshipniki` — `реальные данные/изделия/приводная_система/bldc/часть_bldc_korpus_podshipniki/_index.md`
- `часть_cw-lazer_cw_lazer_korpus` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_korpus/_index.md`
- `часть_dvs_dvs240_korpus_polikarbonat` — `реальные данные/изделия/сенсоры/dvs/часть_dvs_dvs240_korpus_polikarbonat/_index.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod/_index.md`
- `часть_emi-generator_emi_generator_ekranirovannyy_korpus` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_emi_generator_ekranirovannyy_korpus/_index.md`
- `часть_eo_ir_kamera_korpus` — `реальные данные/изделия/сенсоры/eo_ir_kamera/часть_eo_ir_kamera_korpus/_index.md`
- `часть_event_cameras_evk4_korpus_alyuminievogo_splava` — `реальные данные/изделия/сенсоры/event_cameras/часть_event_cameras_evk4_korpus_alyuminievogo_splava/_index.md`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka` — `реальные данные/изделия/сенсоры/ferritovye_klinya_na_kabelyah_sensorov/часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka/_index.md`
- `часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo` — `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo/_index.md`
- `часть_flir_boson_640_boson_640_korpus` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_korpus/_index.md`
- `часть_flir_lwir_2_vue_tz20_korpus_pn` — `реальные данные/изделия/сенсоры/flir_lwir_2/часть_flir_lwir_2_vue_tz20_korpus_pn/_index.md`
- `часть_flir_tau2_korpus` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_korpus/_index.md`
- `часть_granatomet_m320_korpus` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_korpus/_index.md`
- `часть_ibm_northpole_package` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_package/_index.md`
- `часть_iridium_sbd_ekranirovannyi_korpus` — `реальные данные/изделия/система_связи/iridium_sbd/часть_iridium_sbd_ekranirovannyi_korpus/_index.md`
- `часть_lidar_os1_korpus` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_korpus/_index.md`
- `часть_lidar_robosense_ac1_korpus` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_korpus/_index.md`
- `часть_litii-tionilhloridnye_batarei_case` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_case/_index.md`
- `часть_lwir_boson_1024_boson_sx8_korpus` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_korpus/_index.md`
- `часть_mems-imu_mems_imu_korpus` — `реальные данные/изделия/сенсоры/mems-imu/часть_mems-imu_mems_imu_korpus/_index.md`
- `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` — `реальные данные/изделия/сенсоры/mems-mikrofonov/часть_mems-mikrofonov_mems_mikrofon_korpus_lga/_index.md`
- `часть_minigun_m134_korpus` — `реальные данные/изделия/встроенное_оружие/minigun_m134/часть_minigun_m134_korpus/_index.md`
- `часть_mmrtg_korpus_radiator` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_korpus_radiator/_index.md`
- `часть_mptm_korpus_s_izolyaciei` — `реальные данные/изделия/энергетическая/mptm/часть_mptm_korpus_s_izolyaciei/_index.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom` — `реальные данные/изделия/сенсоры/multispektralnye_cmos-matritsy_s_ik-diapazonom/часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom/_index.md`
- `часть_mwir_2_korpus` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_korpus/_index.md`
- `часть_mwir_nbn_640_korpus` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_korpus/_index.md`
- `часть_ni-63_betavoltaik_4h-sic_case` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_case/_index.md`
- `часть_nvidia_jetson_orin_nano_enclosure` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_enclosure/_index.md`
- `часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus/_index.md`
- `часть_obd-ii_obd_ii_korpus_kabel` — `реальные данные/изделия/система_связи/obd-ii/часть_obd-ii_obd_ii_korpus_kabel/_index.md`
- `часть_pezo-mems_pezo_mems_korpus` — `реальные данные/изделия/сенсоры/pezo-mems/часть_pezo-mems_pezo_mems_korpus/_index.md`
- `часть_pezo-sensor_pezo_sensor_korpus_316l` — `реальные данные/изделия/сенсоры/pezo-sensor/часть_pezo-sensor_pezo_sensor_korpus_316l/_index.md`
- `часть_pezoelektricheskie_mems_korpus_lga` — `реальные данные/изделия/сенсоры/pezoelektricheskie_mems/часть_pezoelektricheskie_mems_korpus_lga/_index.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator` — `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator/_index.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory` — `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory/_index.md`
- `часть_pmut_korpus_chip` — `реальные данные/изделия/сенсоры/pmut/часть_pmut_korpus_chip/_index.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus` — `реальные данные/изделия/сенсоры/poristyi_gazovyi_podshipnik_iz_sic/часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus/_index.md`
- `часть_povorotnoe_uplotnenie_korpus` — `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/часть_povorotnoe_uplotnenie_korpus/_index.md`
- `часть_quantum_cascade_laser_qcl_hhl_korpus` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_hhl_korpus/_index.md`
- `часть_quantum_cascade_laser_qcl_radiatornyy_korpus` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_radiatornyy_korpus/_index.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie` — `реальные данные/изделия/система_связи/radiatsionno-stoikii_neiromorfnyi_tmr/часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie/_index.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami` — `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami/_index.md`
- `часть_sensora_volnovogo_fronta_wfs40_korpus` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/часть_sensora_volnovogo_fronta_wfs40_korpus/_index.md`
- `часть_superkondensatory_case` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_case/_index.md`
- `часть_svintsovo-kislotnye_akb_case` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_case/_index.md`
- `часть_tpv_korpus_teplovoy_uzel` — `реальные данные/изделия/энергетическая/tpv/часть_tpv_korpus_teplovoy_uzel/_index.md`
- `часть_tverdotelnye_akkumulyatory_case` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_case/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_korpus` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_korpus/_index.md`
- `часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana` — `реальные данные/изделия/приводная_система/3d-pechatnye_dea/часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana/_index.md`
- `часть_3d-pechatnye_dea_3d-pechatnye_elektrody` — `реальные данные/изделия/приводная_система/3d-pechatnye_dea/часть_3d-pechatnye_dea_3d-pechatnye_elektrody/_index.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_isotope` — `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/часть_3d_sic-mikropillarnyi_tritii-betavoltaik_isotope/_index.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_micropillars` — `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/часть_3d_sic-mikropillarnyi_tritii-betavoltaik_micropillars/_index.md`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_substrate` — `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/часть_3d_sic-mikropillarnyi_tritii-betavoltaik_substrate/_index.md`
- `часть_4h-sic_betavoltaik_encapsulant` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/часть_4h-sic_betavoltaik_encapsulant/_index.md`
- `часть_4h-sic_betavoltaik_isotope` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/часть_4h-sic_betavoltaik_isotope/_index.md`
- `часть_4h-sic_betavoltaik_sic_diode` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/часть_4h-sic_betavoltaik_sic_diode/_index.md`
- `часть_4h-sic_betavoltaik_substrate` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/часть_4h-sic_betavoltaik_substrate/_index.md`
- `часть_SkyNet-LegActuator_ankle_двигатель` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_ankle/часть_SkyNet-LegActuator_ankle_двигатель/_index.md`
- `часть_SkyNet-LegActuator_ankle_дифференциал` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_ankle/часть_SkyNet-LegActuator_ankle_дифференциал/_index.md`
- `часть_SkyNet-LegActuator_ankle_пружина` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_ankle/часть_SkyNet-LegActuator_ankle_пружина/_index.md`
- `часть_SkyNet-LegActuator_ankle_энкодер` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_ankle/часть_SkyNet-LegActuator_ankle_энкодер/_index.md`
- `часть_SkyNet-LegActuator_hip_двигатель` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_hip/часть_SkyNet-LegActuator_hip_двигатель/_index.md`
- `часть_SkyNet-LegActuator_hip_редуктор` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_hip/часть_SkyNet-LegActuator_hip_редуктор/_index.md`
- `часть_SkyNet-LegActuator_hip_тормоз` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_hip/часть_SkyNet-LegActuator_hip_тормоз/_index.md`
- `часть_SkyNet-LegActuator_hip_энкодер` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_hip/часть_SkyNet-LegActuator_hip_энкодер/_index.md`
- `часть_SkyNet-LegActuator_knee_двигатель` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_knee/часть_SkyNet-LegActuator_knee_двигатель/_index.md`
- `часть_SkyNet-LegActuator_knee_редуктор` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_knee/часть_SkyNet-LegActuator_knee_редуктор/_index.md`
- `часть_SkyNet-LegActuator_knee_тормоз` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_knee/часть_SkyNet-LegActuator_knee_тормоз/_index.md`
- `часть_SkyNet-LegActuator_knee_энкодер` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_knee/часть_SkyNet-LegActuator_knee_энкодер/_index.md`
- `часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom/_index.md`
- `часть_SkyNet-PowerBackpack_bms_плата` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_bms/часть_SkyNet-PowerBackpack_bms_плата/_index.md`
- `часть_SkyNet-PowerBackpack_bms_теплоотвод` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_bms/часть_SkyNet-PowerBackpack_bms_теплоотвод/_index.md`
- `часть_SkyNet-PowerBackpack_bms_шины` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_bms/часть_SkyNet-PowerBackpack_bms_шины/_index.md`
- `часть_SkyNet-PowerBackpack_cells_термопрокладки` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/часть_SkyNet-PowerBackpack_cells_термопрокладки/_index.md`
- `часть_SkyNet-PowerBackpack_cells_шины` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/часть_SkyNet-PowerBackpack_cells_шины/_index.md`
- `часть_SkyNet-PowerBackpack_cells_ячейки` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/часть_SkyNet-PowerBackpack_cells_ячейки/_index.md`
- `часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama/_index.md`
- `часть_ads-b_priemnik_ads_b_plata_usb` — `реальные данные/изделия/навигация/ads-b_priemnik/часть_ads-b_priemnik_ads_b_plata_usb/_index.md`
- `часть_ads-b_priemnik_ads_b_tuner_front_sdr` — `реальные данные/изделия/навигация/ads-b_priemnik/часть_ads-b_priemnik_ads_b_tuner_front_sdr/_index.md`
- `часть_aesa_radar_aesa_antennaya_reshetka` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_antennaya_reshetka/_index.md`
- `часть_aesa_radar_aesa_cifrovaya_plata` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_cifrovaya_plata/_index.md`
- `часть_aesa_radar_aesa_montazhnyi_uzel` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_montazhnyi_uzel/_index.md`
- `часть_aesa_radar_aesa_svch_trakt` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_svch_trakt/_index.md`
- `часть_aesa_radar_aesa_tr_moduli` — `реальные данные/изделия/сенсоры/aesa_radar/часть_aesa_radar_aesa_tr_moduli/_index.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode/_index.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi/_index.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde/_index.md`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_anode` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/часть_alyuminievo-vozdushnye_toplivnye_elementy_anode/_index.md`
- `часть_apa_deformiruemaya_obolochka` — `реальные данные/изделия/приводная_система/apa/часть_apa_deformiruemaya_obolochka/_index.md`
- `часть_apa_piezostek_mla` — `реальные данные/изделия/приводная_система/apa/часть_apa_piezostek_mla/_index.md`
- `часть_apa_vyvody_krepezh` — `реальные данные/изделия/приводная_система/apa/часть_apa_vyvody_krepezh/_index.md`
- `часть_asrg_alternator` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_alternator/_index.md`
- `часть_asrg_heater_head` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_heater_head/_index.md`
- `часть_asrg_isotope` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_isotope/_index.md`
- `часть_asrg_piston` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_piston/_index.md`
- `часть_asrg_regenerator` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_regenerator/_index.md`
- `часть_asrg_uzly_upravleniya` — `реальные данные/изделия/энергетическая/asrg/часть_asrg_uzly_upravleniya/_index.md`
- `часть_betavoltaiki_encapsulant` — `реальные данные/изделия/энергетическая/betavoltaiki/часть_betavoltaiki_encapsulant/_index.md`
- `часть_betavoltaiki_isotope` — `реальные данные/изделия/энергетическая/betavoltaiki/часть_betavoltaiki_isotope/_index.md`
- `часть_betavoltaiki_semiconductor` — `реальные данные/изделия/энергетическая/betavoltaiki/часть_betavoltaiki_semiconductor/_index.md`
- `часть_betavoltaiki_terminal` — `реальные данные/изделия/энергетическая/betavoltaiki/часть_betavoltaiki_terminal/_index.md`
- `часть_bldc_datchiki_holla` — `реальные данные/изделия/приводная_система/bldc/часть_bldc_datchiki_holla/_index.md`
- `часть_bldc_enkoder_multipolyusnoe_koltso` — `реальные данные/изделия/приводная_система/bldc_enkoder/часть_bldc_enkoder_multipolyusnoe_koltso/_index.md`
- `часть_bldc_enkoder_plata_s_chteniem` — `реальные данные/изделия/приводная_система/bldc_enkoder/часть_bldc_enkoder_plata_s_chteniem/_index.md`
- `часть_bldc_enkoder_sensornyi_chip` — `реальные данные/изделия/приводная_система/bldc_enkoder/часть_bldc_enkoder_sensornyi_chip/_index.md`
- `часть_bldc_rotor_s_magnitami` — `реальные данные/изделия/приводная_система/bldc/часть_bldc_rotor_s_magnitami/_index.md`
- `часть_bldc_stator_s_obmotkami` — `реальные данные/изделия/приводная_система/bldc/часть_bldc_stator_s_obmotkami/_index.md`
- `часть_brainchip_akida_2_capacitors` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_capacitors/_index.md`
- `часть_brainchip_akida_2_die` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_die/_index.md`
- `часть_brainchip_akida_2_encapsulant` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_encapsulant/_index.md`
- `часть_brainchip_akida_2_pcb` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_pcb/_index.md`
- `часть_brainchip_akida_2_pins_balls` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_pins_balls/_index.md`
- `часть_brainchip_akida_2_substrate` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_substrate/_index.md`
- `часть_brainchip_akida_2_thermal_spreader` — `реальные данные/изделия/вычислительная/brainchip_akida_2/часть_brainchip_akida_2_thermal_spreader/_index.md`
- `часть_coilgun_barrel` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_barrel/_index.md`
- `часть_coilgun_capacitor_bank` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_capacitor_bank/_index.md`
- `часть_coilgun_coil` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_coil/_index.md`
- `часть_coilgun_projectile` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_projectile/_index.md`
- `часть_coilgun_silovaya_konstruktsiya` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_silovaya_konstruktsiya/_index.md`
- `часть_coilgun_switch` — `реальные данные/изделия/встроенное_оружие/coilgun/часть_coilgun_switch/_index.md`
- `часть_copv_gorlovina_shutcer` — `реальные данные/изделия/система_питания/copv/часть_copv_gorlovina_shutcer/_index.md`
- `часть_copv_lainer_6061` — `реальные данные/изделия/система_питания/copv/часть_copv_lainer_6061/_index.md`
- `часть_copv_uglevolokonnaya_namotka` — `реальные данные/изделия/система_питания/copv/часть_copv_uglevolokonnaya_namotka/_index.md`
- `часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp/_index.md`
- `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm/_index.md`
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_plata_upravleniya/_index.md`
- `часть_cw-lazer_cw_lazer_rezonatornaya_optika` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_rezonatornaya_optika/_index.md`
- `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` — `реальные данные/изделия/сенсоры/cw-lazer/часть_cw-lazer_cw_lazer_termoelektricheskiy_modul/_index.md`
- `часть_dea_elastomernaya_membrana` — `реальные данные/изделия/приводная_система/dea/часть_dea_elastomernaya_membrana/_index.md`
- `часть_dea_podatlivye_elektrody` — `реальные данные/изделия/приводная_система/dea/часть_dea_podatlivye_elektrody/_index.md`
- `часть_dea_vysokovoltnye_vyvody` — `реальные данные/изделия/приводная_система/dea/часть_dea_vysokovoltnye_vyvody/_index.md`
- `часть_dea_zhestkaya_rama` — `реальные данные/изделия/приводная_система/dea/часть_dea_zhestkaya_rama/_index.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana` — `реальные данные/изделия/сенсоры/dielektricheskie_elastomernye_datchiki/часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana/_index.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody` — `реальные данные/изделия/сенсоры/dielektricheskie_elastomernye_datchiki/часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody/_index.md`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami` — `реальные данные/изделия/сенсоры/dielektricheskie_elastomernye_datchiki/часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami/_index.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` — `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil/_index.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets` — `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets/_index.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka` — `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka/_index.md`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring` — `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring/_index.md`
- `часть_dvs_dvs240_opticheskii_uzel_cs` — `реальные данные/изделия/сенсоры/dvs/часть_dvs_dvs240_opticheskii_uzel_cs/_index.md`
- `часть_dvs_dvs240_plata_elektroniki_imu` — `реальные данные/изделия/сенсоры/dvs/часть_dvs_dvs240_plata_elektroniki_imu/_index.md`
- `часть_dvs_dvs240_razemnyi_uzel_usb` — `реальные данные/изделия/сенсоры/dvs/часть_dvs_dvs240_razemnyi_uzel_usb/_index.md`
- `часть_dvs_dvs240_sensornyi_chip_dvs` — `реальные данные/изделия/сенсоры/dvs/часть_dvs_dvs240_sensornyi_chip_dvs/_index.md`
- `часть_elastomernyh_dempferah_elastomernyi_massiv` — `реальные данные/изделия/каркас/elastomernyh_dempferah/часть_elastomernyh_dempferah_elastomernyi_massiv/_index.md`
- `часть_elastomernyh_dempferah_krepiozh_i_regulirovki` — `реальные данные/изделия/каркас/elastomernyh_dempferah/часть_elastomernyh_dempferah_krepiozh_i_regulirovki/_index.md`
- `часть_elastomernyh_dempferah_metallicheskie_armatury` — `реальные данные/изделия/каркас/elastomernyh_dempferah/часть_elastomernyh_dempferah_metallicheskie_armatury/_index.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` — `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya/_index.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka` — `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka/_index.md`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zhidkostnyi_kontur` — `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zhidkostnyi_kontur/_index.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil/_index.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor/_index.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor/_index.md`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator/_index.md`
- `часть_emi-generator_antenna` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_antenna/_index.md`
- `часть_emi-generator_capacitor_bank` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_capacitor_bank/_index.md`
- `часть_emi-generator_source` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_source/_index.md`
- `часть_emi-generator_switch` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_switch/_index.md`
- `часть_emi-generator_waveguide` — `реальные данные/изделия/встроенное_оружие/emi-generator/часть_emi-generator_waveguide/_index.md`
- `часть_eo_ir_kamera_eo_kanal_4k` — `реальные данные/изделия/сенсоры/eo_ir_kamera/часть_eo_ir_kamera_eo_kanal_4k/_index.md`
- `часть_eo_ir_kamera_modul_datchikov` — `реальные данные/изделия/сенсоры/eo_ir_kamera/часть_eo_ir_kamera_modul_datchikov/_index.md`
- `часть_eo_ir_kamera_processornyi_blok` — `реальные данные/изделия/сенсоры/eo_ir_kamera/часть_eo_ir_kamera_processornyi_blok/_index.md`
- `часть_eo_ir_kamera_teplvizionnyi_kanal` — `реальные данные/изделия/сенсоры/eo_ir_kamera/часть_eo_ir_kamera_teplvizionnyi_kanal/_index.md`
- `часть_event_cameras_evk4_plata_interfeisa_usb` — `реальные данные/изделия/сенсоры/event_cameras/часть_event_cameras_evk4_plata_interfeisa_usb/_index.md`
- `часть_event_cameras_evk4_sensornyi_modul_imx636` — `реальные данные/изделия/сенсоры/event_cameras/часть_event_cameras_evk4_sensornyi_modul_imx636/_index.md`
- `часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta` — `реальные данные/изделия/сенсоры/event_cameras/часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta/_index.md`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso` — `реальные данные/изделия/сенсоры/ferritovye_klinya_na_kabelyah_sensorov/часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso/_index.md`
- `часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki` — `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki/_index.md`
- `часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa` — `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa/_index.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh` — `реальные данные/изделия/приводная_система/fleksury_8_diskov_po_0_15_mm/часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh/_index.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov` — `реальные данные/изделия/приводная_система/fleksury_8_diskov_po_0_15_mm/часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov/_index.md`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy` — `реальные данные/изделия/приводная_система/fleksury_8_diskov_po_0_15_mm/часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy/_index.md`
- `часть_flir_boson_640_boson_640_fpa` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_fpa/_index.md`
- `часть_flir_boson_640_boson_640_obektiv` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_obektiv/_index.md`
- `часть_flir_boson_640_boson_640_plata_obrabotki` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_plata_obrabotki/_index.md`
- `часть_flir_boson_640_boson_640_razemy` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_razemy/_index.md`
- `часть_flir_boson_640_boson_640_zatvor_ffc` — `реальные данные/изделия/сенсоры/flir_boson_640/часть_flir_boson_640_boson_640_zatvor_ffc/_index.md`
- `часть_flir_lwir_2_vue_tz20_kreplenie` — `реальные данные/изделия/сенсоры/flir_lwir_2/часть_flir_lwir_2_vue_tz20_kreplenie/_index.md`
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — `реальные данные/изделия/сенсоры/flir_lwir_2/часть_flir_lwir_2_vue_tz20_plata_upravleniya/_index.md`
- `часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal` — `реальные данные/изделия/сенсоры/flir_lwir_2/часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal/_index.md`
- `часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal` — `реальные данные/изделия/сенсоры/flir_lwir_2/часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal/_index.md`
- `часть_flir_tau2_fpu` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_fpu/_index.md`
- `часть_flir_tau2_montazhnyi_flanec` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_montazhnyi_flanec/_index.md`
- `часть_flir_tau2_obektiv` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_obektiv/_index.md`
- `часть_flir_tau2_plata_elektroniki` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_plata_elektroniki/_index.md`
- `часть_flir_tau2_razemy` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_razemy/_index.md`
- `часть_flir_tau2_zatvor_ffc` — `реальные данные/изделия/сенсоры/flir/часть_flir_tau2_zatvor_ffc/_index.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr` — `реальные данные/изделия/приводная_система/gidravlicheskie_iskusstvennye_myshtsy_makkibbena/часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr/_index.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi` — `реальные данные/изделия/приводная_система/gidravlicheskie_iskusstvennye_myshtsy_makkibbena/часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi/_index.md`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka` — `реальные данные/изделия/приводная_система/gidravlicheskie_iskusstvennye_myshtsy_makkibbena/часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka/_index.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi` — `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi/_index.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val` — `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val/_index.md`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami` — `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami/_index.md`
- `часть_gr801_noel-v_risc-v_capacitors` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_capacitors/_index.md`
- `часть_gr801_noel-v_risc-v_crystal_osc` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_crystal_osc/_index.md`
- `часть_gr801_noel-v_risc-v_die` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_die/_index.md`
- `часть_gr801_noel-v_risc-v_flash` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_flash/_index.md`
- `часть_gr801_noel-v_risc-v_pcb` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_pcb/_index.md`
- `часть_gr801_noel-v_risc-v_pins` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_pins/_index.md`
- `часть_gr801_noel-v_risc-v_sram` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_sram/_index.md`
- `часть_gr801_noel-v_risc-v_substrate` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_substrate/_index.md`
- `часть_gr801_noel-v_risc-v_thermal_pad` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/часть_gr801_noel-v_risc-v_thermal_pad/_index.md`
- `часть_granatomet_m320_kronshtein_picatinny` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_kronshtein_picatinny/_index.md`
- `часть_granatomet_m320_mehanicheskiy_pritsel` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_mehanicheskiy_pritsel/_index.md`
- `часть_granatomet_m320_perednyaya_rukoyatka` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_perednyaya_rukoyatka/_index.md`
- `часть_granatomet_m320_stvolnaya_gruppa` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_stvolnaya_gruppa/_index.md`
- `часть_granatomet_m320_usm` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/часть_granatomet_m320_usm/_index.md`
- `часть_halve_capacitors` — `реальные данные/изделия/вычислительная/halve/часть_halve_capacitors/_index.md`
- `часть_halve_die` — `реальные данные/изделия/вычислительная/halve/часть_halve_die/_index.md`
- `часть_halve_encapsulant` — `реальные данные/изделия/вычислительная/halve/часть_halve_encapsulant/_index.md`
- `часть_halve_pcb` — `реальные данные/изделия/вычислительная/halve/часть_halve_pcb/_index.md`
- `часть_halve_pins_balls` — `реальные данные/изделия/вычислительная/halve/часть_halve_pins_balls/_index.md`
- `часть_halve_substrate` — `реальные данные/изделия/вычислительная/halve/часть_halve_substrate/_index.md`
- `часть_halve_thermal_spreader` — `реальные данные/изделия/вычислительная/halve/часть_halve_thermal_spreader/_index.md`
- `часть_hasel_elektrody` — `реальные данные/изделия/приводная_система/hasel/часть_hasel_elektrody/_index.md`
- `часть_hasel_paket_meshochkov` — `реальные данные/изделия/приводная_система/hasel/часть_hasel_paket_meshochkov/_index.md`
- `часть_hasel_vysokovoltnyi_istochnik_vyvody` — `реальные данные/изделия/приводная_система/hasel/часть_hasel_vysokovoltnyi_istochnik_vyvody/_index.md`
- `часть_hasel_zhidkii_dielektrik` — `реальные данные/изделия/приводная_система/hasel/часть_hasel_zhidkii_dielektrik/_index.md`
- `часть_ibm_northpole_capacitors` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_capacitors/_index.md`
- `часть_ibm_northpole_die` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_die/_index.md`
- `часть_ibm_northpole_hbm` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_hbm/_index.md`
- `часть_ibm_northpole_substrate` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_substrate/_index.md`
- `часть_ibm_northpole_thermal_spreader` — `реальные данные/изделия/вычислительная/ibm_northpole/часть_ibm_northpole_thermal_spreader/_index.md`
- `часть_induktivnyi_nakopitel_coil` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/часть_induktivnyi_nakopitel_coil/_index.md`
- `часть_induktivnyi_nakopitel_cooling` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/часть_induktivnyi_nakopitel_cooling/_index.md`
- `часть_induktivnyi_nakopitel_kriostat` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/часть_induktivnyi_nakopitel_kriostat/_index.md`
- `часть_induktivnyi_nakopitel_switch` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/часть_induktivnyi_nakopitel_switch/_index.md`
- `часть_induktivnyi_nakopitel_tokovvody` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/часть_induktivnyi_nakopitel_tokovvody/_index.md`
- `часть_intel_loihi_2_capacitors` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_capacitors/_index.md`
- `часть_intel_loihi_2_die` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_die/_index.md`
- `часть_intel_loihi_2_encapsulant` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_encapsulant/_index.md`
- `часть_intel_loihi_2_pcb` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_pcb/_index.md`
- `часть_intel_loihi_2_pins_balls` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_pins_balls/_index.md`
- `часть_intel_loihi_2_substrate` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_substrate/_index.md`
- `часть_intel_loihi_2_thermal_spreader` — `реальные данные/изделия/вычислительная/intel_loihi_2/часть_intel_loihi_2_thermal_spreader/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_shkaf` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_shkaf/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya/_index.md`
- `часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator` — `реальные данные/изделия/сенсоры/ipg_yls-eco/часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator/_index.md`
- `часть_ipmc_elektrody_pt` — `реальные данные/изделия/приводная_система/ipmc/часть_ipmc_elektrody_pt/_index.md`
- `часть_ipmc_kontakty_kreplenie` — `реальные данные/изделия/приводная_система/ipmc/часть_ipmc_kontakty_kreplenie/_index.md`
- `часть_ipmc_membrana_nafion` — `реальные данные/изделия/приводная_система/ipmc/часть_ipmc_membrana_nafion/_index.md`
- `часть_iridium_sbd_bazovyi_processor` — `реальные данные/изделия/система_связи/iridium_sbd/часть_iridium_sbd_bazovyi_processor/_index.md`
- `часть_iridium_sbd_transformer_l_diapazona` — `реальные данные/изделия/система_связи/iridium_sbd/часть_iridium_sbd_transformer_l_diapazona/_index.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` — `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka/_index.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` — `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem/_index.md`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo` — `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo/_index.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator` — `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator/_index.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` — `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor/_index.md`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya` — `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya/_index.md`
- `часть_kompensatory_koncevye_fittingi` — `реальные данные/изделия/каркас/kompensatory/часть_kompensatory_koncevye_fittingi/_index.md`
- `часть_kompensatory_silfonnyi_paket` — `реальные данные/изделия/каркас/kompensatory/часть_kompensatory_silfonnyi_paket/_index.md`
- `часть_kompensatory_zashchitnyi_kozhuh` — `реальные данные/изделия/каркас/kompensatory/часть_kompensatory_zashchitnyi_kozhuh/_index.md`
- `часть_kondensatory_keramicheskie_ceramic_layers` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_ceramic_layers/_index.md`
- `часть_kondensatory_keramicheskie_inner_electrodes` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_inner_electrodes/_index.md`
- `часть_kondensatory_keramicheskie_outer_electrodes` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_outer_electrodes/_index.md`
- `часть_kondensatory_keramicheskie_plating` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_plating/_index.md`
- `часть_kondensatory_keramicheskie_termination` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_termination/_index.md`
- `часть_lidar_os1_lazernyi_peredatchik` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_lazernyi_peredatchik/_index.md`
- `часть_lidar_os1_montazhnaya_kryshka` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_montazhnaya_kryshka/_index.md`
- `часть_lidar_os1_plata_upravleniya` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_plata_upravleniya/_index.md`
- `часть_lidar_os1_priemnik_spad` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_priemnik_spad/_index.md`
- `часть_lidar_os1_razemy` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_razemy/_index.md`
- `часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel` — `реальные данные/изделия/сенсоры/lidar/часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel/_index.md`
- `часть_lidar_robosense_ac1_imu` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_imu/_index.md`
- `часть_lidar_robosense_ac1_kreplenie` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_kreplenie/_index.md`
- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_lazernaya_podsvetka/_index.md`
- `часть_lidar_robosense_ac1_plata_fuzii` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_plata_fuzii/_index.md`
- `часть_lidar_robosense_ac1_priemnik_glubiny` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_priemnik_glubiny/_index.md`
- `часть_lidar_robosense_ac1_rgb_kamera` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/часть_lidar_robosense_ac1_rgb_kamera/_index.md`
- `часть_litii-tionilhloridnye_batarei_anode` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_anode/_index.md`
- `часть_litii-tionilhloridnye_batarei_cathode` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_cathode/_index.md`
- `часть_litii-tionilhloridnye_batarei_electrolyte` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_electrolyte/_index.md`
- `часть_litii-tionilhloridnye_batarei_separator` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_separator/_index.md`
- `часть_litii-tionilhloridnye_batarei_terminal` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/часть_litii-tionilhloridnye_batarei_terminal/_index.md`
- `часть_loop_heat_pipe_lhp_isparitel_s_fitlem` — `реальные данные/изделия/система_охлаждения/loop_heat_pipe/часть_loop_heat_pipe_lhp_isparitel_s_fitlem/_index.md`
- `часть_loop_heat_pipe_lhp_kondensator` — `реальные данные/изделия/система_охлаждения/loop_heat_pipe/часть_loop_heat_pipe_lhp_kondensator/_index.md`
- `часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii` — `реальные данные/изделия/система_охлаждения/loop_heat_pipe/часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii/_index.md`
- `часть_lt-sofc_anode` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_anode/_index.md`
- `часть_lt-sofc_cathode` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_cathode/_index.md`
- `часть_lt-sofc_electrolyte` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_electrolyte/_index.md`
- `часть_lt-sofc_interconnect` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_interconnect/_index.md`
- `часть_lt-sofc_manifold` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_manifold/_index.md`
- `часть_lt-sofc_seal` — `реальные данные/изделия/энергетическая/lt-sofc/часть_lt-sofc_seal/_index.md`
- `часть_lwir_boson_1024_boson_sx8_fpa` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_fpa/_index.md`
- `часть_lwir_boson_1024_boson_sx8_obektiv` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_obektiv/_index.md`
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_plata_obrabotki/_index.md`
- `часть_lwir_boson_1024_boson_sx8_razemy` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_razemy/_index.md`
- `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` — `реальные данные/изделия/сенсоры/lwir_boson_1024/часть_lwir_boson_1024_boson_sx8_zatvor_ffc/_index.md`
- `часть_marx_generator_bak_sf6` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_bak_sf6/_index.md`
- `часть_marx_generator_capacitors` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_capacitors/_index.md`
- `часть_marx_generator_insulator` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_insulator/_index.md`
- `часть_marx_generator_output_terminal` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_output_terminal/_index.md`
- `часть_marx_generator_resistors` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_resistors/_index.md`
- `часть_marx_generator_spark_gaps` — `реальные данные/изделия/энергетическая/marx_generator/часть_marx_generator_spark_gaps/_index.md`
- `часть_mednyi_provod_izolyatsiya` — `реальные данные/изделия/система_питания/mednyi_provod/часть_mednyi_provod_izolyatsiya/_index.md`
- `часть_mednyi_provod_zhila` — `реальные данные/изделия/система_питания/mednyi_provod/часть_mednyi_provod_zhila/_index.md`
- `часть_memristornye_matritsy_adc` — `реальные данные/изделия/вычислительная/memristornye_matritsy/часть_memristornye_matritsy_adc/_index.md`
- `часть_memristornye_matritsy_bit_sense` — `реальные данные/изделия/вычислительная/memristornye_matritsy/часть_memristornye_matritsy_bit_sense/_index.md`
- `часть_memristornye_matritsy_controller` — `реальные данные/изделия/вычислительная/memristornye_matritsy/часть_memristornye_matritsy_controller/_index.md`
- `часть_memristornye_matritsy_crossbar` — `реальные данные/изделия/вычислительная/memristornye_matritsy/часть_memristornye_matritsy_crossbar/_index.md`
- `часть_memristornye_matritsy_word_drivers` — `реальные данные/изделия/вычислительная/memristornye_matritsy/часть_memristornye_matritsy_word_drivers/_index.md`
- `часть_mems-imu_mems_imu_akselerometr_kristall` — `реальные данные/изделия/сенсоры/mems-imu/часть_mems-imu_mems_imu_akselerometr_kristall/_index.md`
- `часть_mems-imu_mems_imu_asic` — `реальные данные/изделия/сенсоры/mems-imu/часть_mems-imu_mems_imu_asic/_index.md`
- `часть_mems-imu_mems_imu_giroskop_kristall` — `реальные данные/изделия/сенсоры/mems-imu/часть_mems-imu_mems_imu_giroskop_kristall/_index.md`
- `часть_mems-imu_mems_imu_podlozhka_lga` — `реальные данные/изделия/сенсоры/mems-imu/часть_mems-imu_mems_imu_podlozhka_lga/_index.md`
- `часть_mems-mikrofonov_mems_mikrofon_asic` — `реальные данные/изделия/сенсоры/mems-mikrofonov/часть_mems-mikrofonov_mems_mikrofon_asic/_index.md`
- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — `реальные данные/изделия/сенсоры/mems-mikrofonov/часть_mems-mikrofonov_mems_mikrofon_mems_chip/_index.md`
- `часть_metalinza_metapoverhnostnyi_sloy` — `реальные данные/изделия/сенсоры/metalinza/часть_metalinza_metapoverhnostnyi_sloy/_index.md`
- `часть_metalinza_prosvetlyayushchee_pokrytie` — `реальные данные/изделия/сенсоры/metalinza/часть_metalinza_prosvetlyayushchee_pokrytie/_index.md`
- `часть_metalinza_steklyannaya_podlozhka` — `реальные данные/изделия/сенсоры/metalinza/часть_metalinza_steklyannaya_podlozhka/_index.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` — `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory/_index.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` — `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami/_index.md`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery` — `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery/_index.md`
- `часть_mikroreaktor_deleniya_control_rods` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_control_rods/_index.md`
- `часть_mikroreaktor_deleniya_coolant` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_coolant/_index.md`
- `часть_mikroreaktor_deleniya_fuel` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_fuel/_index.md`
- `часть_mikroreaktor_deleniya_heat_exchanger` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_heat_exchanger/_index.md`
- `часть_mikroreaktor_deleniya_moderator` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_moderator/_index.md`
- `часть_mikroreaktor_deleniya_shielding` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_shielding/_index.md`
- `часть_mikroreaktor_deleniya_vessel` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/часть_mikroreaktor_deleniya_vessel/_index.md`
- `часть_minigun_m134_delinker_mau201` — `реальные данные/изделия/встроенное_оружие/minigun_m134/часть_minigun_m134_delinker_mau201/_index.md`
- `часть_minigun_m134_elektroprivod` — `реальные данные/изделия/встроенное_оружие/minigun_m134/часть_minigun_m134_elektroprivod/_index.md`
- `часть_minigun_m134_rotor_s_zatvorami` — `реальные данные/изделия/встроенное_оружие/minigun_m134/часть_minigun_m134_rotor_s_zatvorami/_index.md`
- `часть_minigun_m134_stvolnyy_blok` — `реальные данные/изделия/встроенное_оружие/minigun_m134/часть_minigun_m134_stvolnyy_blok/_index.md`
- `часть_mmrtg_cold_side` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_cold_side/_index.md`
- `часть_mmrtg_hot_side` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_hot_side/_index.md`
- `часть_mmrtg_isotope` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_isotope/_index.md`
- `часть_mmrtg_teploizolyaciya_i_upravlenie` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_teploizolyaciya_i_upravlenie/_index.md`
- `часть_mmrtg_thermal_insulation` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_thermal_insulation/_index.md`
- `часть_mmrtg_thermocouples` — `реальные данные/изделия/энергетическая/mmrtg/часть_mmrtg_thermocouples/_index.md`
- `часть_mptm_engine` — `реальные данные/изделия/энергетическая/mptm/часть_mptm_engine/_index.md`
- `часть_mptm_generator` — `реальные данные/изделия/энергетическая/mptm/часть_mptm_generator/_index.md`
- `часть_mptm_heat_exchanger` — `реальные данные/изделия/энергетическая/mptm/часть_mptm_heat_exchanger/_index.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas` — `реальные данные/изделия/сенсоры/multispektralnye_cmos-matritsy_s_ik-diapazonom/часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas/_index.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz` — `реальные данные/изделия/сенсоры/multispektralnye_cmos-matritsy_s_ik-diapazonom/часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz/_index.md`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — `реальные данные/изделия/сенсоры/multispektralnye_cmos-matritsy_s_ik-diapazonom/часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi/_index.md`
- `часть_mwir_2_fpu_insb_krt` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_fpu_insb_krt/_index.md`
- `часть_mwir_2_germanievyi_obyektiv` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_germanievyi_obyektiv/_index.md`
- `часть_mwir_2_kriokuler_stirlinga` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_kriokuler_stirlinga/_index.md`
- `часть_mwir_2_kriostat_dewar` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_kriostat_dewar/_index.md`
- `часть_mwir_2_plata_obrabotki` — `реальные данные/изделия/сенсоры/mwir_2/часть_mwir_2_plata_obrabotki/_index.md`
- `часть_mwir_nbn_640_fpu_nbn` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_fpu_nbn/_index.md`
- `часть_mwir_nbn_640_germanievyi_obyektiv` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_germanievyi_obyektiv/_index.md`
- `часть_mwir_nbn_640_kriostat` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_kriostat/_index.md`
- `часть_mwir_nbn_640_mikrokriokuler` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_mikrokriokuler/_index.md`
- `часть_mwir_nbn_640_plata_elektroniki` — `реальные данные/изделия/сенсоры/mwir_nbn_640/часть_mwir_nbn_640_plata_elektroniki/_index.md`
- `часть_nasa_asc-e_srsc_alternator` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_alternator/_index.md`
- `часть_nasa_asc-e_srsc_cooler` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_cooler/_index.md`
- `часть_nasa_asc-e_srsc_displacer_piston` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_displacer_piston/_index.md`
- `часть_nasa_asc-e_srsc_heater_head` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_heater_head/_index.md`
- `часть_nasa_asc-e_srsc_power_piston` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_power_piston/_index.md`
- `часть_nasa_asc-e_srsc_regenerator` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/часть_nasa_asc-e_srsc_regenerator/_index.md`
- `часть_ni-63_betavoltaik_4h-sic_encapsulant` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_encapsulant/_index.md`
- `часть_ni-63_betavoltaik_4h-sic_isotope` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_isotope/_index.md`
- `часть_ni-63_betavoltaik_4h-sic_sic_diode` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_sic_diode/_index.md`
- `часть_ni-63_betavoltaik_4h-sic_substrate` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/часть_ni-63_betavoltaik_4h-sic_substrate/_index.md`
- `часть_nvidia_jetson_orin_nano_heat_sink` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_heat_sink/_index.md`
- `часть_nvidia_jetson_orin_nano_memory` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_memory/_index.md`
- `часть_nvidia_jetson_orin_nano_pcb` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_pcb/_index.md`
- `часть_nvidia_jetson_orin_nano_pmic` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_pmic/_index.md`
- `часть_nvidia_jetson_orin_nano_storage` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_storage/_index.md`
- `часть_nvidia_jetson_orin_nano_wifi_bt` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/часть_nvidia_jetson_orin_nano_wifi_bt/_index.md`
- `часть_obd-ii_obd_ii_gnezdo_j1962` — `реальные данные/изделия/система_связи/obd-ii/часть_obd-ii_obd_ii_gnezdo_j1962/_index.md`
- `часть_obd-ii_obd_ii_plata_s_transformerom_can` — `реальные данные/изделия/система_связи/obd-ii/часть_obd-ii_obd_ii_plata_s_transformerom_can/_index.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` — `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov/_index.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` — `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka/_index.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki` — `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki/_index.md`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka` — `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka/_index.md`
- `часть_optovolokonnaya_shina_ekranirovannye_moduli` — `реальные данные/изделия/система_связи/optovolokonnaya_shina/часть_optovolokonnaya_shina_ekranirovannye_moduli/_index.md`
- `часть_optovolokonnaya_shina_fotopriemniki` — `реальные данные/изделия/система_связи/optovolokonnaya_shina/часть_optovolokonnaya_shina_fotopriemniki/_index.md`
- `часть_optovolokonnaya_shina_opticheskie_izluchateli` — `реальные данные/изделия/система_связи/optovolokonnaya_shina/часть_optovolokonnaya_shina_opticheskie_izluchateli/_index.md`
- `часть_optovolokonnaya_shina_volokonnyi_trakt` — `реальные данные/изделия/система_связи/optovolokonnaya_shina/часть_optovolokonnaya_shina_volokonnyi_trakt/_index.md`
- `часть_pcm_cell_array` — `реальные данные/изделия/вычислительная/pcm/часть_pcm_cell_array/_index.md`
- `часть_pcm_controller` — `реальные данные/изделия/вычислительная/pcm/часть_pcm_controller/_index.md`
- `часть_pcm_io_interface` — `реальные данные/изделия/вычислительная/pcm/часть_pcm_io_interface/_index.md`
- `часть_pcm_periphery` — `реальные данные/изделия/вычислительная/pcm/часть_pcm_periphery/_index.md`
- `часть_pcm_selector` — `реальные данные/изделия/вычислительная/pcm/часть_pcm_selector/_index.md`
- `часть_perovskite_tandem_backsheet` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_backsheet/_index.md`
- `часть_perovskite_tandem_cells` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_cells/_index.md`
- `часть_perovskite_tandem_encapsulant` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_encapsulant/_index.md`
- `часть_perovskite_tandem_frame` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_frame/_index.md`
- `часть_perovskite_tandem_front_glass` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_front_glass/_index.md`
- `часть_perovskite_tandem_junction_box` — `реальные данные/изделия/энергетическая/perovskite_tandem/часть_perovskite_tandem_junction_box/_index.md`
- `часть_pezo-mems_pezo_mems_elektrody` — `реальные данные/изделия/сенсоры/pezo-mems/часть_pezo-mems_pezo_mems_elektrody/_index.md`
- `часть_pezo-mems_pezo_mems_piezostruktura_aln` — `реальные данные/изделия/сенсоры/pezo-mems/часть_pezo-mems_pezo_mems_piezostruktura_aln/_index.md`
- `часть_pezo-mems_pezo_mems_podlozhka_si` — `реальные данные/изделия/сенсоры/pezo-mems/часть_pezo-mems_pezo_mems_podlozhka_si/_index.md`
- `часть_pezo-sensor_pezo_sensor_icp_predusilitel` — `реальные данные/изделия/сенсоры/pezo-sensor/часть_pezo-sensor_pezo_sensor_icp_predusilitel/_index.md`
- `часть_pezo-sensor_pezo_sensor_kvarcevyi_element` — `реальные данные/изделия/сенсоры/pezo-sensor/часть_pezo-sensor_pezo_sensor_kvarcevyi_element/_index.md`
- `часть_pezo-sensor_pezo_sensor_razem` — `реальные данные/изделия/сенсоры/pezo-sensor/часть_pezo-sensor_pezo_sensor_razem/_index.md`
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — `реальные данные/изделия/сенсоры/pezoelektricheskie_mems/часть_pezoelektricheskie_mems_kremnievye_membrany/_index.md`
- `часть_pezoelektricheskie_mems_piezoplanka_pzt` — `реальные данные/изделия/сенсоры/pezoelektricheskie_mems/часть_pezoelektricheskie_mems_piezoplanka_pzt/_index.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana` — `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana/_index.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk` — `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk/_index.md`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` — `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator/_index.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut` — `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut/_index.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` — `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb/_index.md`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw` — `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw/_index.md`
- `часть_pmut_massiv_membran` — `реальные данные/изделия/сенсоры/pmut/часть_pmut_massiv_membran/_index.md`
- `часть_pmut_podlozhka_si` — `реальные данные/изделия/сенсоры/pmut/часть_pmut_podlozhka_si/_index.md`
- `часть_polyimide_fpc_base_filmy` — `реальные данные/изделия/вычислительная/polyimide_fpc/часть_polyimide_fpc_base_filmy/_index.md`
- `часть_polyimide_fpc_coverlay` — `реальные данные/изделия/вычислительная/polyimide_fpc/часть_polyimide_fpc_coverlay/_index.md`
- `часть_polyimide_fpc_kontakty_usiliteli` — `реальные данные/изделия/вычислительная/polyimide_fpc/часть_polyimide_fpc_kontakty_usiliteli/_index.md`
- `часть_polyimide_fpc_mednye_sloi` — `реальные данные/изделия/вычислительная/polyimide_fpc/часть_polyimide_fpc_mednye_sloi/_index.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka` — `реальные данные/изделия/сенсоры/poristyi_gazovyi_podshipnik_iz_sic/часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka/_index.md`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic` — `реальные данные/изделия/сенсоры/poristyi_gazovyi_podshipnik_iz_sic/часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic/_index.md`
- `часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya` — `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya/_index.md`
- `часть_povorotnoe_uplotnenie_podshipniki` — `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/часть_povorotnoe_uplotnenie_podshipniki/_index.md`
- `часть_povorotnoe_uplotnenie_val` — `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/часть_povorotnoe_uplotnenie_val/_index.md`
- `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_kollimacionnaya_optika/_index.md`
- `часть_quantum_cascade_laser_qcl_lazernyy_chip` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_lazernyy_chip/_index.md`
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_plata_drayvera/_index.md`
- `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul/_index.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — `реальные данные/изделия/система_связи/radiatsionno-stoikii_neiromorfnyi_tmr/часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina/_index.md`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek` — `реальные данные/изделия/система_связи/radiatsionno-stoikii_neiromorfnyi_tmr/часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek/_index.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel` — `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel/_index.md`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata` — `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata/_index.md`
- `часть_reshetchatyi_karkas_obshivka` — `реальные данные/изделия/каркас/reshetchatyi_karkas/часть_reshetchatyi_karkas_obshivka/_index.md`
- `часть_reshetchatyi_karkas_reshetka_reber` — `реальные данные/изделия/каркас/reshetchatyi_karkas/часть_reshetchatyi_karkas_reshetka_reber/_index.md`
- `часть_reshetchatyi_karkas_uzly_soedineniya` — `реальные данные/изделия/каркас/reshetchatyi_karkas/часть_reshetchatyi_karkas_uzly_soedineniya/_index.md`
- `часть_reversivnye_pelte_ceramic_top` — `реальные данные/изделия/система_охлаждения/reversivnye_pelte/часть_reversivnye_pelte_ceramic_top/_index.md`
- `часть_reversivnye_pelte_electrodes` — `реальные данные/изделия/система_охлаждения/reversivnye_pelte/часть_reversivnye_pelte_electrodes/_index.md`
- `часть_reversivnye_pelte_peltier_couples` — `реальные данные/изделия/система_охлаждения/reversivnye_pelte/часть_reversivnye_pelte_peltier_couples/_index.md`
- `часть_reversivnye_pelte_solder` — `реальные данные/изделия/система_охлаждения/reversivnye_pelte/часть_reversivnye_pelte_solder/_index.md`
- `часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount/_index.md`
- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/часть_sensora_volnovogo_fronta_wfs40_matrica_cmos/_index.md`
- `часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka/_index.md`
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb/_index.md`
- `часть_sic_mosfet_die` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_die/_index.md`
- `часть_sic_mosfet_encapsulant` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_encapsulant/_index.md`
- `часть_sic_mosfet_gate_terminal` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_gate_terminal/_index.md`
- `часть_sic_mosfet_lead_frame` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_lead_frame/_index.md`
- `часть_sic_mosfet_solder` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_solder/_index.md`
- `часть_sic_mosfet_wire_bonds` — `реальные данные/изделия/вычислительная/sic_mosfet/часть_sic_mosfet_wire_bonds/_index.md`
- `часть_sot-mram_cell_array` — `реальные данные/изделия/вычислительная/sot-mram/часть_sot-mram_cell_array/_index.md`
- `часть_sot-mram_io_interface` — `реальные данные/изделия/вычислительная/sot-mram/часть_sot-mram_io_interface/_index.md`
- `часть_sot-mram_periphery` — `реальные данные/изделия/вычислительная/sot-mram/часть_sot-mram_periphery/_index.md`
- `часть_sot-mram_row_decoders` — `реальные данные/изделия/вычислительная/sot-mram/часть_sot-mram_row_decoders/_index.md`
- `часть_sot-mram_sense_amplifiers` — `реальные данные/изделия/вычислительная/sot-mram/часть_sot-mram_sense_amplifiers/_index.md`
- `часть_starlink_mini_fazirovannaya_reshetka` — `реальные данные/изделия/система_связи/starlink_mini/часть_starlink_mini_fazirovannaya_reshetka/_index.md`
- `часть_starlink_mini_modul_wifi_i_bpp` — `реальные данные/изделия/система_связи/starlink_mini/часть_starlink_mini_modul_wifi_i_bpp/_index.md`
- `часть_starlink_mini_sbc_catapult` — `реальные данные/изделия/система_связи/starlink_mini/часть_starlink_mini_sbc_catapult/_index.md`
- `часть_stm32_bond_provoda` — `реальные данные/изделия/вычислительная/stm32/часть_stm32_bond_provoda/_index.md`
- `часть_stm32_epoksidnyi_kompauend` — `реальные данные/изделия/вычислительная/stm32/часть_stm32_epoksidnyi_kompauend/_index.md`
- `часть_stm32_kremnievyi_kristall` — `реальные данные/изделия/вычислительная/stm32/часть_stm32_kremnievyi_kristall/_index.md`
- `часть_stm32_ledfreim` — `реальные данные/изделия/вычислительная/stm32/часть_stm32_ledfreim/_index.md`
- `часть_stm32h743_bond_mezhsoedineniya` — `реальные данные/изделия/вычислительная/stm32h743/часть_stm32h743_bond_mezhsoedineniya/_index.md`
- `часть_stm32h743_kompauend_termo` — `реальные данные/изделия/вычислительная/stm32h743/часть_stm32h743_kompauend_termo/_index.md`
- `часть_stm32h743_kristall_h7` — `реальные данные/изделия/вычислительная/stm32h743/часть_stm32h743_kristall_h7/_index.md`
- `часть_stm32h743_nositel_ledfreim_podlozhka` — `реальные данные/изделия/вычислительная/stm32h743/часть_stm32h743_nositel_ledfreim_podlozhka/_index.md`
- `часть_superkondensatory_current_collector` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_current_collector/_index.md`
- `часть_superkondensatory_electrode_pos` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_electrode_pos/_index.md`
- `часть_superkondensatory_electrolyte` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_electrolyte/_index.md`
- `часть_superkondensatory_separator` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_separator/_index.md`
- `часть_superkondensatory_terminal` — `реальные данные/изделия/система_питания/superkondensatory/часть_superkondensatory_terminal/_index.md`
- `часть_svintsovo-kislotnye_akb_anode` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_anode/_index.md`
- `часть_svintsovo-kislotnye_akb_cathode` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_cathode/_index.md`
- `часть_svintsovo-kislotnye_akb_electrolyte` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_electrolyte/_index.md`
- `часть_svintsovo-kislotnye_akb_grid_pos` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_grid_pos/_index.md`
- `часть_svintsovo-kislotnye_akb_separator` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_separator/_index.md`
- `часть_svintsovo-kislotnye_akb_terminal` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/часть_svintsovo-kislotnye_akb_terminal/_index.md`
- `часть_svobodnoporshnevoi_stirling_alternator` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_alternator/_index.md`
- `часть_svobodnoporshnevoi_stirling_cooler` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_cooler/_index.md`
- `часть_svobodnoporshnevoi_stirling_gas_spring` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_gas_spring/_index.md`
- `часть_svobodnoporshnevoi_stirling_heater` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_heater/_index.md`
- `часть_svobodnoporshnevoi_stirling_piston` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_piston/_index.md`
- `часть_svobodnoporshnevoi_stirling_regenerator` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/часть_svobodnoporshnevoi_stirling_regenerator/_index.md`
- `часть_tcp_kontsevye_uzly` — `реальные данные/изделия/приводная_система/tcp/часть_tcp_kontsevye_uzly/_index.md`
- `часть_tcp_polimernaya_nit` — `реальные данные/изделия/приводная_система/tcp/часть_tcp_polimernaya_nit/_index.md`
- `часть_tcp_provodnik_podogreva` — `реальные данные/изделия/приводная_система/tcp/часть_tcp_provodnik_podogreva/_index.md`
- `часть_termoelektricheskii_postoyannyi_magnit_clamping` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/часть_termoelektricheskii_postoyannyi_magnit_clamping/_index.md`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold/_index.md`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot/_index.md`
- `часть_termoelektricheskii_postoyannyi_magnit_insulation` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/часть_termoelektricheskii_postoyannyi_magnit_insulation/_index.md`
- `часть_termoelektricheskii_postoyannyi_magnit_teg_modules` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/часть_termoelektricheskii_postoyannyi_magnit_teg_modules/_index.md`
- `часть_termomoduli_pelte_ceramic_top` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/часть_termomoduli_pelte_ceramic_top/_index.md`
- `часть_termomoduli_pelte_electrodes` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/часть_termomoduli_pelte_electrodes/_index.md`
- `часть_termomoduli_pelte_peltier_couples` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/часть_termomoduli_pelte_peltier_couples/_index.md`
- `часть_termomoduli_pelte_solder` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/часть_termomoduli_pelte_solder/_index.md`
- `часть_termomoduli_pelte_wires` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/часть_termomoduli_pelte_wires/_index.md`
- `часть_tpv-lenty_cooling` — `реальные данные/изделия/энергетическая/tpv-lenty/часть_tpv-lenty_cooling/_index.md`
- `часть_tpv-lenty_emitter_ribbon` — `реальные данные/изделия/энергетическая/tpv-lenty/часть_tpv-lenty_emitter_ribbon/_index.md`
- `часть_tpv-lenty_pv_cells` — `реальные данные/изделия/энергетическая/tpv-lenty/часть_tpv-lenty_pv_cells/_index.md`
- `часть_tpv-lenty_reflector` — `реальные данные/изделия/энергетическая/tpv-lenty/часть_tpv-lenty_reflector/_index.md`
- `часть_tpv_filter` — `реальные данные/изделия/энергетическая/tpv/часть_tpv_filter/_index.md`
- `часть_tpv_opticheskii_filtr` — `реальные данные/изделия/энергетическая/tpv/часть_tpv_opticheskii_filtr/_index.md`
- `часть_tpv_pv_cell` — `реальные данные/изделия/энергетическая/tpv/часть_tpv_pv_cell/_index.md`
- `часть_tsa_motor_maxon` — `реальные данные/изделия/приводная_система/tsa/часть_tsa_motor_maxon/_index.md`
- `часть_tsa_napryavlyayushchii_uzel` — `реальные данные/изделия/приводная_система/tsa/часть_tsa_napryavlyayushchii_uzel/_index.md`
- `часть_tsa_strunnyi_paket_uhmwpe` — `реальные данные/изделия/приводная_система/tsa/часть_tsa_strunnyi_paket_uhmwpe/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_anode` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_anode/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_cathode` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_cathode/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_electrolyte` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_electrolyte/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_interconnect` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_interconnect/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_manifold` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_manifold/_index.md`
- `часть_tverdooksidnyi_toplivnyi_element_seal` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/часть_tverdooksidnyi_toplivnyi_element_seal/_index.md`
- `часть_tverdotelnye_akkumulyatory_anode` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_anode/_index.md`
- `часть_tverdotelnye_akkumulyatory_cathode` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_cathode/_index.md`
- `часть_tverdotelnye_akkumulyatory_current_collector_al` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_current_collector_al/_index.md`
- `часть_tverdotelnye_akkumulyatory_current_collector_cu` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_current_collector_cu/_index.md`
- `часть_tverdotelnye_akkumulyatory_electrolyte` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_electrolyte/_index.md`
- `часть_tverdotelnye_akkumulyatory_separator` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/часть_tverdotelnye_akkumulyatory_separator/_index.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_kreplenie` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/часть_tverdotelnyi_mmwave_radar_ars408_kreplenie/_index.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom/_index.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki/_index.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami/_index.md`
- `часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam/_index.md`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya/_index.md`
- `часть_usb-c_usb_c_krepiozh_lapy` — `реальные данные/изделия/система_связи/usb-c/часть_usb-c_usb_c_krepiozh_lapy/_index.md`
- `часть_usb-c_usb_c_metallicheskie_shell` — `реальные данные/изделия/система_связи/usb-c/часть_usb-c_usb_c_metallicheskie_shell/_index.md`
- `часть_usb-c_usb_c_nesushchaya_izolyaciya` — `реальные данные/изделия/система_связи/usb-c/часть_usb-c_usb_c_nesushchaya_izolyaciya/_index.md`
- `часть_usb-c_usb_c_yazychok_s_kontaktami` — `реальные данные/изделия/система_связи/usb-c/часть_usb-c_usb_c_yazychok_s_kontaktami/_index.md`
- `часть_vodorodnye_toplivnye_elementy_bipolar_plate` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_bipolar_plate/_index.md`
- `часть_vodorodnye_toplivnye_elementy_catalyst_anode` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_catalyst_anode/_index.md`
- `часть_vodorodnye_toplivnye_elementy_catalyst_cathode` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_catalyst_cathode/_index.md`
- `часть_vodorodnye_toplivnye_elementy_end_plate` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_end_plate/_index.md`
- `часть_vodorodnye_toplivnye_elementy_gasket` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_gasket/_index.md`
- `часть_vodorodnye_toplivnye_elementy_gdl_anode` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_gdl_anode/_index.md`
- `часть_vodorodnye_toplivnye_elementy_gdl_cathode` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_gdl_cathode/_index.md`
- `часть_vodorodnye_toplivnye_elementy_membrane` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/часть_vodorodnye_toplivnye_elementy_membrane/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco/_index.md`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor/_index.md`
- `часть_zeno_power_am-241_isotope` — `реальные данные/изделия/энергетическая/zeno_power_am-241/часть_zeno_power_am-241_isotope/_index.md`
- `часть_zeno_power_am-241_shielding` — `реальные данные/изделия/энергетическая/zeno_power_am-241/часть_zeno_power_am-241_shielding/_index.md`
- `часть_zeno_power_am-241_thermocouples` — `реальные данные/изделия/энергетическая/zeno_power_am-241/часть_zeno_power_am-241_thermocouples/_index.md`
- `часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom` — `реальные данные/изделия/энергетическая/zeno_power_am-241/часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom/_index.md`
- `часть_zubchataya_mufta_krepezh` — `реальные данные/изделия/приводная_система/zubchataya_mufta/часть_zubchataya_mufta_krepezh/_index.md`
- `часть_zubchataya_mufta_oboima` — `реальные данные/изделия/приводная_система/zubchataya_mufta/часть_zubchataya_mufta_oboima/_index.md`
- `часть_zubchataya_mufta_uplotneniya` — `реальные данные/изделия/приводная_система/zubchataya_mufta/часть_zubchataya_mufta_uplotneniya/_index.md`
- `часть_zubchataya_mufta_vtulki` — `реальные данные/изделия/приводная_система/zubchataya_mufta/часть_zubchataya_mufta_vtulki/_index.md`

## Полнота состава (v11.1) — очередь сверки с источником

Изделий с декомпозицией без поля: **115** (приоритет — изделия с публичными teardown/спецификациями).

- `izdelie_3d-pechatnye_dea` — `реальные данные/изделия/приводная_система/3d-pechatnye_dea/_index.md`
- `izdelie_3d_sic-mikropillarnyi_tritii-betavoltaik` — `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/_index.md`
- `izdelie_4h-sic_betavoltaik` — `реальные данные/изделия/энергетическая/4h-sic_betavoltaik/_index.md`
- `izdelie_SkyNet-LegActuator` — `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/_index.md`
- `izdelie_SkyNet-PowerBackpack` — `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/_index.md`
- `izdelie_ads-b_priemnik` — `реальные данные/изделия/навигация/ads-b_priemnik/_index.md`
- `izdelie_aesa_radar` — `реальные данные/изделия/сенсоры/aesa_radar/_index.md`
- `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` — `реальные данные/изделия/энергетическая/alyuminievo-vozdushnye_toplivnye_elementy/_index.md`
- `izdelie_apa` — `реальные данные/изделия/приводная_система/apa/_index.md`
- `izdelie_asrg` — `реальные данные/изделия/энергетическая/asrg/_index.md`
- `izdelie_betavoltaiki` — `реальные данные/изделия/энергетическая/betavoltaiki/_index.md`
- `izdelie_bldc` — `реальные данные/изделия/приводная_система/bldc/_index.md`
- `izdelie_bldc_enkoder` — `реальные данные/изделия/приводная_система/bldc_enkoder/_index.md`
- `izdelie_brainchip_akida_2` — `реальные данные/изделия/вычислительная/brainchip_akida_2/_index.md`
- `izdelie_coilgun` — `реальные данные/изделия/встроенное_оружие/coilgun/_index.md`
- `izdelie_copv` — `реальные данные/изделия/система_питания/copv/_index.md`
- `izdelie_cw-lazer` — `реальные данные/изделия/сенсоры/cw-lazer/_index.md`
- `izdelie_dea` — `реальные данные/изделия/приводная_система/dea/_index.md`
- `izdelie_dielektricheskie_elastomernye_datchiki` — `реальные данные/изделия/сенсоры/dielektricheskie_elastomernye_datchiki/_index.md`
- `izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist` — `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/_index.md`
- `izdelie_dvs` — `реальные данные/изделия/сенсоры/dvs/_index.md`
- `izdelie_elastomernyh_dempferah` — `реальные данные/изделия/каркас/elastomernyh_dempferah/_index.md`
- `izdelie_elektroflyuidnye_volokna_mit` — `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/_index.md`
- `izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza` — `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/_index.md`
- `izdelie_emi-generator` — `реальные данные/изделия/встроенное_оружие/emi-generator/_index.md`
- `izdelie_eo_ir_kamera` — `реальные данные/изделия/сенсоры/eo_ir_kamera/_index.md`
- `izdelie_event_cameras` — `реальные данные/изделия/сенсоры/event_cameras/_index.md`
- `izdelie_ferritovye_klinya_na_kabelyah_sensorov` — `реальные данные/изделия/сенсоры/ferritovye_klinya_na_kabelyah_sensorov/_index.md`
- `izdelie_flat-face_couplings_iso_16028` — `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/_index.md`
- `izdelie_fleksury_8_diskov_po_0_15_mm` — `реальные данные/изделия/приводная_система/fleksury_8_diskov_po_0_15_mm/_index.md`
- `izdelie_flir` — `реальные данные/изделия/сенсоры/flir/_index.md`
- `izdelie_flir_boson_640` — `реальные данные/изделия/сенсоры/flir_boson_640/_index.md`
- `izdelie_flir_lwir_2` — `реальные данные/изделия/сенсоры/flir_lwir_2/_index.md`
- `izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena` — `реальные данные/изделия/приводная_система/gidravlicheskie_iskusstvennye_myshtsy_makkibbena/_index.md`
- `izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii` — `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/_index.md`
- `izdelie_gr801_noel-v_risc-v` — `реальные данные/изделия/вычислительная/gr801_noel-v_risc-v/_index.md`
- `izdelie_granatomet_m320` — `реальные данные/изделия/встроенное_оружие/granatomet_m320/_index.md`
- `izdelie_halve` — `реальные данные/изделия/вычислительная/halve/_index.md`
- `izdelie_hasel` — `реальные данные/изделия/приводная_система/hasel/_index.md`
- `izdelie_ibm_northpole` — `реальные данные/изделия/вычислительная/ibm_northpole/_index.md`
- `izdelie_induktivnyi_nakopitel` — `реальные данные/изделия/система_питания/induktivnyi_nakopitel/_index.md`
- `izdelie_intel_loihi_2` — `реальные данные/изделия/вычислительная/intel_loihi_2/_index.md`
- `izdelie_ipg_yls-eco` — `реальные данные/изделия/сенсоры/ipg_yls-eco/_index.md`
- `izdelie_ipmc` — `реальные данные/изделия/приводная_система/ipmc/_index.md`
- `izdelie_iridium_sbd` — `реальные данные/изделия/система_связи/iridium_sbd/_index.md`
- `izdelie_kapillyarnaya_teplovaya_trubka` — `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/_index.md`
- `izdelie_kaskadnyi_stirling-kriokuler` — `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/_index.md`
- `izdelie_kompensatory` — `реальные данные/изделия/каркас/kompensatory/_index.md`
- `izdelie_kondensatory_keramicheskie` — `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md`
- `izdelie_lidar` — `реальные данные/изделия/сенсоры/lidar/_index.md`
- `izdelie_lidar_robosense_ac1` — `реальные данные/изделия/сенсоры/lidar_robosense_ac1/_index.md`
- `izdelie_litii-tionilhloridnye_batarei` — `реальные данные/изделия/система_питания/litii-tionilhloridnye_batarei/_index.md`
- `izdelie_loop_heat_pipe` — `реальные данные/изделия/система_охлаждения/loop_heat_pipe/_index.md`
- `izdelie_lt-sofc` — `реальные данные/изделия/энергетическая/lt-sofc/_index.md`
- `izdelie_lwir_boson_1024` — `реальные данные/изделия/сенсоры/lwir_boson_1024/_index.md`
- `izdelie_marx_generator` — `реальные данные/изделия/энергетическая/marx_generator/_index.md`
- `izdelie_mednyi_provod` — `реальные данные/изделия/система_питания/mednyi_provod/_index.md`
- `izdelie_memristornye_matritsy` — `реальные данные/изделия/вычислительная/memristornye_matritsy/_index.md`
- `izdelie_mems-imu` — `реальные данные/изделия/сенсоры/mems-imu/_index.md`
- `izdelie_mems-mikrofonov` — `реальные данные/изделия/сенсоры/mems-mikrofonov/_index.md`
- `izdelie_metalinza` — `реальные данные/изделия/сенсоры/metalinza/_index.md`
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` — `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md`
- `izdelie_mikroreaktor_deleniya` — `реальные данные/изделия/энергетическая/mikroreaktor_deleniya/_index.md`
- `izdelie_minigun_m134` — `реальные данные/изделия/встроенное_оружие/minigun_m134/_index.md`
- `izdelie_mmrtg` — `реальные данные/изделия/энергетическая/mmrtg/_index.md`
- `izdelie_mptm` — `реальные данные/изделия/энергетическая/mptm/_index.md`
- `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` — `реальные данные/изделия/сенсоры/multispektralnye_cmos-matritsy_s_ik-diapazonom/_index.md`
- `izdelie_mwir_2` — `реальные данные/изделия/сенсоры/mwir_2/_index.md`
- `izdelie_mwir_nbn_640` — `реальные данные/изделия/сенсоры/mwir_nbn_640/_index.md`
- `izdelie_nasa_asc-e_srsc` — `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/_index.md`
- `izdelie_ni-63_betavoltaik_4h-sic` — `реальные данные/изделия/энергетическая/ni-63_betavoltaik_4h-sic/_index.md`
- `izdelie_nvidia_jetson_orin_nano` — `реальные данные/изделия/вычислительная/nvidia_jetson_orin_nano/_index.md`
- `izdelie_obd-ii` — `реальные данные/изделия/система_связи/obd-ii/_index.md`
- `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov` — `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/_index.md`
- `izdelie_optovolokonnaya_shina` — `реальные данные/изделия/система_связи/optovolokonnaya_shina/_index.md`
- `izdelie_pcm` — `реальные данные/изделия/вычислительная/pcm/_index.md`
- `izdelie_perovskite_tandem` — `реальные данные/изделия/энергетическая/perovskite_tandem/_index.md`
- `izdelie_pezo-mems` — `реальные данные/изделия/сенсоры/pezo-mems/_index.md`
- `izdelie_pezo-sensor` — `реальные данные/изделия/сенсоры/pezo-sensor/_index.md`
- `izdelie_pezoelektricheskie_mems` — `реальные данные/изделия/сенсоры/pezoelektricheskie_mems/_index.md`
- `izdelie_pezoelektricheskii_gromkogovoritel` — `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/_index.md`
- `izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami` — `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/_index.md`
- `izdelie_pmut` — `реальные данные/изделия/сенсоры/pmut/_index.md`
- `izdelie_polyimide_fpc` — `реальные данные/изделия/вычислительная/polyimide_fpc/_index.md`
- `izdelie_poristyi_gazovyi_podshipnik_iz_sic` — `реальные данные/изделия/сенсоры/poristyi_gazovyi_podshipnik_iz_sic/_index.md`
- `izdelie_povorotnoe_uplotnenie` — `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/_index.md`
- `izdelie_quantum_cascade_laser` — `реальные данные/изделия/сенсоры/quantum_cascade_laser/_index.md`
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` — `реальные данные/изделия/система_связи/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md`
- `izdelie_razryvnye_mufty_iso_16028` — `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/_index.md`
- `izdelie_reshetchatyi_karkas` — `реальные данные/изделия/каркас/reshetchatyi_karkas/_index.md`
- `izdelie_reversivnye_pelte` — `реальные данные/изделия/система_охлаждения/reversivnye_pelte/_index.md`
- `izdelie_sensora_volnovogo_fronta` — `реальные данные/изделия/сенсоры/sensora_volnovogo_fronta/_index.md`
- `izdelie_sic_mosfet` — `реальные данные/изделия/вычислительная/sic_mosfet/_index.md`
- `izdelie_sot-mram` — `реальные данные/изделия/вычислительная/sot-mram/_index.md`
- `izdelie_starlink_mini` — `реальные данные/изделия/система_связи/starlink_mini/_index.md`
- `izdelie_stm32` — `реальные данные/изделия/вычислительная/stm32/_index.md`
- `izdelie_stm32h743` — `реальные данные/изделия/вычислительная/stm32h743/_index.md`
- `izdelie_superkondensatory` — `реальные данные/изделия/система_питания/superkondensatory/_index.md`
- `izdelie_svintsovo-kislotnye_akb` — `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/_index.md`
- `izdelie_svobodnoporshnevoi_stirling` — `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/_index.md`
- `izdelie_tcp` — `реальные данные/изделия/приводная_система/tcp/_index.md`
- `izdelie_termoelektricheskii_postoyannyi_magnit` — `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/_index.md`
- `izdelie_termomoduli_pelte` — `реальные данные/изделия/система_охлаждения/termomoduli_pelte/_index.md`
- `izdelie_tpv` — `реальные данные/изделия/энергетическая/tpv/_index.md`
- `izdelie_tpv-lenty` — `реальные данные/изделия/энергетическая/tpv-lenty/_index.md`
- `izdelie_tsa` — `реальные данные/изделия/приводная_система/tsa/_index.md`
- `izdelie_tverdooksidnyi_toplivnyi_element` — `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/_index.md`
- `izdelie_tverdotelnye_akkumulyatory` — `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/_index.md`
- `izdelie_tverdotelnyi_mmwave_radar` — `реальные данные/изделия/сенсоры/tverdotelnyi_mmwave_radar/_index.md`
- `izdelie_ultrakorotkoimpulsnye_lazery` — `реальные данные/изделия/сенсоры/ultrakorotkoimpulsnye_lazery/_index.md`
- `izdelie_usb-c` — `реальные данные/изделия/система_связи/usb-c/_index.md`
- `izdelie_vodorodnye_toplivnye_elementy` — `реальные данные/изделия/энергетическая/vodorodnye_toplivnye_elementy/_index.md`
- `izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik` — `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/_index.md`
- `izdelie_zeno_power_am-241` — `реальные данные/изделия/энергетическая/zeno_power_am-241/_index.md`
- `izdelie_zubchataya_mufta` — `реальные данные/изделия/приводная_система/zubchataya_mufta/_index.md`

## Зеркала в реализациях моделей (информативно)

- копий изделий в «реальная реализация»: 0; карточек в «доработанная ии реализация»: 86 — составы моделей наследуют BOM реальных изделий (повторы id — штатный механизм, см. Трекер 0).
