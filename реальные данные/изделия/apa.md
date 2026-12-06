---
id: izdelie_apa
тип: изделие
категория: машиностроение
уровень_иерархии: верхний
уровень_номер: 1
подсистема: приводная_система
подтип: прочее
стандарты:
- IEC 60034
- ISO 1940
исследовательская_группа: maxon_faulhaber
родитель: null
дочерние_части:
- часть_apa_piezostek_mla
- часть_apa_deformiruemaya_obolochka
- часть_apa_vyvody_krepezh
материалы_частей:
- часть: часть_apa_piezostek_mla
  материал: 12626-81-2
  форма: спечённый пакет
  доля_массы: 0.55
  оптимальная_структура:
    вариант_id: pzt_keramika_поликристаллический
    обоснование_выбора: основной вариант материала pzt_keramika
    источник_обоснования: web_search
- часть: часть_apa_deformiruemaya_obolochka
  материал: spring_steel
  форма: фрезерованная/эрозионная деталь
  доля_массы: 0.3
  оптимальная_структура:
    вариант_id: spring-steel-ototzhzhennyi
    обоснование_выбора: основной вариант материала spring_steel
    источник_обоснования: web_search
- часть: часть_apa_vyvody_krepezh
  материал: 7440-50-8
  форма: гибкие петли
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
полнота_состава:
  статус: проверено
  источник: 'https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators'
  проверено: '2026-12-06'
технологии_частей:
- часть: часть_apa_piezostek_mla
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 12626-81-2
    роль: активные слои
  - материал: 7440-22-4
    роль: внутренние электроды
- часть: часть_apa_deformiruemaya_obolochka
  технология: frezervanie_chpu
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: spring_steel
    роль: оболочка
- часть: часть_apa_vyvody_krepezh
  технология: germetichnaya_pajka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: выводы
  - материал: steel_1045
    роль: крепёжные узлы
scaling_type: количественный
соединители: []
основные:
  масса_kg: 1
  габариты_mm:
    l: 100
    w: 50
    h: 50
  выработка_энергии_W: 0
  выработка_тепла_W: 5
наследуемые: {}
дополнительные:
  цена_usd: null
наследуемые_материалы:
- материал: 12626-81-2
  форма: спечённый пакет
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_apa_piezostek_mla
- материал: spring_steel
  форма: фрезерованная/эрозионная деталь
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_apa_deformiruemaya_obolochka
- материал: 7440-50-8
  форма: гибкие петли
  суммарная_доля_массы: 0.15
  источники_частей:
  - часть_apa_vyvody_krepezh
масштабируемость:
  режим: масштабируемая
  параметры:
  - имя: количество_единиц
    диапазон:
    - 1
    - 1000
    единица: шт
  - имя: масса_единицы
    диапазон:
    - 0.01
    - 0.5
    единица: kg
  - имя: напряжение_управления
    диапазон:
    - 50
    - 500
    единица: V
  пределы:
    max_единиц_в_системе: 1000
    min_массы: 0.01
    max_массы: 0.5
    min_напряжения: 50
    max_напряжения: 500
  закон_масштабирования: 'линейный — масса_системы = N × масса_единицы; типовая установка:
    Active Piezoelectric Actuator (BaTiO3, тетрагональная P4mm фаза, 50-500V, stack/диск
    actuator)'
  ограничивающие_части:
  - часть_apa_core (BaTiO3 piezo ceramic — критическая точность производства)
  - часть_apa_housing (aluminum + anodizing — стандартное производство)
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators;
      https://www.mmech.com/cedrat-actuators/selection-guide-apas; https://metrology-spb.ru/upload-files/CEDRAT_TECHNOLOGIES/Customized_piezo_actuators/Micro_Piezo_Actuators.pdf
    дата: '2026-11-29'
  создано: '2026-11-03'
  обновлено: '2026-12-06'
---

# Изделие: APA — Amplified Piezo Actuator (CEDRAT Technologies)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter
> (`дочерние_части`, `материалы_частей`, `технологии_частей`, `основные`). Тело —
> повествование и ссылки; повторять значения запрещено (F26).

## Описание

APA — Amplified Piezo Actuator (CEDRAT Technologies). Реальная конструкция подтверждена: запатентованный CEDRAT APA — механически увеличенный преднагруженный пакет низковольтных пьезокерамик (MLA) в деформируемой металлической оболочке; оболочка усиливает перемещение до ~10× и создаёт преднагрузку стека (CEDRAT; mmech). Внуки заглушки _core (piezostack, shell) покрыты частями: пьезостек и оболочка — реальные узлы.

## Состав

Изделие верхнего уровня (уровень 1), состоит из 3 частей:

- `часть_apa_piezostek_mla` — пьезостек;
- `часть_apa_deformiruemaya_obolochka` — оболочка;
- `часть_apa_vyvody_krepezh` — выводы;

## Используемые материалы

- `pzt_keramika` (форма: спечённый пакет) → [`pzt_keramika`](../материалы/12626-81-2.md)
- `spring_steel` (форма: фрезерованная/эрозионная деталь) → [`spring_steel`](../материалы/spring_steel.md)
- `copper` (форма: гибкие петли) → [`copper`](../материалы/7440-50-8.md)

## Используемые технологии

- [`frezervanie_chpu`](../технологии/frezervanie_chpu.md) — части: apa_deformiruemaya_obolochka
- [`germetichnaya_pajka`](../технологии/germetichnaya_pajka.md) — части: apa_vyvody_krepezh
- [`goryachaya_shtampovka`](../технологии/goryachaya_shtampovka.md) — части: apa_piezostek_mla

## Принцип работы

APA — Amplified Piezo Actuator (CEDRAT Technologies): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от массы APA-модулей CEDRAT (типовые 10–100 г): пьезостек и стальная оболочка — доминанты (оболочка одновременно пре stressed стек)).

## Варианты реализации

- APA (stacked) актуаторы разных типоразмеров и жёсткостей.
- С усилителем перемещения (гибкие шарниры) и без.

## Источники

- Сверка полноты состава (2026-12-06): CEDRAT Technologies (официальное описание APA®: «mechanical magnified preloaded stack of low voltage piezoelectric ceramics (MLA)» с «external elliptical shell made of stainless steel», оболочка также защищает MLA от растяжения и даёт механические интерфейсы) + Claeyssen 2003 (Aero India / SPIE 540781: «The shells and the central moving frame were made in one stainless steel part»): пьезоактюатор — преднапряжённый пакет низковольтной пьезокерамики MLA в эллиптической оболочке из нержавеющей стали — все 3 части BOM (пьезостек MLA: PZT; деформируемая оболочка: пружинная нерж. сталь — оболочка и рамка одной деталью; выводы/крепёж: Cu) подтверждены, упущенных материалов нет: https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators
- CEDRAT — Amplified Piezo Actuators (MLA + shell, patented) — https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators
- mmech — Selection Guide APAs (piezo stack + deformable shell, до 10×) — https://www.mmech.com/cedrat-actuators/selection-guide-apas
- CEDRAT — Micro Piezo Actuators (shell amplifies and pre-stresses stack) — https://metrology-spb.ru/upload-files/CEDRAT_TECHNOLOGIES/Customized_piezo_actuators/Micro_Piezo_Actuators.pdf

## Декомпозиция

```mermaid
graph TD
    izdelie_apa["izdelie_apa"]
    n1["часть_apa_piezostek_mla"]
    izdelie_apa --> n1
    n2["часть_apa_deformiruemaya_obolochka"]
    izdelie_apa --> n2
    n3["часть_apa_vyvody_krepezh"]
    izdelie_apa --> n3
```

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8); совпадают с папкой-классификатором.
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части.
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] доли_массы частей = реальная пропорция по ресёрчу; Σ = 1.0 (F29).

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-04 — пересмотр после соизменения шаблона изделия (v11.1: материалы — только неделимые части; новые опц. поля значимые_параметры/отбрасывание_при_интеграции/полнота_состава) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->

<!-- AI review: 2026-12-06 — стадия С5 (Трекер 12): полнота_состава — фактическая сверка перечня материалов с внешним источником (правила_полноты_состава.md, веб-поиск 2026-12-06): статус «проверено» с источником и датой; упущенных материалов нет; check_cards.py: 0 ошибок -->
