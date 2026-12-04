<!-- skynet-tracker:9 — полный список проблемных файлов -->

# Трекер 9 — ИИ-улучшения изделий: подбор альтернатив (поле «альтернативы» материалов → очередь кандидатов)

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-04 04:16:46 UTC

Изделий (тип: изделие): **190**; с кандидатами: **52**; материалов с полем «альтернативы»: **25** из 253; кандидатов: **128**; обёрток §12.7 изделий: **2**.

## 1. Поле «альтернативы» в карточках материалов

- `реальные данные/материалы/10028-17-8.md` — 2: `ni-63`, `am241_oxide`
- `реальные данные/материалы/1344-28-1.md` — 3: `sapfir_ar`, `aln`, `beo`
- `реальные данные/материалы/24937-78-8.md` — 1: `tedlar_pet`
- `реальные данные/материалы/25068-38-6.md` — 1: `bt_resin`
- `реальные данные/материалы/7440-44-0.md` — 2: `carbon_black`, `graphite`
- `реальные данные/материалы/agm_steklovolokno.md` — 1: `pp_membrane`
- `реальные данные/материалы/al_bondwire.md` — 1: `aluminum`
- `реальные данные/материалы/aluminum_1100.md` — 2: `aluminum`, `al_6061-t6`
- `реальные данные/материалы/am241_oxide.md` — 4: `dioksid_plutoniya-238`, `pu-238`, `ni-63`, `sr-90`
- `реальные данные/материалы/bt_abf_substrate.md` — 1: `fr4`
- `реальные данные/материалы/carbon_ptfe.md` — 3: `ptfe`, `carbon_black`, `carbon_paper`
- `реальные данные/материалы/cast_iron.md` — 2: `steel_1045`, `steel_track`
- `реальные данные/материалы/ceramic_mlcc.md` — 1: `batio3`
- `реальные данные/материалы/emc_underfill.md` — 2: `epoxy_molding`, `epotek_301-2`
- `реальные данные/материалы/epoksid_epon_828_teta.md` — 1: `epoxy`
- `реальные данные/материалы/epotek_301-2.md` — 2: `emc_underfill`, `epoksid_epon_828_teta`
- `реальные данные/материалы/epoxy_molding.md` — 1: `epoxy`
- `реальные данные/материалы/fr4.md` — 2: `bt_resin`, `stekloplastik`
- `реальные данные/материалы/ionogel.md` — 1: `ionnaya_zhidkost_emim_tfsi`
- `реальные данные/материалы/karbon.md` — 3: `cnt`, `carbon_black`, `e-steklo`
- `реальные данные/материалы/koh_aqueous.md` — 3: `h2so4_aqueous`, `tebabf4_acn`, `acetonitrile_teabf4`
- `реальные данные/материалы/lipf6_ec_dmc.md` — 2: `acetonitrile_teabf4`, `tebabf4_acn`
- `реальные данные/материалы/low_iron_glass.md` — 1: `tedlar_pet`
- `реальные данные/материалы/pu-238.md` — 2: `12059-95-9`, `14596-10-2`
- `реальные данные/материалы/titanium_alloy.md` — 3: `al_6061-t6`, `ss_316l`, `inconel_718`

Очередь заполнения — материалов без поля: **228** (приоритет — использований в BOM изделий: чем больше изделий применяют материал, тем раньше заполнение даёт кандидатов):

- `al_6061-t6` (`реальные данные/материалы/al_6061-t6.md`) — использований в BOM: 68
- `7440-21-3` (`реальные данные/материалы/7440-21-3.md`) — использований в BOM: 52
- `7440-50-8` (`реальные данные/материалы/7440-50-8.md`) — использований в BOM: 44
- `ss_aisi_304` (`реальные данные/материалы/ss_aisi_304.md`) — использований в BOM: 19
- `stal_st3` (`реальные данные/материалы/stal_st3.md`) — использований в BOM: 16
- `ss_316l` (`реальные данные/материалы/ss_316l.md`) — использований в BOM: 12
- `steel_1045` (`реальные данные/материалы/steel_1045.md`) — использований в BOM: 11
- `12047-27-7` (`реальные данные/материалы/12047-27-7.md`) — использований в BOM: 8
- `32131-17-2` (`реальные данные/материалы/32131-17-2.md`) — использований в BOM: 8
- `409-21-2` (`реальные данные/материалы/409-21-2.md`) — использований в BOM: 8
- `1304-82-1` (`реальные данные/материалы/1304-82-1.md`) — использований в BOM: 7
- `copper_alloy` (`реальные данные/материалы/copper_alloy.md`) — использований в BOM: 7
- `splav_sn-pb` (`реальные данные/материалы/splav_sn-pb.md`) — использований в BOM: 7
- `14808-60-7` (`реальные данные/материалы/14808-60-7.md`) — использований в BOM: 6
- `7440-56-4` (`реальные данные/материалы/7440-56-4.md`) — использований в BOM: 6
- `becu` (`реальные данные/материалы/becu.md`) — использований в BOM: 6
- `ndfeb` (`реальные данные/материалы/ndfeb.md`) — использований в BOM: 6
- `spring_steel` (`реальные данные/материалы/spring_steel.md`) — использований в BOM: 6
- `25036-53-7` (`реальные данные/материалы/25036-53-7.md`) — использований в BOM: 5
- `7631-86-9` (`реальные данные/материалы/7631-86-9.md`) — использований в BOM: 5
- `stainless_steel_440c` (`реальные данные/материалы/stainless_steel_440c.md`) — использований в BOM: 5
- `ti-6al-4v` (`реальные данные/материалы/ti-6al-4v.md`) — использований в BOM: 5
- `7440-06-4` (`реальные данные/материалы/7440-06-4.md`) — использований в BOM: 4
- `7440-33-7` (`реальные данные/материалы/7440-33-7.md`) — использований в BOM: 4
- `inconel_625` (`реальные данные/материалы/inconel_625.md`) — использований в BOM: 4
- `inconel_718` (`реальные данные/материалы/inconel_718.md`) — использований в BOM: 4
- `latun_c36000` (`реальные данные/материалы/latun_c36000.md`) — использований в BOM: 4
- `oksid_alyuminiya` (`реальные данные/материалы/oksid_alyuminiya.md`) — использований в BOM: 4
- `silikon_40_50_shore_a` (`реальные данные/материалы/silikon_40_50_shore_a.md`) — использований в BOM: 4
- `100cr6` (`реальные данные/материалы/100cr6.md`) — использований в BOM: 3
- `107539-20-8` (`реальные данные/материалы/107539-20-8.md`) — использований в BOM: 3
- `1303-00-0` (`реальные данные/материалы/1303-00-0.md`) — использований в BOM: 3
- `1333-86-4` (`реальные данные/материалы/1333-86-4.md`) — использований в BOM: 3
- `7429-90-5` (`реальные данные/материалы/7429-90-5.md`) — использований в BOM: 3
- `7782-42-5` (`реальные данные/материалы/7782-42-5.md`) — использований в BOM: 3
- `9002-84-0` (`реальные данные/материалы/9002-84-0.md`) — использований в BOM: 3
- `aramid` (`реальные данные/материалы/aramid.md`) — использований в BOM: 3
- `ni-63` (`реальные данные/материалы/ni-63.md`) — использований в BOM: 3
- `tedlar_pet` (`реальные данные/материалы/tedlar_pet.md`) — использований в BOM: 3
- `12626-81-2` (`реальные данные/материалы/12626-81-2.md`) — использований в BOM: 2
- `22398-80-7` (`реальные данные/материалы/22398-80-7.md`) — использований в BOM: 2
- `66796-30-3` (`реальные данные/материалы/66796-30-3.md`) — использований в BOM: 2
- `7439-98-7` (`реальные данные/материалы/7439-98-7.md`) — использований в BOM: 2
- `8ysz` (`реальные данные/материалы/8ysz.md`) — использований в BOM: 2
- `al_6063-t5` (`реальные данные/материалы/al_6063-t5.md`) — использований в BOM: 2
- `algaas` (`реальные данные/материалы/algaas.md`) — использований в BOM: 2
- `crofer_22_apu` (`реальные данные/материалы/crofer_22_apu.md`) — использований в BOM: 2
- `elastomernaya_matritsa` (`реальные данные/материалы/elastomernaya_matritsa.md`) — использований в BOM: 2
- `electrical_steel` (`реальные данные/материалы/electrical_steel.md`) — использований в BOM: 2
- `fkm-silikon` (`реальные данные/материалы/fkm-silikon.md`) — использований в BOM: 2
- `glass_ceramic_bcas` (`реальные данные/материалы/glass_ceramic_bcas.md`) — использований в BOM: 2
- `gst` (`реальные данные/материалы/gst.md`) — использований в BOM: 2
- `ingaas` (`реальные данные/материалы/ingaas.md`) — использований в BOM: 2
- `lsm_cathode` (`реальные данные/материалы/lsm_cathode.md`) — использований в BOM: 2
- `ni-ysz` (`реальные данные/материалы/ni-ysz.md`) — использований в BOM: 2
- `nichrome` (`реальные данные/материалы/nichrome.md`) — использований в BOM: 2
- `pbt_gf30` (`реальные данные/материалы/pbt_gf30.md`) — использований в BOM: 2
- `sic_b4c_nanostrukturirovannyi_gibrid` (`реальные данные/материалы/sic_b4c_nanostrukturirovannyi_gibrid.md`) — использований в BOM: 2
- `steel_4340` (`реальные данные/материалы/steel_4340.md`) — использований в BOM: 2
- `12055-23-1` (`реальные данные/материалы/12055-23-1.md`) — использований в BOM: 1
- `12059-95-9` (`реальные данные/материалы/12059-95-9.md`) — использований в BOM: 1
- `12069-32-8` (`реальные данные/материалы/12069-32-8.md`) — использований в BOM: 1
- `1309-60-0` (`реальные данные/материалы/1309-60-0.md`) — использований в BOM: 1
- `1315-09-9` (`реальные данные/материалы/1315-09-9.md`) — использований в BOM: 1
- `24304-00-5` (`реальные данные/материалы/24304-00-5.md`) — использований в BOM: 1
- `25037-45-0` (`реальные данные/материалы/25037-45-0.md`) — использований в BOM: 1
- `25038-59-9` (`реальные данные/материалы/25038-59-9.md`) — использований в BOM: 1
- `25038-71-5` (`реальные данные/материалы/25038-71-5.md`) — использований в BOM: 1
- `25583-20-4` (`реальные данные/материалы/25583-20-4.md`) — использований в BOM: 1
- `31694-16-3` (`реальные данные/материалы/31694-16-3.md`) — использований в BOM: 1
- `63148-62-9` (`реальные данные/материалы/63148-62-9.md`) — использований в BOM: 1
- `63394-02-5` (`реальные данные/материалы/63394-02-5.md`) — использований в BOM: 1
- `7439-89-6` (`реальные данные/материалы/7439-89-6.md`) — использований в BOM: 1
- `7439-92-1` (`реальные данные/материалы/7439-92-1.md`) — использований в BOM: 1
- `7439-93-2` (`реальные данные/материалы/7439-93-2.md`) — использований в BOM: 1
- `7440-02-0` (`реальные данные/материалы/7440-02-0.md`) — использований в BOM: 1
- `7440-22-4` (`реальные данные/материалы/7440-22-4.md`) — использований в BOM: 1
- `7440-23-5` (`реальные данные/материалы/7440-23-5.md`) — использований в BOM: 1
- `7732-18-5` (`реальные данные/материалы/7732-18-5.md`) — использований в BOM: 1
- `9002-88-4` (`реальные данные/материалы/9002-88-4.md`) — использований в BOM: 1
- `9003-07-0` (`реальные данные/материалы/9003-07-0.md`) — использований в BOM: 1
- `9004-34-6` (`реальные данные/материалы/9004-34-6.md`) — использований в BOM: 1
- `acetonitrile_teabf4` (`реальные данные/материалы/acetonitrile_teabf4.md`) — использований в BOM: 1
- `aluminum_6063` (`реальные данные/материалы/aluminum_6063.md`) — использований в BOM: 1
- `aluminum_electrolytic` (`реальные данные/материалы/aluminum_electrolytic.md`) — использований в BOM: 1
- `borosilikatnoe_steklo` (`реальные данные/материалы/borosilikatnoe_steklo.md`) — использований в BOM: 1
- `carbon_fiber_composite` (`реальные данные/материалы/carbon_fiber_composite.md`) — использований в BOM: 1
- `carbon_paper` (`реальные данные/материалы/carbon_paper.md`) — использований в BOM: 1
- `coefeb_mgo` (`реальные данные/материалы/coefeb_mgo.md`) — использований в BOM: 1
- `concrete_barite` (`реальные данные/материалы/concrete_barite.md`) — использований в BOM: 1
- `epdm-kevlar` (`реальные данные/материалы/epdm-kevlar.md`) — использований в BOM: 1
- `gan_hemt` (`реальные данные/материалы/gan_hemt.md`) — использований в BOM: 1
- `grafit_kompozit_bpp` (`реальные данные/материалы/grafit_kompozit_bpp.md`) — использований в BOM: 1
- `h2so4_aqueous` (`реальные данные/материалы/h2so4_aqueous.md`) — использований в BOM: 1
- `halkogenidnoe_ik_steklo` (`реальные данные/материалы/halkogenidnoe_ik_steklo.md`) — использований в BOM: 1
- `ingaassb` (`реальные данные/материалы/ingaassb.md`) — использований в BOM: 1
- `kovar` (`реальные данные/материалы/kovar.md`) — использований в BOM: 1
- `li7la3zr2o12` (`реальные данные/материалы/li7la3zr2o12.md`) — использований в BOM: 1
- `lini_mn_co_o2` (`реальные данные/материалы/lini_mn_co_o2.md`) — использований в BOM: 1
- `metapoverhnost` (`реальные данные/материалы/metapoverhnost.md`) — использований в BOM: 1
- `nd_yvo4` (`реальные данные/материалы/nd_yvo4.md`) — использований в BOM: 1
- `nife_gdc` (`реальные данные/материалы/nife_gdc.md`) — использований в BOM: 1
- `nizn_ferrit` (`реальные данные/материалы/nizn_ferrit.md`) — использований в BOM: 1
- `nmc_graphite` (`реальные данные/материалы/nmc_graphite.md`) — использований в BOM: 1
- `opticheskoe_steklo` (`реальные данные/материалы/opticheskoe_steklo.md`) — использований в BOM: 1
- `pb_sb_alloy` (`реальные данные/материалы/pb_sb_alloy.md`) — использований в BOM: 1
- `pbte_teg` (`реальные данные/материалы/pbte_teg.md`) — использований в BOM: 1
- `ptfe_microwave_substrate` (`реальные данные/материалы/ptfe_microwave_substrate.md`) — использований в BOM: 1
- `sct` (`реальные данные/материалы/sct.md`) — использований в BOM: 1
- `smco` (`реальные данные/материалы/smco.md`) — использований в BOM: 1
- `socl2_lialcl4_electrolit` (`реальные данные/материалы/socl2_lialcl4_electrolit.md`) — использований в BOM: 1
- `steel_4140` (`реальные данные/материалы/steel_4140.md`) — использований в BOM: 1
- `steel_4150` (`реальные данные/материалы/steel_4150.md`) — использований в BOM: 1
- `tungsten_alloy` (`реальные данные/материалы/tungsten_alloy.md`) — использований в BOM: 1
- `yb_kgw_kristall` (`реальные данные/материалы/yb_kgw_kristall.md`) — использований в BOM: 1
- `10034-99-8` (`реальные данные/материалы/10034-99-8.md`) — использований в BOM: 0
- `112-24-3` (`реальные данные/материалы/112-24-3.md`) — использований в BOM: 0
- `12005-67-3` (`реальные данные/материалы/12005-67-3.md`) — использований в BOM: 0
- `12007-25-9` (`реальные данные/материалы/12007-25-9.md`) — использований в BOM: 0
- `12033-89-5` (`реальные данные/материалы/12033-89-5.md`) — использований в BOM: 0
- `12036-21-4` (`реальные данные/материалы/12036-21-4.md`) — использований в BOM: 0
- `12039-79-1` (`реальные данные/материалы/12039-79-1.md`) — использований в BOM: 0
- `12064-03-8` (`реальные данные/материалы/12064-03-8.md`) — использований в BOM: 0
- `124-38-9` (`реальные данные/материалы/124-38-9.md`) — использований в BOM: 0
- `12690-20-9` (`реальные данные/материалы/12690-20-9.md`) — использований в BOM: 0
- `1304-56-9` (`реальные данные/материалы/1304-56-9.md`) — использований в BOM: 0
- `1309-48-4` (`реальные данные/материалы/1309-48-4.md`) — использований в BOM: 0
- `1312-41-0` (`реальные данные/материалы/1312-41-0.md`) — использований в BOM: 0
- `1317-33-5` (`реальные данные/материалы/1317-33-5.md`) — использований в BOM: 0
- `1344-57-6` (`реальные данные/материалы/1344-57-6.md`) — использований в BOM: 0
- `13463-67-7` (`реальные данные/материалы/13463-67-7.md`) — использований в BOM: 0
- `14596-10-2` (`реальные данные/материалы/14596-10-2.md`) — использований в BOM: 0
- `174899-82-2` (`реальные данные/материалы/174899-82-2.md`) — использований в BOM: 0
- `24937-79-9` (`реальные данные/материалы/24937-79-9.md`) — использований в BOM: 0
- `24981-14-4` (`реальные данные/материалы/24981-14-4.md`) — использований в BOM: 0
- `2551-62-4` (`реальные данные/материалы/2551-62-4.md`) — использований в BOM: 0
- `3m_novec` (`реальные данные/материалы/3m_novec.md`) — использований в BOM: 0
- `74-82-8` (`реальные данные/материалы/74-82-8.md`) — использований в BOM: 0
- `7439-88-5` (`реальные данные/материалы/7439-88-5.md`) — использований в BOM: 0
- `7440-32-6` (`реальные данные/материалы/7440-32-6.md`) — использований в BOM: 0
- `7440-37-1` (`реальные данные/материалы/7440-37-1.md`) — использований в BOM: 0
- `7440-41-7` (`реальные данные/материалы/7440-41-7.md`) — использований в BOM: 0
- `7440-47-3` (`реальные данные/материалы/7440-47-3.md`) — использований в BOM: 0
- `7440-59-7` (`реальные данные/материалы/7440-59-7.md`) — использований в BOM: 0
- `7440-74-6` (`реальные данные/материалы/7440-74-6.md`) — использований в BOM: 0
- `7664-41-7` (`реальные данные/материалы/7664-41-7.md`) — использований в BOM: 0
- `77-73-6` (`реальные данные/материалы/77-73-6.md`) — использований в BOM: 0
- `7719-09-7` (`реальные данные/материалы/7719-09-7.md`) — использований в BOM: 0
- `7774-34-7` (`реальные данные/материалы/7774-34-7.md`) — использований в BOM: 0
- `7789-53-9` (`реальные данные/материалы/7789-53-9.md`) — использований в BOM: 0
- `7803-62-5` (`реальные данные/материалы/7803-62-5.md`) — использований в BOM: 0
- `8002-74-2` (`реальные данные/материалы/8002-74-2.md`) — использований в BOM: 0
- `9002-83-9` (`реальные данные/материалы/9002-83-9.md`) — использований в BOM: 0
- `9009-54-5` (`реальные данные/материалы/9009-54-5.md`) — использований в BOM: 0
- `9052-19-1` (`реальные данные/материалы/9052-19-1.md`) — использований в BOM: 0
- `akusticheskii_metamaterial` (`реальные данные/материалы/akusticheskii_metamaterial.md`) — использований в BOM: 0
- `avesta_yfoa_yb_caf2` (`реальные данные/материалы/avesta_yfoa_yb_caf2.md`) — использований в BOM: 0
- `bt_resin` (`реальные данные/материалы/bt_resin.md`) — использований в BOM: 0
- `c-14` (`реальные данные/материалы/c-14.md`) — использований в BOM: 0
- `cnt` (`реальные данные/материалы/cnt.md`) — использований в BOM: 0
- `cp-ti` (`реальные данные/материалы/cp-ti.md`) — использований в BOM: 0
- `e-steklo` (`реальные данные/материалы/e-steklo.md`) — использований в BOM: 0
- `elektrohromnyi_polimer_ecp` (`реальные данные/материалы/elektrohromnyi_polimer_ecp.md`) — использований в BOM: 0
- `epon_828` (`реальные данные/материалы/epon_828.md`) — использований в BOM: 0
- `epoxy` (`реальные данные/материалы/epoxy.md`) — использований в BOM: 0
- `ferrozhidkost` (`реальные данные/материалы/ferrozhidkost.md`) — использований в BOM: 0
- `gallinstan` (`реальные данные/материалы/gallinstan.md`) — использований в BOM: 0
- `gofrirovannyi_silikon` (`реальные данные/материалы/gofrirovannyi_silikon.md`) — использований в BOM: 0
- `half-heusler` (`реальные данные/материалы/half-heusler.md`) — использований в BOM: 0
- `halve_p_vdf-trfe-cfe` (`реальные данные/материалы/halve_p_vdf-trfe-cfe.md`) — использований в BOM: 0
- `invar_36` (`реальные данные/материалы/invar_36.md`) — использований в BOM: 0
- `kompozit_ti-6al-4v_10_ob_tic` (`реальные данные/материалы/kompozit_ti-6al-4v_10_ob_tic.md`) — использований в BOM: 0
- `laurin` (`реальные данные/материалы/laurin.md`) — использований в BOM: 0
- `lce` (`реальные данные/материалы/lce.md`) — использований в BOM: 0
- `lead_free_solder` (`реальные данные/материалы/lead_free_solder.md`) — использований в BOM: 0
- `liquid_metal_polyalloy` (`реальные данные/материалы/liquid_metal_polyalloy.md`) — использований в BOM: 0
- `ltcc_substrate` (`реальные данные/материалы/ltcc_substrate.md`) — использований в BOM: 0
- `m-rgo` (`реальные данные/материалы/m-rgo.md`) — использований в BOM: 0
- `magnitnaya_rezina_ferritovyi_poroshok` (`реальные данные/материалы/magnitnaya_rezina_ferritovyi_poroshok.md`) — использований в BOM: 0
- `magnitoelastomery` (`реальные данные/материалы/magnitoelastomery.md`) — использований в BOM: 0
- `marm-247` (`реальные данные/материалы/marm-247.md`) — использований в BOM: 0
- `mcraly` (`реальные данные/материалы/mcraly.md`) — использований в BOM: 0
- `mo_hf_w_ti_si2_nb-podsloi` (`реальные данные/материалы/mo_hf_w_ti_si2_nb-podsloi.md`) — использований в BOM: 0
- `mosi2_tasi2_keramicheskoe_pokrytie` (`реальные данные/материалы/mosi2_tasi2_keramicheskoe_pokrytie.md`) — использований в BOM: 0
- `mxene` (`реальные данные/материалы/mxene.md`) — использований в BOM: 0
- `nbr_polisaharid_bentonit` (`реальные данные/материалы/nbr_polisaharid_bentonit.md`) — использований в BOM: 0
- `nikasil` (`реальные данные/материалы/nikasil.md`) — использований в BOM: 0
- `nitinol` (`реальные данные/материалы/nitinol.md`) — использований в BOM: 0
- `p_vdf-trfe-cfe` (`реальные данные/материалы/p_vdf-trfe-cfe.md`) — использований в BOM: 0
- `p_vdf-trfe-ctfe` (`реальные данные/материалы/p_vdf-trfe-ctfe.md`) — использований в BOM: 0
- `pcm_rt35` (`реальные данные/материалы/pcm_rt35.md`) — использований в BOM: 0
- `pe_pp` (`реальные данные/материалы/pe_pp.md`) — использований в BOM: 0
- `phde` (`реальные данные/материалы/phde.md`) — использований в BOM: 0
- `plastic_qfp` (`реальные данные/материалы/plastic_qfp.md`) — использований в BOM: 0
- `po-210` (`реальные данные/материалы/po-210.md`) — использований в BOM: 0
- `provodnikovaya_nanoreshetka` (`реальные данные/материалы/provodnikovaya_nanoreshetka.md`) — использований в BOM: 0
- `pt_carbon` (`реальные данные/материалы/pt_carbon.md`) — использований в BOM: 0
- `rolled_homogeneous_armor` (`реальные данные/материалы/rolled_homogeneous_armor.md`) — использований в BOM: 0
- `rvc` (`реальные данные/материалы/rvc.md`) — использований в BOM: 0
- `sapfir_ar` (`реальные данные/материалы/sapfir_ar.md`) — использований в BOM: 0
- `silicone-textile_composite` (`реальные данные/материалы/silicone-textile_composite.md`) — использований в BOM: 0
- `silikon-pena_20_30_shore_a` (`реальные данные/материалы/silikon-pena_20_30_shore_a.md`) — использований в BOM: 0
- `silikon_80_shore_a_steklyannye_mikrosfery` (`реальные данные/материалы/silikon_80_shore_a_steklyannye_mikrosfery.md`) — использований в BOM: 0
- `sinteticheskoe_maslo_pao` (`реальные данные/материалы/sinteticheskoe_maslo_pao.md`) — использований в BOM: 0
- `skoropolimerizuyuschiisya_poliuretan` (`реальные данные/материалы/skoropolimerizuyuschiisya_poliuretan.md`) — использований в BOM: 0
- `skutterudit` (`реальные данные/материалы/skutterudit.md`) — использований в BOM: 0
- `sma` (`реальные данные/материалы/sma.md`) — использований в BOM: 0
- `sr-90` (`реальные данные/материалы/sr-90.md`) — использований в BOM: 0
- `steel_track` (`реальные данные/материалы/steel_track.md`) — использований в BOM: 0
- `stekloplastik` (`реальные данные/материалы/stekloplastik.md`) — использований в BOM: 0
- `ta-10w` (`реальные данные/материалы/ta-10w.md`) — использований в BOM: 0
- `taal3_wal5_al2o3` (`реальные данные/материалы/taal3_wal5_al2o3.md`) — использований в BOM: 0
- `tab2-podsloi` (`реальные данные/материалы/tab2-podsloi.md`) — использований в BOM: 0
- `tebabf4_acn` (`реальные данные/материалы/tebabf4_acn.md`) — использований в BOM: 0
- `teng` (`реальные данные/материалы/teng.md`) — использований в BOM: 0
- `ti-6al-4v_poroshok` (`реальные данные/материалы/ti-6al-4v_poroshok.md`) — использований в BOM: 0
- `ti-al-nb` (`реальные данные/материалы/ti-al-nb.md`) — использований в BOM: 0
- `ti-argonovyi_kompozit` (`реальные данные/материалы/ti-argonovyi_kompozit.md`) — использований в BOM: 0
- `ti-mmc` (`реальные данные/материалы/ti-mmc.md`) — использований в BOM: 0
- `trimodalnyi` (`реальные данные/материалы/trimodalnyi.md`) — использований в BOM: 0
- `u-235` (`реальные данные/материалы/u-235.md`) — использований в BOM: 0
- `uv-absorbing_pmma` (`реальные данные/материалы/uv-absorbing_pmma.md`) — использований в BOM: 0
- `w-ni-fe` (`реальные данные/материалы/w-ni-fe.md`) — использований в BOM: 0
- `wc-co` (`реальные данные/материалы/wc-co.md`) — использований в BOM: 0
- `yb2sio5` (`реальные данные/материалы/yb2sio5.md`) — использований в BOM: 0
- `ysz_electrolyte` (`реальные данные/материалы/ysz_electrolyte.md`) — использований в BOM: 0
- `zhidkokristallicheskii_elastomer` (`реальные данные/материалы/zhidkokristallicheskii_elastomer.md`) — использований в BOM: 0
- `β-metal` (`реальные данные/материалы/β-metal.md`) — использований в BOM: 0

Некорректных значений нет.

## 2. Очередь кандидатов по изделиям

Кандидат = (изделие, часть, материал BOM, альтернатива из поля «альтернативы» карточки материала). **Кандидат ≠ готовое улучшение**: отбор и физическое обоснование — алгоритм 13 (этап 3) + алгоритм 10; полный реестр — `результаты/_ии_улучшения_изделий.md` (`scripts/ai_improvements.py`).

| Изделие | Часть | Материал | Альтернатива |
|---|---|---|---|
| `izdelie_brainchip_akida_2` | часть_brainchip_akida_2_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_brainchip_akida_2` | часть_brainchip_akida_2_pcb | `fr4` | `bt_resin` |
| `izdelie_brainchip_akida_2` | часть_brainchip_akida_2_pcb | `fr4` | `stekloplastik` |
| `izdelie_gr801_noel-v_risc-v` | часть_gr801_noel-v_risc-v_package | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_gr801_noel-v_risc-v` | часть_gr801_noel-v_risc-v_substrate | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_halve` | часть_halve_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_halve` | часть_halve_pcb | `fr4` | `bt_resin` |
| `izdelie_halve` | часть_halve_pcb | `fr4` | `stekloplastik` |
| `izdelie_ibm_northpole` | часть_ibm_northpole_package | `emc_underfill` | `epoxy_molding` |
| `izdelie_ibm_northpole` | часть_ibm_northpole_package | `emc_underfill` | `epotek_301-2` |
| `izdelie_ibm_northpole` | часть_ibm_northpole_substrate | `bt_abf_substrate` | `fr4` |
| `izdelie_intel_loihi_2` | часть_intel_loihi_2_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_intel_loihi_2` | часть_intel_loihi_2_pcb | `fr4` | `bt_resin` |
| `izdelie_intel_loihi_2` | часть_intel_loihi_2_pcb | `fr4` | `stekloplastik` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_storage | `fr4` | `bt_resin` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_storage | `fr4` | `stekloplastik` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_pmic | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_wifi_bt | `fr4` | `bt_resin` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_wifi_bt | `fr4` | `stekloplastik` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_pcb | `fr4` | `bt_resin` |
| `izdelie_nvidia_jetson_orin_nano` | часть_nvidia_jetson_orin_nano_pcb | `fr4` | `stekloplastik` |
| `izdelie_polyimide_fpc` | часть_polyimide_fpc_kontakty_usiliteli | `fr4` | `bt_resin` |
| `izdelie_polyimide_fpc` | часть_polyimide_fpc_kontakty_usiliteli | `fr4` | `stekloplastik` |
| `izdelie_sic_mosfet` | часть_sic_mosfet_wire_bonds | `al_bondwire` | `aluminum` |
| `izdelie_sic_mosfet` | часть_sic_mosfet_encapsulant | `epotek_301-2` | `emc_underfill` |
| `izdelie_sic_mosfet` | часть_sic_mosfet_encapsulant | `epotek_301-2` | `epoksid_epon_828_teta` |
| `izdelie_sic_mosfet` | часть_sic_mosfet_gate_terminal | `al_bondwire` | `aluminum` |
| `izdelie_stm32` | часть_stm32_epoksidnyi_kompauend | `epoxy_molding` | `epoxy` |
| `izdelie_stm32h743` | часть_stm32h743_bond_mezhsoedineniya | `al_bondwire` | `aluminum` |
| `izdelie_stm32h743` | часть_stm32h743_kompauend_termo | `epoxy_molding` | `epoxy` |
| `izdelie_ads-b_priemnik` | часть_ads-b_priemnik_ads_b_plata_usb | `fr4` | `bt_resin` |
| `izdelie_ads-b_priemnik` | часть_ads-b_priemnik_ads_b_plata_usb | `fr4` | `stekloplastik` |
| `izdelie_bldc` | часть_bldc_datchiki_holla | `fr4` | `bt_resin` |
| `izdelie_bldc` | часть_bldc_datchiki_holla | `fr4` | `stekloplastik` |
| `izdelie_bldc_enkoder` | часть_bldc_enkoder_plata_s_chteniem | `fr4` | `bt_resin` |
| `izdelie_bldc_enkoder` | часть_bldc_enkoder_plata_s_chteniem | `fr4` | `stekloplastik` |
| `izdelie_hasel` | часть_hasel_elektrody | `ionogel` | `ionnaya_zhidkost_emim_tfsi` |
| `izdelie_aesa_radar` | часть_aesa_radar_aesa_cifrovaya_plata | `fr4` | `bt_resin` |
| `izdelie_aesa_radar` | часть_aesa_radar_aesa_cifrovaya_plata | `fr4` | `stekloplastik` |
| `izdelie_cw-lazer` | часть_cw-lazer_cw_lazer_plata_upravleniya | `fr4` | `bt_resin` |
| `izdelie_cw-lazer` | часть_cw-lazer_cw_lazer_plata_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_dvs` | часть_dvs_dvs240_plata_elektroniki_imu | `fr4` | `bt_resin` |
| `izdelie_dvs` | часть_dvs_dvs240_plata_elektroniki_imu | `fr4` | `stekloplastik` |
| `izdelie_eo_ir_kamera` | часть_eo_ir_kamera_processornyi_blok | `fr4` | `bt_resin` |
| `izdelie_eo_ir_kamera` | часть_eo_ir_kamera_processornyi_blok | `fr4` | `stekloplastik` |
| `izdelie_eo_ir_kamera` | часть_eo_ir_kamera_modul_datchikov | `fr4` | `bt_resin` |
| `izdelie_eo_ir_kamera` | часть_eo_ir_kamera_modul_datchikov | `fr4` | `stekloplastik` |
| `izdelie_event_cameras` | часть_event_cameras_evk4_plata_interfeisa_usb | `fr4` | `bt_resin` |
| `izdelie_event_cameras` | часть_event_cameras_evk4_plata_interfeisa_usb | `fr4` | `stekloplastik` |
| `izdelie_flir` | часть_flir_tau2_plata_elektroniki | `fr4` | `bt_resin` |
| `izdelie_flir` | часть_flir_tau2_plata_elektroniki | `fr4` | `stekloplastik` |
| `izdelie_flir_boson_640` | часть_flir_boson_640_boson_640_plata_obrabotki | `fr4` | `bt_resin` |
| `izdelie_flir_boson_640` | часть_flir_boson_640_boson_640_plata_obrabotki | `fr4` | `stekloplastik` |
| `izdelie_flir_lwir_2` | часть_flir_lwir_2_vue_tz20_plata_upravleniya | `fr4` | `bt_resin` |
| `izdelie_flir_lwir_2` | часть_flir_lwir_2_vue_tz20_plata_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_ipg_yls-eco` | часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya | `fr4` | `bt_resin` |
| `izdelie_ipg_yls-eco` | часть_ipg_yls-eco_ipg_yls_eco_blok_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_lidar` | часть_lidar_os1_plata_upravleniya | `fr4` | `bt_resin` |
| `izdelie_lidar` | часть_lidar_os1_plata_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_lidar_robosense_ac1` | часть_lidar_robosense_ac1_plata_fuzii | `fr4` | `bt_resin` |
| `izdelie_lidar_robosense_ac1` | часть_lidar_robosense_ac1_plata_fuzii | `fr4` | `stekloplastik` |
| `izdelie_lwir_boson_1024` | часть_lwir_boson_1024_boson_sx8_plata_obrabotki | `fr4` | `bt_resin` |
| `izdelie_lwir_boson_1024` | часть_lwir_boson_1024_boson_sx8_plata_obrabotki | `fr4` | `stekloplastik` |
| `izdelie_mems-imu` | часть_mems-imu_mems_imu_podlozhka_lga | `fr4` | `bt_resin` |
| `izdelie_mems-imu` | часть_mems-imu_mems_imu_podlozhka_lga | `fr4` | `stekloplastik` |
| `izdelie_mems-mikrofonov` | часть_mems-mikrofonov_mems_mikrofon_korpus_lga | `fr4` | `bt_resin` |
| `izdelie_mems-mikrofonov` | часть_mems-mikrofonov_mems_mikrofon_korpus_lga | `fr4` | `stekloplastik` |
| `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` | часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_massiv_mikrolinz | `25068-38-6` | `bt_resin` |
| `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` | часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom | `1344-28-1` | `sapfir_ar` |
| `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` | часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom | `1344-28-1` | `aln` |
| `izdelie_multispektralnye_cmos-matritsy_s_ik-diapazonom` | часть_multispektralnye_cmos-matritsy_s_ik-diapazonom_cmos_matrica_korpus_s_oknom | `1344-28-1` | `beo` |
| `izdelie_mwir_2` | часть_mwir_2_plata_obrabotki | `fr4` | `bt_resin` |
| `izdelie_mwir_2` | часть_mwir_2_plata_obrabotki | `fr4` | `stekloplastik` |
| `izdelie_mwir_nbn_640` | часть_mwir_nbn_640_plata_elektroniki | `fr4` | `bt_resin` |
| `izdelie_mwir_nbn_640` | часть_mwir_nbn_640_plata_elektroniki | `fr4` | `stekloplastik` |
| `izdelie_pezo-mems` | часть_pezo-mems_pezo_mems_korpus | `fr4` | `bt_resin` |
| `izdelie_pezo-mems` | часть_pezo-mems_pezo_mems_korpus | `fr4` | `stekloplastik` |
| `izdelie_pezo-sensor` | часть_pezo-sensor_pezo_sensor_icp_predusilitel | `fr4` | `bt_resin` |
| `izdelie_pezo-sensor` | часть_pezo-sensor_pezo_sensor_icp_predusilitel | `fr4` | `stekloplastik` |
| `izdelie_pezoelektricheskie_mems` | часть_pezoelektricheskie_mems_korpus_lga | `fr4` | `bt_resin` |
| `izdelie_pezoelektricheskie_mems` | часть_pezoelektricheskie_mems_korpus_lga | `fr4` | `stekloplastik` |
| `izdelie_pmut` | часть_pmut_korpus_chip | `fr4` | `bt_resin` |
| `izdelie_pmut` | часть_pmut_korpus_chip | `fr4` | `stekloplastik` |
| `izdelie_quantum_cascade_laser` | часть_quantum_cascade_laser_qcl_plata_drayvera | `fr4` | `bt_resin` |
| `izdelie_quantum_cascade_laser` | часть_quantum_cascade_laser_qcl_plata_drayvera | `fr4` | `stekloplastik` |
| `izdelie_sensora_volnovogo_fronta` | часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb | `fr4` | `bt_resin` |
| `izdelie_sensora_volnovogo_fronta` | часть_sensora_volnovogo_fronta_wfs40_plata_interfeisa_usb | `fr4` | `stekloplastik` |
| `izdelie_tverdotelnyi_mmwave_radar` | часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki | `fr4` | `bt_resin` |
| `izdelie_tverdotelnyi_mmwave_radar` | часть_tverdotelnyi_mmwave_radar_ars408_plata_obrabotki | `fr4` | `stekloplastik` |
| `izdelie_ultrakorotkoimpulsnye_lazery` | часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya | `fr4` | `bt_resin` |
| `izdelie_ultrakorotkoimpulsnye_lazery` | часть_ultrakorotkoimpulsnye_lazery_uspl_plata_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_SkyNet-PowerBackpack` | часть_SkyNet-PowerBackpack_bms | `fr4` | `bt_resin` |
| `izdelie_SkyNet-PowerBackpack` | часть_SkyNet-PowerBackpack_bms | `fr4` | `stekloplastik` |
| `izdelie_litii-tionilhloridnye_batarei` | часть_litii-tionilhloridnye_batarei_cathode | `carbon_ptfe` | `ptfe` |
| `izdelie_litii-tionilhloridnye_batarei` | часть_litii-tionilhloridnye_batarei_cathode | `carbon_ptfe` | `carbon_black` |
| `izdelie_litii-tionilhloridnye_batarei` | часть_litii-tionilhloridnye_batarei_cathode | `carbon_ptfe` | `carbon_paper` |
| `izdelie_litii-tionilhloridnye_batarei` | часть_litii-tionilhloridnye_batarei_separator | `agm_steklovolokno` | `pp_membrane` |
| `izdelie_superkondensatory` | часть_superkondensatory_electrode_pos | `7440-44-0` | `carbon_black` |
| `izdelie_superkondensatory` | часть_superkondensatory_electrode_pos | `7440-44-0` | `graphite` |
| `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` | часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie | `1344-28-1` | `sapfir_ar` |
| `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` | часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie | `1344-28-1` | `aln` |
| `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` | часть_radiatsionno-stoikii_neiromorfnyi_tmr_neiromorfnyi_tmr_radiacionno_stoikoe_korpusirovanie | `1344-28-1` | `beo` |
| `izdelie_starlink_mini` | часть_starlink_mini_fazirovannaya_reshetka | `fr4` | `bt_resin` |
| `izdelie_starlink_mini` | часть_starlink_mini_fazirovannaya_reshetka | `fr4` | `stekloplastik` |
| `izdelie_starlink_mini` | часть_starlink_mini_modul_wifi_i_bpp | `fr4` | `bt_resin` |
| `izdelie_starlink_mini` | часть_starlink_mini_modul_wifi_i_bpp | `fr4` | `stekloplastik` |
| `izdelie_4h-sic_betavoltaik` | часть_4h-sic_betavoltaik_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` | часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi | `koh_aqueous` | `h2so4_aqueous` |
| `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` | часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi | `koh_aqueous` | `tebabf4_acn` |
| `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` | часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi | `koh_aqueous` | `acetonitrile_teabf4` |
| `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` | часть_alyuminievo-vozdushnye_toplivnye_elementy_anode | `aluminum_1100` | `aluminum` |
| `izdelie_alyuminievo-vozdushnye_toplivnye_elementy` | часть_alyuminievo-vozdushnye_toplivnye_elementy_anode | `aluminum_1100` | `al_6061-t6` |
| `izdelie_asrg` | часть_asrg_heater_head | `pu-238` | `12059-95-9` |
| `izdelie_asrg` | часть_asrg_heater_head | `pu-238` | `14596-10-2` |
| `izdelie_asrg` | часть_asrg_uzly_upravleniya | `fr4` | `bt_resin` |
| `izdelie_asrg` | часть_asrg_uzly_upravleniya | `fr4` | `stekloplastik` |
| `izdelie_betavoltaiki` | часть_betavoltaiki_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_mikroreaktor_deleniya` | часть_mikroreaktor_deleniya_fuel | `karbon` | `cnt` |
| `izdelie_mikroreaktor_deleniya` | часть_mikroreaktor_deleniya_fuel | `karbon` | `carbon_black` |
| `izdelie_mikroreaktor_deleniya` | часть_mikroreaktor_deleniya_fuel | `karbon` | `e-steklo` |
| `izdelie_ni-63_betavoltaik_4h-sic` | часть_ni-63_betavoltaik_4h-sic_encapsulant | `epoksid_epon_828_teta` | `epoxy` |
| `izdelie_perovskite_tandem` | часть_perovskite_tandem_front_glass | `low_iron_glass` | `tedlar_pet` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_anode | `carbon_ptfe` | `ptfe` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_anode | `carbon_ptfe` | `carbon_black` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_anode | `carbon_ptfe` | `carbon_paper` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_cathode | `carbon_ptfe` | `ptfe` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_cathode | `carbon_ptfe` | `carbon_black` |
| `izdelie_vodorodnye_toplivnye_elementy` | часть_vodorodnye_toplivnye_elementy_gdl_cathode | `carbon_ptfe` | `carbon_paper` |

## 3. Изделия без кандидатов

| Изделие | Путь | Материалы BOM без поля «альтернативы» |
|---|---|---|
| `izdelie_3d-pechatnye_dea` | `реальные данные/изделия/приводная_система/3d-pechatnye_dea/_index.md` | `63394-02-5`, `1333-86-4`, `32131-17-2` |
| `izdelie_3d_sic-mikropillarnyi_tritii-betavoltaik` | `реальные данные/изделия/энергетическая/3d_sic-mikropillarnyi_tritii-betavoltaik/_index.md` | `sct`, `409-21-2`, `409-21-2`, `ti-6al-4v` |
| `izdelie_SkyNet-LegActuator` | `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/_index.md` | `steel_1045`, `al_6061-t6`, `7440-50-8`, `7440-50-8` |
| `izdelie_aerogel` | `реальные данные/изделия/компоненты/термические/aerogel/_index.md` | — |
| `izdelie_ag_pena` | `реальные данные/изделия/компоненты/термические/ag_pena/_index.md` | — |
| `izdelie_agm_steklovolokno` | `реальные данные/изделия/компоненты/термические/agm_steklovolokno/_index.md` | — |
| `izdelie_akusticheskaya_linza` | `реальные данные/изделия/компоненты/механические/akusticheskaya_linza/_index.md` | — |
| `izdelie_al_bondwire` | `реальные данные/изделия/компоненты/электромеханические/al_bondwire/_index.md` | — |
| `izdelie_aluminum_electrolytic` | `реальные данные/изделия/компоненты/электронные/aluminum_electrolytic/_index.md` | — |
| `izdelie_anodisc_47` | `реальные данные/изделия/компоненты/мембраны/anodisc_47/_index.md` | — |
| `izdelie_apa` | `реальные данные/изделия/приводная_система/apa/_index.md` | `12626-81-2`, `spring_steel`, `7440-50-8` |
| `izdelie_barium_titanate` | `реальные данные/изделия/компоненты/электронные/barium_titanate/_index.md` | — |
| `izdelie_bearing_steel_52100` | `реальные данные/изделия/компоненты/механические/bearing_steel_52100/_index.md` | — |
| `izdelie_belleville_shaiby` | `реальные данные/изделия/компоненты/механические/belleville_shaiby/_index.md` | — |
| `izdelie_bt_abf_substrate` | `реальные данные/изделия/компоненты/электронные/bt_abf_substrate/_index.md` | — |
| `izdelie_carbon_ptfe` | `реальные данные/изделия/компоненты/мембраны/carbon_ptfe/_index.md` | — |
| `izdelie_ceramic_capacitors` | `реальные данные/изделия/компоненты/электронные/ceramic_capacitors/_index.md` | — |
| `izdelie_ceramic_mlcc` | `реальные данные/изделия/компоненты/электронные/ceramic_mlcc/_index.md` | — |
| `izdelie_cfrp_t1100g` | `реальные данные/изделия/компоненты/композитные/cfrp_t1100g/_index.md` | — |
| `izdelie_cfrp_t800s` | `реальные данные/изделия/компоненты/композитные/cfrp_t800s/_index.md` | — |
| `izdelie_cnt_kompozit` | `реальные данные/изделия/компоненты/композитные/cnt_kompozit/_index.md` | — |
| `izdelie_cnt_volokno` | `реальные данные/изделия/компоненты/композитные/cnt_volokno/_index.md` | — |
| `izdelie_coilgun` | `реальные данные/изделия/встроенное_оружие/coilgun/_index.md` | `stal_st3`, `7440-50-8`, `aluminum_electrolytic`, `becu`, `7440-50-8`, `stal_st3` |
| `izdelie_composite_material` | `реальные данные/изделия/компоненты/механические/composite_material/_index.md` | — |
| `izdelie_copper_wire` | `реальные данные/изделия/компоненты/электромеханические/copper_wire/_index.md` | — |
| `izdelie_copv` | `реальные данные/изделия/система_питания/copv/_index.md` | `al_6061-t6`, `carbon_fiber_composite`, `ss_316l` |
| `izdelie_cu_aerogel_regenerator` | `реальные данные/изделия/компоненты/термические/cu_aerogel_regenerator/_index.md` | — |
| `izdelie_cu_pena_duocel` | `реальные данные/изделия/компоненты/термические/cu_pena_duocel/_index.md` | — |
| `izdelie_dea` | `реальные данные/изделия/приводная_система/dea/_index.md` | `elastomernaya_matritsa`, `1333-86-4`, `al_6061-t6`, `7440-50-8` |
| `izdelie_dielektricheskie_elastomernye_datchiki` | `реальные данные/изделия/сенсоры/dielektricheskie_elastomernye_datchiki/_index.md` | `elastomernaya_matritsa`, `1333-86-4`, `al_6061-t6` |
| `izdelie_dvoinaya_sshitaya_magnitnaya_myshtsa_unist` | `реальные данные/изделия/приводная_система/dvoinaya_sshitaya_magnitnaya_myshtsa_unist/_index.md` | `silikon_40_50_shore_a`, `ndfeb`, `7440-50-8`, `spring_steel` |
| `izdelie_elastomernyh_dempferah` | `реальные данные/изделия/каркас/elastomernyh_dempferah/_index.md` | `epdm-kevlar`, `stal_st3`, `steel_1045` |
| `izdelie_elektroflyuidnye_volokna_mit` | `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/_index.md` | `silikon_40_50_shore_a`, `7440-50-8`, `aramid` |
| `izdelie_elektromagnitnye_poroshkovye_mufty_i_tormoza` | `реальные данные/изделия/приводная_система/elektromagnitnye_poroshkovye_mufty_i_tormoza/_index.md` | `7439-89-6`, `stal_st3`, `7440-50-8`, `stal_st3`, `stal_st3` |
| `izdelie_emc_underfill` | `реальные данные/изделия/компоненты/электронные/emc_underfill/_index.md` | — |
| `izdelie_emi-generator` | `реальные данные/изделия/встроенное_оружие/emi-generator/_index.md` | `stal_st3`, `ss_aisi_304`, `al_6061-t6`, `7440-33-7`, `7440-50-8`, `7440-50-8` |
| `izdelie_epoksid_epon_828_teta` | `реальные данные/изделия/компоненты/композитные/epoksid_epon_828_teta/_index.md` | — |
| `izdelie_epotek_301_2` | `реальные данные/изделия/компоненты/композитные/epotek_301_2/_index.md` | — |
| `izdelie_epoxy_molding` | `реальные данные/изделия/компоненты/электронные/epoxy_molding/_index.md` | — |
| `izdelie_ferritovye_klinya_na_kabelyah_sensorov` | `реальные данные/изделия/сенсоры/ferritovye_klinya_na_kabelyah_sensorov/_index.md` | `nizn_ferrit`, `32131-17-2` |
| `izdelie_flat-face_couplings_iso_16028` | `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/_index.md` | `steel_1045`, `steel_1045`, `32131-17-2` |
| `izdelie_fleksury_8_diskov_po_0_15_mm` | `реальные данные/изделия/приводная_система/fleksury_8_diskov_po_0_15_mm/_index.md` | `spring_steel`, `al_6061-t6`, `steel_1045` |
| `izdelie_fotonnyi_kristall_filtr` | `реальные данные/изделия/компоненты/композитные/fotonnyi_kristall_filtr/_index.md` | — |
| `izdelie_fr4` | `реальные данные/изделия/компоненты/электронные/fr4/_index.md` | — |
| `izdelie_fto_steklo` | `реальные данные/изделия/компоненты/электронные/fto_steklo/_index.md` | — |
| `izdelie_gidravlicheskie_iskusstvennye_myshtsy_makkibbena` | `реальные данные/изделия/приводная_система/gidravlicheskie_iskusstvennye_myshtsy_makkibbena/_index.md` | `silikon_40_50_shore_a`, `aramid`, `al_6061-t6` |
| `izdelie_gidrostaticheskie_gazovye_podshipniki_na_gelii` | `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/_index.md` | `copper_alloy`, `stainless_steel_440c`, `ss_316l` |
| `izdelie_gold_coating` | `реальные данные/изделия/компоненты/механические/gold_coating/_index.md` | — |
| `izdelie_grafen_aerogel` | `реальные данные/изделия/компоненты/термические/grafen_aerogel/_index.md` | — |
| `izdelie_granatomet_m320` | `реальные данные/изделия/встроенное_оружие/granatomet_m320/_index.md` | `steel_4140`, `al_6061-t6`, `32131-17-2`, `al_6061-t6`, `32131-17-2`, `al_6061-t6` |
| `izdelie_gst_chalcogenide` | `реальные данные/изделия/компоненты/электронные/gst_chalcogenide/_index.md` | — |
| `izdelie_induktivnyi_nakopitel` | `реальные данные/изделия/система_питания/induktivnyi_nakopitel/_index.md` | `ss_aisi_304`, `7440-50-8`, `107539-20-8`, `7440-50-8`, `7440-50-8` |
| `izdelie_ipmc` | `реальные данные/изделия/приводная_система/ipmc/_index.md` | `66796-30-3`, `7440-06-4`, `al_6061-t6` |
| `izdelie_iridium_sbd` | `реальные данные/изделия/система_связи/iridium_sbd/_index.md` | `7440-21-3`, `7440-21-3`, `stal_st3` |
| `izdelie_iron_powder` | `реальные данные/изделия/компоненты/механические/iron_powder/_index.md` | — |
| `izdelie_kapillyarnaya_teplovaya_trubka` | `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/_index.md` | `7440-50-8`, `7732-18-5`, `7440-50-8` |
| `izdelie_karbon` | `реальные данные/изделия/компоненты/композитные/karbon/_index.md` | — |
| `izdelie_kaskadnyi_stirling-kriokuler` | `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/_index.md` | `stal_st3`, `stal_st3`, `spring_steel` |
| `izdelie_kevlar_49` | `реальные данные/изделия/компоненты/композитные/kevlar_49/_index.md` | — |
| `izdelie_kompensatory` | `реальные данные/изделия/каркас/kompensatory/_index.md` | `ss_aisi_304`, `ss_316l`, `ss_aisi_304` |
| `izdelie_kondensatory_keramicheskie` | `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md` | `12047-27-7`, `7440-02-0`, `7440-50-8`, `7440-50-8`, `25583-20-4` |
| `izdelie_lithium_metal` | `реальные данные/изделия/компоненты/электронные/lithium_metal/_index.md` | — |
| `izdelie_loop_heat_pipe` | `реальные данные/изделия/система_охлаждения/loop_heat_pipe/_index.md` | `al_6061-t6`, `al_6061-t6`, `al_6061-t6` |
| `izdelie_low_iron_glass` | `реальные данные/изделия/компоненты/композитные/low_iron_glass/_index.md` | — |
| `izdelie_lt-sofc` | `реальные данные/изделия/энергетическая/lt-sofc/_index.md` | `ni-ysz`, `8ysz`, `lsm_cathode`, `crofer_22_apu`, `glass_ceramic_bcas`, `ss_aisi_304` |
| `izdelie_lumotive_metasurface` | `реальные данные/изделия/компоненты/композитные/lumotive_metasurface/_index.md` | — |
| `izdelie_marx_generator` | `реальные данные/изделия/энергетическая/marx_generator/_index.md` | `stal_st3`, `12047-27-7`, `oksid_alyuminiya`, `nichrome`, `7440-50-8`, `oksid_alyuminiya` |
| `izdelie_mednyi_provod` | `реальные данные/изделия/система_питания/mednyi_provod/_index.md` | `7440-50-8`, `25036-53-7` |
| `izdelie_memristornye_matritsy` | `реальные данные/изделия/вычислительная/memristornye_matritsy/_index.md` | `12055-23-1`, `7440-21-3`, `7440-21-3`, `7440-21-3`, `7440-21-3` |
| `izdelie_metalinza` | `реальные данные/изделия/сенсоры/metalinza/_index.md` | `metapoverhnost`, `borosilikatnoe_steklo`, `7631-86-9` |
| `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` | `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md` | `7440-50-8`, `7440-50-8`, `ss_aisi_304` |
| `izdelie_mikrokapsuly_dcpd` | `реальные данные/изделия/компоненты/композитные/mikrokapsuly_dcpd/_index.md` | — |
| `izdelie_mikrokapsuly_dcpd_v_elastomere` | `реальные данные/изделия/компоненты/композитные/mikrokapsuly_dcpd_v_elastomere/_index.md` | — |
| `izdelie_minigun_m134` | `реальные данные/изделия/встроенное_оружие/minigun_m134/_index.md` | `steel_4150`, `steel_4340`, `steel_4340`, `7440-50-8`, `al_6061-t6` |
| `izdelie_mmrtg` | `реальные данные/изделия/энергетическая/mmrtg/_index.md` | `12059-95-9`, `pbte_teg`, `al_6061-t6`, `7439-98-7`, `al_6063-t5`, `inconel_625`, `7631-86-9` |
| `izdelie_mnogosloinoe_dlar` | `реальные данные/изделия/компоненты/термические/mnogosloinoe_dlar/_index.md` | — |
| `izdelie_monocrystalline_si` | `реальные данные/изделия/компоненты/электронные/monocrystalline_si/_index.md` | — |
| `izdelie_mptm` | `реальные данные/изделия/энергетическая/mptm/_index.md` | `inconel_625`, `7440-50-8`, `ss_316l`, `stal_st3` |
| `izdelie_mylar` | `реальные данные/изделия/компоненты/композитные/mylar/_index.md` | — |
| `izdelie_nafion_117` | `реальные данные/изделия/компоненты/мембраны/nafion_117/_index.md` | — |
| `izdelie_nasa_asc-e_srsc` | `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/_index.md` | `inconel_625`, `ss_316l`, `al_6061-t6`, `inconel_718`, `inconel_718`, `7440-50-8` |
| `izdelie_ndfeb_magnity` | `реальные данные/изделия/компоненты/электромеханические/ndfeb_magnity/_index.md` | — |
| `izdelie_neilonovaya_nit` | `реальные данные/изделия/компоненты/композитные/neilonovaya_nit/_index.md` | — |
| `izdelie_neodimovye_magnitnye_diski` | `реальные данные/изделия/компоненты/электромеханические/neodimovye_magnitnye_diski/_index.md` | — |
| `izdelie_ni63_metal` | `реальные данные/изделия/компоненты/композитные/ni63_metal/_index.md` | — |
| `izdelie_obd-ii` | `реальные данные/изделия/система_связи/obd-ii/_index.md` | `copper_alloy`, `7440-21-3`, `32131-17-2` |
| `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov` | `реальные данные/изделия/приводная_система/opletku_iz_tokoprovodyaschih_izolirovannyh_provodov/_index.md` | `7440-50-8`, `tedlar_pet`, `aramid`, `copper_alloy` |
| `izdelie_optovolokonnaya_shina` | `реальные данные/изделия/система_связи/optovolokonnaya_shina/_index.md` | `1303-00-0`, `ingaas`, `stal_st3`, `14808-60-7` |
| `izdelie_pcm` | `реальные данные/изделия/вычислительная/pcm/_index.md` | `gst`, `gst`, `7440-21-3`, `7440-21-3`, `7440-21-3` |
| `izdelie_pcm_rt35` | `реальные данные/изделия/компоненты/композитные/pcm_rt35/_index.md` | — |
| `izdelie_pcm_thermal` | `реальные данные/изделия/компоненты/композитные/pcm_thermal/_index.md` | — |
| `izdelie_pe_separator` | `реальные данные/изделия/компоненты/мембраны/pe_separator/_index.md` | — |
| `izdelie_peek_volokno` | `реальные данные/изделия/компоненты/композитные/peek_volokno/_index.md` | — |
| `izdelie_pezoelektricheskii_gromkogovoritel` | `реальные данные/изделия/приводная_система/pezoelektricheskii_gromkogovoritel/_index.md` | `12047-27-7`, `latun_c36000`, `32131-17-2`, `7440-50-8` |
| `izdelie_planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami` | `реальные данные/изделия/приводная_система/planetarnye_rolikovintovye_elektroprivody_s_neodimovymi_magnitami/_index.md` | `steel_1045`, `100cr6`, `ndfeb`, `al_6061-t6` |
| `izdelie_plastic_qfp` | `реальные данные/изделия/компоненты/электронные/plastic_qfp/_index.md` | — |
| `izdelie_pof` | `реальные данные/изделия/компоненты/композитные/pof/_index.md` | — |
| `izdelie_poristyi_gazovyi_podshipnik_iz_sic` | `реальные данные/изделия/сенсоры/poristyi_gazovyi_podshipnik_iz_sic/_index.md` | `sic_b4c_nanostrukturirovannyi_gibrid`, `ss_316l`, `ss_316l` |
| `izdelie_povorotnoe_uplotnenie` | `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/_index.md` | `ss_316l`, `steel_1045`, `sic_b4c_nanostrukturirovannyi_gibrid`, `100cr6` |
| `izdelie_pp_membrane` | `реальные данные/изделия/компоненты/мембраны/pp_membrane/_index.md` | — |
| `izdelie_pt_carbon` | `реальные данные/изделия/компоненты/композитные/pt_carbon/_index.md` | — |
| `izdelie_ptfe_kompozit_du_vtulki` | `реальные данные/изделия/компоненты/композитные/ptfe_kompozit_du_vtulki/_index.md` | — |
| `izdelie_ptfe_kompozit_vtulki` | `реальные данные/изделия/компоненты/композитные/ptfe_kompozit_vtulki/_index.md` | — |
| `izdelie_pu238_oxide` | `реальные данные/изделия/компоненты/механические/pu238_oxide/_index.md` | — |
| `izdelie_razryvnye_mufty_iso_16028` | `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/_index.md` | `steel_1045`, `steel_1045`, `stainless_steel_440c` |
| `izdelie_reshetchatyi_karkas` | `реальные данные/изделия/каркас/reshetchatyi_karkas/_index.md` | `al_6061-t6`, `al_6061-t6`, `al_6061-t6` |
| `izdelie_reversivnye_pelte` | `реальные данные/изделия/система_охлаждения/reversivnye_pelte/_index.md` | `1304-82-1`, `oksid_alyuminiya`, `7440-50-8`, `splav_sn-pb` |
| `izdelie_sacnt_sf` | `реальные данные/изделия/компоненты/композитные/sacnt_sf/_index.md` | — |
| `izdelie_sapfir_ar` | `реальные данные/изделия/компоненты/термические/sapfir_ar/_index.md` | — |
| `izdelie_silan_praimer` | `реальные данные/изделия/компоненты/композитные/silan_praimer/_index.md` | — |
| `izdelie_silica_aerogel_blanket` | `реальные данные/изделия/компоненты/термические/silica_aerogel_blanket/_index.md` | — |
| `izdelie_silicon_carbide` | `реальные данные/изделия/компоненты/электронные/silicon_carbide/_index.md` | — |
| `izdelie_silicon_wafer` | `реальные данные/изделия/компоненты/электронные/silicon_wafer/_index.md` | — |
| `izdelie_silicone_textile_composite` | `реальные данные/изделия/компоненты/композитные/silicone_textile_composite/_index.md` | — |
| `izdelie_sot-mram` | `реальные данные/изделия/вычислительная/sot-mram/_index.md` | `coefeb_mgo`, `7440-21-3`, `7440-21-3`, `7440-21-3`, `7440-21-3` |
| `izdelie_spectra` | `реальные данные/изделия/компоненты/композитные/spectra/_index.md` | — |
| `izdelie_stainless_steel_304` | `реальные данные/изделия/компоненты/механические/stainless_steel_304/_index.md` | — |
| `izdelie_svintsovo-kislotnye_akb` | `реальные данные/изделия/система_питания/svintsovo-kislotnye_akb/_index.md` | `1309-60-0`, `7439-92-1`, `h2so4_aqueous`, `7631-86-9`, `pb_sb_alloy`, `9003-07-0`, `latun_c36000` |
| `izdelie_svobodnoporshnevoi_stirling` | `реальные данные/изделия/энергетическая/svobodnoporshnevoi_stirling/_index.md` | `inconel_718`, `ss_316l`, `ss_aisi_304`, `al_6061-t6`, `ndfeb`, `ss_aisi_304` |
| `izdelie_tcp` | `реальные данные/изделия/приводная_система/tcp/_index.md` | `32131-17-2`, `nichrome`, `copper_alloy` |
| `izdelie_tedlar` | `реальные данные/изделия/компоненты/композитные/tedlar/_index.md` | — |
| `izdelie_tedlar_pet` | `реальные данные/изделия/компоненты/композитные/tedlar_pet/_index.md` | — |
| `izdelie_termoelektricheskii_postoyannyi_magnit` | `реальные данные/изделия/энергетическая/termoelektricheskii_postoyannyi_magnit/_index.md` | `1304-82-1`, `al_6061-t6`, `al_6061-t6`, `ss_aisi_304`, `7631-86-9` |
| `izdelie_termomoduli_pelte` | `реальные данные/изделия/система_охлаждения/termomoduli_pelte/_index.md` | `1304-82-1`, `oksid_alyuminiya`, `7440-50-8`, `splav_sn-pb`, `7440-50-8` |
| `izdelie_tin_metal` | `реальные данные/изделия/компоненты/механические/tin_metal/_index.md` | — |
| `izdelie_tpv` | `реальные данные/изделия/энергетическая/tpv/_index.md` | `7440-33-7`, `ingaas`, `7631-86-9`, `7782-42-5` |
| `izdelie_tpv-lenty` | `реальные данные/изделия/энергетическая/tpv-lenty/_index.md` | `7440-33-7`, `ingaassb`, `al_6061-t6`, `7440-50-8` |
| `izdelie_tsa` | `реальные данные/изделия/приводная_система/tsa/_index.md` | `7440-50-8`, `9002-88-4`, `al_6061-t6` |
| `izdelie_tungsten_electrodes` | `реальные данные/изделия/компоненты/электромеханические/tungsten_electrodes/_index.md` | — |
| `izdelie_tverdooksidnyi_toplivnyi_element` | `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/_index.md` | `ni-ysz`, `8ysz`, `lsm_cathode`, `crofer_22_apu`, `glass_ceramic_bcas`, `ss_aisi_304` |
| `izdelie_tverdotelnye_akkumulyatory` | `реальные данные/изделия/система_питания/tverdotelnye_akkumulyatory/_index.md` | `7782-42-5`, `lini_mn_co_o2`, `li7la3zr2o12`, `25036-53-7`, `7440-50-8`, `7429-90-5`, `al_6061-t6` |
| `izdelie_uhmwpe_dyneema` | `реальные данные/изделия/компоненты/композитные/uhmwpe_dyneema/_index.md` | — |
| `izdelie_uo2_pellets` | `реальные данные/изделия/компоненты/механические/uo2_pellets/_index.md` | — |
| `izdelie_usb-c` | `реальные данные/изделия/система_связи/usb-c/_index.md` | `stainless_steel_440c`, `copper_alloy`, `tedlar_pet`, `stainless_steel_440c` |
| `izdelie_vysokotemperaturnyi_sverhprovodyaschii_podshipnik` | `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/_index.md` | `107539-20-8`, `ndfeb`, `100cr6`, `107539-20-8`, `ndfeb`, `ss_aisi_304`, `ss_aisi_304` |
| `izdelie_ybco_bulk` | `реальные данные/изделия/компоненты/композитные/ybco_bulk/_index.md` | — |
| `izdelie_zeno_power_am-241` | `реальные данные/изделия/энергетическая/zeno_power_am-241/_index.md` | `al_6061-t6`, `7440-06-4`, `7440-33-7`, `1304-82-1` |
| `izdelie_zubchataya_mufta` | `реальные данные/изделия/приводная_система/zubchataya_mufta/_index.md` | `stal_st3`, `steel_1045`, `fkm-silikon`, `steel_1045` |

## 4. Обёртки §12.7 и покрытие кандидатами

- `izdelie_akusticheskaya_linza` → `работа и и/изделия/сенсоры/zvukovaya_linza__ии/_index.md` (созданная обёртка ИИ-улучшения изделия)
- `izdelie_asrg` → `работа и и/изделия/энергетическая/asrg__ии/_index.md` (созданная обёртка ИИ-улучшения изделия)

Изделий без обёртки и без кандидатов: **137** (сначала поле «альтернативы» — раздел 1, затем кандидаты); изделий с обёрткой, но без новых кандидатов: **1** (обёртка создана; дальнейший подбор — по мере заполнения поля).
