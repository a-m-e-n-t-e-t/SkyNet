---
id: izdelie_al_bondwire
тип: изделие
категория: машиностроение
уровень_иерархии: неделимый
уровень_номер: 1
подсистема: компоненты
исследовательская_группа: null
стандарты:
  - MIL-STD-883, метод 2011.9 (испытание прочности проволочных соединений, pull test)
  - чистота 4N/5N (99.99 %/99.999 % Al) — товарные классы heavy bonding wire (Inseto IKB-037)
  - спецификации производителей: Heraeus Al-H11 / Al-H11 CR, Tanaka TANW
дополнительные:
  класс_компонента: электромеханические
  цена_usd_kg: 6
  твердость_vickers_HV: 25
  твердость_rockwell_HRC: null
  твердость_по_моосу: 2.75
  относительное_удлинение_процентов: 12
  магнитная_проницаемость: null
  коэффициент_демпфирования: null
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://www.bond-iq.de/blog-publications/publication-007
    дата: '2026-11-05'
  создано: '2026-11-05'
  обновлено: '2026-12-06'
---
# Материал: Алюминиевая бондинг-проволока (heavy Al wire)

## Описание

Алюминиевая heavy bonding wire (Al ≥99.99%, классы Al-H11/Al-CR/AlX с добавками Si, Mg или Sc): основной материал проволочных соединений силовых полупроводников — IGBT и MOSFET, включая дискретные SiC MOSFET в корпусах TO-247. Типовые диаметры large-diameter Al wire — 125–500 мкм (стандартные ряды 125, 300, 400 мкм); в power-cycling исследованиях MOSFET-модулей (DCB-подложка Al₂O₃, topside металлизация AlSiCu0.5) проволока Ø125 мкм показала в 10–15 раз больший ресурс, чем Ø300 мкм, а Sc-легированный AlX за счёт выделений-упрочнителей при 200–300 °C сохраняет ресурс >500 тыс. циклов при ΔT=95 K. Соединение выполняется ультразвуковой клин-бондингом на алюминиевую топ-метализацию кристалла.

## Состав

Однокомпонентное изделие (материал-компонент): составных частей не выделяется, декомпозиция не применяется. Состав и структура материала — в карточке материала (см. «Используемые материалы»).

## Принцип работы

Алюминиевая проволочная межсоединительная связь: ультразвуковая сварка формирует контакт; усталость от термоциклов и интерметаллиды ограничивают ресурс.

## Варианты реализации

- Проволока разных диаметров (мкм-ряды).
- Чистоты heavy bonding (4N/5N) и сплавные классы.

## Источники

- [bond-iq Publication 007: Impact of Aluminum Wire Material and Diameter on Power Cycling — Al-H11/Al-CR/AlX, 125/300/400 µm](https://www.bond-iq.de/blog-publications/publication-007)
- [Inseto: Large Diameter Aluminium Bonding Wire — 125–500 µm for power electronics](https://www.inseto.com/consumables/bonding-wire-ribbon-precision-metal-stampings-solder-preforms-by-coining/bonding-wire-and-ribbons-by-coining/large-diameter-aluminium-bonding-wire)
- [Tanaka: Aluminum Bonding Wire for Power Devices — IGBT/MOSFET track record](https://tanaka-preciousmetals.com/en/products/bonding_wires/power_devices)
- [Heraeus: Bonding Wire brochure — heavy aluminum wires Al-H11 / Al-H11 CR](https://www.heraeus-electronics.com/dam/jcr:de987512-61eb-42ed-be8e-e50c2627dd5c/brochure-bonding-wire.pdf)
- [Inseto IKB-037: Bonding Wire Sizes and Selection — 4N/5N purity, 100–500 µm](https://www.inseto.com/bonding-wire-sizes-and-selection-ikb-037)
- [AMETEK Coining: Aluminum / Al-Si bonding wire and ribbon](https://www.ametek-coining.com/products/metal-bonding-wire-and-ribbon/aluminum-wire)
- [University of Arkansas HiDEC: Heavy Al wire bond specs — Ø100–500 µm, ribbon 75×75–300×2000 µm](https://high-density-electronics.uark.edu/services/wire-bonding)
- [ResearchGate: микроструктуры Al-H11 / Al-R / Al-CR после бондинга (power-cycling MOSFET)](https://www.researchgate.net/figure/Microstructure-of-a-Al-H11-b-Al-R-and-Al-CR-after-wire-bonding-8_fig3_299861190)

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
