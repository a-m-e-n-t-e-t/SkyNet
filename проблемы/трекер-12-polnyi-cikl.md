<!-- skynet-tracker:12 — полный список проблемных файлов -->

# Трекер 12 — единый цикл базы: фундамент Б1–Б3 (справочники → материалы → технологии) + полный цикл С1–С8 (произведения → модели, изделия канона и фантастические материалы → функции/ограничения → пул реальных изделий → декомпозиция → реализации (ворота Т01–Т12) → ии-улучшения → итерация до сходимости) — конвейер — единый алгоритм — алгоритмы/00_единый_алгоритм.md (запросы 2026-12-05/06/07: объединение 00–17; фундамент Б1–Б3 между С5 и С6; С2 дополнена изделиями канона — частями моделей — запрос 2026-12-07))

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-08 03:21:58 UTC

Стадий: **11** (С1–С8 полный цикл + фундамент Б1–Б3 между С5 и С6, `konstanty.py: EDINYI_TSIKL`); моделей: **41** (средний процент 73%, полный цикл прошли **0**); **следующий шаг: Б1 — справочники базы: висячие ссылки на стандарты (создать карточку по единому алгоритму, раздел 3.6)**. Снимок фундамента: стандартов 172 (висячих ссылок 161), групп 84 (висячих 0), материалов 238 (cas заполнен 92, без номера 146; null-долг свойств 1585 полей — блокирующая очередь Б2: без заполненных свойств корректное выполнение С7 невозможно (директива 2026-12-07; партиями Трекера 1); дублей по CAS 0 групп), технологий 140 (висячих 0). Снимок цикла: произведений 52 (висячих ссылок 0), моделей без expected_subsystems 0, с канон_изделия 37 (изделия канона — части моделей; без канон_изделия 0 — веб-поиск устройств канона), без канонной массы 0 (null по канону с обоснованием: 3), фантастических материалов канона 3, изделий 190 (без декомпозиции 0, частей 562), кандидатов улучшений 142 (без обёрток 56), нарушений Т01–Т12 **4134** (критических — 747).

## 1. Сводка по стадиям

| Стадия | Что делает | Метрики | В очереди |
|---|---|---|---:|
| **С1** канон произведений | найти все произведения по вселенной Скайнет | карточек произведений: 52; ссылок моделей резолвится: 52 | 0 |
| **С2** модели техники, изделия канона и фантастические материалы | найти все модели техники Скайнет, изделия канона (части моделей) и фантастические материалы канона | моделей (тип: модель_SkyNet): 41; с expected_subsystems: 41; с канон_изделия (изделия канона — части моделей: устройства): 37; канон-изделия по причине (канон устройства не описывает): 4; фантастических материалов (канон, раздел 3.9): 3 | 0 |
| **С3** функции и ограничения моделей | найти все функции и ограничения каждой модели | моделей с «функции»: 41; с канонной массой: 38; масса null по канону (обоснование): 3; с expected_subsystems: 41 | 0 |
| **С4** пул реальных изделий | найти реальные изделия, выполняющие похожие или те же функции | карточек изделий (верхний уровень): 190; занято категорий: 5 из 5; моделей со ссылками на изделия в реализациях: 41 | 0 |
| **С5** декомпозиция изделий | выполнить декомпозицию всех изделий | изделий верхнего уровня: 190; из них с декомпозицией (дочерние_части): 115; неделимых целиком (уровень «неделимый»): 75; карточек частей: 562; полнота состава проверена (материалы и технологии, охват): 52; сверено только по материалам (охват «материалы» — пересверка): 0; полнота не требует сверки (не_проверено с причиной): 138 | 0 |
| **Б1** справочники базы | создать справочники: стандарты и исследовательские группы (на них ссылаются материалы, технологии, изделия) | карточек стандартов: 172; карточек исследовательских групп: 84 | 161 |
| **Б2** материалы | найти и заполнить карточки материалов (вещества реальных изделий: свойства с источниками, CAS, цены, дедупликация) | карточек материалов: 238; заглушек (пустой_шаблон + заглушка): 0; cas заполнен (N-N-N): 92; cas null — без номера (смеси/сплавы; обоснование — комментарий поля): 146; null-долг свойств (без причины — блокирует С7, директива 2026-12-07; Трекер 1): 1585 полей / 106 карточек; дублей по CAS (лишних карточек): 0 | 106 |
| **Б3** технологии | найти и заполнить карточки технологий (процессы обработки, сборки, покрытия; материалы и оборудование с источниками) | карточек технологий: 140 | 0 |
| **С6** реализации моделей | на основе изделий создать реализацию каждой модели на основе реальных изделий, материалов и технологий (модель должна иметь схожие параметры и выполнять те же функции, что и в произведениях) | средний процент выполнения: 73; моделей со 100% подсистем: 0; карточек реализаций: 703; нарушений Т01–Т12: 4134; — из них критических: 747 | 10 |
| **С7** ии-улучшения изделий | попытаться улучшить каждое изделие путём изменения материалов и добавления или изменения технологий производства изделий | кандидатов в очереди: 142; изделий-предков с обёртками §12.7: 2; кандидатов без обёрток: 56 | 607 |
| **С8** итерация цикла | на основе улучшенных изделий повторить шаг 6 | моделей с ии-вариантом реализаций: 11; моделей с полным циклом (100% + ии): 0; моделей на повторной сборке С6: 0 | 0 |

## 2. Очередь Б1 — справочники базы

### висячие ссылки на стандарты (создать карточку по единому алгоритму, раздел 3.6) (161)

- `IEC 61788` — 1 ссылок
- `ISO 6507-1 (определение твёрдости по Виккерсу — методика Yu et al. 2024)` — 1 ссылок
- `ASTM C697` — 1 ссылок
- `ASTM C750 (порошок карбида бора ядерной чистоты)` — 1 ссылок
- `ASTM C751 (гранулы карбида бора ядерной чистоты)` — 1 ссылок
- `ГОСТ 5744-75 (порошки карбида бора)` — 1 ссылок
- `IEC 62830 (полупроводниковые приборы — термоэлектрические приборы)` — 1 ссылок
- `ASTM D1765 — классификация углеродно-технических саж для каучука` — 1 ссылок
- `ASTM D2414 — маслопоглощение (DBP absorption — показатель structure)` — 1 ссылок
- `ASTM D6556 — tint strength / удельная поверхность` — 1 ссылок
- `ASTM D1510 — йодное число (активность поверхности)` — 1 ссылок
- `DIN EN 60672 (керамические электроизоляционные материалы, класс C-7xx)` — 1 ссылок
- `ISO 6474` — 1 ссылок
- `ASTM C1326` — 1 ссылок
- `ISO 14705` — 1 ссылок
- `IAEA SSR-6 (перевозка радиоактивных материалов)` — 1 ссылок
- `IEC 60122` — 1 ссылок
- `IPC-4204/4206 (гибкие диэлектрики для FPC)` — 1 ссылок
- `ISO 527 (растяжение пластиков)` — 1 ссылок
- `ISO 11359 (ТКЛР ТМА)` — 1 ссылок
- `ISO 75 (HDT/B — теплостойкость под нагрузкой)` — 1 ссылок
- `ISO 1874 (материалы для литья PA66)` — 1 ссылок
- `ISO 22007 (теплопроводность)` — 1 ссылок
- `DIN EN ISO 1183-1 A (плотность)` — 1 ссылок
- `ISO 815-1` — 1 ссылок
- `ASTM F2029-22 (практика измерения водородного кроссовера PEM-мембран)` — 1 ссылок
- `EN AW-1050A (Al99.5, номер 3.0255)` — 1 ссылок
- `ASTM B491 (фольга и лента)` — 1 ссылок
- `ISO 6361-1/-2 (полуфабрикаты алюминиевые)` — 1 ссылок
- `ГОСТ 11069-2019 (аналоги АД1/АД0)` — 1 ссылок
- `ГОСТ 8774-75 (литий металлический, марки ЛЭ1/ЛЭ2)` — 1 ссылок
- `ASTM B160 (пруток, стержень Ni 200/201)` — 1 ссылок
- `ASTM F3 (Ni для электронных применений)` — 1 ссылок
- `ASTM B561 (рафинированная платина, поставка)` — 1 ссылок
- `IEC 60584-1 (термопары тип S/R, классы допусков)` — 1 ссылок
- `ITS-90` — 1 ссылок
- `SEMI M8 (поликремний, сорта по содержанию доноров/акцепторов)` — 1 ссылок
- `ГОСТ 19658-81 (кремний монокристаллический для изделий электронной техники)` — 1 ссылок
- `NP-086-15 (теплоносители ЯЭУ, РФ)` — 1 ссылок
- `ASTM E2653 (sodium technology)` — 1 ссылок
- `ГОСТ 859-2014 (марки меди, М1)` — 1 ссылок
- `ASTM D7219 (ядерный графит блоков HTGR)` — 1 ссылок
- `ASTM D8202 (свойства ядерного графита)` — 1 ссылок
- `ГОСТ 10007-81 (фторопласт-4, технические условия)` — 1 ссылок
- `ISO 845` — 1 ссылок
- `ISO 844` — 1 ссылок
- `DIN 53516 (истирание абразивом)` — 1 ссылок
- `ASTM B241 / B241M (трубы)` — 1 ссылок
- `ASTM B247 (поковки)` — 1 ссылок
- `EN 755-9 (EN AW-6063)` — 1 ссылок
- `ASTM B194 (лист и плита из медно-бериллиевого сплава)` — 1 ссылок
- `ASTM B196 (пруток и брусок)` — 1 ссылок
- `ASTM B197 (проволока)` — 1 ссылок
- `ASTM B198 (полоса)` — 1 ссылок
- `AMS 4530 (брусок/пруток, закалённый и состаренный)` — 1 ссылок
- `MGC BT resin — торговое семейство смол и препрегов` — 1 ссылок
- `MGC HFBT — безгалогенная BT для IC plastic packages` — 1 ссылок
- `US4456712A — базовый патент bismaleimide triazine compositions` — 1 ссылок
- `ASTM D4018 (углеродные волокна)` — 1 ссылок
- `ASTM D7290 (структурные композиты)` — 1 ссылок
- `ISO 14062 (CFRP для авиации)` — 1 ссылок
- `JEDEC JESD235 (STT-MRAM, для сравнения)` — 1 ссылок
- `ASTM C638 (aggregates for radiation-shielding concrete)` — 1 ссылок
- `ГОСТ 27006 (бетоны тяжёлые)` — 1 ссылок
- `ASTM B301` — 1 ссылок
- `ГОСТ 18175-78` — 1 ссылок
- `ASTM B443` — 1 ссылок
- `ASTM B446` — 1 ссылок
- `AMS 5596` — 1 ссылок
- `AMS 5597` — 1 ссылок
- `API 6A` — 1 ссылок
- `NACE MR0175` — 1 ссылок
- `JIS Z 3282 / ISO 9453 — составы бессвинцовых припоев` — 1 ссылок
- `IPC-9701 — квалификация паяных соединений BGA по термоциклам` — 1 ссылок
- `ASTM C1259` — 1 ссылок
- `ASTM B344 (NiCr electrical resistance wire)` — 1 ссылок
- `ASTM E794 (DSC для phase transitions)` — 1 ссылок
- `ГОСТ 21930-76` — 1 ссылок
- `ГОСТ 21931-76` — 1 ссылок
- `ISO 9453 (мягкие припои — химсоставы и формы; сплав 101 Sn63Pb37)` — 1 ссылок
- `ASTM B32 (мягкие припои, марка Sn63)` — 1 ссылок
- `MIL-DTL-11821` — 1 ссылок
- `MIL-W-22759 (aerospace wire)` — 1 ссылок
- `ASTM B265` — 1 ссылок
- `ASTM F136 / ISO 5832-3 (имплантабельный Ti-6Al-4V ELI)` — 1 ссылок
- `AMS 4967` — 1 ссылок
- `ISO 7823-1 (PMMA листы, литые)` — 1 ссылок
- `ISO 7823-2 (PMMA листы, экструзионные)` — 1 ссылок
- `ASTM D4802` — 1 ссылок
- `ASTM B777 Grade 1 (ρ 16.85–17.30 г/см³, UTS ≥758 МПа, YS ≥517 МПа, δ ≥5 %, HRC ≤32)` — 1 ссылок
- `MIL-T-21014D Class 1 (высокоплотный вольфрамовый сплав 90 % W)` — 1 ссылок
- `AMS 7725E Class 1 Type 2 (W-Ni-Fe бруски/заготовки)` — 1 ссылок
- `SAE AMS-T-21014` — 1 ссылок
- `IEEE 2700-2018 (сенсоры)` — 1 ссылок
- `ISO 4762 (M8)` — 1 ссылок
- `ASTM F136 (Ti-6Al-4V)` — 1 ссылок
- `чистота 4N/5N (99.99 %/99.999 % Al) — товарные классы heavy bonding wire (Inseto IKB-037)` — 1 ссылок
- `NASA/TM—2018-219944` — 1 ссылок
- `NASA GRC ASRG EU Specs` — 1 ссылок
- `ISO 4115 (металлический фетр)` — 1 ссылок
- `JEDEC MS-001 (DIP)` — 1 ссылок
- `IPC-6012 (жёсткие платы)` — 1 ссылок
- `BME/PME — технологии внутренних электродов (Ni vs Ag/Pd)` — 1 ссылок
- `ASTM D3039 (растяжение полимерных композитов)` — 1 ссылок
- `ASTM D6641 (сжатие UD-композитов)` — 1 ссылок
- `ASTM D2344 (короткопролётный изгиб)` — 1 ссылок
- `TORAYCA T1100G fiber spec / prepreg 3960 (отверждение 177 °C)` — 1 ссылок
- `SB-U-01…04 — внутренние методики испытаний Sumitomo Bakelite` — 1 ссылок
- `JEDEC JESD22 — методы надёжностных испытаний памяти (endurance/retention/TID-квалификация PCM)` — 1 ссылок
- `AEC-Q100 — квалификация ePCM-компонентов automotive` — 1 ссылок
- `IPC-6012` — 1 ссылок
- `EPJ Appl. Phys. 80, 20901 (2017)` — 1 ссылок
- `ASTM D4018` — 1 ссылок
- `ISO 10618` — 1 ссылок
- `JIS C 5101-11` — 1 ссылок
- `ГОСТ 8774-75 (литий металлический, марки ЛЭ1/ЛЭ2 — канон)` — 1 ссылок
- `IEC 60086` — 1 ссылок
- `ASTM B1 (твёрдотянутая медная проволока)` — 1 ссылок
- `ASTM B2 (среднеотожжённая проволока)` — 1 ссылок
- `ASTM B3 (мягкая/отожжённая проволока)` — 1 ссылок
- `Micromachines 12:913 (2021)` — 1 ссылок
- `JEDEC JESD22` — 1 ссылок
- `10 CFR 50` — 1 ссылок
- `ASTM C750` — 1 ссылок
- `ASTM E2653` — 1 ссылок
- `ASTM D7219` — 1 ссылок
- `ASTM C638` — 1 ссылок
- `ASTM C534` — 1 ссылок
- `EN 50598` — 1 ссылок
- `EN 13345` — 1 ссылок
- `PED` — 1 ссылок
- `IPC-2221` — 1 ссылок
- `BCI specifications` — 1 ссылок
- `NREL 89857 (2024)` — 1 ссылок
- `EN 755-9 (EN AW-6063-T5)` — 1 ссылок
- `Resonac CEL-9240 ZHF10HT3W / HF10, CEL-8240 HF10, CEL-9200 HF10 / HF9 — марки leadframe EMC` — 1 ссылок
- `JEDEC MS-024 (QFP размеры тела/шаг выводов семейство)` — 1 ссылок
- `ГОСТ 26996-86 (полипропилен и сополимеры пропилена — марки сырья)` — 1 ссылок
- `ASTM F316 (поровые характеристики мембранных фильтров — bubble point / пористость)` — 1 ссылок
- `ISO 3547-1 (цилиндрические втулки скольжения, размеры/допуски серии)` — 1 ссылок
- `DIN 1494 (втулки DU/DX-типа, германская классификация)` — 1 ссылок
- `AEC-Q101` — 1 ссылок
- `IDTechEx Die-Attach Trend (2024)` — 1 ссылок
- `ASTM C1728 Type III Grade 1A` — 1 ссылок
- `JEDEC JEP180 (guideline for SiC power device qualification)` — 1 ссылок
- `AQG 324 (автомобильная квалификация силовых модулей, включая SiC)` — 1 ссылок
- `SEMI M106 (SiC substrate specification)` — 1 ссылок
- `SEMI M59 (пластины 300 мм)` — 1 ссылок
- `SEMI M6 (боковые поверхности/фаски) — семейство стандартов пластин` — 1 ссылок
- `ISO 2286-2 (поверхностная плотность и толщина покрытых тканей)` — 1 ссылок
- `ASTM D578 (стеклоткань E-типа)` — 1 ссылок
- `ASTM D2256` — 1 ссылок
- `ISO 2062` — 1 ссылок
- `ASTM D885 (текстильные тросы и верёвки из промышленных волокон)` — 1 ссылок
- `Honeywell Spectra fiber spec AFC-SP-012 (Capability Guide, S-900/S-1000/HT)` — 1 ссылок
- `ASTM C1728` — 1 ссылок
- `MIL-T-10727` — 1 ссылок
- `ASTM D4020` — 1 ссылок
- `ISO 5834-1` — 1 ссылок
- `ISO 5834-2` — 1 ссылок
- `ASTM F648` — 1 ссылок

## 3. Очередь Б2 — материалы

### null-долг свойств — БЛОКИРУЮЩАЯ очередь (директива 2026-12-07: без заполненных свойств прогноз С7 по значимым_параметрам и «альтернативы» некорректны — «нет данных по значимым» (ai_improvements.py); до нуля null-долга С7 не выполняется; cas-без-номера и дубли по CAS — фоновые, не блокируют) (106)

- `metapoverhnost` — 21 null-полей
- `12069-32-8` — 20 null-полей
- `akusticheskii_metamaterial` — 20 null-полей
- `carbon_paper` — 20 null-полей
- `cuchr1zr` — 20 null-полей
- `elektrohromnyi_polimer_ecp` — 20 null-полей
- `lce` — 20 null-полей
- `phde` — 20 null-полей
- `spring_steel` — 20 null-полей
- `steel_1045` — 20 null-полей
- `teng` — 20 null-полей
- `uv-absorbing_pmma` — 20 null-полей
- `w-ni-fe` — 20 null-полей
- `100cr6` — 19 null-полей
- `32131-17-2` — 19 null-полей
- `bt_abf_substrate` — 19 null-полей
- `cast_iron` — 19 null-полей
- `epdm-kevlar` — 19 null-полей
- `inconel_625` — 19 null-полей
- `m-rgo` — 19 null-полей
- `magnitoreologicheskii_elastomer` — 19 null-полей
- `nbr_polisaharid_bentonit` — 19 null-полей
- `sinteticheskoe_maslo_pao` — 19 null-полей
- `skoropolimerizuyuschiisya_poliuretan` — 19 null-полей
- `ss_aisi_304` — 19 null-полей
- `ti-argonovyi_kompozit` — 19 null-полей
- `12626-81-2` — 18 null-полей
- `1317-33-5` — 18 null-полей
- `24937-78-8` — 18 null-полей
- `al_6061-t6` — 18 null-полей
- `algaas` — 18 null-полей
- `emc_underfill` — 18 null-полей
- `ferrozhidkost` — 18 null-полей
- `inconel_718` — 18 null-полей
- `mcraly` — 18 null-полей
- `nizn_ferrit` — 18 null-полей
- `sic_b4c_nanostrukturirovannyi_gibrid` — 18 null-полей
- `silikon-pena_20_30_shore_a` — 18 null-полей
- `taal3_wal5_al2o3` — 18 null-полей
- `tab2-podsloi` — 18 null-полей
- `ti-al-nb` — 18 null-полей
- `10034-99-8` — 17 null-полей
- `12005-67-3` — 17 null-полей
- `12007-25-9` — 17 null-полей
- `becu` — 17 null-полей
- `gofrirovannyi_silikon` — 17 null-полей
- `half-heusler` — 17 null-полей
- `ingaas` — 17 null-полей
- `karbon` — 17 null-полей
- `kompozit_ti-6al-4v_10_ob_tic` — 17 null-полей
- `mo_hf_w_ti_si2_nb-podsloi` — 17 null-полей
- `mosi2_tasi2_keramicheskoe_pokrytie` — 17 null-полей
- `nife_gdc` — 17 null-полей
- `nikasil` — 17 null-полей
- `p_vdf-trfe-ctfe` — 17 null-полей
- `po-210` — 17 null-полей
- `skutterudit` — 17 null-полей
- `sr-90` — 17 null-полей
- `ti-mmc` — 17 null-полей
- `trimodalnyi` — 17 null-полей
- `u-235` — 17 null-полей
- `yb2sio5` — 17 null-полей
- `β-metal` — 17 null-полей
- `12033-89-5` — 16 null-полей
- `low_iron_glass` — 16 null-полей
- `ltcc_substrate` — 16 null-полей
- `wc-co` — 16 null-полей
- `1304-56-9` — 15 null-полей
- `174899-82-2` — 15 null-полей
- `7429-90-5` — 15 null-полей
- `laurin` — 15 null-полей
- `marm-247` — 15 null-полей
- `steel_4140` — 15 null-полей
- `7719-09-7` — 14 null-полей
- `gallinstan` — 14 null-полей
- `steel_4340` — 14 null-полей
- `ta-10w` — 14 null-полей
- `7439-88-5` — 13 null-полей
- `7440-47-3` — 13 null-полей
- `invar_36` — 13 null-полей
- `7440-32-6` — 12 null-полей
- `9002-83-9` — 12 null-полей
- `9052-19-1` — 12 null-полей
- `steel_4150` — 12 null-полей
- `24937-79-9` — 11 null-полей
- `kovar` — 11 null-полей
- `nitinol` — 11 null-полей
- `carbon_ptfe` — 9 null-полей
- `112-24-3` — 8 null-полей
- `74-82-8` — 7 null-полей
- `7440-37-1` — 7 null-полей
- `7440-59-7` — 7 null-полей
- `124-38-9` — 6 null-полей
- `756-13-8` — 6 null-полей
- `7664-41-7` — 6 null-полей
- `1333-86-4` — 4 null-полей
- `al_bondwire` — 4 null-полей
- `25068-38-6` — 3 null-полей
- `borosilikatnoe_steklo` — 2 null-полей
- `ceramic_mlcc` — 2 null-полей
- `epoxy_molding` — 2 null-полей
- `1344-28-1` — 1 null-полей
- `7440-56-4` — 1 null-полей
- `7440-74-6` — 1 null-полей
- `epoksid_epon_828_teta` — 1 null-полей
- `fr4` — 1 null-полей

## 4. Очередь С6 — реализации моделей

### модели с минимальным процентом (первые 10) (10)

- `SkyNet-Core` — 57%
- `SkyNet-DefenseGrid` — 57%
- `SkyNet-Turret` — 57%
- `SkyNet-HKAerial` — 58%
- `SkyNet-T3000` — 60%
- `SkyNet-T5000` — 60%
- `SkyNet-T70` — 60%
- `SkyNet-T888` — 60%
- `SkyNet-HKSubmarine` — 67%
- `SkyNet-Hydrobot` — 67%

## 5. Очередь С7 — ии-улучшения изделий

### изделия с кандидатами улучшений, но без обёрток (56)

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
- `izdelie_marx_generator`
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
- `izdelie_reversivnye_pelte`
- `izdelie_sensora_volnovogo_fronta`
- `izdelie_sic_mosfet`
- `izdelie_starlink_mini`
- `izdelie_stm32`
- `izdelie_stm32h743`
- `izdelie_superkondensatory`
- `izdelie_termomoduli_pelte`
- `izdelie_tsa`
- `izdelie_tverdotelnye_akkumulyatory`
- `izdelie_tverdotelnyi_mmwave_radar`
- `izdelie_ultrakorotkoimpulsnye_lazery`
- `izdelie_vodorodnye_toplivnye_elementy`

### записи BOM без значимые_параметры (прогноз заблокирован) (551)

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
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_anode` — материал `7429-90-5`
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
- `часть_asrg_rabochee_telo` — материал `7440-59-7`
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
- `часть_dea_elastomernaya_membrana` — материал `63148-62-9`
- `часть_dea_podatlivye_elektrody` — материал `1333-86-4`
- `часть_dea_zhestkaya_rama` — материал `al_6061-t6`
- `часть_dea_vysokovoltnye_vyvody` — материал `7440-50-8`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_elastomernaya_membrana` — материал `63148-62-9`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_podatlivye_elektrody` — материал `1333-86-4`
- `часть_dielektricheskie_elastomernye_datchiki_de_datchiki_rama_s_kontaktami` — материал `al_6061-t6`
- `часть_dvoinaya_sshitaya_magnitnaya_myshtsa_unist_magnitokompositnaya_obolochka` — материал `63394-02-5`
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
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zhidkostnyi_kontur` — материал `63394-02-5`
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
- `часть_flir_lwir_2_vue_tz20_ventilyator` — материал `pbt_gf30`
- `часть_gidravlicheskie_iskusstvennye_myshtsy_makkibbena_elastomernyi_puzyr` — материал `63394-02-5`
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
- `часть_gr801_noel-v_risc-v_thermal_pad` — материал `63394-02-5`
- `часть_gr801_noel-v_risc-v_pins` — материал `splav_sn-pb`
- `часть_gr801_noel-v_risc-v_capacitors` — материал `12047-27-7`
- `часть_gr801_noel-v_risc-v_pcb` — материал `25036-53-7`
- `часть_granatomet_m320_stvolnaya_gruppa` — материал `steel_4140`
- `часть_granatomet_m320_korpus` — материал `al_6061-t6`
- `часть_granatomet_m320_usm` — материал `32131-17-2`
- `часть_granatomet_m320_kronshtein_picatinny` — материал `al_6061-t6`
- `часть_granatomet_m320_perednyaya_rukoyatka` — материал `32131-17-2`
- `часть_granatomet_m320_mehanicheskiy_pritsel` — материал `32131-17-2`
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
- `часть_lidar_os1_modul_pelte` — материал `1304-82-1`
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
- `часть_loop_heat_pipe_lhp_rabochee_telo` — материал `7664-41-7`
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
- `часть_marx_generator_spark_gaps` — материал `1344-28-1`
- `часть_marx_generator_resistors` — материал `nichrome`
- `часть_marx_generator_output_terminal` — материал `7440-50-8`
- `часть_marx_generator_insulator` — материал `1344-28-1`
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
- `часть_reversivnye_pelte_ceramic_top` — материал `1344-28-1`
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
- `часть_termomoduli_pelte_ceramic_top` — материал `1344-28-1`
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

## 6. Полный цикл по моделям

| Модель | Процент | Карточек ии | Статус цикла |
|---|---:|---:|---|
| `SkyNet-Core` | 57% | 0 | в работе (С6) |
| `SkyNet-DefenseGrid` | 57% | 0 | в работе (С6) |
| `SkyNet-Turret` | 57% | 0 | в работе (С6) |
| `SkyNet-HKAerial` | 58% | 7 | в работе (С6) |
| `SkyNet-T3000` | 60% | 0 | в работе (С6) |
| `SkyNet-T5000` | 60% | 0 | в работе (С6) |
| `SkyNet-T70` | 60% | 0 | в работе (С6) |
| `SkyNet-T888` | 60% | 0 | в работе (С6) |
| `SkyNet-HKSubmarine` | 67% | 0 | в работе (С6) |
| `SkyNet-Hydrobot` | 67% | 0 | в работе (С6) |
| `SkyNet-MKSub` | 67% | 0 | в работе (С6) |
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
| `SkyNet-Aerostat` | 75% | 0 | в работе (С6) |
| `SkyNet-AerostatBomber` | 75% | 0 | в работе (С6) |
| `SkyNet-HKDrone` | 75% | 0 | в работе (С6) |
| `SkyNet-MKNaval` | 80% | 0 | в работе (С6) |
| `SkyNet-T1` | 80% | 0 | в работе (С6) |
| `SkyNet-T20` | 80% | 0 | в работе (С6) |
| `SkyNet-T200` | 80% | 0 | в работе (С6) |
| `SkyNet-T300` | 80% | 0 | в работе (С6) |
| `SkyNet-T400` | 80% | 0 | в работе (С6) |
| `SkyNet-T500` | 80% | 0 | в работе (С6) |
| `SkyNet-T600Early` | 80% | 0 | в работе (С6) |
| `SkyNet-T7T` | 80% | 0 | в работе (С6) |
| `SkyNet-T800` | 80% | 10 | в работе (С6) |
| `SkyNet-T850` | 80% | 9 | в работе (С6) |
| `SkyNet-MotoTerminator` | 89% | 0 | в работе (С6) |
| `SkyNet-T100Wheeled` | 89% | 0 | в работе (С6) |
| `SkyNet-T202` | 89% | 0 | в работе (С6) |
| `SkyNet-T204` | 89% | 0 | в работе (С6) |
| `SkyNet-T1000` | 90% | 1 | в работе (С6) |
| `SkyNet-T1001` | 90% | 1 | в работе (С6) |
