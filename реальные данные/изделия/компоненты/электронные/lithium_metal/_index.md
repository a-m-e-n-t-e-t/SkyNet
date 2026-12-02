---
id: izdelie_lithium_metal
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: компоненты
исследовательская_группа: group_saft_tadiran
стандарты:
  - ГОСТ 8774-75 (литий металлический, марки ЛЭ1/ЛЭ2 — канон)
  - UN 3090 (транспорт литий-металлических батарей — изделие_litii-tionilhloridnye_batarei)
  - IEC 60086-2 (первичные литиевые элементы)
дополнительные:
  перенос_субстанции: 'ρ 534 / k 85 / Tm 180.5 °C / cp 3580 / σ 1.1e7 перенесены от канонического material_lithium (та же субстанция — металлический Li ≥99.9 %); подтверждение спецификацией фольги: ρ 0.534 г/см³, Tm 180.5 °C (MTI/mtixtl, Li-фольга 0.75 мм 99.9 %)'
  анодная_реакция: 'Li → Li+ + e− (анод); суммарно 4Li + 2SOCl2 → 4LiCl↓ + S + SO2 — продукты растворяются в избытке электролита (crazell.com); номинальное напряжение элемента 3.5–3.6 В'
  теоретическая_ёмкость_анода: 3860
  пассивация: 'спонтанная плёнка LiCl на аноде в SOCl2-электролите: в хранении блокирует ионный транспорт → саморазряд bobbin-элементов как low as 0.7 %/год (Tadiran white paper) и хранение до 20 лет (изделие: T_хранения_лет 20); при подключении нагрузки плёнка частично пробивается — short-term voltage delay (секунды—минуты после длительного/высокотемпературного хранения, восстанавливается), описана Tadiran/Ultralife white papers и X. He 2021 (Cited by 436, пассивность Li-электродов)'
  bobbin_конструкция: 'Li-фольга-лайнер против стенки корпуса + стекловолоконный сепаратор + пористый угольный бобин-катод; альтернатива — spirally wound (jabber/jelly-roll) конструкция с большей площадью и током (batterypowertips.com): bobbin — низкий ток (230 мА макс. непрерывно для D 19 А·ч), но максимальное хранение'
  толщина_фольги: 'bobbin D-элемент: ~0.2–0.5 мм прокатная/прессованная фольга (промышленные спецификации прокатки 0.1–10 мм толщиной × 3–100 мм шириной; research foil 5 мкм–0.75 мм); Li-metal аккумуляторные: 20 мкм ±1 (Ganfeng/Neware-класс); anode-free: 5 мкм Li на Cu-ламинате'
  энергетическая_плотность_элемента: 'до 710 Вт·ч/кг на уровне элемента Li/SOCl2 (VARTA-классификация, 2019); референс D-элемент 19 А·ч × 3.6 В = 68.4 Вт·ч на 100 г = 684 Вт·ч/кг (EVE ER34615) — согласовано'
  рабочие_температуры: '−55…+85 °C (bobbin Li-SOCl2 с Li-анодом; изделие_litii-tionilhloridnye_batarei)'
  безопасность: 'Li-анод реакционноспособен: водород с водой, возгорание при вскрытии/перегреве; герметичный корпус + стекло-металлический ввод; транспортировка UN 3090 (литий-металлические батареи) — класс 9 опасных грузов'
  обоснование_null_механика: 'модуль/Пуассон/ударная/усталостная субстанции Li в роли анода не нормируются как конструкционные характеристики (мягкий щелочной металл, твёрдость 0.6 Мооса; анод работает только в сжатии от сепаратора, не как несущий элемент); консистентно с каноническим material_lithium — там те же поля null'
  обоснование_null_cte: 'CTE анизотропен и фазозависим (α-Li BCC аномально высокий ~46–56e-6 K^-1 по разным осям/температурам, открытые таблицы не консолидированы); для анодного применения критична не CTE, а тепловая совместимость с корпусом (нержавейка 304 CTE 17.2e-6 — уже в части_..._case); консистентно с каноническим material_lithium (null)'
# legacy v9: алиас_обоснование: lithium_metal — металлический литий (Li ≥99.9 %): та же субстанция, что material_lithium — канонический файл уже описывает металлический Li (марки ЛЭ-1/ЛЭ-2 по ГОСТ 8774-75, α-Li BCC, ρ 534 кг/м³, Tm 180.5 °C) и прямо указывает применение_по_умолчанию «анод_первичных_литии_элемен
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://tadiranbat.com/wp-content/uploads/2022/03/Tadiran-White-paper-Understanding-Passivation-bottles.pdf
    дата: '2026-11-08'
  создано: '2026-11-08'
  обновлено: '2026-11-09'
---
# material_lithium_metal — Металлический литий-анод (алиас material_lithium)

## Общее описание

Металлический литий (Li ≥99.9 %, battery-grade / марки ЛЭ-1/ЛЭ-2) — самый лёгкий из металлов (ρ 534 кг/м³) и самый отрицательный стандартный электродный потенциал (−3.04 В vs SHE), что делает его анодом с максимальной теоретической ёмкостью 3860 мА·ч/г среди всех металлов. В bobbin-элементе Li-SOCl2 (референс EVE ER34615 / Tadiran TL-5903, D-размер Ø34.0–34.2 × 61.5 мм, 19 А·ч, 100 г) Li-фольга используется в форме цилиндрического лайнера, прижатого к внутренней стенке стального корпуса, — против угольного бобин-катода, отделённого стекловолоконным сепаратором. Энергоплотность первичного Li/SOCl2-элемента — до 710 Вт·ч/кг, одна из самых высоких среди всех первичных систем.

## Алиас-связь с каноническим файлом

Субстанция «lithium_metal» идентична субстанции канонического файла `материалы/lithium.md` (id material_lithium): металлический Li ≥99.9 % (ГОСТ 8774-75, марки ЛЭ-1/ЛЭ-2), α-Li BCC, ρ 534, Tm 180.5 °C. Канонический файл прямо указывает оптимальное применение «анод_первичных_литии_элементов» (bobbin Li-SOCl2). Данный алиас несёт анодную/device-специфику Li-SOCl2: конструкцию bobbin-анода, электрохимию, пассивацию LiCl и формы фольги. Субстанция-значения (ρ, k, Tm, cp, σ) перенесены от канонического. Алиас-связь по прецедентам: silicon_wafer↔si (#899), plastic_qfp↔epoxy_molding (#904), ceramic_mlcc↔batio3 (#903), gst_chalcogenide↔gst (#905).

## Bobbin-анод Li-SOCl₂: конструкция и электрохимия

Bobbin-конструкция (vs spirally wound) — минимальная межэлектродная площадь: Li-фольга-лайнер на всю высоту цилиндра, стекловолоконный сепаратор, пористый цилиндрический катод из ацетиленовой сажи с PTFE в центре. Анодная реакция: Li → Li⁺ + e⁻; суммарно 4Li + 2SOCl₂ → 4LiCl↓ + S + SO₂, продукты (S, SO₂) растворяются в избытке тионилхлорида. Номинальное напряжение 3.5–3.6 В. Низкая площадь интерфейса ограничивает максимальный непрерывный ток (230 мА для D-элемента 19 А·ч), но именно она в паре с пассивацией даёт саморазряд ≤1 %/год и хранение до 20 лет — ключевые метрики изделия_litii-tionilhloridnye_batarei (счётчики воды/тепла, метрология, телеметрия). Рабочий диапазон −55…+85 °C.

## Пассивация LiCl: напряжение задержки и низкий саморазряд

На поверхности Li-анода в SOCl₂-электролите спонтанно формируется плёнка LiCl — электрон-ион-проводящий слой с порами. В хранении плёнка блокирует паразитный ионный транспорт: саморазряд bobbin-элементов — as low as 0.7 %/год (Tadiran white paper «Understanding the passivation effect»). При подключении нагрузки плёнка частично пробивается (de-passivation), но после длительного или высокотемпературного хранения наблюдается voltage delay — кратковременное падение напряжения (секунды—минуты) до восстановления; явление описано в white papers Tadiran/Ultralife и обзорно X. He 2021 (Cited by 436). Это же свойство защищает Li-SOCl2-элементы при транспортных требованиях UN 3090 (литий-металлические батареи, класс 9).

## Формы Li-металлического анода (фольга/ламинаты)

Промышленная прокатка battery-grade Li-фольги: толщина 0.1–10 мм × ширина 3–100 мм (custom), чистота ≥99.9 %, примеси Na/K/Ca < 0.1 %; research-форматы: фольга 5 мкм–0.75 мм (MTI/mtixtl: 0.75×19 мм, 99.9 %, ρ 0.534, Tm 180.5), Li-чипы Ø16 мм для coin cells (Sigma-Aldrich: 0.6 мм, 25×300 мм, 99.9 %). Перезаряжаемое направление: тонкая фольга 20 мкм ±1 (минимальный избыток Li) и Li-Cu ламинаты 5–20 мкм для anode-free ячеек (в отгруженной ячейке анодного Li нет — Li осаждается на Cu при первом заряде; Qian et al. 2016, 857 цитирований). Ключевая проблема перезаряжаемого Li-metal — dendrites и нестабильный SEI (Wu et al. 2023 Energy Storage Materials; S. Li 2025 sciopen) — в первичных bobbin-элементах не проявляется (один цикл, низкая плотность тока).

## Применение в изделиях

**Используется в частях/изделиях (1 ссылка):**
- `часть_litii-tionilhloridnye_batarei_anode` → izdelie_litii-tionilhloridnye_batarei — Li-анод bobbin-элемента 3S1P-сборки (доля_массы 0.19): Li-фольга-лайнер Ø~34 × 61.5 мм, рабочий объём хранения 20 лет, саморазряд ≤1 %/год, пассивация как защитный механизм.

Каноническая субстанция — material_lithium (металлический Li: изотопный состав, обогащение Li-6/Li-7, сплавы Li-Al/Li-Mg, криогенные фазы) — в анодном применении Li-SOCl2 описан этим алиасом.

## Технологии применения

- Прокатка/прессовка Li-фольги в цилиндрический лайнер (инертная атмосфера AR/He, масло-/сухой процесс)
- Сборка bobbin-элемента: лайнер + сепаратор + угольный катод + заливка SOCl2/LiAlCl4 + герметизация стекло-металлическим вводом
- Контроль чистоты поверхности анода (Na/K/Ca < 0.1 %) против паразитных реакций и пассивационных дефектов

## Источники

- [Tadiran white paper: Understanding the passivation effect — саморазряд bobbin Li-SOCl2 as low as 0.7 %/yr, механизм пассивации LiCl](https://tadiranbat.com/wp-content/uploads/2022/03/Tadiran-White-paper-Understanding-Passivation-bottles.pdf) (обращение 2026-11-08)
- [Ultralife Corporation: Lithium Battery Passivation and De-passivation white paper — voltage delay, де-пассивация нагрузкой](https://ultralifecorporation.com/wp-content/uploads/2026/09/lithium-battery-passivation-de-passivation-whitepaper.pdf) (обращение 2026-11-08)
- [Tadiran Technical Brochure LTC-Batteries — voltage delay phenomenon, пассивационный слой на аноде](https://tadiranbatteries.de/wp-content/uploads/2021/05/Technical-Brochure-LTC-Batteries.pdf) (обращение 2026-11-08)
- [Crazell: Advantages and disadvantages of LiSOCl2 batteries — суммарная реакция 4Li + 2SOCl2 → 4LiCl↓ + S + SO2](https://www.crazell.com/advantages-and-disadvantages-of-lithium-thionyl-chloride-batteries) (обращение 2026-11-08)
- [Battery Power Tips: What is a lithium thionyl chloride battery — bobbin vs spirally wound конструкции](https://www.batterypowertips.com/what-is-a-lithium-thionyl-chloride-battery-2) (обращение 2026-11-08)
- [MTI (tobmachine): Lithium Chips, Strip, Foil — ≥99.9 % Li, custom thickness для Li-metal и solid-state анодов](https://www.tobmachine.com/lithium-metal_c208) (обращение 2026-11-08)
- [mtixtl: Lithium Foil 0.75 mm × 19 mm — purity 99.9 %, melting point 180.5 °C, density 0.534 g/cm³](https://mtixtl.com/products/lithium-foil-0-75-mm-thick-x-19mm-w-x-3000-mm-l-for-li-ion-battery-r-d-22g-bag-eq-lib-lif25) (обращение 2026-11-08)
- [Sigma-Aldrich: Lithium foil, thickness 0.6 mm, 25×300 mm, purity 99.9 % — Li-металлический анод для coin cell](https://www.sigmaaldrich.com/US/en/product/aldrich/gf11597913) (обращение 2026-11-08)
- [Wu et al. 2023, Energy Storage Materials: Li-growth and SEI engineering for anode-free Li-metal rechargeable batteries](https://www.sciopen.com/article/10.34133/energymatadv.0168) (обращение 2026-11-08)
- [J. Wang et al. 2025, RSC Sustainability: challenges and strategies towards high-performance Li metal anodes](https://pubs.rsc.org/sc/article/16/2/552/870167/the-challenges-and-strategies-towards-high) (обращение 2026-11-08)
- [X. He et al. 2021: The passivity of lithium electrodes in liquid electrolytes for primary batteries (Cited by 436)](https://scholar.google.com/scholar?q=The+passivity+of+lithium+electrodes+in+liquid+electrolytes) (обращение 2026-11-08)
- Изделие-контекст: izdelie_litii-tionilhloridnye_batarei (EVE ER34615 / Tadiran TL-5903, bobbin 3S1P, 19 А·ч) — файл изделия и его источники
