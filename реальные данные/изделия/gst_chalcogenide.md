---
id: izdelie_gst_chalcogenide
тип: изделие
категория: электроника
уровень_иерархии: неделимый
уровень_номер: 1
подсистема: компоненты
исследовательская_группа: group_intel_micron
стандарты:
  - JEDEC JESD22 — методы надёжностных испытаний памяти (endurance/retention/TID-квалификация PCM)
  - AEC-Q100 — квалификация ePCM-компонентов automotive
  - MIL-STD-883 / ESCC — радиационные испытания космических NVM (TID/SEE)
дополнительные:
  класс_компонента: электронные
  перенос_субстанции: 'ρ 6150 / k 0.5 / Tm 621 °C / cp 210 перенесены от канонического material_gst (та же субстанция Ge2Sb2Te5); аморфная фаза ~5900, fcc ~6300 кг/м³; всё PCM-устройство-специфичное — новое в этом алиасе'
  ячейка_и_подогреватель: 'PCM-ячейка: объём GST между двумя электродами, один из них — W/TiN-подогреватель (bottom electrode contact), фокусирующий Джоулево тепло в объёме переключения; граничное тепловое сопротивление GST/W определяет КПД нагрева и порог RESET (Aryana 2021)'
  3d_xpoint_кристалл: 'teardown TechInsights (2017): кристалл 3D XPoint 206.5 мм² (16.16×12.78 мм), 91.4 % площади — массив памяти, GST-основана; Intel/Micron никогда официально не подтверждали PCM-природу 3D XPoint, teardown снял спор («Why 3D XPoint Isn''t PCM» дискуссия); бизнес Optane свёрнут Intel в 2022, Micron продала fab Lehi (2021)'
  переключение: 'SET — длинный умеренный импульс (кристаллизация 150–400 °C); RESET — короткий высокоэнергетический импульс: расплав + закалка >10^9 K/с (канонический файл); энергоуровень iPCM: SET 90 пДж (0.3 мА × 3 В × 100 нс, Simpson 2011) — на порядок ниже классической mushroom-ячейки'
  endurance_retention: 'endurance 10^8–10^9 циклов, retention 10 лет при 85 °C — типовые спецификации PCM на GST-225 (Wong et al., arXiv:1001.1164 — тот же источник, что у канонического файла); главное преимущество над flash: нет зарядовой деградации туннельного оксида'
  tid_стойкость: 'TID-стойкость на уровне Мрад(Si) (Zhou 2013, протоны); механизм — хранение в атомной конфигурации (не заряд) + самозалечивание аморфной сети через рекомбинацию разорванных связей (Konstantinou 2018); heavy-ion SEU-испытания 4kb PCM-массивов с радиационно-стойкой CMOS-периферией (Serra 2020); уязвимость — периферийная CMOS, не GST-массив'
  обоснование_null_механика: 'модуль/Пуассон/ударная/усталостная субстанции GST в открытых источниках не нормируются как конструкционные характеристики (материал работает тонкими плёнками 10–100 нм в ячейке; механика плёнок исследуется наноиндентированием) — обоснованный null, консистентно с каноническим material_gst'
  обоснование_null_cte: 'CTE тонкоплёночного GST зависит от фазы (аморфная/кристаллическая) и в открытых таблицах не консолидирован — обоснованный null, перенос от канонического'
  обоснование_null_электропроводность: 'проводимость GST — на 5 порядков зависит от фазы (переключаемый параметр); диапазон 2.2e4…5e6 См/м (аморфная/кристаллическая) разнесён по фазам в каноническом файле — в агрегат-поле не консолидируется, обоснованный null'
# legacy v9: алиас_обоснование: gst_chalcogenide — халькогенид GST (Ge2Sb2Te5, GST-225): та же субстанция, что material_gst — канонический файл уже описывает Ge2Sb2Te5 с фазами (аморфная/метастабильная fcc/гексагональная/жидкая) и стехиометриями псевдобинарной системы GeTe:Sb2Te3; алиас-связь по прецедентам sil
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.techinsights.com/blog/intel-3d-xpoint-memory-die-removed-intel-optanetm-pcm-phase-change-memory
    дата: '2026-11-08'
  создано: '2026-11-08'
  обновлено: '2026-12-06'
---
# material_gst_chalcogenide — Халькогенид GST для PCM-ячеек (алиас Ge2Sb2Te5)

## Описание

Полипропиленовая микропористая мембрана — фильтрующий компонент (разделение по размеру пор).

## Общее описание

gst_chalcogenide — материал PCM-ячейки: наноразмерный объём фазопереходного халькогенида **Ge2Sb2Te5 (GST-225), той же субстанции, что `material_gst`** (канонический файл описывает фазы и стехиометрии). Алиас-связь по прецедентам silicon_wafer↔si (#899), plastic_qfp↔epoxy_molding (#904), ceramic_mlcc↔batio3 (#903). В этом файле — специфика устройства: архитектура ячейки (mushroom / confined / iPCM), W-подогреватель, токи и энергии переключения, **радиационная стойкость** (изделие_pcm декларирует «радиационно-стойкую PCM») и контекст 3D XPoint.

Принцип: бит хранится в атомной конфигурации — аморфная фаза (RESET, закалка из расплава >10^9 K/с) против метастабильной кубической fcc (SET, кристаллизация 150–400 °C) — с контрастом сопротивления ~5 порядков. Поскольку заряд не хранится, нет деградации туннельного оксида flash-типа: endurance 10^8–10^9 циклов и retention 10 лет при 85 °C (Wong et al., arXiv:1001.1164).

## Архитектура ячейки и 3D XPoint

PCM-ячейка — объём GST между двумя электродами, нижний — W/TiN-подогреватель (bottom electrode contact): Джоулево тепло фокусируется в объёме переключения, граничное тепловое сопротивление GST/W задаёт КПД нагрева и порог RESET (Aryana 2021). Эволюция геометрии: классическая mushroom (простая, но RESET-ток единицы мА) → confined (отверстие в диэлектрике, ток на порядок ниже) → iPCM-суперрешётка GeTe/Sb2Te3 (переключение на интерфейсе, SET 90 пДж: 0.3 мА × 3 В × 100 нс — Simpson 2011).

Cross-point интеграция (ячейка + селектор, без транзистора) реализована в 3D XPoint Intel/Micron: teardown TechInsights показал кристалл 206.5 мм² (16.16×12.78 мм) с 91.4 % площади под массивом памяти и GST-основу — официального подтверждения PCM-природы от Intel/Micron не было, teardown закрыл дискуссию «Why 3D XPoint Isn't Phase Change Memory». Бизнес свёрнут: Micron продала fab Lehi в 2021, Intel закрыла Optane в 2022 — но архитектура остаётся эталоном storage-class памяти.

## Радиационная стойкость (профиль изделия_pcm)

Хранение в атомной конфигурации даёт intrinsic стойкость к TID: протонная имплантация GST-PCM показала robustness на уровне Мрад(Si) (Zhou 2013). Механизм раскрыт ab-initio (Konstantinou 2018): разорванные радиацией связи аморфной сети GST самовосстанавливаются (рекомбинация дефектов) — материал «лечит» себя сам. Heavy-ion испытания 4kb PCM-массивов с радиационно-стойкой CMOS (Serra 2020) локализуют уязвимость в периферийной CMOS, а не в GST-массиве; Ge-rich и интерфейсные варианты повышают запас. Это делает GST-PCM кандидатом для космических NVM наравне с MRAM.

## Технологии получения

GST осаждается магнетронным напылением или CVD плёнками 10–100 нм на CMOS-обвязку с W/TiN-подогревателем (стек: W-подогреватель → GST → верхний электрод TiN/W), затем интегрируется в back-end ячейки; для cross-point — самоориентируемые стеки PCM+селектор. Легирование N/C и Ge-rich сдвиг стехиометрии настраивают сопротивление аморфной фазы, RESET-ток и термостабильность (Wang 2025 — ePCM). Декомпозиция GST-сплавов при термообработке контролируется стехиометрией (Abou El Kheir 2021).

## Применение в изделиях

**Используется в частях/изделиях (1 ссылка):**
- `часть_pcm_cell_array` → izdelie_pcm — массив PCM-ячеек GST (доля_массы 0.24): радиационно-стойкая память 8 Гб в формате 12×12×1 мм, источник-прототип Intel/Micron 3D XPoint; селектор ячейки — silicon_wafer (часть_pcm_selector).

Каноническая субстанция — material_gst (GST-225: фазы, стехиометрии GeTe:Sb2Te3, AIST-альтернатива) — в применении PCM-ячейки описан этим алиасом.

## Состав

Однокомпонентное изделие (материал-компонент): составных частей не выделяется, декомпозиция не применяется. Состав и структура материала — в карточке материала (см. «Используемые материалы»).

## Принцип работы

Фазовая память: Ge₂Sb₂Te₅ переключается аморфный↔кристаллический нагревом импульсами; сопротивление фаз отличается на порядки — биты.

## Варианты реализации

- Плёнки GST разного стехиометрического состава (2-2-5 / 2-2-5N).
- Материалы PCM под ячейки разного масштаба.

## Источники

- [TechInsights: Intel 3D XPoint Memory Die Removed from Intel Optane PCM — кристалл 206.5 мм² (16.16×12.78 мм), 91.4 % памяти, GST-основана](https://www.techinsights.com/blog/intel-3d-xpoint-memory-die-removed-intel-optanetm-pcm-phase-change-memory) (обращение 2026-11-08)
- [Wikipedia: 3D XPoint — совместная технология Intel/Micron, cross-point массив, свёртывание Optane (2022) и продажа Lehi (2021)](https://en.wikipedia.org/wiki/3D_XPoint) (обращение 2026-11-08)
- [Simpson R.E. et al. (2011): Interfacial phase-change memory — SET 0.3 мА / 3 В / 100 нс / 90 пДж](https://www.nature.com/articles/nnano.2011.96) (снипет web_search 2026-11-08)
- [Zhou D. et al. (2013): High tolerance of proton irradiation of Ge2Sb2Te5 PCM — TID robustness на уровне Мрад(Si)](https://www.google.com/goto?url=CAEShAEBxCJF13dqjxENS0enKuRu_zM-gQgTBwCsfs9DqezGp2ddXV4Xgn-_THjq3M5UD6yDUOon7r9SGbXY7Kv3du6VUBv0NZjpPdvnIBP8Ogskew8b2EAd-Uj8rLJBd-FnMBpHG_3BI8fgzsUEjNvwzIIQtgWp9DkgpFVS9ObWtsilTCUMfk4) (снипет web_search 2026-11-08)
- [Konstantinou K. et al. (2018): Origin of radiation tolerance in amorphous Ge2Sb2Te5 — самозалечивание аморфной сети](https://www.google.com/goto?url=CAESbgHEIkXXKRBVrMnPGtsNBCTTLXY5cQomAcza2mRAJh4fI53ZdYmh-ZbRzAfxv1IaawCS5uYM50fQIHgiq60FVmBcb6eE_pMyJE4h5xd0UuW7wcSoDlFlAwZffHueztX4DJ95OpEyxnc4xWsorKCt) (снипет web_search 2026-11-08)
- [Serra A.L. et al. (2020): Heavy Ions Radiation Effects on 4kb Phase-Change Memory — Ge-rich GST, interfacial PCM](https://www.google.com/goto?url=CAESagHEIkXXFoF_xKYFW8483DsBHln2xjma-gkGjkTeAMmDr03cOwJtZ1PnJRDS7fJ5AUWZxL8HVuozwFNX_9Fihzyfs8u5EYhpJSOn5Oc5SptDFOxwtGXKs4qHqs8IrZIGp82Nr41PuFJxCvs) (снипет web_search 2026-11-08)
- [Aryana K. et al. (2021): Interface controlled thermal resistances of ultra-thin GST/W-подогреватель в PCM-устройствах](https://www.google.com/goto?url=CAESbwHEIkXXIJbquQKDN0y6NjmyRtrA6bU3ag4xZbBg0VdVr5FjBJlYMyszWrM8uFQpEhx48EtHRBR3THbxmp4TMEhM2QIDeHhWbqu9McxJRorNRIWXHaJ2NE0CnOMZ2CjVhbOp584RdQ01yUSJeJObwA) (снипет web_search 2026-11-08)
- [Wang R. et al. (2025): High thermal stability chalcogenide phase-change ePCM — Ge-rich GST для automotive](https://www.google.com/goto?url=CAESgAEBxCJF1yQjNotonKML2XPvYwJNCAjftWvKaIjAXcdFWZWI5z1kwAUqb0Y19mG9SoPSEoSA5fnuWnqdsBrB6ai7U_O1uMwdQQ7bO0kw3Mr3ZAynLq2mGTGXXLyGLv3LVmbTzi5i_5HWtT1tx5kWWgEOHSOsDZTp0oXunbAggm8QaQ) (снипет web_search 2026-11-08)
- [Jiang K. et al. (2023): Microstructure characterization, phase transition GST — rock salt-like фазы, cycling performance](https://www.tandfonline.com/doi/full/10.1080/14686996.2023.2252725) (снипет web_search 2026-11-08)
- [Канонический файл material_gst — субстанция Ge2Sb2Te5: ρ 6150, k 0.5, Tm 621 °C, cp 210; фазы и стехиометрии (Wong et al., arXiv:1001.1164)](https://ar5iv.labs.arxiv.org/html/1001.1164) (обращение 2026-11-08)

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Для ии-улучшенной: предок + улучшения + real_check (§12.7).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): уровень_иерархии верхний → неделимый — v11.1: лист без дочерних_частей = «неделимый» (подсистема «компоненты» — материальный продукт без разбора на части, Трекер 2: штатно); check_cards.py: 0 ошибок -->
