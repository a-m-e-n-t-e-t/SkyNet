<!-- skynet-tracker:12 — полный список проблемных файлов -->

# Трекер 12 — полный цикл базы: стадии С1–С8 — произведения → модели → функции/ограничения → пул реальных изделий → декомпозиция → реализации (ворота Т01–Т12) → ии-улучшения → итерация до сходимости (конвейер — алгоритм 16, запрос 2026-12-05)

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-05 18:18:26 UTC

Стадий: **8** (С1–С8, `konstanty.py: STADII_POLNOGO_TSIKLA`); моделей: **41** (средний процент 58%, полный цикл прошли **0**); **следующий шаг: С2 — модели техники: модели без expected_subsystems (канон)**. Снимок цикла: произведений 52 (висячих ссылок 0), моделей без expected_subsystems 2, без канонной массы 31, изделий 190 (без декомпозиции 73, частей 559), кандидатов улучшений 127 (без обёрток 51), нарушений Т01–Т12 **4270** (критических — 1075).

## 1. Сводка по стадиям

| Стадия | Что делает | Метрики | В очереди |
|---|---|---|---:|
| **С1** канон произведений | найти все произведения по вселенной Скайнет | карточек произведений: 52; ссылок моделей резолвится: 52 | 0 |
| **С2** модели техники | найти все модели техники Скайнет | моделей (тип: модель_SkyNet): 41; с expected_subsystems: 39 | 2 |
| **С3** функции и ограничения моделей | найти все функции и ограничения каждой модели | моделей с «функции»: 41; с канонной массой: 10; с expected_subsystems: 39 | 31 |
| **С4** пул реальных изделий | найти реальные изделия, выполняющие похожие или те же функции | карточек изделий (верхний уровень): 190; занято категорий: 5 из 5; моделей со ссылками на изделия в реализациях: 41 | 0 |
| **С5** декомпозиция изделий | выполнить декомпозицию всех изделий | изделий верхнего уровня: 190; из них с декомпозицией (дочерние_части): 115; неделимых целиком (уровень «неделимый»): 2; карточек частей: 559; полнота состава проверена: 0 | 263 |
| **С6** реализации моделей | на основе изделий создать реализацию каждой модели на основе реальных изделий, материалов и технологий (модель должна иметь схожие параметры и выполнять те же функции, что и в произведениях) | средний процент выполнения: 58; моделей со 100% подсистем: 0; карточек реализаций: 613; нарушений Т01–Т12: 4270; — из них критических: 1075 | 10 |
| **С7** ии-улучшения изделий | попытаться улучшить каждое изделие путём изменения материалов и добавления или изменения технологий производства изделий | кандидатов в очереди: 127; изделий-предков с обёртками §12.7: 2; кандидатов без обёрток: 51 | 599 |
| **С8** итерация цикла | на основе улучшенных изделий повторить шаг 6 | моделей с ии-вариантом реализаций: 11; моделей с полным циклом (100% + ии): 0; моделей на повторной сборке С6: 0 | 0 |

## 2. Очередь С2 — модели техники

### модели без expected_subsystems (канон) (2)

- `SkyNet-T1000`
- `SkyNet-T1001`

## 3. Очередь С3 — функции и ограничения моделей

### модели без канонной массы (физика_канон) (31)

- `SkyNet-AerostatBomber`
- `SkyNet-Cameron`
- `SkyNet-HKAerial`
- `SkyNet-HKTank`
- `SkyNet-MarcusWright`
- `SkyNet-MKNaval`
- `SkyNet-MKSub`
- `SkyNet-Rev9`
- `SkyNet-Core`
- `SkyNet-DefenseGrid`
- `SkyNet-T1000`
- `SkyNet-T1001`
- `SkyNet-T100Wheeled`
- `SkyNet-T20`
- `SkyNet-T200`
- `SkyNet-T202`
- `SkyNet-T204`
- `SkyNet-T300`
- `SkyNet-T400`
- `SkyNet-T500`
- `SkyNet-T600`
- `SkyNet-T600Early`
- `SkyNet-T700`
- `SkyNet-T7T`
- `SkyNet-T800`
- `SkyNet-T850`
- `SkyNet-T900`
- `SkyNet-T950`
- `SkyNet-TRIP`
- `SkyNet-TX`
- `SkyNet-Turret`

## 4. Очередь С5 — декомпозиция изделий

Шаг: «выполнить декомпозицию всех изделий». Алгоритмы стадии: `02_алгоритм_изделия.md`.

### изделия без декомпозиции (уровень не «неделимый») (73)

- `izdelie_aerogel`
- `izdelie_ag_pena`
- `izdelie_agm_steklovolokno`
- `izdelie_al_bondwire`
- `izdelie_aluminum_electrolytic`
- `izdelie_anodisc_47`
- `izdelie_barium_titanate`
- `izdelie_bearing_steel_52100`
- `izdelie_bt_abf_substrate`
- `izdelie_carbon_ptfe`
- `izdelie_ceramic_capacitors`
- `izdelie_ceramic_mlcc`
- `izdelie_cfrp_t1100g`
- `izdelie_cfrp_t800s`
- `izdelie_cnt_kompozit`
- `izdelie_cnt_volokno`
- `izdelie_composite_material`
- `izdelie_copper_wire`
- `izdelie_cu_aerogel_regenerator`
- `izdelie_cu_pena_duocel`
- `izdelie_emc_underfill`
- `izdelie_epoksid_epon_828_teta`
- `izdelie_epotek_301_2`
- `izdelie_epoxy_molding`
- `izdelie_fotonnyi_kristall_filtr`
- `izdelie_fr4`
- `izdelie_fto_steklo`
- `izdelie_gold_coating`
- `izdelie_grafen_aerogel`
- `izdelie_gst_chalcogenide`
- `izdelie_iron_powder`
- `izdelie_karbon`
- `izdelie_kevlar_49`
- `izdelie_lithium_metal`
- `izdelie_low_iron_glass`
- `izdelie_lumotive_metasurface`
- `izdelie_mikrokapsuly_dcpd`
- `izdelie_mikrokapsuly_dcpd_v_elastomere`
- `izdelie_mnogosloinoe_dlar`
- `izdelie_monocrystalline_si`
- `izdelie_mylar`
- `izdelie_nafion_117`
- `izdelie_ndfeb_magnity`
- `izdelie_neilonovaya_nit`
- `izdelie_neodimovye_magnitnye_diski`
- `izdelie_ni63_metal`
- `izdelie_pcm_rt35`
- `izdelie_pcm_thermal`
- `izdelie_pe_separator`
- `izdelie_peek_volokno`
- `izdelie_plastic_qfp`
- `izdelie_pof`
- `izdelie_pp_membrane`
- `izdelie_pt_carbon`
- `izdelie_ptfe_kompozit_du_vtulki`
- `izdelie_ptfe_kompozit_vtulki`
- `izdelie_pu238_oxide`
- `izdelie_sacnt_sf`
- `izdelie_sapfir_ar`
- `izdelie_silan_praimer`
- `izdelie_silica_aerogel_blanket`
- `izdelie_silicon_carbide`
- `izdelie_silicon_wafer`
- `izdelie_silicone_textile_composite`
- `izdelie_spectra`
- `izdelie_stainless_steel_304`
- `izdelie_tedlar`
- `izdelie_tedlar_pet`
- `izdelie_tin_metal`
- `izdelie_tungsten_electrodes`
- `izdelie_uhmwpe_dyneema`
- `izdelie_uo2_pellets`
- `izdelie_ybco_bulk`

### полнота состава не проверена (сверка с внешним источником) (190)

- `izdelie_3d-pechatnye_dea`
- `izdelie_3d_sic-mikropillarnyi_tritii-betavoltaik`
- `izdelie_4h-sic_betavoltaik`
- `izdelie_SkyNet-LegActuator`
- `izdelie_SkyNet-PowerBackpack`
- `izdelie_ads-b_priemnik`
- `izdelie_aerogel`
- `izdelie_aesa_radar`
- `izdelie_ag_pena`
- `izdelie_agm_steklovolokno`
- `izdelie_akusticheskaya_linza`
- `izdelie_al_bondwire`
- `izdelie_aluminum_electrolytic`
- `izdelie_alyuminievo-vozdushnye_toplivnye_elementy`
- `izdelie_anodisc_47`
- `izdelie_apa`
- `izdelie_asrg`
- `izdelie_barium_titanate`
- `izdelie_bearing_steel_52100`
- `izdelie_belleville_shaiby`
- `izdelie_betavoltaiki`
- `izdelie_bldc`
- `izdelie_bldc_enkoder`
- `izdelie_brainchip_akida_2`
- `izdelie_bt_abf_substrate`
- `izdelie_carbon_ptfe`
- `izdelie_ceramic_capacitors`
- `izdelie_ceramic_mlcc`
- `izdelie_cfrp_t1100g`
- `izdelie_cfrp_t800s`
- `izdelie_cnt_kompozit`
- `izdelie_cnt_volokno`
- `izdelie_coilgun`
- `izdelie_composite_material`
- `izdelie_copper_wire`
- `izdelie_copv`
- `izdelie_cu_aerogel_regenerator`
- `izdelie_cu_pena_duocel`
- `izdelie_cw-lazer`
- `izdelie_dea`
- `izdelie_dielektricheskie_elastomernye_datchiki`
- `izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist`
- `izdelie_dvs`
- `izdelie_elastomernyh_dempferah`
- `izdelie_elektroflyuidnye_volokna_mit`
- `izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza`
- `izdelie_emc_underfill`
- `izdelie_emi-generator`
- `izdelie_eo_ir_kamera`
- `izdelie_epoksid_epon_828_teta`
- `izdelie_epotek_301_2`
- `izdelie_epoxy_molding`
- `izdelie_event_cameras`
- `izdelie_ferritovye_klinya_na_kabelyah_sensorov`
- `izdelie_flat-face_couplings_iso_16028`
- `izdelie_fleksury_8_diskov_po_0_15_mm`
- `izdelie_flir`
- `izdelie_flir_boson_640`
- `izdelie_flir_lwir_2`
- `izdelie_fotonnyi_kristall_filtr`
- `izdelie_fr4`
- `izdelie_fto_steklo`
- `izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena`
- `izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii`
- `izdelie_gold_coating`
- `izdelie_gr801_noel-v_risc-v`
- `izdelie_grafen_aerogel`
- `izdelie_granatomet_m320`
- `izdelie_gst_chalcogenide`
- `izdelie_halve`
- `izdelie_hasel`
- `izdelie_ibm_northpole`
- `izdelie_induktivnyi_nakopitel`
- `izdelie_intel_loihi_2`
- `izdelie_ipg_yls-eco`
- `izdelie_ipmc`
- `izdelie_iridium_sbd`
- `izdelie_iron_powder`
- `izdelie_kapillyarnaya_teplovaya_trubka`
- `izdelie_karbon`
- `izdelie_kaskadnyi_stirling-kriokuler`
- `izdelie_kevlar_49`
- `izdelie_kompensatory`
- `izdelie_kondensatory_keramicheskie`
- `izdelie_lidar`
- `izdelie_lidar_robosense_ac1`
- `izdelie_lithium_metal`
- `izdelie_litii-tionilhloridnye_batarei`
- `izdelie_loop_heat_pipe`
- `izdelie_low_iron_glass`
- `izdelie_lt-sofc`
- `izdelie_lumotive_metasurface`
- `izdelie_lwir_boson_1024`
- `izdelie_marx_generator`
- `izdelie_mednyi_provod`
- `izdelie_memristornye_matritsy`
- `izdelie_mems-imu`
- `izdelie_mems-mikrofonov`
- `izdelie_metalinza`
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny`
- `izdelie_mikrokapsuly_dcpd`
- `izdelie_mikrokapsuly_dcpd_v_elastomere`
- `izdelie_mikroreaktor_deleniya`
- `izdelie_minigun_m134`
- `izdelie_mmrtg`
- `izdelie_mnogosloinoe_dlar`
- `izdelie_monocrystalline_si`
- `izdelie_mptm`
- `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom`
- `izdelie_mwir_2`
- `izdelie_mwir_nbn_640`
- `izdelie_mylar`
- `izdelie_nafion_117`
- `izdelie_nasa_asc-e_srsc`
- `izdelie_ndfeb_magnity`
- `izdelie_neilonovaya_nit`
- `izdelie_neodimovye_magnitnye_diski`
- `izdelie_ni-63_betavoltaik_4h-sic`
- `izdelie_ni63_metal`
- `izdelie_nvidia_jetson_orin_nano`
- `izdelie_obd-ii`
- `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov`
- `izdelie_optovolokonnaya_shina`
- `izdelie_pcm`
- `izdelie_pcm_rt35`
- `izdelie_pcm_thermal`
- `izdelie_pe_separator`
- `izdelie_peek_volokno`
- `izdelie_perovskite_tandem`
- `izdelie_pezo-mems`
- `izdelie_pezo-sensor`
- `izdelie_pezoelektricheskie_mems`
- `izdelie_pezoelektricheskii_gromkogovoritel`
- `izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami`
- `izdelie_plastic_qfp`
- `izdelie_pmut`
- `izdelie_pof`
- `izdelie_polyimide_fpc`
- `izdelie_poristyi_gazovyi_podshipnik_iz_sic`
- `izdelie_povorotnoe_uplotnenie`
- `izdelie_pp_membrane`
- `izdelie_pt_carbon`
- `izdelie_ptfe_kompozit_du_vtulki`
- `izdelie_ptfe_kompozit_vtulki`
- `izdelie_pu238_oxide`
- `izdelie_quantum_cascade_laser`
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`
- `izdelie_razryvnye_mufty_iso_16028`
- `izdelie_reshetchatyi_karkas`
- `izdelie_reversivnye_pelte`
- `izdelie_sacnt_sf`
- `izdelie_sapfir_ar`
- `izdelie_sensora_volnovogo_fronta`
- `izdelie_sic_mosfet`
- `izdelie_silan_praimer`
- `izdelie_silica_aerogel_blanket`
- `izdelie_silicon_carbide`
- `izdelie_silicon_wafer`
- `izdelie_silicone_textile_composite`
- `izdelie_sot-mram`
- `izdelie_spectra`
- `izdelie_stainless_steel_304`
- `izdelie_starlink_mini`
- `izdelie_stm32`
- `izdelie_stm32h743`
- `izdelie_superkondensatory`
- `izdelie_svintsovo-kislotnye_akb`
- `izdelie_svobodnoporshnevoi_stirling`
- `izdelie_tcp`
- `izdelie_tedlar`
- `izdelie_tedlar_pet`
- `izdelie_termoelektricheskii_postoyannyi_magnit`
- `izdelie_termomoduli_pelte`
- `izdelie_tin_metal`
- `izdelie_tpv-lenty`
- `izdelie_tpv`
- `izdelie_tsa`
- `izdelie_tungsten_electrodes`
- `izdelie_tverdooksidnyi_toplivnyi_element`
- `izdelie_tverdotelnye_akkumulyatory`
- `izdelie_tverdotelnyi_mmwave_radar`
- `izdelie_uhmwpe_dyneema`
- `izdelie_ultrakorotkoimpulsnye_lazery`
- `izdelie_uo2_pellets`
- `izdelie_usb-c`
- `izdelie_vodorodnye_toplivnye_elementy`
- `izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik`
- `izdelie_ybco_bulk`
- `izdelie_zeno_power_am-241`
- `izdelie_zubchataya_mufta`

## 5. Очередь С6 — реализации моделей

### модели с минимальным процентом (первые 10) (10)

- `SkyNet-Aerostat` — 42%
- `SkyNet-AerostatBomber` — 42%
- `SkyNet-HKDrone` — 42%
- `SkyNet-HKSubmarine` — 42%
- `SkyNet-Hydrobot` — 42%
- `SkyNet-MKSub` — 42%
- `SkyNet-MKNaval` — 50%
- `SkyNet-T1` — 50%
- `SkyNet-T20` — 50%
- `SkyNet-T200` — 50%

## 6. Очередь С7 — ии-улучшения изделий

### изделия с кандидатами улучшений, но без обёрток (51)

- `izdelie_4h-sic_betavoltaik`
- `izdelie_SkyNet-PowerBackpack`
- `izdelie_ads-b_priemnik`
- `izdelie_aesa_radar`
- `izdelie_alyuminievo-vozdushnye_toplivnye_elementy`
- `izdelie_betavoltaiki`
- `izdelie_bldc`
- `izdelie_bldc_enkoder`
- `izdelie_brainchip_akida_2`
- `izdelie_cw-lazer`
- `izdelie_dvs`
- `izdelie_eo_ir_kamera`
- `izdelie_event_cameras`
- `izdelie_flir`
- `izdelie_flir_boson_640`
- `izdelie_flir_lwir_2`
- `izdelie_gr801_noel-v_risc-v`
- `izdelie_halve`
- `izdelie_hasel`
- `izdelie_ibm_northpole`
- `izdelie_intel_loihi_2`
- `izdelie_ipg_yls-eco`
- `izdelie_lidar`
- `izdelie_lidar_robosense_ac1`
- `izdelie_litii-tionilhloridnye_batarei`
- `izdelie_lwir_boson_1024`
- `izdelie_mems-imu`
- `izdelie_mems-mikrofonov`
- `izdelie_mikroreaktor_deleniya`
- `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom`
- `izdelie_mwir_2`
- `izdelie_mwir_nbn_640`
- `izdelie_ni-63_betavoltaik_4h-sic`
- `izdelie_nvidia_jetson_orin_nano`
- `izdelie_perovskite_tandem`
- `izdelie_pezo-mems`
- `izdelie_pezo-sensor`
- `izdelie_pezoelektricheskie_mems`
- `izdelie_pmut`
- `izdelie_polyimide_fpc`
- `izdelie_quantum_cascade_laser`
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`
- `izdelie_sensora_volnovogo_fronta`
- `izdelie_sic_mosfet`
- `izdelie_starlink_mini`
- `izdelie_stm32`
- `izdelie_stm32h743`
- `izdelie_superkondensatory`
- `izdelie_tverdotelnyi_mmwave_radar`
- `izdelie_ultrakorotkoimpulsnye_lazery`
- `izdelie_vodorodnye_toplivnye_elementy`

### записи BOM без значимые_параметры (прогноз заблокирован) (548)

- `часть_3d-pechatnye_dea_3d-pechatnaya_silikonovaya_membrana` — материал `63394-02-5`
- `часть_3d-pechatnye_dea_3d-pechatnye_elektrody` — материал `1333-86-4`
- `часть_3d-pechatnye_dea_3d-pechatnyi_korpus_napryavlenie` — материал `32131-17-2`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_isotope` — материал `sct`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_micropillars` — материал `409-21-2`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_substrate` — материал `409-21-2`
- `часть_3d_sic-mikropillarnyi_tritii-betavoltaik_case` — материал `ti-6al-4v`
- `часть_4h-sic_betavoltaik_isotope` — материал `ni-63`
- `часть_4h-sic_betavoltaik_sic_diode` — материал `409-21-2`
- `часть_4h-sic_betavoltaik_substrate` — материал `409-21-2`
- `часть_4h-sic_betavoltaik_encapsulant` — материал `epoksid_epon_828_teta`
- `часть_4h-sic_betavoltaik_case` — материал `ti-6al-4v`
- `часть_SkyNet-LegActuator_hip_двигатель` — материал `7440-50-8`
- `часть_SkyNet-LegActuator_hip_редуктор` — материал `100cr6`
- `часть_SkyNet-LegActuator_hip_энкодер` — материал `al_6061-t6`
- `часть_SkyNet-LegActuator_hip_тормоз` — материал `spring_steel`
- `часть_SkyNet-LegActuator_legactuator_nesushchaya_opyora_s_podshipnikom` — материал `al_6061-t6`
- `часть_SkyNet-LegActuator_knee_двигатель` — материал `7440-50-8`
- `часть_SkyNet-LegActuator_knee_редуктор` — материал `100cr6`
- `часть_SkyNet-LegActuator_knee_энкодер` — материал `al_6061-t6`
- `часть_SkyNet-LegActuator_knee_тормоз` — материал `spring_steel`
- `часть_SkyNet-LegActuator_ankle_двигатель` — материал `7440-50-8`
- `часть_SkyNet-LegActuator_ankle_дифференциал` — материал `100cr6`
- `часть_SkyNet-LegActuator_ankle_энкодер` — материал `al_6061-t6`
- `часть_SkyNet-LegActuator_ankle_пружина` — материал `spring_steel`
- `часть_SkyNet-PowerBackpack_cells_ячейки` — материал `nmc_graphite`
- `часть_SkyNet-PowerBackpack_cells_шины` — материал `7440-02-0`
- `часть_SkyNet-PowerBackpack_cells_термопрокладки` — материал `pcm_rt35`
- `часть_SkyNet-PowerBackpack_bms_теплоотвод` — материал `al_6061-t6`
- `часть_SkyNet-PowerBackpack_bms_плата` — материал `25068-38-6`
- `часть_SkyNet-PowerBackpack_bms_шины` — материал `7440-50-8`
- `часть_SkyNet-PowerBackpack_powerbackpack_korpus_s_termoregulirovaniem` — материал `al_6061-t6`
- `часть_SkyNet-PowerBackpack_powerbackpack_nesushchaya_rama` — материал `al_6061-t6`
- `часть_ads-b_priemnik_ads_b_tuner_front_sdr` — материал `7440-21-3`
- `часть_ads-b_priemnik_ads_b_plata_usb` — материал `fr4`
- `часть_ads-b_priemnik_ads_b_antennyi_blok_korpus` — материал `al_6061-t6`
- `часть_aesa_radar_aesa_antennaya_reshetka` — материал `7440-50-8`
- `часть_aesa_radar_aesa_tr_moduli` — материал `gan_hemt`
- `часть_aesa_radar_aesa_svch_trakt` — материал `7440-50-8`
- `часть_aesa_radar_aesa_cifrovaya_plata` — материал `fr4`
- `часть_aesa_radar_aesa_korpus_ohlazhdenie` — материал `al_6061-t6`
- `часть_aesa_radar_aesa_montazhnyi_uzel` — материал `al_6061-t6`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_air_electrode` — материал `7429-90-5`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_vozdushnyi_katod_gde` — материал `carbon_paper`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` — материал `koh_aqueous`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_korpus_s_vozduhoprovodami` — материал `al_6061-t6`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_anode` — материал `aluminum_1100`
- `часть_apa_piezostek_mla` — материал `12626-81-2`
- `часть_apa_deformiruemaya_obolochka` — материал `spring_steel`
- `часть_apa_vyvody_krepezh` — материал `7440-50-8`
- `часть_asrg_isotope` — материал `inconel_625`
- `часть_asrg_heater_head` — материал `pu-238`
- `часть_asrg_korpus_izolyaciya` — материал `al_6061-t6`
- `часть_asrg_uzly_upravleniya` — материал `fr4`
- `часть_asrg_regenerator` — материал `ss_aisi_304`
- `часть_asrg_piston` — материал `inconel_718`
- `часть_asrg_alternator` — материал `smco`
- `часть_betavoltaiki_isotope` — материал `ni-63`
- `часть_betavoltaiki_semiconductor` — материал `409-21-2`
- `часть_betavoltaiki_encapsulant` — материал `epoksid_epon_828_teta`
- `часть_betavoltaiki_case` — материал `ti-6al-4v`
- `часть_betavoltaiki_terminal` — материал `becu`
- `часть_bldc_stator_s_obmotkami` — материал `electrical_steel`
- `часть_bldc_rotor_s_magnitami` — материал `stal_st3`
- `часть_bldc_datchiki_holla` — материал `fr4`
- `часть_bldc_korpus_podshipniki` — материал `al_6061-t6`
- `часть_bldc_enkoder_multipolyusnoe_koltso` — материал `ndfeb`
- `часть_bldc_enkoder_sensornyi_chip` — материал `7440-21-3`
- `часть_bldc_enkoder_plata_s_chteniem` — материал `fr4`
- `часть_bldc_enkoder_korpus` — материал `al_6061-t6`
- `часть_brainchip_akida_2_capacitors` — материал `12047-27-7`
- `часть_coilgun_silovaya_konstruktsiya` — материал `stal_st3`
- `часть_coilgun_coil` — материал `7440-50-8`
- `часть_coilgun_capacitor_bank` — материал `aluminum_electrolytic`
- `часть_coilgun_barrel` — материал `becu`
- `часть_coilgun_switch` — материал `7440-50-8`
- `часть_coilgun_projectile` — материал `stal_st3`
- `часть_copv_lainer_6061` — материал `al_6061-t6`
- `часть_copv_uglevolokonnaya_namotka` — материал `carbon_fiber_composite`
- `часть_copv_gorlovina_shutcer` — материал `ss_316l`
- `часть_cw-lazer_cw_lazer_korpus` — материал `al_6061-t6`
- `часть_cw-lazer_cw_lazer_nasosnyy_diod_808nm` — материал `1303-00-0`
- `часть_cw-lazer_cw_lazer_kristall_nd_yvo4_ktp` — материал `nd_yvo4`
- `часть_cw-lazer_cw_lazer_rezonatornaya_optika` — материал `14808-60-7`
- `часть_cw-lazer_cw_lazer_termoelektricheskiy_modul` — материал `1304-82-1`
- `часть_cw-lazer_cw_lazer_plata_upravleniya` — материал `fr4`
- `часть_dea_elastomernaya_membrana` — материал `pdms_elastomer`
- `часть_dea_podatlivye_elektrody` — материал `1333-86-4`
- `часть_dea_zhestkaya_rama` — материал `al_6061-t6`
- `часть_dea_vysokovoltnye_vyvody` — материал `7440-50-8`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana` — материал `pdms_elastomer`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody` — материал `1333-86-4`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami` — материал `al_6061-t6`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka` — материал `silikon_40_50_shore_a`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnets` — материал `ndfeb`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_coil` — материал `7440-50-8`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_spring` — материал `spring_steel`
- `часть_dvs_dvs240_sensornyi_chip_dvs` — материал `7440-21-3`
- `часть_dvs_dvs240_plata_elektroniki_imu` — материал `fr4`
- `часть_dvs_dvs240_korpus_polikarbonat` — материал `25037-45-0`
- `часть_dvs_dvs240_opticheskii_uzel_cs` — материал `latun_c36000`
- `часть_dvs_dvs240_razemnyi_uzel_usb` — материал `ss_aisi_304`
- `часть_elastomernyh_dempferah_elastomernyi_massiv` — материал `epdm-kevlar`
- `часть_elastomernyh_dempferah_metallicheskie_armatury` — материал `stal_st3`
- `часть_elastomernyh_dempferah_krepiozh_i_regulirovki` — материал `steel_1045`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zhidkostnyi_kontur` — материал `silikon_40_50_shore_a`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_ustanovlennaya_aktivaciya` — материал `7440-50-8`
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka` — материал `25035-37-4`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_poroshkovyi_zazor` — материал `7439-89-6`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor` — материал `stal_st3`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil` — материал `7440-50-8`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_poroshkovye_mufty_korpus_magnitoprovod` — материал `stal_st3`
- `часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator` — материал `stal_st3`
- `часть_emi-generator_emi_generator_ekranirovannyy_korpus` — материал `stal_st3`
- `часть_emi-generator_capacitor_bank` — материал `ss_aisi_304`
- `часть_emi-generator_antenna` — материал `al_6061-t6`
- `часть_emi-generator_switch` — материал `7440-33-7`
- `часть_emi-generator_source` — материал `7440-50-8`
- `часть_emi-generator_waveguide` — материал `7440-50-8`
- `часть_eo_ir_kamera_teplvizionnyi_kanal` — материал `7440-56-4`
- `часть_eo_ir_kamera_eo_kanal_4k` — материал `opticheskoe_steklo`
- `часть_eo_ir_kamera_processornyi_blok` — материал `fr4`
- `часть_eo_ir_kamera_modul_datchikov` — материал `fr4`
- `часть_eo_ir_kamera_korpus` — материал `al_6061-t6`
- `часть_event_cameras_evk4_sensornyi_modul_imx636` — материал `7440-21-3`
- `часть_event_cameras_evk4_plata_interfeisa_usb` — материал `fr4`
- `часть_event_cameras_evk4_korpus_alyuminievogo_splava` — материал `al_6061-t6`
- `часть_event_cameras_evk4_uzel_krepleniya_i_bayoneta` — материал `latun_c36000`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_ferritovoe_koltso` — материал `nizn_ferrit`
- `часть_ferritovye_klinya_na_kabelyah_sensorov_ferritovye_klinya_korpus_zashchelka` — материал `32131-17-2`
- `часть_flat-face_couplings_iso_16028_flat_face_korpus_gnezdo` — материал `steel_1045`
- `часть_flat-face_couplings_iso_16028_flat_face_shtucer_papa` — материал `steel_1045`
- `часть_flat-face_couplings_iso_16028_flat_face_pylezashchitnye_kryshki` — материал `32131-17-2`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_paket_diskov` — материал `spring_steel`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_stupicy` — материал `al_6061-t6`
- `часть_fleksury_8_diskov_po_0_15_mm_fleksury_8_diskov_krepezh` — материал `steel_1045`
- `часть_flir_tau2_fpu` — материал `7440-21-3`
- `часть_flir_tau2_obektiv` — материал `7440-56-4`
- `часть_flir_tau2_plata_elektroniki` — материал `fr4`
- `часть_flir_tau2_zatvor_ffc` — материал `al_6061-t6`
- `часть_flir_tau2_korpus` — материал `al_6061-t6`
- `часть_flir_tau2_montazhnyi_flanec` — материал `al_6061-t6`
- `часть_flir_tau2_razemy` — материал `becu`
- `часть_flir_boson_640_boson_640_obektiv` — материал `halkogenidnoe_ik_steklo`
- `часть_flir_boson_640_boson_640_fpa` — материал `7440-21-3`
- `часть_flir_boson_640_boson_640_plata_obrabotki` — материал `fr4`
- `часть_flir_boson_640_boson_640_zatvor_ffc` — материал `al_6061-t6`
- `часть_flir_boson_640_boson_640_korpus` — материал `al_6061-t6`
- `часть_flir_boson_640_boson_640_razemy` — материал `becu`
- `часть_flir_lwir_2_vue_tz20_uzkougolnyi_kanal` — материал `7440-56-4`
- `часть_flir_lwir_2_vue_tz20_shirokougolnyi_kanal` — материал `al_6061-t6`
- `часть_flir_lwir_2_vue_tz20_korpus_pn` — материал `al_6061-t6`
- `часть_flir_lwir_2_vue_tz20_plata_upravleniya` — материал `fr4`
- `часть_flir_lwir_2_vue_tz20_kreplenie` — материал `al_6061-t6`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr` — материал `silikon_40_50_shore_a`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_pletenaya_obolochka` — материал `25035-37-4`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_fittingi` — материал `al_6061-t6`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_vtulka_s_drosselyami` — материал `cuchr1zr`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_val` — материал `stainless_steel_440c`
- `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi` — материал `ss_316l`
- `часть_gr801_noel-v_risc-v_die` — материал `7440-21-3`
- `часть_gr801_noel-v_risc-v_package` — материал `epoksid_epon_828_teta`
- `часть_gr801_noel-v_risc-v_crystal_osc` — материал `14808-60-7`
- `часть_gr801_noel-v_risc-v_flash` — материал `7440-21-3`
- `часть_gr801_noel-v_risc-v_sram` — материал `7440-21-3`
- `часть_gr801_noel-v_risc-v_substrate` — материал `epoksid_epon_828_teta`
- `часть_gr801_noel-v_risc-v_thermal_pad` — материал `silikon_40_50_shore_a`
- `часть_gr801_noel-v_risc-v_pins` — материал `splav_sn-pb`
- `часть_gr801_noel-v_risc-v_capacitors` — материал `12047-27-7`
- `часть_gr801_noel-v_risc-v_pcb` — материал `25036-53-7`
- `часть_granatomet_m320_stvolnaya_gruppa` — материал `steel_4140`
- `часть_granatomet_m320_korpus` — материал `al_6061-t6`
- `часть_granatomet_m320_usm` — материал `32131-17-2`
- `часть_granatomet_m320_kronshtein_picatinny` — материал `al_6061-t6`
- `часть_granatomet_m320_perednyaya_rukoyatka` — материал `32131-17-2`
- `часть_granatomet_m320_mehanicheskiy_pritsel` — материал `al_6061-t6`
- `часть_halve_die` — материал `7440-21-3`
- `часть_halve_substrate` — материал `9002-84-0`
- `часть_halve_pins_balls` — материал `splav_sn-pb`
- `часть_halve_thermal_spreader` — материал `7440-50-8`
- `часть_halve_encapsulant` — материал `epoksid_epon_828_teta`
- `часть_halve_capacitors` — материал `12047-27-7`
- `часть_halve_pcb` — материал `fr4`
- `часть_hasel_paket_meshochkov` — материал `25038-59-9`
- `часть_hasel_zhidkii_dielektrik` — материал `63148-62-9`
- `часть_hasel_elektrody` — материал `ionogel`
- `часть_hasel_vysokovoltnyi_istochnik_vyvody` — материал `7440-50-8`
- `часть_ibm_northpole_die` — материал `7440-21-3`
- `часть_ibm_northpole_package` — материал `emc_underfill`
- `часть_ibm_northpole_hbm` — материал `7440-21-3`
- `часть_ibm_northpole_substrate` — материал `bt_abf_substrate`
- `часть_ibm_northpole_thermal_spreader` — материал `7440-50-8`
- `часть_ibm_northpole_capacitors` — материал `12047-27-7`
- `часть_induktivnyi_nakopitel_kriostat` — материал `ss_aisi_304`
- `часть_induktivnyi_nakopitel_tokovvody` — материал `7440-50-8`
- `часть_induktivnyi_nakopitel_coil` — материал `107539-20-8`
- `часть_induktivnyi_nakopitel_switch` — материал `7440-50-8`
- `часть_induktivnyi_nakopitel_cooling` — материал `7440-50-8`
- `часть_intel_loihi_2_die` — материал `7440-21-3`
- `часть_intel_loihi_2_substrate` — материал `9002-84-0`
- `часть_intel_loihi_2_pins_balls` — материал `splav_sn-pb`
- `часть_intel_loihi_2_thermal_spreader` — материал `7440-50-8`
- `часть_intel_loihi_2_encapsulant` — материал `epoksid_epon_828_teta`
- `часть_intel_loihi_2_capacitors` — материал `12047-27-7`
- `часть_intel_loihi_2_pcb` — материал `fr4`
- `часть_ipg_yls-eco_ipg_yls_eco_shkaf` — материал `ss_aisi_304`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_pitaniya` — материал `electrical_steel`
- `часть_ipg_yls-eco_ipg_yls_eco_sistema_ohlazhdeniya` — материал `7440-50-8`
- `часть_ipg_yls-eco_ipg_yls_eco_nasosnye_diodnye_moduli` — материал `7440-50-8`
- `часть_ipg_yls-eco_ipg_yls_eco_volokonnyy_rezonator` — материал `al_6061-t6`
- `часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya` — материал `fr4`
- `часть_ipg_yls-eco_ipg_yls_eco_processnyy_opticheskiy_zhgut` — материал `ss_aisi_304`
- `часть_ipmc_membrana_nafion` — материал `66796-30-3`
- `часть_ipmc_elektrody_pt` — материал `7440-06-4`
- `часть_ipmc_kontakty_kreplenie` — материал `al_6061-t6`
- `часть_iridium_sbd_transformer_l_diapazona` — материал `7440-21-3`
- `часть_iridium_sbd_bazovyi_processor` — материал `7440-21-3`
- `часть_iridium_sbd_ekranirovannyi_korpus` — материал `stal_st3`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem` — материал `7440-50-8`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo` — материал `7732-18-5`
- `часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka` — материал `7440-50-8`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_lineinyi_kompressor` — материал `stal_st3`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator` — материал `stal_st3`
- `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_shatuynyie_mehanizmy_i_aktivnaya_amortizaciya` — материал `spring_steel`
- `часть_kompensatory_silfonnyi_paket` — материал `ss_aisi_304`
- `часть_kompensatory_koncevye_fittingi` — материал `ss_316l`
- `часть_kompensatory_zashchitnyi_kozhuh` — материал `ss_aisi_304`
- `часть_kondensatory_keramicheskie_ceramic_layers` — материал `12047-27-7`
- `часть_kondensatory_keramicheskie_inner_electrodes` — материал `7440-02-0`
- `часть_kondensatory_keramicheskie_outer_electrodes` — материал `7440-50-8`
- `часть_kondensatory_keramicheskie_termination` — материал `7440-50-8`
- `часть_kondensatory_keramicheskie_plating` — материал `25583-20-4`
- `часть_lidar_os1_vrashchayushiysya_skaniyushchiy_uzel` — материал `al_6061-t6`
- `часть_lidar_os1_lazernyi_peredatchik` — материал `algaas`
- `часть_lidar_os1_priemnik_spad` — материал `7440-21-3`
- `часть_lidar_os1_plata_upravleniya` — материал `fr4`
- `часть_lidar_os1_korpus` — материал `al_6061-t6`
- `часть_lidar_os1_montazhnaya_kryshka` — материал `al_6061-t6`
- `часть_lidar_os1_razemy` — материал `becu`
- `часть_lidar_robosense_ac1_lazernaya_podsvetka` — материал `algaas`
- `часть_lidar_robosense_ac1_priemnik_glubiny` — материал `7440-21-3`
- `часть_lidar_robosense_ac1_rgb_kamera` — материал `7440-21-3`
- `часть_lidar_robosense_ac1_imu` — материал `7440-21-3`
- `часть_lidar_robosense_ac1_plata_fuzii` — материал `fr4`
- `часть_lidar_robosense_ac1_korpus` — материал `al_6061-t6`
- `часть_lidar_robosense_ac1_kreplenie` — материал `al_6061-t6`
- `часть_litii-tionilhloridnye_batarei_anode` — материал `7439-93-2`
- `часть_litii-tionilhloridnye_batarei_cathode` — материал `carbon_ptfe`
- `часть_litii-tionilhloridnye_batarei_electrolyte` — материал `socl2_lialcl4_electrolit`
- `часть_litii-tionilhloridnye_batarei_separator` — материал `agm_steklovolokno`
- `часть_litii-tionilhloridnye_batarei_case` — материал `ss_aisi_304`
- `часть_litii-tionilhloridnye_batarei_terminal` — материал `stal_st3`
- `часть_loop_heat_pipe_lhp_isparitel_s_fitlem` — материал `al_6061-t6`
- `часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii` — материал `al_6061-t6`
- `часть_loop_heat_pipe_lhp_kondensator` — материал `al_6061-t6`
- `часть_lt-sofc_anode` — материал `ni-ysz`
- `часть_lt-sofc_electrolyte` — материал `8ysz`
- `часть_lt-sofc_cathode` — материал `lsm_cathode`
- `часть_lt-sofc_interconnect` — материал `crofer_22_apu`
- `часть_lt-sofc_seal` — материал `glass_ceramic_bcas`
- `часть_lt-sofc_manifold` — материал `ss_aisi_304`
- `часть_lwir_boson_1024_boson_sx8_obektiv` — материал `7440-56-4`
- `часть_lwir_boson_1024_boson_sx8_fpa` — материал `7440-21-3`
- `часть_lwir_boson_1024_boson_sx8_plata_obrabotki` — материал `fr4`
- `часть_lwir_boson_1024_boson_sx8_zatvor_ffc` — материал `al_6061-t6`
- `часть_lwir_boson_1024_boson_sx8_korpus` — материал `al_6061-t6`
- `часть_lwir_boson_1024_boson_sx8_razemy` — материал `becu`
- `часть_marx_generator_bak_sf6` — материал `stal_st3`
- `часть_marx_generator_capacitors` — материал `12047-27-7`
- `часть_marx_generator_spark_gaps` — материал `oksid_alyuminiya`
- `часть_marx_generator_resistors` — материал `nichrome`
- `часть_marx_generator_output_terminal` — материал `7440-50-8`
- `часть_marx_generator_insulator` — материал `oksid_alyuminiya`
- `часть_mednyi_provod_zhila` — материал `7440-50-8`
- `часть_mednyi_provod_izolyatsiya` — материал `25036-53-7`
- `часть_memristornye_matritsy_crossbar` — материал `12055-23-1`
- `часть_memristornye_matritsy_word_drivers` — материал `7440-21-3`
- `часть_memristornye_matritsy_bit_sense` — материал `7440-21-3`
- `часть_memristornye_matritsy_adc` — материал `7440-21-3`
- `часть_memristornye_matritsy_controller` — материал `7440-21-3`
- `часть_mems-imu_mems_imu_giroskop_kristall` — материал `7440-21-3`
- `часть_mems-imu_mems_imu_akselerometr_kristall` — материал `7440-21-3`
- `часть_mems-imu_mems_imu_asic` — материал `7440-21-3`
- `часть_mems-imu_mems_imu_podlozhka_lga` — материал `fr4`
- `часть_mems-imu_mems_imu_korpus` — материал `kovar`
- `часть_mems-mikrofonov_mems_mikrofon_mems_chip` — материал `7440-21-3`
- `часть_mems-mikrofonov_mems_mikrofon_asic` — материал `7440-21-3`
- `часть_mems-mikrofonov_mems_mikrofon_korpus_lga` — материал `fr4`
- `часть_metalinza_metapoverhnostnyi_sloy` — материал `metapoverhnost`
- `часть_metalinza_steklyannaya_podlozhka` — материал `borosilikatnoe_steklo`
- `часть_metalinza_prosvetlyayushchee_pokrytie` — материал `7631-86-9`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami` — материал `7440-50-8`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory` — материал `7440-50-8`
- `часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery` — материал `ss_aisi_304`
- `часть_mikroreaktor_deleniya_fuel` — материал `karbon`
- `часть_mikroreaktor_deleniya_moderator` — материал `7782-42-5`
- `часть_mikroreaktor_deleniya_heat_exchanger` — материал `ss_316l`
- `часть_mikroreaktor_deleniya_control_rods` — материал `12069-32-8`
- `часть_mikroreaktor_deleniya_shielding` — материал `concrete_barite`
- `часть_mikroreaktor_deleniya_vessel` — материал `ss_316l`
- `часть_mikroreaktor_deleniya_coolant` — материал `7440-23-5`
- `часть_minigun_m134_stvolnyy_blok` — материал `steel_4150`
- `часть_minigun_m134_korpus` — материал `steel_4340`
- `часть_minigun_m134_rotor_s_zatvorami` — материал `steel_4340`
- `часть_minigun_m134_elektroprivod` — материал `7440-50-8`
- `часть_minigun_m134_delinker_mau201` — материал `al_6061-t6`
- `часть_mmrtg_isotope` — материал `12059-95-9`
- `часть_mmrtg_thermocouples` — материал `pbte_te1010`
- `часть_mmrtg_korpus_radiator` — материал `al_6061-t6`
- `часть_mmrtg_teploizolyaciya_i_upravlenie` — материал `7439-98-7`
- `часть_mmrtg_cold_side` — материал `al_6063-t5`
- `часть_mmrtg_hot_side` — материал `inconel_625`
- `часть_mmrtg_thermal_insulation` — материал `7631-86-9`
- `часть_mptm_engine` — материал `inconel_625`
- `часть_mptm_generator` — материал `7440-50-8`
- `часть_mptm_heat_exchanger` — материал `ss_316l`
- `часть_mptm_korpus_s_izolyaciei` — материал `stal_st3`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_fotopriemnyi_sloi_ingaas` — материал `22398-80-7`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_roic_kremnievyi` — материал `7440-21-3`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz` — материал `25068-38-6`
- `часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom` — материал `1344-28-1`
- `часть_mwir_2_fpu_insb_krt` — материал `7440-21-3`
- `часть_mwir_2_kriostat_dewar` — материал `ss_aisi_304`
- `часть_mwir_2_kriokuler_stirlinga` — материал `spring_steel`
- `часть_mwir_2_plata_obrabotki` — материал `fr4`
- `часть_mwir_2_germanievyi_obyektiv` — материал `7440-56-4`
- `часть_mwir_2_korpus` — материал `al_6061-t6`
- `часть_mwir_nbn_640_fpu_nbn` — материал `7440-21-3`
- `часть_mwir_nbn_640_kriostat` — материал `ss_aisi_304`
- `часть_mwir_nbn_640_mikrokriokuler` — материал `spring_steel`
- `часть_mwir_nbn_640_plata_elektroniki` — материал `fr4`
- `часть_mwir_nbn_640_germanievyi_obyektiv` — материал `7440-56-4`
- `часть_mwir_nbn_640_korpus` — материал `al_6061-t6`
- `часть_nasa_asc-e_srsc_heater_head` — материал `inconel_625`
- `часть_nasa_asc-e_srsc_regenerator` — материал `ss_316l`
- `часть_nasa_asc-e_srsc_cooler` — материал `al_6061-t6`
- `часть_nasa_asc-e_srsc_displacer_piston` — материал `inconel_718`
- `часть_nasa_asc-e_srsc_power_piston` — материал `inconel_718`
- `часть_nasa_asc-e_srsc_alternator` — материал `7440-50-8`
- `часть_ni-63_betavoltaik_4h-sic_isotope` — материал `ni-63`
- `часть_ni-63_betavoltaik_4h-sic_sic_diode` — материал `409-21-2`
- `часть_ni-63_betavoltaik_4h-sic_substrate` — материал `409-21-2`
- `часть_ni-63_betavoltaik_4h-sic_encapsulant` — материал `epoksid_epon_828_teta`
- `часть_ni-63_betavoltaik_4h-sic_case` — материал `ti-6al-4v`
- `часть_nvidia_jetson_orin_nano_memory` — материал `7440-21-3`
- `часть_nvidia_jetson_orin_nano_storage` — материал `fr4`
- `часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus` — материал `al_6061-t6`
- `часть_nvidia_jetson_orin_nano_pmic` — материал `epoksid_epon_828_teta`
- `часть_nvidia_jetson_orin_nano_wifi_bt` — материал `fr4`
- `часть_nvidia_jetson_orin_nano_heat_sink` — материал `al_6063-t5`
- `часть_nvidia_jetson_orin_nano_pcb` — материал `fr4`
- `часть_nvidia_jetson_orin_nano_enclosure` — материал `al_6061-t6`
- `часть_obd-ii_obd_ii_gnezdo_j1962` — материал `cuchr1zr`
- `часть_obd-ii_obd_ii_plata_s_transformerom_can` — материал `7440-21-3`
- `часть_obd-ii_obd_ii_korpus_kabel` — материал `32131-17-2`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_mednaya_opletka` — материал `7440-50-8`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` — материал `tedlar_pet`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_zashchitnaya_obmotka` — материал `25035-37-4`
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_nakonechniki` — материал `cuchr1zr`
- `часть_optovolokonnaya_shina_opticheskie_izluchateli` — материал `1303-00-0`
- `часть_optovolokonnaya_shina_fotopriemniki` — материал `ingaas`
- `часть_optovolokonnaya_shina_ekranirovannye_moduli` — материал `stal_st3`
- `часть_optovolokonnaya_shina_volokonnyi_trakt` — материал `14808-60-7`
- `часть_pcm_cell_array` — материал `gst`
- `часть_pcm_selector` — материал `gst`
- `часть_pcm_periphery` — материал `7440-21-3`
- `часть_pcm_io_interface` — материал `7440-21-3`
- `часть_pcm_controller` — материал `7440-21-3`
- `часть_perovskite_tandem_cells` — материал `7440-21-3`
- `часть_perovskite_tandem_front_glass` — материал `low_iron_glass`
- `часть_perovskite_tandem_backsheet` — материал `tedlar_pet`
- `часть_perovskite_tandem_frame` — материал `al_6063-t5`
- `часть_perovskite_tandem_junction_box` — материал `31694-16-3`
- `часть_perovskite_tandem_encapsulant` — материал `25038-71-5`
- `часть_pezo-mems_pezo_mems_piezostruktura_aln` — материал `24304-00-5`
- `часть_pezo-mems_pezo_mems_elektrody` — материал `7439-98-7`
- `часть_pezo-mems_pezo_mems_podlozhka_si` — материал `7440-21-3`
- `часть_pezo-mems_pezo_mems_korpus` — материал `fr4`
- `часть_pezo-sensor_pezo_sensor_kvarcevyi_element` — материал `14808-60-7`
- `часть_pezo-sensor_pezo_sensor_icp_predusilitel` — материал `fr4`
- `часть_pezo-sensor_pezo_sensor_korpus_316l` — материал `ss_316l`
- `часть_pezo-sensor_pezo_sensor_razem` — материал `stainless_steel_440c`
- `часть_pezoelektricheskie_mems_piezoplanka_pzt` — материал `12626-81-2`
- `часть_pezoelektricheskie_mems_kremnievye_membrany` — материал `7440-21-3`
- `часть_pezoelektricheskie_mems_korpus_lga` — материал `fr4`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_pzt_disk` — материал `12047-27-7`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_membrana` — материал `latun_c36000`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_korpus_rezonator` — материал `32131-17-2`
- `часть_pezoelektricheskii_gromkogovoritel_pezogromkogovoritel_vyvody_generator` — материал `7440-50-8`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_screw` — материал `steel_1045`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_nut` — материал `100cr6`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_dvigatel_ndfeb` — материал `ndfeb`
- `часть_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami_planetarnye_rolikovintovye_korpus_opory` — материал `al_6061-t6`
- `часть_pmut_massiv_membran` — материал `7440-21-3`
- `часть_pmut_podlozhka_si` — материал `7440-21-3`
- `часть_pmut_korpus_chip` — материал `fr4`
- `часть_polyimide_fpc_base_filmy` — материал `25036-53-7`
- `часть_polyimide_fpc_mednye_sloi` — материал `7440-50-8`
- `часть_polyimide_fpc_coverlay` — материал `25036-53-7`
- `часть_polyimide_fpc_kontakty_usiliteli` — материал `fr4`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_poristaya_vstavka_sic` — материал `sic_b4c_nanostrukturirovannyi_gibrid`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_korpus` — материал `ss_316l`
- `часть_poristyi_gazovyi_podshipnik_iz_sic_poristyi_gazovyi_podshipnik_obvyazka` — материал `ss_316l`
- `часть_povorotnoe_uplotnenie_korpus` — материал `ss_316l`
- `часть_povorotnoe_uplotnenie_val` — материал `steel_1045`
- `часть_povorotnoe_uplotnenie_mehanicheskie_uplotneniya` — материал `sic_b4c_nanostrukturirovannyi_gibrid`
- `часть_povorotnoe_uplotnenie_podshipniki` — материал `100cr6`
- `часть_quantum_cascade_laser_qcl_lazernyy_chip` — материал `22398-80-7`
- `часть_quantum_cascade_laser_qcl_hhl_korpus` — материал `w-ni-fe`
- `часть_quantum_cascade_laser_qcl_termoelektricheskiy_modul` — материал `1304-82-1`
- `часть_quantum_cascade_laser_qcl_kollimacionnaya_optika` — материал `1315-09-9`
- `часть_quantum_cascade_laser_qcl_plata_drayvera` — материал `fr4`
- `часть_quantum_cascade_laser_qcl_radiatornyy_korpus` — материал `al_6061-t6`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_mtj_stek` — материал `nife_gdc`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_kremnievaya_shina` — материал `7440-21-3`
- `часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie` — материал `1344-28-1`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_polukorpusa_s_klapanami` — материал `steel_1045`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_razryvnoi_uzel` — материал `steel_1045`
- `часть_razryvnye_mufty_iso_16028_razryvnye_mufty_trosy_vozvrata` — материал `stainless_steel_440c`
- `часть_reshetchatyi_karkas_obshivka` — материал `al_6061-t6`
- `часть_reshetchatyi_karkas_reshetka_reber` — материал `al_6061-t6`
- `часть_reshetchatyi_karkas_uzly_soedineniya` — материал `al_6061-t6`
- `часть_reversivnye_pelte_peltier_couples` — материал `1304-82-1`
- `часть_reversivnye_pelte_ceramic_top` — материал `oksid_alyuminiya`
- `часть_reversivnye_pelte_electrodes` — материал `7440-50-8`
- `часть_reversivnye_pelte_solder` — материал `splav_sn-pb`
- `часть_sensora_volnovogo_fronta_wfs40_matrica_cmos` — материал `7440-21-3`
- `часть_sensora_volnovogo_fronta_wfs40_mikrolinzovaya_reshotka` — материал `14808-60-7`
- `часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb` — материал `fr4`
- `часть_sensora_volnovogo_fronta_wfs40_korpus` — материал `al_6061-t6`
- `часть_sensora_volnovogo_fronta_wfs40_adapter_c_mount` — материал `al_6061-t6`
- `часть_sic_mosfet_die` — материал `409-21-2`
- `часть_sic_mosfet_lead_frame` — материал `7440-50-8`
- `часть_sic_mosfet_wire_bonds` — материал `al_bondwire`
- `часть_sic_mosfet_encapsulant` — материал `epotek_301-2`
- `часть_sic_mosfet_solder` — материал `splav_sn-pb`
- `часть_sic_mosfet_gate_terminal` — материал `al_bondwire`
- `часть_sot-mram_cell_array` — материал `coefeb_mgo`
- `часть_sot-mram_periphery` — материал `7440-21-3`
- `часть_sot-mram_sense_amplifiers` — материал `7440-21-3`
- `часть_sot-mram_row_decoders` — материал `7440-21-3`
- `часть_sot-mram_io_interface` — материал `7440-21-3`
- `часть_starlink_mini_fazirovannaya_reshetka` — материал `fr4`
- `часть_starlink_mini_sbc_catapult` — материал `7440-21-3`
- `часть_starlink_mini_modul_wifi_i_bpp` — материал `fr4`
- `часть_starlink_mini_korpus_radiator` — материал `al_6061-t6`
- `часть_stm32_kremnievyi_kristall` — материал `7440-21-3`
- `часть_stm32_ledfreim` — материал `cuchr1zr`
- `часть_stm32_bond_provoda` — материал `7440-22-4`
- `часть_stm32_epoksidnyi_kompauend` — материал `epoxy_molding`
- `часть_stm32h743_kristall_h7` — материал `7440-21-3`
- `часть_stm32h743_nositel_ledfreim_podlozhka` — материал `cuchr1zr`
- `часть_stm32h743_bond_mezhsoedineniya` — материал `al_bondwire`
- `часть_stm32h743_kompauend_termo` — материал `epoxy_molding`
- `часть_superkondensatory_electrode_pos` — материал `7440-44-0`
- `часть_superkondensatory_separator` — материал `9004-34-6`
- `часть_superkondensatory_electrolyte` — материал `acetonitrile_teabf4`
- `часть_superkondensatory_current_collector` — материал `7429-90-5`
- `часть_superkondensatory_terminal` — материал `al_6061-t6`
- `часть_superkondensatory_case` — материал `al_6061-t6`
- `часть_svintsovo-kislotnye_akb_anode` — материал `1309-60-0`
- `часть_svintsovo-kislotnye_akb_cathode` — материал `7439-92-1`
- `часть_svintsovo-kislotnye_akb_electrolyte` — материал `h2so4_aqueous`
- `часть_svintsovo-kislotnye_akb_separator` — материал `7631-86-9`
- `часть_svintsovo-kislotnye_akb_grid_pos` — материал `pb_sb_alloy`
- `часть_svintsovo-kislotnye_akb_case` — материал `9003-07-0`
- `часть_svintsovo-kislotnye_akb_terminal` — материал `latun_c36000`
- `часть_svobodnoporshnevoi_stirling_heater` — материал `inconel_718`
- `часть_svobodnoporshnevoi_stirling_regenerator` — материал `ss_316l`
- `часть_svobodnoporshnevoi_stirling_cooler` — материал `ss_aisi_304`
- `часть_svobodnoporshnevoi_stirling_piston` — материал `al_6061-t6`
- `часть_svobodnoporshnevoi_stirling_alternator` — материал `ndfeb`
- `часть_svobodnoporshnevoi_stirling_gas_spring` — материал `ss_aisi_304`
- `часть_tcp_polimernaya_nit` — материал `32131-17-2`
- `часть_tcp_provodnik_podogreva` — материал `nichrome`
- `часть_tcp_kontsevye_uzly` — материал `cuchr1zr`
- `часть_termoelektricheskii_postoyannyi_magnit_teg_modules` — материал `1304-82-1`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_hot` — материал `al_6061-t6`
- `часть_termoelektricheskii_postoyannyi_magnit_heat_sink_cold` — материал `al_6061-t6`
- `часть_termoelektricheskii_postoyannyi_magnit_clamping` — материал `ss_aisi_304`
- `часть_termoelektricheskii_postoyannyi_magnit_insulation` — материал `7631-86-9`
- `часть_termomoduli_pelte_peltier_couples` — материал `1304-82-1`
- `часть_termomoduli_pelte_ceramic_top` — материал `oksid_alyuminiya`
- `часть_termomoduli_pelte_electrodes` — материал `7440-50-8`
- `часть_termomoduli_pelte_solder` — материал `splav_sn-pb`
- `часть_termomoduli_pelte_wires` — материал `7440-50-8`
- `часть_tpv-lenty_emitter_ribbon` — материал `7440-33-7`
- `часть_tpv-lenty_pv_cells` — материал `ingaassb`
- `часть_tpv-lenty_reflector` — материал `al_6061-t6`
- `часть_tpv-lenty_cooling` — материал `7440-50-8`
- `часть_tpv_filter` — материал `7440-33-7`
- `часть_tpv_pv_cell` — материал `ingaas`
- `часть_tpv_opticheskii_filtr` — материал `7631-86-9`
- `часть_tpv_korpus_teplovoy_uzel` — материал `7782-42-5`
- `часть_tsa_motor_maxon` — материал `7440-50-8`
- `часть_tsa_strunnyi_paket_uhmwpe` — материал `9002-88-4`
- `часть_tsa_napryavlyayushchii_uzel` — материал `al_6061-t6`
- `часть_tverdooksidnyi_toplivnyi_element_anode` — материал `ni-ysz`
- `часть_tverdooksidnyi_toplivnyi_element_electrolyte` — материал `8ysz`
- `часть_tverdooksidnyi_toplivnyi_element_cathode` — материал `lsm_cathode`
- `часть_tverdooksidnyi_toplivnyi_element_interconnect` — материал `crofer_22_apu`
- `часть_tverdooksidnyi_toplivnyi_element_seal` — материал `glass_ceramic_bcas`
- `часть_tverdooksidnyi_toplivnyi_element_manifold` — материал `ss_aisi_304`
- `часть_tverdotelnye_akkumulyatory_anode` — материал `7782-42-5`
- `часть_tverdotelnye_akkumulyatory_cathode` — материал `lini_mn_co_o2`
- `часть_tverdotelnye_akkumulyatory_electrolyte` — материал `li7la3zr2o12`
- `часть_tverdotelnye_akkumulyatory_separator` — материал `25036-53-7`
- `часть_tverdotelnye_akkumulyatory_current_collector_cu` — материал `7440-50-8`
- `часть_tverdotelnye_akkumulyatory_current_collector_al` — материал `7429-90-5`
- `часть_tverdotelnye_akkumulyatory_case` — материал `al_6061-t6`
- `часть_tverdotelnyi_mmwave_radar_ars408_rf_plata_s_antennami` — материал `ptfe_microwave_substrate`
- `часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki` — материал `fr4`
- `часть_tverdotelnyi_mmwave_radar_ars408_perednyaya_kryshka_radom` — материал `pbt_gf30`
- `часть_tverdotelnyi_mmwave_radar_ars408_zadnyaya_kryshka_s_razemom` — материал `pbt_gf30`
- `часть_tverdotelnyi_mmwave_radar_ars408_kreplenie` — материал `al_6061-t6`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_nasosnyy_diod` — материал `1303-00-0`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_kristall_yb_kgw` — материал `yb_kgw_kristall`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_rezonatornaya_optika_sesam` — материал `14808-60-7`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_termoelektricheskaya_stabilizatsiya` — материал `1304-82-1`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya` — материал `fr4`
- `часть_ultrakorotkoimpulsnye_lazery_uspl_korpus` — материал `al_6061-t6`
- `часть_usb-c_usb_c_metallicheskie_shell` — материал `stainless_steel_440c`
- `часть_usb-c_usb_c_yazychok_s_kontaktami` — материал `cuchr1zr`
- `часть_usb-c_usb_c_nesushchaya_izolyaciya` — материал `tedlar_pet`
- `часть_usb-c_usb_c_krepiozh_lapy` — материал `stainless_steel_440c`
- `часть_vodorodnye_toplivnye_elementy_membrane` — материал `66796-30-3`
- `часть_vodorodnye_toplivnye_elementy_catalyst_anode` — материал `7440-06-4`
- `часть_vodorodnye_toplivnye_elementy_catalyst_cathode` — материал `7440-06-4`
- `часть_vodorodnye_toplivnye_elementy_gdl_anode` — материал `carbon_ptfe`
- `часть_vodorodnye_toplivnye_elementy_gdl_cathode` — материал `carbon_ptfe`
- `часть_vodorodnye_toplivnye_elementy_bipolar_plate` — материал `grafit_kompozit_bpp`
- `часть_vodorodnye_toplivnye_elementy_gasket` — материал `fkm-silikon`
- `часть_vodorodnye_toplivnye_elementy_end_plate` — материал `ti-6al-4v`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco` — материал `107539-20-8`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_magnitnyi_rotor` — материал `ndfeb`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_aksialnaya_podveska` — материал `100cr6`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element` — материал `107539-20-8`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet` — материал `ndfeb`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat` — материал `ss_aisi_304`
- `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft` — материал `ss_aisi_304`
- `часть_zeno_power_am-241_zeno_power_konstrukciya_s_teplootvodom` — материал `al_6061-t6`
- `часть_zeno_power_am-241_isotope` — материал `7440-06-4`
- `часть_zeno_power_am-241_thermocouples` — материал `7440-33-7`
- `часть_zeno_power_am-241_shielding` — материал `1304-82-1`
- `часть_zubchataya_mufta_oboima` — материал `stal_st3`
- `часть_zubchataya_mufta_vtulki` — материал `steel_1045`
- `часть_zubchataya_mufta_uplotneniya` — материал `fkm-silikon`
- `часть_zubchataya_mufta_krepezh` — материал `steel_1045`

## 7. Полный цикл по моделям

| Модель | Процент | Карточек ии | Статус цикла |
|---|---:|---:|---|
| `SkyNet-T1000` | — | 1 | канон (С2 — этап 2 алгоритма 14) |
| `SkyNet-T1001` | — | 1 | канон (С2 — этап 2 алгоритма 14) |
| `SkyNet-Aerostat` | 42% | 0 | в работе (С6) |
| `SkyNet-AerostatBomber` | 42% | 0 | в работе (С6) |
| `SkyNet-HKDrone` | 42% | 0 | в работе (С6) |
| `SkyNet-HKSubmarine` | 42% | 0 | в работе (С6) |
| `SkyNet-Hydrobot` | 42% | 0 | в работе (С6) |
| `SkyNet-MKSub` | 42% | 0 | в работе (С6) |
| `SkyNet-MKNaval` | 50% | 0 | в работе (С6) |
| `SkyNet-T1` | 50% | 0 | в работе (С6) |
| `SkyNet-T20` | 50% | 0 | в работе (С6) |
| `SkyNet-T200` | 50% | 0 | в работе (С6) |
| `SkyNet-T300` | 50% | 0 | в работе (С6) |
| `SkyNet-T400` | 50% | 0 | в работе (С6) |
| `SkyNet-T500` | 50% | 0 | в работе (С6) |
| `SkyNet-T600Early` | 50% | 0 | в работе (С6) |
| `SkyNet-T7T` | 50% | 0 | в работе (С6) |
| `SkyNet-MotoTerminator` | 56% | 0 | в работе (С6) |
| `SkyNet-T100Wheeled` | 56% | 0 | в работе (С6) |
| `SkyNet-T202` | 56% | 0 | в работе (С6) |
| `SkyNet-T204` | 56% | 0 | в работе (С6) |
| `SkyNet-Core` | 57% | 0 | в работе (С6) |
| `SkyNet-DefenseGrid` | 57% | 0 | в работе (С6) |
| `SkyNet-Turret` | 57% | 0 | в работе (С6) |
| `SkyNet-HKAerial` | 58% | 7 | в работе (С6) |
| `SkyNet-T3000` | 60% | 0 | в работе (С6) |
| `SkyNet-T5000` | 60% | 0 | в работе (С6) |
| `SkyNet-T70` | 60% | 0 | в работе (С6) |
| `SkyNet-T888` | 60% | 0 | в работе (С6) |
| `SkyNet-Cameron` | 70% | 8 | в работе (С6) |
| `SkyNet-HKTank` | 70% | 9 | в работе (С6) |
| `SkyNet-MarcusWright` | 70% | 8 | в работе (С6) |
| `SkyNet-Rev9` | 70% | 2 | в работе (С6) |
| `SkyNet-T600` | 70% | 6 | в работе (С6) |
| `SkyNet-T700` | 70% | 0 | в работе (С6) |
| `SkyNet-T900` | 70% | 0 | в работе (С6) |
| `SkyNet-T950` | 70% | 0 | в работе (С6) |
| `SkyNet-TRIP` | 70% | 0 | в работе (С6) |
| `SkyNet-TX` | 70% | 9 | в работе (С6) |
| `SkyNet-T800` | 80% | 10 | в работе (С6) |
| `SkyNet-T850` | 80% | 9 | в работе (С6) |
