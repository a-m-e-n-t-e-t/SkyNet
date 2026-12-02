---
id: izdelie_tedlar_pet
тип: изделие
категория: прочее
уровень_иерархии: верхний
уровень_номер: 1
подсистема: компоненты
исследовательская_группа: null
стандарты:
  - IEC 61215
  - IEC 61730
  - ASTM D882
дополнительные:
  цена_usd_kg: null
  твердость_vickers_HV: null
  твердость_rockwell_HRC: null
  твердость_по_моосу: null
  относительное_удлинение_процентов: 90
  магнитная_проницаемость: null
  коэффициент_демпфирования: null
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://taiyangnews.info/technology/renewsys-offers-pvdf-and-tedlar-backsheets-with-multiple-thickness-options
    дата: '2026-11-05'
  создано: '2026-11-05'
  обновлено: '2026-11-09'
---
# Материал: tedlar_pet (TPT — Tedlar/PET/Tedlar)

## Описание

Трёхслойная тыльная подложка PV-модуля класса TPT (Tedlar® Polyester Tedlar®): наружная (воздушная) и внутренняя (к ЭВА) плёнки Tedlar® PVF производства DuPont толщиной 25 мкм, сердцевина — двуосно-ориентированный ПЭТ 150–280 мкм. Поставляется в рулонах шириной до 1310 мм (длина 180–230 м); серийные исполнения на 1000 В и 1500 В систем (UL E353124, IEC 61730-1).

## Химический состав

Поливинилфторид (–CH₂–CHF–)ₙ в наружных плёнках; полиэтилентерефталат в сердцевине; тонкие праймерный и адгезионные слои между ними.

## Физические свойства

Плотность ламината ≈1440 кг/м³ — расчёт по слоям 25/250/25 мкм: PVF 1.71 г/см³ (ASTM D1505, DuPont Tedlar® TWH20BS3) + ПЭТ 1.39 г/см³. Толщины серий: 225 мкм (PRESERV 1-225 WV) до 370 мкм (класс 300 WV для 1500 В). Влагопроницаемость MVTR ≈1.7 г/(м²·сут) (ASTM F1249, 38 °C/90 % RH) против 1.6 г/(м²·сут) у PVDF-аналога.

## Механические свойства

Прочность при растяжении ≥90 МПа (ASTM D882, MD и TD), относительное удлинение при разрыве ≥90 % (ASTM D1204). Модуль упругости ≈3.8 ГПа — оценка по правилу смесей: плёнка Tedlar® 2.65 ГПа (секущий модуль, ASTM D822) + ПЭТ-сердцевина ≈4 ГПа.

## Тепловые свойства

Рабочий диапазон подложки TPT −70…+110 °C (Sinovoltaics). Температура плавления PVF-плёнки 185–210 °C (пик 190 °C); ПЭТ-сердцевина плавится при ~250–255 °C. Теплопроводность ≈0.15 Вт/(м·К) (типично для ПЭТ-плёнок), теплоёмкость ≈1100 Дж/(кг·К), ТКЛР 83–97 мкм/(м·°C) по плёнке Tedlar® (ASTM D696).

## Электрические свойства

Диэлектрик: электрическая прочность ≥100 В/мкм класса (спецификация PRESERV 1 WV на 1000/1500 В DC); удельная электропроводность ПЭТ-сердцевины ~10⁻¹⁶ См/м. Внутренний PVF-слой предотвращает ПИД-пути утечки от элементов к раме.

## Эксплуатационные характеристики

Ключевой барьер против влаги, пара и загрязнений вместе с фронтальным стеклом; низкая влагопроницаемость PVF определяет срок службы модуля 25–30 лет; Tedlar® имеет минимальный уровень дефектов в эксплуатации среди подложечных материалов после 30 лет службы (PolymerFilms).

## Технологии получения

Экструзия PVF-плёнки (биаксиальная ориентация), ламинация с ПЭТ-сердцевиной через праймер/адгезив; поставка рулонами шириной до 1310 мм с раскроем в формат модуля.

## Применение в изделиях

- `часть_perovskite_tandem_backsheet` → [`часть_perovskite_tandem_backsheet/_index.md`](../../../энергетическая/perovskite_tandem/часть_perovskite_tandem_backsheet/_index.md)

## Аналоги и заменители

- KPK/KPE (PVF/Kynar), TPE (Tedlar/PET/EVA), PVDF-подложки (PRESERV 1 WD), прозрачные варианты (PRESERV 1 TV/TF), ПЭТ-подложки без фторполимера.

## Состав

Однокомпонентное изделие (материал-компонент): составных частей не выделяется, декомпозиция не применяется. Состав и структура материала — в карточке материала (см. «Используемые материалы»).

## Принцип работы

Двухслойная плёнка: PVF-слой даёт УФ/химстойкость лицевой поверхности, PET-основа — механическую прочность.

## Варианты реализации

- Ламинаты PVF/PET разных толщин слоёв.
- Клеевые варианты (с адгезивом/без).

## Источники

- RenewSys PRESERV 1 — Tedlar-подложки с ПЭТ-сердцевиной 150/190/280 мкм, слой Tedlar 25 мкм, MVTR 1.7 г/м²/сут, прочность ≥90 МПа: https://taiyangnews.info/technology/renewsys-offers-pvdf-and-tedlar-backsheets-with-multiple-thickness-options (проверено 2026-11-05)
- Спецификация RenewSys PRESERV 1 WV (толщины 150/190/225/300 мкм, рулоны до 1310 мм, UL E353124): https://www.scribd.com/document/693508968/PRESERV-1-WV-150-190-225-300 (проверено 2026-11-05)
- Sinovoltaics — TPT (Tedlar Polyester Tedlar): определение, диапазон −70…+110 °C: https://sinovoltaics.com/learning-center/materials/tpt-tedlar-polyester-tedlar-what-is-it (проверено 2026-11-05)
- DuPont Tedlar® TWH20BS3 — плотность 1.71 г/см³ (ASTM D1505), секущий модуль 2.65 ГПа, ТКЛР 83–97 мкм/(м·°C): https://www.lookpolymers.com/polymer_DuPont-Tedlar-TWH20BS3-Satin-White-Polyvinyl-Fluoride-Film.php (проверено 2026-11-05)
- Welch Fluorocarbon — Tedlar® PVF: удельный вес 1.77, прочность 104 МПа (ASTM D882): https://welchfluorocarbon.com/material-profiles/films/pvf (проверено 2026-11-05)
- Wikipedia — Polyvinyl fluoride, T плавления 185–210 °C: https://en.wikipedia.org/wiki/Polyvinyl_fluoride (проверено 2026-11-05)
- Taiyang News, Different Backsheet Structures In PV Modules (2025): таксономия TPT/TPE/KPK/KPE/PPE/CPC/TPC/KPO/TPO/PPO/PPU/all-PP, эволюция к снижению стоимости: https://taiyangnews.info/technology/different-backsheet-structures-in-pv-modules (проверено 2026-11-06)
- Dun-more DUN-SOLAR TPE: трёхслойная конструкция Tedlar® PVF + ПЭТ-сердцевина + PE-герметизирующий слой: https://www.dunmore.com/products/tedlar-pv-backsheet.html (проверено 2026-11-06)
- Ooitech, PV Backsheet — TPT, KPK, PVDF: TPT и KPK — 30+ лет полевой эксплуатации: https://www.ooitech.com/Photovoltaic-Backsheet-The-Critical-Protective-Layer-for-Solar-Modules.html (проверено 2026-11-06)
- Emco Plastics — Tedlar PVF: толщины плёнки 12.5–50 мкм (0.5–2 mil), обработанная/pristine поверхность: https://www.emcoplastics.com/tedlar-pvf (проверено 2026-11-06)
- DuPont EI00241 General Properties of Tedlar® PVF Films: типовые толщины 13–100 мкм, поверхность pristine или обработанная: https://www.dupont.com/content/dam/dupont/amer/us/en/tedlar-pvf-films/public/documents/EI00241-Dupont_TedlarGeneralProperty-Digital.pdf (проверено 2026-11-06)
- DuPont, 60th Anniversary of DuPont™ Tedlar (30.04.2021): PVF-полимер изобретён DuPont в 1940-х; в 1961 г. получен оригинальный товарный знак Tedlar® и начат официальный коммерческий выпуск плёнки: https://www.dupont.com/content/dupont/amer/us/en/news/tedlar/2021/press-releases/20210430-60th-anniversary-of-dupont-tedlar.html (проверено 2026-11-06)
- Mylar Specialty Films (бывш. DuPont Teijin Films), The History of Polyester Film: изобретение двуосно-ориентированных ПЭТ-плёнок в 1952 г., развитие индустрии ICI и DuPont с 1950-х: https://mylar.com/history-of-polyester-film (проверено 2026-11-06)
- Wikipedia — Mylar (boPET): разработка в середине 1950-х DuPont, ICI и Hoechst; первая двуосно-ориентированная полимерная плёнка массового коммерческого производства: https://en.wikipedia.org/wiki/Mylar (проверено 2026-11-06)

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Габариты обоснованы: V ≥ ΣV(детей) × 1.15 (F15g).
- [ ] Для ии-улучшенной: предок + улучшения + real_check (§12.7).
