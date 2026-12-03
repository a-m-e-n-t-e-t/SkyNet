---
id: material_tedlar_pet
cas: null   # ламинат BOPET + Tedlar PVF; PVF — CAS 24981-14-4, PET — 25038-59-9 (у ламината своего номера нет)
тип: материал
класс: полимер
химический_состав: 'биполярно-ориентированная полиэтилентерефталатная (BOPET) плёнка DuPont Tedlar (PVF — polyvinyl fluoride), Tg 40-80°C, T_плав 198-200°C'
структурные_варианты:
- id: tedlar-pet-laminate
  вариант: композиционный
  основной: да
  существует: да
  описание: 'Ламинат Tedlar® (PVF) / PET: плёнка поливинилфторида на полиэфирной сердцевине; атмосферостойкая'
  механические:
    плотность_кг_м3: 1400
    предел_прочности_МПа: null
    предел_текучести_МПа: 120   # 120 — номинал; диапазон 80–150 (v6: одно значение — одно свойство)
    модуль_юна_ГПа: 2.5
    коэффициент_пуассона: 0.38
    относительное_удлинение_pct: null
    ударная_вязкость_Дж_см2: 8
    усталостная_прочность_МПа: null
    твердость_hv: null
    твердость_hrc: null
    твердость_мооса: null
    коэффициент_демпфирования: null
  термические:
    температура_плавления_C: 200
    теплопроводность_вт_м_к: 0.15
    теплоёмкость_Дж_кг_К: 1200
    ктр_1_К: 5e-05
    минимальная_рабочая_температура_C: null
    максимальная_рабочая_температура_C: null
  электрические_магнитные:
    электропроводность_S_м: null   # электропроводность_S_m: 1e-18
    магнитная_проницаемость: null
  прочее:
    пористость_pct: null
  химическая_стойкость:
    вода_и_влажность: null
    кислоты: null
    щёлочи: null
    солевой_туман: null
    растворители_и_топливо: null
    высокотемпературное_окисление: null
    уф_излучение: null
    радиация: null
    биоповреждения: null
    скорость_коррозии_мм_год: null
  экономика:
    цена_usd_kg: null
    форма_поставки: 'ламинат (рулон)'
    условия_цены: 'ламинат Tedlar/PET — цена за м² (оверламинаты Tedlar ~13,7 USD/м², Readinkjet, 2026); кг-цена в отрасли не используется'
  источник_url: 'веб-поиск (see карточка)'

  # legacy: примечание_толщина_изоляция: 25 — номинал; диапазон 10–50 мкм плёнки для изоляции проводов (v6: одно значение — одно свойство)
  # legacy: примечание_толщина_tpt: 250 — номинал; диапазон 100–350 мкм TPT-триплекса (v6: одно значение — одно свойство)
применения_структур:
  'tpt_классическая_двусторонняя':
    вариант_id: 'tedlar-pet-laminate'
    описание: 'Tedlar (PVF) + PET film + Tedlar = TPT классическая двусторонняя защита: внешняя сторона UV/weathering protection (PVF), средний слой PET для механической прочности, внутренняя сторона PVF для электрической изоляции. DuPont Tedlar SP (10-50 μm), IEC 61730, IEC 61215 | TPT (Tedlar-PET-Tedlar) триплексная backsheet плёнка для солнечных модулей: PVF + PET + PVF, 100-350 μm total | свойства: толщина_мкм=250; UV_защита=99% UV blocking; электрическая_прочность_kV_mm=60'
    применение: 'solar module backsheet (IEC 61730/61215), aerospace insulation'
  'плёночная_изоляция_проводов':
    вариант_id: 'tedlar-pet-laminate'
    описание: 'тонкая Tedlar плёнка для изоляции проводов и кабелей (aerospace MIL-W-22759) | свойства: толщина_мкм=25; темп_диапазон_C={''min'': -70, ''max'': 150}'
    применение: 'авиация, космос (MIL-W-22759 wire insulation), электротехника'
исследовательская_группа: null
стандарты:
  - IEC 61730 (PV module safety)
  - IEC 61215 (PV module design qualification)
  - MIL-W-22759 (aerospace wire)
метаданные:
  версия_схемы: 10.3
  версия_данных: 'реальная'
  реальность: реальный
  доступность_tlr: 9
  статус: верифицировано
  ии_перепроектирован: нет
  источник:
    тип: веб_поиск
    разбор: 'веб-верификация'
    url: 'https://www.dupont.com/products/tedlar-films.html'
    проверено: '2026-12-02'
  создано: '2026-11-11'
  обновлено: '2026-12-02'
---
# tedlar_pet

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла;
> GitHub отрендерит его таблицей. Тело карточки — повествование и ссылки; повторять значения
> из front matter запрещено (правило «одно значение — одно место», F26).
> Цена (`экономика.цена_usd_kg`) указывается для каждого структурного варианта отдельно —
> моно- и поликристаллические формы, волокно/плёнка/порошок одного материала стоят по-разному.

## Описание

Tedlar PET — биполярно-ориентированная полиэтилентерефталатная (BOPET) плёнка с покрытием DuPont Tedlar (PVF, polyvinyl fluoride). TPT (Tedlar-PET-Tedlar) триплексная плёнка — стандартная backsheet для солнечных модулей: внешняя сторона PVF обеспечивает UV/weathering защиту, средний PET слой даёт механическую прочность, внутренний PVF — электрическую изоляцию.

Применяется в солнечных модулях (IEC 61730/61215), авиационной изоляции проводов (MIL-W-22759), гибкой электронике. DuPont Tedlar SP — 10-50 μm, плотность 1.4 g/cm³, T_плав 200°C.

## Структура и варианты

| Вариант | `id` | Основной? | Когда выбирать |
|---|---|---|---|
| композиционный | `tedlar-pet-laminate` | да | Ламинат Tedlar® (PVF) / PET: плёнка поливинилфторида на полиэфирной сердцевине; атмосферостойкая |

Числовые свойства и цены вариантов — в front matter (`структурные_варианты`); выбор для конкретного узла — в карточке изделия (`оптимальная_структура`, F62).


## Эксплуатационные особенности

- Рабочий диапазон температур: не задан числом в front matter — см. источники карточки.
- Химическая стойкость: среды не классифицированы — см. front matter.
- Обработка/переработка: промышленная форма поставки — ламинат (рулон); техпроцессы — в карточках технологий (обратные ссылки).
## Технические характеристики

| Параметр | Значение | Единица | Источник |
|---|---|---|---|
| тип узла | материал | — | canon |


## Технологии получения

Экструзия PVF-плёнки (Tedlar) с ориентацией; ламинация на BOPET- основу адгезивом (тандемная линия). Карточек нет — создать при наполнении `технологии/`; плёнки — [termosvarka_plenok](../технологии/termosvarka_plenok.md).

## Применение в изделиях

**Используется в частях/изделиях (по BOM):**
- `izdelie_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov` — `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` (доля 0.3), `(агрегат)`
- `izdelie_perovskite_tandem` — `часть_perovskite_tandem_backsheet` (доля 0.09), `(агрегат)`
- `izdelie_usb-c` — `часть_usb-c_usb_c_nesushchaya_izolyaciya` (доля 0.15), `(агрегат)`
- `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` — `часть_alyuminievo-vozdushnye_toplivnye_elementy_al_air_elektrolit_shelochnoi` (доля 0.2)
- `часть_dea_zhestkaya_rama` — `часть_dea_zhestkaya_rama` (доля 0.4)
- `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka` — `часть_elektroflyuidnye_volokna_mit_elektroflyuidnye_volokna_zashchitnaya_opletka` (доля 0.5)
- `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` — `часть_opletku_iz_tokoprovodyaschih_izolirovannyh_provodov_opletku_izolyaciya_provodov` (доля 0.5)
- `часть_optovolokonnaya_shina_volokonnyi_trakt` — `часть_optovolokonnaya_shina_volokonnyi_trakt` (доля 0.3)
- `часть_perovskite_tandem_backsheet` — `часть_perovskite_tandem_backsheet` (доля 1.0)
- `часть_tcp_kontsevye_uzly` — `часть_tcp_kontsevye_uzly` (доля 0.4)
- `часть_usb-c_usb_c_nesushchaya_izolyaciya` — `часть_usb-c_usb_c_nesushchaya_izolyaciya` (доля 1.0)
- `часть_usb-c_usb_c_yazychok_s_kontaktami` — `часть_usb-c_usb_c_yazychok_s_kontaktami` (доля 0.3)

Полный список обратных ссылок ведёт CI в `_список_материалов.md`.

## Аналоги и заменители

- PVDF-плёнки — прочнее, дороже.
- ETFE — выше термостойкость, стекло/ткань.
- PET без PVF — дешевле, ниже УФ/грязестойкость.

## Источники

- DuPont Tedlar SP product line — dupont.com/products/tedlar-films.html
- IEC 61730 — PV module safety qualification
- IEC 61215 — PV module design qualification
- MIL-W-22759 — aerospace wire insulation

<!-- AI review: confirmed template freshness -->

<!-- AI review: confirmed template freshness -->

<!-- AI review: 2026-12-03 — пересмотр по шаблону v10.3 (cas: номер CAS или null с причиной; химическая_стойкость — числа 0–5; версия_схемы 10.3; класс в enum 14; id ↔ имя файла; директива «нет данных ≠ ответ» — причин-«нет данных» в карточке нет, значения-причины сформулированы физически) — соответствие подтверждено, соизменений не требуется -->
