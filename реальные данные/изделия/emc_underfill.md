---
id: izdelie_emc_underfill
тип: изделие
категория: электроника
уровень_иерархии: неделимый
уровень_номер: 1
подсистема: компоненты
исследовательская_группа: group_ibm_research
стандарты:
  - JEDEC J-STD-020
  - JEDEC JESD22-A104
дополнительные:
  класс_компонента: электронные
  примечание_температура_стеклования_C: '130 — номинал; диапазон 100–150 (v6: одно значение — одно свойство)'
  примечание_наполнитель_SiO2_мас_процентов: '70 — номинал; диапазон 65–75 (v6: одно значение — одно свойство)'
  примечание_CTE_присоединённый_ppm_K: '25 — номинал; диапазон 20–40 (v6: одно значение — одно свойство)'
  примечание_вязкость_Pa_s: '20 — номинал; диапазон 5–60 (v6: одно значение — одно свойство)'
  цена_usd_kg: 90
  температура_стеклования_C: 130
  температура_разложения_C: 320
  рабочая_температура_C: {min: -55, max: 150}
  наполнитель_SiO2_мас_процентов: 70
  CTE_присоединённый_ppm_K: 25
  вязкость_Pa_s: 20
полнота_состава:
  статус: не_проверено
  причина: 'неделимый материальный продукт: Материал: кварценаполненный эпоксидный underfill/формовочный компаунд (FCBGA) — изделие без разбора на части (раздел «Состав» карточки: составных частей не выделяется, декомпозиция на уровне материалов), упущенные неделимые части невозможны по определению; состав и свойства материала — домен карточки материала (очередь Б2/Трекера 1), внешний перечень частей изделия неприменим (правила_полноты_состава.md п. 2)'
  проверено: '2026-12-08'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.wnie.online/henkel-unveils-semiconductor-capillary-underfill-for-advanced-silicon-node-flip-chip-applications
    дата: '2026-11-06'
  создано: '2026-11-06'
  обновлено: '2026-12-06'
---
# Материал: кварценаполненный эпоксидный underfill/формовочный компаунд (FCBGA)

## Описание

Кремнезём-наполненный эпоксидный компаунд — обязательный элемент корпуса FCBGA: капиллярный underfill заполняет зазор между перевёрнутым кристаллом и органической подложкой, формовочный компаунд (EMC) укрывает бампы и проводники в lidless-исполнении. Ненаполненная отверждённая эпоксидка имеет CTE 45–65 ppm/°C (Polymer Innovation Blog); загрузка сферическим SiO₂ 65–75 мас.% снижает CTE до <20–40 ppm/K и поднимает модуль (силы: силика-частицы «reduce the CTE and increase the elastic modulus», Wong et al., GaTech). Передовой класс — Henkel Loctite ECCOBOND UF 9000AG (2022): «high glass transition temperature (Tg) and ultra-low (<20 ppm) coefficient of thermal expansion» (WNIE). Функция — перераспределение термических напряжений от рассогласования CTE кремния ~2.6 ppm/°C и органической подложки 14–17 ppm/°C (EpoxySet), защита припойных C4-микробамперов при термоциклировании JESD22-A104. Плотность 1760 кг/м³ — расчёт для 70 мас.% SiO₂ (ряд CUF 1.6–1.9 г/см³); теплопроводность 0.6 Вт/(м·К) — класс-типичная для наполненных CUF (Namics выпускает специальные высокотеплопроводные серии выше). Термореактив: плавления нет, разложение ~320 °C, температура_плавления_C = null (обоснованный null).

Историческая атрибуция технологии: flip-chip появился в IBM в начале 1960-х (Solid Logic Technology), но на дешёвые органические платы его перевёл именно underfill — в 1992 году Yutaka Tsukada (IBM Japan) опубликовал данные, что «FC chips could be reliably attached directly to PWB laminate if the chips were similarly underfilled» (обзор origins of flip chip, imapsource.org; процесс SBB — solder bump bonding + underfill). Второе поколение — no-flow underfill, совмещённый с пайкой: первый патент на материал — C.P. Wong и S.H. Shi (Georgia Institute of Technology), «No-flow underfill of epoxy resin, anhydride, fluxing agent and surfactant», US 6,180,696 (30.01.2001, Georgia Tech Research Corp.). Класс формовочных компаундов (EMC) для корпусирования ИС создан и де-факто стандартизован Sumitomo Bakelite (линейка SUMIKON EME — эталонные эпоксидные формовочные компаунды для полупроводниковых пакетов).

## Состав

Однокомпонентное изделие (материал-компонент): составных частей не выделяется, декомпозиция не применяется. Состав и структура материала — в карточке материала (см. «Используемые материалы»).

## Принцип работы

Андерфилл: капиллярно затекает под BGA-компонент и перераспределяет термоупругие напряжения между паяными соединениями и платой.

## Варианты реализации

- Андерфиллы разных вязкостей и Tg (классы).
- Капиллярные и формованные (molded) варианты.

## Источники

- https://www.wnie.online/henkel-unveils-semiconductor-capillary-underfill-for-advanced-silicon-node-flip-chip-applications (Henkel Loctite ECCOBOND UF 9000AG: высокая Tg, CTE <20 ppm)
- https://www.henkel.com/press-and-media/press-releases-and-kits/2022-09-19-henkel-unveils-semiconductor-capillary-underfill-for-advanced-silicon-node-flip-chip-applications-1752358 (пресс-релиз Henkel, 2022)
- https://polymerinnovationblog.com/fillers-action-reducing-coefficient-thermal-expansion-thermosets (CTE ненаполненной эпоксидки 45–65 ppm/°C)
- https://repository.gatech.edu/bitstreams/f9b4b0e4-ed2b-4a4f-b2ad-73bf850d62e6/download (Wong C.P. et al.: силика снижает CTE и повышает модуль underfill)
- https://epoxysetinc.com/epoxy-adhesive/epoxy-underfill-for-electronics-assembly (Si 2.6 ppm/°C vs органическая подложка 14–17 ppm/°C)
- https://namics-corp.com/capillary-underfills (Namics: класс капиллярных underfills для flip chip)
- https://patents.google.com/patent/US20110122590A1/en (эпоксидные формулы CUF: высоконаполненный низковязкий состав)
- https://imapsource.org/article/56583-on-the-origins-status-and-future-of-flip-chip-wafer-level-packaging.pdf (обзор origins of flip chip: Tsukada IBM Japan 1992 — подfill для прямого монтажа на PWB)
- https://patents.google.com/patent/US6180696B1/en (Wong C.P., Shi S.H., Georgia Tech — первый патент на no-flow underfill, US 6,180,696, 30.01.2001)
- https://repository.gatech.edu/bitstreams/fd36e6d9-82c2-4494-9223-74215a6ae41b/download (C.P. Wong, IEEE 2004: «The first patent on the no-flow underfill material was by Wong and Shi at the Georgia Institute of Technology»)
- https://www.sumibe.co.jp/english/product/it-materials/epoxy/sumikon-eme (Sumitomo Bakelite SUMIKON EME — класс эпоксидных формовочных компаундов для корпусирования ИС)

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
