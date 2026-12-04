#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 2026-12-04 (плоские изделия): справочник ИСТОРИЧЕСКИЙ — данные декомпозиции
# соответствуют структуре до уплощения зон изделий (migrate_ploskie_izdeliya.py);
# идентификаторы частей актуальны, пути — только как справочник.
"""Справочник полной декомпозиции изделий SkyNet (v1, 2026-11-29).

Содержимое:
  • REMAP_MAT — ремап ссылок B-BOM на канонические карточки материалы/
    (та же субстанция; правило F31 — псевдоним канонического материала).
  • REMAP_TEH — ремап ссылок технологии_частей на существующие технологии/.
  • BUDGETS_C — масс-бюджеты (доля_массы, Σ = 1.0000) для изделий корзины C:
    массы частей не бьются с массой изделия и доли карточек не самосогласованы.
    Бюджеты — инженерные оценки типового масс-распределения класса устройств;
    sourcing-массы (веб-верифицированные: конденсаторы Marx, изотопы РИТЭГ…)
    сохранены якорями, остаток закрыт корпусными/конструкционными частями.
"""

# ── Ремап материалов (ссылка в B-BOM → канонический файл материалы/) ──
REMAP_MAT = {
    "silicon_wafer": "si",                       # F31: канонический_id material_si
    "monocrystalline_si": "si",
    "silicon_carbide": "monokristallicheskogo_sic",
    "lithium_metal": "lithium",
    "ni63_metal": "ni-63",
    "pp_membrane": "pe_pp",                      # микропористая PP-мембрана (Celgard)
    "nafion_117": "nafion",
    "gst_chalcogenide": "gst",                   # Ge2Sb2Te5
    "bearing_steel_52100": "100cr6",             # AISI 52100 = 100Cr6
    "uo2_pellets": "uo2",
    "ybco_bulk": "ybco",
    "stainless_steel_304": "ss_aisi_304",
    "stainless_steel_316": "ss_316l",
    "pcm": "gst",                                # селектор фазовой памяти — GST
}

# ── Ремап технологий (ссылка в технологии_частей → существующая технология) ──
REMAP_TEH = {
    "stampovka": "shtampovka_listovaya",
    "stampovka_progressive": "shtampovka_listovaya",
    "magnetron_sputtering_tio2": "dc_magnetron_sputtering",
    "gaas_t_r_module_assembly": "bare-die_integration",   # сборка T/R-модулей = монтаж bare-die
    "lazer_rezka_i_svarka": "lbw",                        # лазерная сварка шин
}

# ── Масс-бюджеты корзины C: {id_изделия: {id_части: доля_массы}} ──
BUDGETS_C = {
    # электромагнитный ускоритель 1 МДж, M = 1000 кг: банк конденсаторов доминирует
    "izdelie_coilgun": {
        "часть_coilgun_capacitor_bank": 0.40,
        "часть_coilgun_housing": 0.27,
        "часть_coilgun_coil": 0.18,
        "часть_coilgun_barrel": 0.09,
        "часть_coilgun_switch": 0.05,
        "часть_coilgun_projectile": 0.01,
    },
    # M320: ствол+ресивер ~60 %, корпус 22 %
    "izdelie_granatomet_m320": {
        "часть_granatomet_m320_core": 0.60,
        "часть_granatomet_m320_housing": 0.22,
        "часть_granatomet_m320_mounting": 0.15,
        "часть_granatomet_m320_connectors": 0.03,
    },
    # Akida 2, M = 10 г (модуль LGA+плата): die/подложка/шарики — якоря расчёта по кристаллу
    "izdelie_brainchip_akida_2": {
        "часть_brainchip_akida_2_pcb": 0.5055,
        "часть_brainchip_akida_2_encapsulant": 0.30,
        "часть_brainchip_akida_2_thermal_spreader": 0.10,
        "часть_brainchip_akida_2_capacitors": 0.05,
        "часть_brainchip_akida_2_substrate": 0.0297,
        "часть_brainchip_akida_2_pins_balls": 0.0091,
        "часть_brainchip_akida_2_die": 0.0057,
    },
    # GR801 NOEL-V, M = 10 г: 10-частный модуль
    "izdelie_gr801_noel-v_risc-v": {
        "часть_gr801_noel-v_risc-v_pcb": 0.65,
        "часть_gr801_noel-v_risc-v_package": 0.20,
        "часть_gr801_noel-v_risc-v_substrate": 0.06,
        "часть_gr801_noel-v_risc-v_thermal_pad": 0.03,
        "часть_gr801_noel-v_risc-v_die": 0.015,
        "часть_gr801_noel-v_risc-v_capacitors": 0.011,
        "часть_gr801_noel-v_risc-v_crystal_osc": 0.01,
        "часть_gr801_noel-v_risc-v_flash": 0.008,
        "часть_gr801_noel-v_risc-v_sram": 0.008,
        "часть_gr801_noel-v_risc-v_pins": 0.008,
    },
    # HALVE, M = 10 г
    "izdelie_halve": {
        "часть_halve_pcb": 0.6603,
        "часть_halve_encapsulant": 0.15,
        "часть_halve_thermal_spreader": 0.064,
        "часть_halve_capacitors": 0.10,
        "часть_halve_substrate": 0.019,
        "часть_halve_pins_balls": 0.0048,
        "часть_halve_die": 0.0019,
    },
    # IBM NorthPole, M = 10 г: die 795 мм² ≈ 1.3 г
    "izdelie_ibm_northpole": {
        "часть_ibm_northpole_package": 0.30,
        "часть_ibm_northpole_thermal_spreader": 0.24,
        "часть_ibm_northpole_substrate": 0.22,
        "часть_ibm_northpole_die": 0.13,
        "часть_ibm_northpole_hbm": 0.10,
        "часть_ibm_northpole_capacitors": 0.01,
    },
    # Loihi 2, M = 10 г
    "izdelie_intel_loihi_2": {
        "часть_intel_loihi_2_pcb": 0.6653,
        "часть_intel_loihi_2_encapsulant": 0.25,
        "часть_intel_loihi_2_capacitors": 0.05,
        "часть_intel_loihi_2_thermal_spreader": 0.0145,
        "часть_intel_loihi_2_substrate": 0.0132,
        "часть_intel_loihi_2_die": 0.0036,
        "часть_intel_loihi_2_pins_balls": 0.0034,
    },
    # полиимидный FPC, M = 5 кг: лента (медь+полиимид) доминирует
    "izdelie_polyimide_fpc": {
        "часть_polyimide_fpc_core": 0.70,
        "часть_polyimide_fpc_connectors": 0.20,
        "часть_polyimide_fpc_housing": 0.06,
        "часть_polyimide_fpc_mounting": 0.04,
    },
    # SiC MOSFET TO-247, M = 3 г: компаунд и выводы
    "izdelie_sic_mosfet": {
        "часть_sic_mosfet_encapsulant": 0.42,
        "часть_sic_mosfet_lead_frame": 0.30,
        "часть_sic_mosfet_gate_terminal": 0.20,
        "часть_sic_mosfet_die": 0.06,
        "часть_sic_mosfet_wire_bonds": 0.01,
        "часть_sic_mosfet_solder": 0.01,
    },
    # SOT-MRAM кристалл, M = 3 г: функциональные блоки
    "izdelie_sot-mram": {
        "часть_sot-mram_cell_array": 0.35,
        "часть_sot-mram_periphery": 0.20,
        "часть_sot-mram_io_interface": 0.20,
        "часть_sot-mram_sense_amplifiers": 0.12,
        "часть_sot-mram_row_decoders": 0.13,
    },
    # STM32-модуль, M = 100 г: плата с МК доминирует
    "izdelie_stm32": {
        "часть_stm32_core": 0.45,
        "часть_stm32_housing": 0.25,
        "часть_stm32_connectors": 0.20,
        "часть_stm32_mounting": 0.10,
    },
    "izdelie_stm32h743": {
        "часть_stm32h743_core": 0.40,
        "часть_stm32h743_housing": 0.25,
        "часть_stm32h743_connectors": 0.20,
        "часть_stm32h743_mounting": 0.15,
    },
    # демпферы, M = 5 кг: эластомерный пакет
    "izdelie_elastomernyh_dempferah": {
        "часть_elastomernyh_dempferah_core": 0.55,
        "часть_elastomernyh_dempferah_housing": 0.25,
        "часть_elastomernyh_dempferah_mounting": 0.18,
        "часть_elastomernyh_dempferah_connectors": 0.02,
    },
    # решётчатый каркас, M = 50 кг: силовой набор + фитинги
    "izdelie_reshetchatyi_karkas": {
        "часть_reshetchatyi_karkas_core": 0.55,
        "часть_reshetchatyi_karkas_mounting": 0.30,
        "часть_reshetchatyi_karkas_housing": 0.10,
        "часть_reshetchatyi_karkas_connectors": 0.05,
    },
    # актуаторы/приводы (M = 1 кг): активный элемент ~55–60 %
    "izdelie_3d-pechatnye_dea": {
        "часть_3d-pechatnye_dea_core": 0.60,
        "часть_3d-pechatnye_dea_mounting": 0.20,
        "часть_3d-pechatnye_dea_housing": 0.15,
        "часть_3d-pechatnye_dea_connectors": 0.05,
    },
    "izdelie_apa": {
        "часть_apa_core": 0.55,
        "часть_apa_mounting": 0.20,
        "часть_apa_housing": 0.20,
        "часть_apa_connectors": 0.05,
    },
    "izdelie_dea": {
        "часть_dea_core": 0.50,
        "часть_dea_housing": 0.25,
        "часть_dea_mounting": 0.15,
        "часть_dea_connectors": 0.10,
    },
    "izdelie_elektroflyuidnye_volokna_mit": {
        "часть_elektroflyuidnye_volokna_mit_core": 0.55,
        "часть_elektroflyuidnye_volokna_mit_mounting": 0.25,
        "часть_elektroflyuidnye_volokna_mit_housing": 0.15,
        "часть_elektroflyuidnye_volokna_mit_connectors": 0.05,
    },
    "izdelie_hasel": {
        "часть_hasel_core": 0.60,
        "часть_hasel_mounting": 0.20,
        "часть_hasel_housing": 0.15,
        "часть_hasel_connectors": 0.05,
    },
    "izdelie_ipmc": {
        "часть_ipmc_core": 0.60,
        "часть_ipmc_mounting": 0.20,
        "часть_ipmc_housing": 0.15,
        "часть_ipmc_connectors": 0.05,
    },
    "izdelie_pezoelektricheskii_gromkogovoritel": {
        "часть_pezoelektricheskii_gromkogovoritel_core": 0.55,
        "часть_pezoelektricheskii_gromkogovoritel_housing": 0.20,
        "часть_pezoelektricheskii_gromkogovoritel_mounting": 0.15,
        "часть_pezoelektricheskii_gromkogovoritel_connectors": 0.10,
    },
    "izdelie_tcp": {
        "часть_tcp_core": 0.60,
        "часть_tcp_mounting": 0.20,
        "часть_tcp_housing": 0.15,
        "часть_tcp_connectors": 0.05,
    },
    # порошковая муфта, M = 5 кг: корпус закрывает бюджет
    "izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza": {
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_housing": 0.32,
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_rotor": 0.20,
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_stator": 0.20,
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_coil": 0.16,
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_powder": 0.06,
        "часть_elektromagnitnye_poroshkovye_mufty_i_tormoza_bearings": 0.06,
    },
    # ВТСП-подшипник, M = 10 кг: криостат доминирует
    "izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik": {
        "часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_cryostat": 0.35,
        "часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_magnet": 0.30,
        "часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_housing": 0.18,
        "часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_shaft": 0.12,
        "часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_hts_element": 0.05,
    },
    # сенсорные/оптические модули, M = 0.5 кг
    "izdelie_akusticheskaya_linza": {
        "часть_akusticheskaya_linza_core": 0.50,
        "часть_akusticheskaya_linza_housing": 0.35,
        "часть_akusticheskaya_linza_mounting": 0.10,
        "часть_akusticheskaya_linza_connectors": 0.05,
    },
    "izdelie_cw-lazer": {
        "часть_cw-lazer_core": 0.55,
        "часть_cw-lazer_housing": 0.30,
        "часть_cw-lazer_mounting": 0.10,
        "часть_cw-lazer_connectors": 0.05,
    },
    "izdelie_dielektricheskie_elastomernye_datchiki": {
        "часть_dielektricheskie_elastomernye_datchiki_core": 0.50,
        "часть_dielektricheskie_elastomernye_datchiki_mounting": 0.25,
        "часть_dielektricheskie_elastomernye_datchiki_housing": 0.15,
        "часть_dielektricheskie_elastomernye_datchiki_connectors": 0.10,
    },
    "izdelie_dvs": {
        "часть_dvs_core": 0.55,
        "часть_dvs_housing": 0.25,
        "часть_dvs_mounting": 0.12,
        "часть_dvs_connectors": 0.08,
    },
    "izdelie_eo_ir_kamera": {
        "часть_eo_ir_kamera_core": 0.45,
        "часть_eo_ir_kamera_housing": 0.35,
        "часть_eo_ir_kamera_mounting": 0.12,
        "часть_eo_ir_kamera_connectors": 0.08,
    },
    "izdelie_event_cameras": {
        "часть_event_cameras_core": 0.40,
        "часть_event_cameras_housing": 0.35,
        "часть_event_cameras_mounting": 0.15,
        "часть_event_cameras_connectors": 0.10,
    },
    "izdelie_ferritovye_klinya_na_kabelyah_sensorov": {
        "часть_ferritovye_klinya_na_kabelyah_sensorov_core": 0.60,
        "часть_ferritovye_klinya_na_kabelyah_sensorov_housing": 0.15,
        "часть_ferritovye_klinya_na_kabelyah_sensorov_mounting": 0.15,
        "часть_ferritovye_klinya_na_kabelyah_sensorov_connectors": 0.10,
    },
    "izdelie_flir": {
        "часть_flir_housing": 0.40,
        "часть_flir_core": 0.35,
        "часть_flir_mounting": 0.15,
        "часть_flir_connectors": 0.10,
    },
    "izdelie_flir_boson_640": {
        "часть_flir_boson_640_housing": 0.45,
        "часть_flir_boson_640_core": 0.30,
        "часть_flir_boson_640_mounting": 0.15,
        "часть_flir_boson_640_connectors": 0.10,
    },
    "izdelie_flir_lwir_2": {
        "часть_flir_lwir_2_housing": 0.40,
        "часть_flir_lwir_2_core": 0.35,
        "часть_flir_lwir_2_mounting": 0.15,
        "часть_flir_lwir_2_connectors": 0.10,
    },
    # IPG YLS-ECO, M = 380 кг: резонатор+БП, корпус, водоохлаждение
    "izdelie_ipg_yls-eco": {
        "часть_ipg_yls-eco_core": 0.45,
        "часть_ipg_yls-eco_housing": 0.35,
        "часть_ipg_yls-eco_mounting": 0.15,
        "часть_ipg_yls-eco_connectors": 0.05,
    },
    "izdelie_lidar_robosense_ac1": {
        "часть_lidar_robosense_ac1_core": 0.45,
        "часть_lidar_robosense_ac1_housing": 0.35,
        "часть_lidar_robosense_ac1_mounting": 0.12,
        "часть_lidar_robosense_ac1_connectors": 0.08,
    },
    "izdelie_mems-imu": {
        "часть_mems-imu_housing": 0.45,
        "часть_mems-imu_core": 0.30,
        "часть_mems-imu_mounting": 0.15,
        "часть_mems-imu_connectors": 0.10,
    },
    "izdelie_mems-mikrofonov": {
        "часть_mems-mikrofonov_housing": 0.45,
        "часть_mems-mikrofonov_core": 0.25,
        "часть_mems-mikrofonov_connectors": 0.15,
        "часть_mems-mikrofonov_mounting": 0.15,
    },
    "izdelie_metalinza": {
        "часть_metalinza_housing": 0.45,
        "часть_metalinza_core": 0.30,
        "часть_metalinza_connectors": 0.10,
        "часть_metalinza_mounting": 0.15,
    },
    "izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom": {
        "часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_core": 0.40,
        "часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_housing": 0.38,
        "часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_mounting": 0.14,
        "часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_connectors": 0.08,
    },
    "izdelie_pezo-mems": {
        "часть_pezo-mems_housing": 0.45,
        "часть_pezo-mems_core": 0.25,
        "часть_pezo-mems_connectors": 0.15,
        "часть_pezo-mems_mounting": 0.15,
    },
    "izdelie_pezo-sensor": {
        "часть_pezo-sensor_housing": 0.45,
        "часть_pezo-sensor_core": 0.30,
        "часть_pezo-sensor_connectors": 0.10,
        "часть_pezo-sensor_mounting": 0.15,
    },
    "izdelie_pezoelektricheskie_mems": {
        "часть_pezoelektricheskie_mems_housing": 0.45,
        "часть_pezoelektricheskie_mems_core": 0.25,
        "часть_pezoelektricheskie_mems_connectors": 0.15,
        "часть_pezoelektricheskie_mems_mounting": 0.15,
    },
    "izdelie_pmut": {
        "часть_pmut_housing": 0.45,
        "часть_pmut_core": 0.25,
        "часть_pmut_connectors": 0.15,
        "часть_pmut_mounting": 0.15,
    },
    "izdelie_quantum_cascade_laser": {
        "часть_quantum_cascade_laser_core": 0.40,
        "часть_quantum_cascade_laser_housing": 0.35,
        "часть_quantum_cascade_laser_mounting": 0.15,
        "часть_quantum_cascade_laser_connectors": 0.10,
    },
    "izdelie_sensora_volnovogo_fronta": {
        "часть_sensora_volnovogo_fronta_core": 0.45,
        "часть_sensora_volnovogo_fronta_housing": 0.35,
        "часть_sensora_volnovogo_fronta_mounting": 0.12,
        "часть_sensora_volnovogo_fronta_connectors": 0.08,
    },
    "izdelie_tverdotelnyi_mmwave_radar": {
        "часть_tverdotelnyi_mmwave_radar_housing": 0.45,
        "часть_tverdotelnyi_mmwave_radar_core": 0.30,
        "часть_tverdotelnyi_mmwave_radar_mounting": 0.15,
        "часть_tverdotelnyi_mmwave_radar_connectors": 0.10,
    },
    # тепловая трубка, M = 0.5 кг: медная труба с фитилем
    "izdelie_kapillyarnaya_teplovaya_trubka": {
        "часть_kapillyarnaya_teplovaya_trubka_core": 0.70,
        "часть_kapillyarnaya_teplovaya_trubka_housing": 0.10,
        "часть_kapillyarnaya_teplovaya_trubka_mounting": 0.12,
        "часть_kapillyarnaya_teplovaya_trubka_connectors": 0.08,
    },
    # реверсивный Пельтье, M = 50 г
    "izdelie_reversivnye_pelte": {
        "часть_reversivnye_pelte_peltier_couples": 0.40,
        "часть_reversivnye_pelte_ceramic_top": 0.28,
        "часть_reversivnye_pelte_electrodes": 0.16,
        "часть_reversivnye_pelte_solder": 0.16,
    },
    # суперконденсатор, M = 0.5 кг: электроды + коллекторы
    "izdelie_superkondensatory": {
        "часть_superkondensatory_electrode_pos": 0.30,
        "часть_superkondensatory_current_collector": 0.20,
        "часть_superkondensatory_electrolyte": 0.18,
        "часть_superkondensatory_case": 0.18,
        "часть_superkondensatory_separator": 0.06,
        "часть_superkondensatory_terminal": 0.08,
    },
    # свинцово-кислотная АКБ, M = 15 кг: свинец ~60 %, электролит ~20 %
    "izdelie_svintsovo-kislotnye_akb": {
        "часть_svintsovo-kislotnye_akb_grid_pos": 0.25,
        "часть_svintsovo-kislotnye_akb_anode": 0.18,
        "часть_svintsovo-kislotnye_akb_electrolyte": 0.20,
        "часть_svintsovo-kislotnye_akb_cathode": 0.17,
        "часть_svintsovo-kislotnye_akb_case": 0.16,
        "часть_svintsovo-kislotnye_akb_separator": 0.02,
        "часть_svintsovo-kislotnye_akb_terminal": 0.02,
    },
    # твёрдотельный Li-аккумулятор, M = 0.5 кг
    "izdelie_tverdotelnye_akkumulyatory": {
        "часть_tverdotelnye_akkumulyatory_cathode": 0.32,
        "часть_tverdotelnye_akkumulyatory_anode": 0.20,
        "часть_tverdotelnye_akkumulyatory_case": 0.18,
        "часть_tverdotelnye_akkumulyatory_electrolyte": 0.10,
        "часть_tverdotelnye_akkumulyatory_current_collector_cu": 0.08,
        "часть_tverdotelnye_akkumulyatory_current_collector_al": 0.08,
        "часть_tverdotelnye_akkumulyatory_separator": 0.04,
    },
    # Iridium SBD-модем, M = 0.5 кг
    "izdelie_iridium_sbd": {
        "часть_iridium_sbd_housing": 0.40,
        "часть_iridium_sbd_core": 0.35,
        "часть_iridium_sbd_mounting": 0.15,
        "часть_iridium_sbd_connectors": 0.10,
    },
    # радиационно-стойкий TMR, M = 100 г
    "izdelie_radiatsionno-stoikii_neiromorfnyi_tmr": {
        "часть_radiatsionno-stoikii_neiromorfnyi_tmr_core": 0.40,
        "часть_radiatsionno-stoikii_neiromorfnyi_tmr_housing": 0.30,
        "часть_radiatsionno-stoikii_neiromorfnyi_tmr_connectors": 0.15,
        "часть_radiatsionno-stoikii_neiromorfnyi_tmr_mounting": 0.15,
    },
    # Starlink Mini, M = 1.16 кг: ФАР+плата ~40 %
    "izdelie_starlink_mini": {
        "часть_starlink_mini_core": 0.40,
        "часть_starlink_mini_housing": 0.35,
        "часть_starlink_mini_mounting": 0.17,
        "часть_starlink_mini_connectors": 0.08,
    },
    # 3D SiC тритий-бетавольтаик, M = 3 г
    "izdelie_3d_sic-mikropillarnyi_tritii-betavoltaik": {
        "часть_3d_sic-mikropillarnyi_tritii-betavoltaik_micropillars": 0.35,
        "часть_3d_sic-mikropillarnyi_tritii-betavoltaik_case": 0.25,
        "часть_3d_sic-mikropillarnyi_tritii-betavoltaik_substrate": 0.25,
        "часть_3d_sic-mikropillarnyi_tritii-betavoltaik_isotope": 0.15,
    },
    # ASRG, M = 24 кг
    "izdelie_asrg": {
        "часть_asrg_housing": 0.35,
        "часть_asrg_isotope": 0.17,
        "часть_asrg_piston": 0.13,
        "часть_asrg_alternator": 0.12,
        "часть_asrg_heater_head": 0.11,
        "часть_asrg_cooler": 0.09,
        "часть_asrg_regenerator": 0.03,
    },
    # бетавольтаик, M = 50 г: Ti-корпус доминирует
    "izdelie_betavoltaiki": {
        "часть_betavoltaiki_case": 0.42,
        "часть_betavoltaiki_semiconductor": 0.30,
        "часть_betavoltaiki_encapsulant": 0.14,
        "часть_betavoltaiki_isotope": 0.08,
        "часть_betavoltaiki_terminal": 0.06,
    },
    # Marx, M = 500 кг: sourcing-массы сохранены якорями, бак-корпус закрывает
    "izdelie_marx_generator": {
        "часть_marx_generator_housing": 0.6028,
        "часть_marx_generator_capacitors": 0.2,
        "часть_marx_generator_spark_gaps": 0.1,
        "часть_marx_generator_resistors": 0.04,
        "часть_marx_generator_insulator": 0.037,
        "часть_marx_generator_output_terminal": 0.0202,
    },
    # микрореактор, M = 10 т: биологическая защита доминирует
    "izdelie_mikroreaktor_deleniya": {
        "часть_mikroreaktor_deleniya_shielding": 0.6277,
        "часть_mikroreaktor_deleniya_vessel": 0.22,
        "часть_mikroreaktor_deleniya_heat_exchanger": 0.06,
        "часть_mikroreaktor_deleniya_coolant": 0.05,
        "часть_mikroreaktor_deleniya_moderator": 0.025,
        "часть_mikroreaktor_deleniya_control_rods": 0.012,
        "часть_mikroreaktor_deleniya_fuel": 0.0053,
    },
    # MMRTG, M = 45 кг: корпус/aeroshell ~60 %
    "izdelie_mmrtg": {
        "часть_mmrtg_housing": 0.60,
        "часть_mmrtg_isotope": 0.11,
        "часть_mmrtg_thermocouples": 0.09,
        "часть_mmrtg_cold_side": 0.08,
        "часть_mmrtg_hot_side": 0.06,
        "часть_mmrtg_thermal_insulation": 0.055,
        "часть_mmrtg_connector": 0.005,
    },
    # микроТЭЦ, M = 10 кг
    "izdelie_mptm": {
        "часть_mptm_engine": 0.35,
        "часть_mptm_generator": 0.25,
        "часть_mptm_heat_exchanger": 0.20,
        "часть_mptm_housing": 0.15,
        "часть_mptm_controls": 0.05,
    },
    # перовскитный тандем-модуль, M = 10 кг: стекло+рама
    "izdelie_perovskite_tandem": {
        "часть_perovskite_tandem_front_glass": 0.55,
        "часть_perovskite_tandem_frame": 0.20,
        "часть_perovskite_tandem_backsheet": 0.09,
        "часть_perovskite_tandem_encapsulant": 0.08,
        "часть_perovskite_tandem_cells": 0.06,
        "часть_perovskite_tandem_junction_box": 0.02,
    },
    # свободнопоршневой Стирлинг, M = 10 кг: корпусная полость закрывает
    "izdelie_svobodnoporshnevoi_stirling": {
        "часть_svobodnoporshnevoi_stirling_gas_spring": 0.30,
        "часть_svobodnoporshnevoi_stirling_heater": 0.22,
        "часть_svobodnoporshnevoi_stirling_alternator": 0.18,
        "часть_svobodnoporshnevoi_stirling_cooler": 0.12,
        "часть_svobodnoporshnevoi_stirling_piston": 0.12,
        "часть_svobodnoporshnevoi_stirling_regenerator": 0.06,
    },
    # TPV, M = 1 кг
    "izdelie_tpv": {
        "часть_tpv_housing": 0.28,
        "часть_tpv_heat_source": 0.20,
        "часть_tpv_emitter": 0.15,
        "часть_tpv_pv_cell": 0.15,
        "часть_tpv_cooling": 0.12,
        "часть_tpv_filter": 0.10,
    },
    # TPV-ленты, M = 0.3 кг
    "izdelie_tpv-lenty": {
        "часть_tpv-lenty_reflector": 0.30,
        "часть_tpv-lenty_pv_cells": 0.30,
        "часть_tpv-lenty_emitter_ribbon": 0.20,
        "часть_tpv-lenty_cooling": 0.20,
    },
    # SOFC, M = 5 кг: интерконнекты и манифольд
    "izdelie_tverdooksidnyi_toplivnyi_element": {
        "часть_tverdooksidnyi_toplivnyi_element_interconnect": 0.25,
        "часть_tverdooksidnyi_toplivnyi_element_manifold": 0.36,
        "часть_tverdooksidnyi_toplivnyi_element_anode": 0.22,
        "часть_tverdooksidnyi_toplivnyi_element_cathode": 0.10,
        "часть_tverdooksidnyi_toplivnyi_element_seal": 0.04,
        "часть_tverdooksidnyi_toplivnyi_element_electrolyte": 0.03,
    },
    # PEMFC, M = 25 кг: биполярные пластины доминируют
    "izdelie_vodorodnye_toplivnye_elementy": {
        "часть_vodorodnye_toplivnye_elementy_bipolar_plate": 0.597,
        "часть_vodorodnye_toplivnye_elementy_end_plate": 0.30,
        "часть_vodorodnye_toplivnye_elementy_membrane": 0.025,
        "часть_vodorodnye_toplivnye_elementy_gdl_anode": 0.025,
        "часть_vodorodnye_toplivnye_elementy_gdl_cathode": 0.025,
        "часть_vodorodnye_toplivnye_elementy_gasket": 0.02,
        "часть_vodorodnye_toplivnye_elementy_catalyst_anode": 0.004,
        "часть_vodorodnye_toplivnye_elementy_catalyst_cathode": 0.004,
    },
    # Zeno Power Am-241, M = 2 кг: вольфрамовое экранирование
    "izdelie_zeno_power_am-241": {
        "часть_zeno_power_am-241_shielding": 0.50,
        "часть_zeno_power_am-241_thermocouples": 0.20,
        "часть_zeno_power_am-241_housing": 0.20,
        "часть_zeno_power_am-241_isotope": 0.10,
    },
    # Jetson Orin Nano, M = 130 г: радиатор доминирует
    "izdelie_nvidia_jetson_orin_nano": {
        "часть_nvidia_jetson_orin_nano_heat_sink": 0.32,
        "часть_nvidia_jetson_orin_nano_pcb": 0.20,
        "часть_nvidia_jetson_orin_nano_soc": 0.10,
        "часть_nvidia_jetson_orin_nano_enclosure": 0.10,
        "часть_nvidia_jetson_orin_nano_memory": 0.08,
        "часть_nvidia_jetson_orin_nano_pmic": 0.06,
        "часть_nvidia_jetson_orin_nano_storage": 0.05,
        "часть_nvidia_jetson_orin_nano_connectors": 0.05,
        "часть_nvidia_jetson_orin_nano_wifi_bt": 0.04,
    },
    # Ni-63/4H-SiC Widetronix, M = 10 г
    "izdelie_ni-63_betavoltaik_4h-sic": {
        "часть_ni-63_betavoltaik_4h-sic_sic_diode": 0.30,
        "часть_ni-63_betavoltaik_4h-sic_case": 0.30,
        "часть_ni-63_betavoltaik_4h-sic_encapsulant": 0.20,
        "часть_ni-63_betavoltaik_4h-sic_substrate": 0.14,
        "часть_ni-63_betavoltaik_4h-sic_isotope": 0.06,
    },
    # медный провод Cu-ETP, M = 1 кг: жила + эмалевая изоляция
    "izdelie_mednyi_provod": {
        "часть_mednyi_provod_zhila": 0.88,
        "часть_mednyi_provod_izolyatsiya": 0.12,
    },
}

# ── Суффиксы «мягких» (конструкционных) частей — закрывают масс-бюджет ──
SOFT_SUFFIXES = ("housing", "case", "mounting", "frame", "enclosure",
                 "shielding", "vessel", "gas_spring", "manifold", "housing")
