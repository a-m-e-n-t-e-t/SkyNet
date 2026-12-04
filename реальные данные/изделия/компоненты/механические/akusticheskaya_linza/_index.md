---
id: izdelie_akusticheskaya_linza
тип: изделие
категория: машиностроение
уровень_иерархии: неделимый
уровень_номер: 1
подсистема: компоненты
подтип: прочее
стандарты:
- MIL-STD-810
- IEC 60068
исследовательская_группа: flir_l3
родитель: null
дочерние_части: []
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.5
  габариты_mm:
    l: 200
    w: 200
    h: 150
  выработка_энергии_W: 0
  выработка_тепла_W: 2
дополнительные:
  цена_usd: null
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 50
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.1
    - 5.0
    единица: kg
  - имя: рабочая_частота
    диапазон:
    - 80
    - 1000
    единица: kHz
  пределы:
    max_единиц_в_системе: 50
    min_массы: 0.1
    max_массы: 5.0
    min_частоты: 80
    max_частоты: 1000
  закон_масштабирования: 'нелинейный — масса_системы = N × масса_единицы × 1.10 (10% overhead на mounting+electronics);
    типовая установка: KRISS detachable acoustic lens (25 μm resolution); Luneburg metamaterial lens (80
    kHz, 3D spherical); HIFU trapezoidal-groove metasurface (250-1000 kHz)'
  ограничивающие_части:
  - часть_akusticheskaya_linza_core (metamaterial meta-atoms ~2mm unit cell — критическая точность производства)
  - часть_akusticheskaya_linza_housing (aluminum + anodizing MIL-A-8625 — стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.yamauchi-rubber.com/products/medical-probe; https://pubmed.ncbi.nlm.nih.gov/19406717;
      https://patents.google.com/patent/US4651850A/en
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: 2026-11-30
---

# Изделие: akusticheskaya_linza

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter. Тело — повествование и ссылки (F26).

## Описание

Акустическая линза ультразвукового датчика/сонара (классы изделий: линзы УЗИ-датчиков Yamauchi Acoustic Lens Rubber, силикон; линзы имидж-сонаров DIDSON/ARIS — Sound Metrics/APL-UW, полиметилпентен TPX). Акустическая линза — монолитная формованная или точёная деталь из одного материала: фокусировка обеспечивается профилем поверхности (сферической, ступенчатой или градиентной), а не сборкой узлов, поэтому вердикт «неделимый». Реальные материалы по классам изделий: линзы медицинских УЗИ-датчиков — силиконовая резина HTV/RTV твёрдостью по Шору 40–50А (серийный производитель Yamauchi, Япония; HTV-силикон с затуханием 0,73 дБ/мм·МГц — Itsumi, 2009; для согласования акустического импеданса в силикон вводят частицы TiO2 — патент US4651850 — или нанопорошки ZnO/Pt — Yamashita); линзы имидж-сонаров DIDSON/ARIS — набор тонких линз из полиметилпентена (TPX) перед 1-3 композитной решёткой; линзы для НКТ и высокочастотной фокусировки (~20 МГц) — ПММА (скорость звука ~2750 м/с), PDMS. Для базы подходят: существующий материал silikon_40_50_shore_a; новые карточки — polimetilpenten_tpx, pmma.

## Состав

Неделимый компонент (уровень 1): функциональные подузлы отсутствуют —
декомпозиция выполняется на уровне материалов.

## Принцип работы

Акустическая линза — монолитная формованная или точёная деталь из одного материала: фокусировка обеспечивается профилем поверхности (сферической, ступенчатой или градиентной), а не сборкой узлов, поэтому вердикт «неделимый». Реальные материалы по классам изделий: линзы медицинских УЗИ-датчиков — силиконовая резина HTV/RTV твёрдостью по Шору 40–50А (серийный производитель Yamauchi, Япония; HTV-силикон с затуханием 0,73 дБ/мм·МГц — Itsumi, 2009; для согласования акустического импеданса в силикон вводят частицы TiO2 — патент US4651850 — или нанопорошки ZnO/Pt — Yamashita); линзы имидж-сонаров DIDSON/ARIS — набор тонких линз из полиметилпентена (TPX) перед 1-3 композитной решёткой; линзы для НКТ и высокочастотной фокусировки (~20 МГц) — ПММА (скорость звука ~2750 м/с), PDMS. Для базы подходят: существующий материал silikon_40_50_shore_a; новые карточки — polimetilpenten_tpx, pmma.

## Источники

- Yamauchi — Acoustic Lens Rubber for Ultrasound Probes — https://www.yamauchi-rubber.com/products/medical-probe
- Itsumi K. et al. Low acoustic attenuation silicone rubber lens for medical ultrasonic array probe (2009) — https://pubmed.ncbi.nlm.nih.gov/19406717
- Патент US4651850A — Acoustic lens (силиконовая резина с частицами диоксида титана) — https://patents.google.com/patent/US4651850A/en
- Belcher E.O. et al. Beamforming and imaging with acoustic lenses in small, high-frequency sonars (APL-UW; линзы из полиметилпентена TPX, сонары DIDSON) — https://apl.uw.edu/programs/z_DIDSON/Media/acoustic_lenses.pdf
- Ghasemishabankareh M. et al. High-Frequency Ultrasound Focusing Using Low-Cost PMMA and PDMS Acoustic Lenses (Micromachines) — https://www.mdpi.com/2072-666x/17/4/414
- Патент WO2017103172A1 — An acoustic lens for an ultrasound array (TPX) — https://patents.google.com/patent/WO2017103172A1/en
- Yamashita Y.J. Low-Acoustic Attenuation and High-Mechanical Strength Silicone Rubber Lens Doped with ZnO Nanopowder (IEEE IUS 2008) — https://engineering.purdue.edu/oxidemems/conferences/ultrasonics2008/files/IUS2008-000177.pdf
- Shinpoly — Silicone Acoustic Lenses for Ultrasound Probes — https://shinpoly.com/acoustic-lens-for-ultrasound
## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
