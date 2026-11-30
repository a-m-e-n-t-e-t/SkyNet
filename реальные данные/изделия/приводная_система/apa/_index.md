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
  материал: pzt_keramika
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
  материал: copper
  форма: гибкие петли
  доля_массы: 0.15
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: основной вариант материала copper
    источник_обоснования: web_search
технологии_частей:
- часть: часть_apa_piezostek_mla
  технология: goryachaya_shtampovka
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: pzt_keramika
    роль: активные слои
  - материал: silver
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
  - материал: copper
    роль: выводы
  - материал: steel_1045
    роль: крепёжные узлы
scaling_type: количественный
соединители: []
версия: реальная
статус_реальности: real
доступность: промышленный
статус: извлечено
ии_перепроектирован:
  статус: false
  верификация: []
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
дата_создания: &id001 2026-11-03
дата_обновления: '2026-11-29'
источник: web_search
источник_разбора: веб-ресёрч декомпозиции
наследуемые_материалы:
- материал: pzt_keramika
  форма: спечённый пакет
  суммарная_доля_массы: 0.55
  источники_частей:
  - часть_apa_piezostek_mla
- материал: spring_steel
  форма: фрезерованная/эрозионная деталь
  суммарная_доля_массы: 0.3
  источники_частей:
  - часть_apa_deformiruemaya_obolochka
- материал: copper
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
источник_url: https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators;
  https://www.mmech.com/cedrat-actuators/selection-guide-apas; https://metrology-spb.ru/upload-files/CEDRAT_TECHNOLOGIES/Customized_piezo_actuators/Micro_Piezo_Actuators.pdf
источник_дата: '2026-11-29'
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: real
  статус: извлечено
  источник:
    тип: web_search
    url: https://cedrat-technologies.com/categorie-produit/amplified-piezo-actuator-piezo-actuators;
      https://www.mmech.com/cedrat-actuators/selection-guide-apas; https://metrology-spb.ru/upload-files/CEDRAT_TECHNOLOGIES/Customized_piezo_actuators/Micro_Piezo_Actuators.pdf
    дата: '2026-11-29'
  создано: *id001
  обновлено: '2026-11-29'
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

- `pzt_keramika` (форма: спечённый пакет) → [`pzt_keramika`](../../../материалы/pzt_keramika.md)
- `spring_steel` (форма: фрезерованная/эрозионная деталь) → [`spring_steel`](../../../материалы/spring_steel.md)
- `copper` (форма: гибкие петли) → [`copper`](../../../материалы/copper.md)

## Принцип работы

APA — Amplified Piezo Actuator (CEDRAT Technologies): назначение и принцип — см. карточки частей; состав подтверждён
веб-ресёрчем 2026-11-29 (оценка от массы APA-модулей CEDRAT (типовые 10–100 г): пьезостек и стальная оболочка — доминанты (оболочка одновременно пре stressed стек)).

## Источники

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
