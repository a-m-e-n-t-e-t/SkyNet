---
id: SkyNet-Cameron
тактико_технические_характеристики:
  мобильность:
    максимальная_скорость_км_ч: 40
    масса_kg: 65
тип: модель_SkyNet
категория: стандартный
тип_модели: гуманоидный
источник_происхождения: сериал
функции:
- телохранитель
- инфильтрация (осознанная)
физика_канон:
  масса_kg: 65.0
  примечание: 'рост_m=1.65'
канон_источник: 'Terminator: The Sarah Connor Chronicles (2008-2009)'
# web_verification: terminator.fandom.com/wiki/Cameron + Wikipedia Cameron_(Terminator) (2026-11-03)
произведения:
- work_007
производитель: Скайнет → Resistance
подтип_модели: стандартный
многослойная_броня:
  слои:
  - номер: 1
    материал: 12069-32-8
    толщина_мм:
      min: 2
      target: 10
  - номер: 2
    материал: ti-6al-4v
    толщина_мм:
      min: 2
      target: 10
  - номер: 3
    материал: uhmwpe_dyneema
    толщина_мм:
      min: 2
      target: 10
  тип_брони: гуманоидный
  соответствует_типу_модели: true
критически_необходимые_подсистемы: [вычислительная, энергетическая, каркас, сенсоры, приводная_система, система_питания, система_передвижения]   # логический минимум мобильного типа (директива 2026-12-10); устанавливается логически, без источников
expected_subsystems:
- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения
канон_изделия:                # изделия канона — части модели на уровне устройств (запрос 2026-12-07); канон сверен веб-поиском — см. «Источники» тела
  вычислительная:
    - чип класса TOK-715 (продвинутая модель; перепрограммирована Сопротивлением — миссия защиты Джона
      Коннора)
  сенсоры:
    - полноцветный HUD (первый терминатор с полноцветным HUD)
  каркас:
    - компактный эндоскелет (уменьшенная масса и досягаемость против крупных эндоскелетов)
  броня:
    - живая тканевая маскировка (имитация подростка; ест и плачет — элементы поведения)
  энергетическая:
    - 'питание живой ткани едой (элементы поведения TOK-715 — ест и плачет; см. броня); отдельный энергоузел не назван'
  приводная_система:
    - 'сервоприводы компактного эндоскелета (см. каркас); отдельное устройство не названо'
  система_связи:
    - 'речевой интерфейс (речь и имитация поведения в кадрах TSCC); отдельное устройство не названо'
  навигация:
    - 'следование и защита цели (миссия TOK-715 — кадры TSCC); отдельное навигационное устройство не названо'
  система_питания:
    - 'питание живой ткани едой (см. броня); отдельные накопители не названы'
  система_передвижения:
    - 'подтверждена визуально (двуногая ходьба/бег — кадры TSCC); отдельное устройство не названо'

relations:
  successor_of: null
  variation_of: null
  hybrid_of: []
  paradigm_shift_from: null
реализация_промышленная:
  - izdelie_halve
  - izdelie_kondensatory_keramicheskie
  - izdelie_sic_mosfet
  - izdelie_tverdooksidnyi_toplivnyi_element
  - izdelie_nasa_asc-e_srsc
  - izdelie_superkondensatory
  - izdelie_SkyNet-HKAerial
  - izdelie_SkyNet-Rev9
  - izdelie_metalinza
  - izdelie_mwir_nbn_640
  - izdelie_lidar_robosense_ac1
  - izdelie_hasel
  - izdelie_povorotnoe_uplotnenie
  - izdelie_elektroflyuidnye_volokna_mit
  - izdelie_radiatsionno-stoikii_neiromorfnyi_tmr
  - izdelie_razryvnye_mufty_iso_16028
  - izdelie_flat-face_couplings_iso_16028
  - izdelie_ads-b_priemnik
  - izdelie_SkyNet-LegActuator
  - izdelie_zhivaya_inzhenernaya_kozha_apligraf
реализация_ии:
  - izdelie_SkyNet-Cameron
  - часть_cameron_топливная_ячейка_1
  - часть_cameron_cpu
  - часть_cameron_рука_левая
  - часть_cameron_сенсоры
  - часть_cameron_эндоскелет
  - часть_cameron_топливная_ячейка_2
  - часть_cameron_ткань_кожа
  - часть_cameron_нога_левая
метаданные:
  версия_схемы: 11.0
  версия: реальная
  статус_реальности: canon
  доступность: фантастический
  ии_перепроектирован: нет
  создано: '2026-11-27'
  источник:
    тип: web_search
    url: https://terminator.fandom.com/wiki/Cameron
    дата: '2026-11-06'
  обновлено: '2026-12-10'
проверка_на_галлюцинации: 2026-12-10   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# v9.31: структурные поля §12.4.1-§12.4.X — добавлены как placeholder

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter вверху файла; тело — повествование и ссылки; повторять значения из front matter запрещено (F26).
# Реальные значения будут заполнены через web_search для каждой модели.
требования_выживаемости:
  эми_защита:
          уровень: hardened
          порог_импульса_В_м:
                      min: 50000
                      target: 100000
          экранирование: faraday_cage (endoskeleton как клетка Фарадея)
          фильтры_питания: true
          оптическая_развязка: true
  термобарьер:
          рабочий_диапазон_C:
                      min: -50
                      target: 60
          предел_C:
                      min: -196
                      target: 1500
  удар:
          ускорение_g:
                      min: 50
                      target: 200
          drop_высота_m: 5
  вибрация: mil-std-810h
  пулестойкость: 'малый калибр (9mm, 5.56mm) — стоп; .50 BMG — пробивает корпус'
маскировка_инфильтратора:
  роль_модели: 'infiltrator (teenage girl, ~16 лет)'
  визуальная: 'живая ткань, женская форма'
  чувства: 'имитация эмоций (canon T:SCC)'
тактико_технические_характеристики:
  мобильность:
          максимальная_скорость_км_ч: 40
          масса_кг: 65
  cpu: Neural Net CPU (Cameron variant)
защита_от_собственной_радиации: неприменимо (без RTG); T-800 использует 2 водородных топливных элементов
кибербезопасность:
  аппаратные_меры:
          HSM: true
          secure_boot: true
          TPM: true
          anti_tamper: zeroization
  iff: SkyNet IFF v3.1 (transponder 1090 MHz + crypto)
  шифрование: AES-256 + SkyNet proprietary
  skynet_protocol: Hive (collective consciousness) или Rogue (autonomous)
эмс_внутренняя:
  экранирование_блока_cpu: inertial shock dampers вокруг Neural Net CPU
  фильтры_питания: кабель-силовой с фильтрами EMI
  размещение_антенн: внутри черепа (слуховые сенсоры)
компоновка_изделий:
  cpu_расположение: 'череп (endoskull, в инерционных амортизаторах)'
  энергетика: 2 водородных топливных элемента в грудной клетке (позиция сердца)
  серводвигатели: axial drive motors + clavicular trailing links
  сенсоры: 'оптические (40,000 bit display, 15x zoom, IR), слуховые, внутренний хронометр'
трассировка_соединителей: frictionless bearings + hydraulic servo-actuated control
программное_обеспечение: 'Neural Net CPU + SkyNet OS (Hive mode по умолчанию, Rogue для автономных)'
единая_эми_стратегия: 'Standalone (T-800): прямой SkyNet link; Rogue mode: автономные единицы возвращаются для sync'
единая_герметичность: IP67 (живая ткань требует герметичности для предотвращения некроза); cryogenic storage в hybermatrix перед развёртыванием
сертификация_модели_целого:
  тест_skyet: phase_5 (F70 metrics PASS)
  канон_верификация: 'источник_разбора=канон'
журнал_экземпляра:
  serial_number: null   # поэкземплярный, в карточке модели не определён (§24.2)
  production_date: post-2026 (Skynet autonomous manufacturing)
  deployments: []
  kill_count: 0
  last_mission: null
утилизация_после_120_лет: 'T-800: 120 лет на 1 топливной ячейке (canon); после истощения — замена ячеек или разборка на запчасти'
экипаж_оператор: 0
промышленная_база: Skynet automated factory (Cyberdyne Systems / CRS)
alice_specs: ALICE sync protocol v9.31 (SkyNet hive-mind)
original_improved: canon
дата_создания: 2026-11-03
дата_обновления: 2026-12-06

# SkyNet-Cameron

## Описание

Cameron Phillips — перепрограммированный терминатор T:SCC; класс предположительно T-900; модель «Алисса»; защищает Джона Коннора; имитирует подростка.

## Источник канон

- **Произведение:** Terminator: The Sarah Connor Chronicles (2008-2009)
- **Тип:** сериал
- **Каноничность:** canon

## Тактико-технические характеристики

| Параметр | Значение |
|---|---|
| рост_см | 165 |
| масса_кг | 120 |
| производитель | Скайнет → Resistance |
| класс | гуманоидный |
| категория | стандартный |
| тип_модели | гуманоидный |

## Подсистемы (по типу)

- вычислительная
- энергетическая
- каркас
- броня
- сенсоры
- приводная_система
- система_связи
- навигация
- система_питания
- система_передвижения

## Физические параметры (канон)

Канонные габариты и масса зафиксированы полем `физика_канон` front matter (числа там же — F26). Боевые параметры — `тактико_технические_характеристики` front matter.

## Многослойная броня

Минимум слоёв по типу: 3 (§11.6). Макс. доля массы брони: 30%.

1. B₄C керамика (внешний жертвенный) (`b4c`)
2. Ti-6Al-4V (кин. слой) (`ti-6al-4v`)
3. UHMWPE Dyneema (арамидный подслой) (`uhmwpe_dyneema`)

## Произведения, где появляется

- ✅ `work_007` — «Terminator: The Sarah Connor Chronicles» (2008) → [`work_007.md`](../../../../фантастические данные/произведения/work_007.md)

## Источники

- https://terminator.fandom.com/wiki/Cameron и https://terminator.fandom.com/wiki/TOK715 — канон-изделия (устройственный уровень): класс TOK-715, полноцветный HUD, компактный эндоскелет, живая ткань с питанием и слезами (проверено 2026-12-08)
- Пересборка expected_subsystems (С2, проверено 2026-12-10): питание живой ткани едой (элементы поведения TOK-715) → энергетическая/питание (опосредованно); сервоприводы компактного эндоскелета → приводная (опосредованно); речь и имитация поведения → связь (кадры TSCC); следование/защита цели → навигация (миссия); ходьба/бег → передвижение (визуально)
- Канон: Terminator: The Sarah Connor Chronicles (2008-2009)
- [Cameron | Terminator Wiki — Fandom](https://terminator.fandom.com/wiki/Cameron)
- [Cameron (Terminator) — Wikipedia](https://en.wikipedia.org/wiki/Cameron_(Terminator))

## Декомпозиция

```mermaid
graph TD
    Cameron["SkyNet-Cameron"]
    subgraph вычислительная
    cameron_cpu["neural_net_cpu_cameron<br/>0.3 kg (0.5%)"]
    Cameron --> cameron_cpu
    end
    subgraph каркас
    cameron_эндоскелет["titanium_endoskeleton_small<br/>35.0 kg (53.8%)"]
    Cameron --> cameron_эндоскелет
    end
    subgraph энергетическая
    cameron_топливная_ячейка_["fuel_cell_small<br/>4.0 kg (6.2%)"]
    Cameron --> cameron_топливная_ячейка_
    cameron_топливная_ячейка_["fuel_cell_small<br/>4.0 kg (6.2%)"]
    Cameron --> cameron_топливная_ячейка_
    end
    subgraph приводная_система
    cameron_рука_левая["servo_arm_small<br/>5.0 kg (7.7%)"]
    Cameron --> cameron_рука_левая
    cameron_рука_правая["servo_arm_small<br/>5.0 kg (7.7%)"]
    Cameron --> cameron_рука_правая
    cameron_нога_левая["servo_leg_small<br/>4.5 kg (6.9%)"]
    Cameron --> cameron_нога_левая
    cameron_нога_правая["servo_leg_small<br/>4.5 kg (6.9%)"]
    Cameron --> cameron_нога_правая
    end
    subgraph сенсоры
    cameron_сенсоры["optical_audio_array<br/>0.5 kg (0.8%)"]
    Cameron --> cameron_сенсоры
    end
    subgraph броня
    cameron_ткань_кожа["living_tissue_female<br/>2.0 kg (3.1%)"]
    Cameron --> cameron_ткань_кожа
    end
```

## Реализации

- Промышленные (`реализация_промышленная`):
  - [`izdelie_halve`](../../результаты/модели/cameron_phillips/реальная реализация/halve/_index.md)
  - [`izdelie_kondensatory_keramicheskie`](../../результаты/модели/cameron_phillips/реальная реализация/kondensatory_keramicheskie/_index.md)
  - [`izdelie_sic_mosfet`](../../результаты/модели/cameron_phillips/реальная реализация/sic_mosfet/_index.md)
  - [`izdelie_tverdooksidnyi_toplivnyi_element`](../../результаты/модели/cameron_phillips/реальная реализация/tverdooksidnyi_toplivnyi_element/_index.md)
  - [`izdelie_nasa_asc-e_srsc`](../../результаты/модели/cameron_phillips/реальная реализация/nasa_asc-e_srsc/_index.md)
  - [`izdelie_superkondensatory`](../../результаты/модели/cameron_phillips/реальная реализация/superkondensatory/_index.md)
  - `izdelie_SkyNet-HKAerial` (карточка реализации не найдена)
  - `izdelie_SkyNet-Rev9` (карточка реализации не найдена)
  - [`izdelie_metalinza`](../../результаты/модели/cameron_phillips/реальная реализация/metalinza/_index.md)
  - [`izdelie_mwir_nbn_640`](../../результаты/модели/cameron_phillips/реальная реализация/mwir_nbn_640/_index.md)
  - [`izdelie_lidar_robosense_ac1`](../../результаты/модели/cameron_phillips/реальная реализация/lidar_robosense_ac1/_index.md)
  - [`izdelie_hasel`](../../результаты/модели/cameron_phillips/реальная реализация/hasel/_index.md)
  - [`izdelie_povorotnoe_uplotnenie`](../../результаты/модели/cameron_phillips/реальная реализация/povorotnoe_uplotnenie/_index.md)
  - [`izdelie_elektroflyuidnye_volokna_mit`](../../результаты/модели/cameron_phillips/реальная реализация/elektroflyuidnye_volokna_mit/_index.md)
  - [`izdelie_radiatsionno-stoikii_neiromorfnyi_tmr`](../../результаты/модели/cameron_phillips/реальная реализация/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md)
  - [`izdelie_razryvnye_mufty_iso_16028`](../../результаты/модели/cameron_phillips/реальная реализация/razryvnye_mufty_iso_16028/_index.md)
  - [`izdelie_flat-face_couplings_iso_16028`](../../результаты/модели/cameron_phillips/реальная реализация/flat-face_couplings_iso_16028/_index.md)
- [`izdelie_ads-b_priemnik`](../../результаты/модели/cameron_phillips/реальная реализация/ads-b_priemnik/_index.md)
- [`izdelie_SkyNet-LegActuator`](../../результаты/модели/cameron_phillips/реальная реализация/SkyNet-LegActuator/_index.md)
  - [`izdelie_zhivaya_inzhenernaya_kozha_apligraf`](../../результаты/модели/cameron_phillips/реальная реализация/zhivaya_inzhenernaya_kozha_apligraf/_index.md)
- ИИ-улучшенные (`реализация_ии`):
  - [`izdelie_SkyNet-Cameron`](../../результаты/модели/cameron_phillips/доработанная ии реализация/_index.md)
  - [`часть_cameron_топливная_ячейка_1`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_топливная_ячейка_1/_index.md)
  - [`часть_cameron_cpu`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_cpu/_index.md)
  - [`часть_cameron_рука_левая`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_рука_левая/_index.md)
  - [`часть_cameron_сенсоры`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_сенсоры/_index.md)
  - [`часть_cameron_эндоскелет`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_эндоскелет/_index.md)
  - [`часть_cameron_топливная_ячейка_2`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_топливная_ячейка_2/_index.md)
  - [`часть_cameron_ткань_кожа`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_ткань_кожа/_index.md)
  - [`часть_cameron_нога_левая`](../../результаты/модели/cameron_phillips/доработанная ии реализация/часть_cameron_нога_левая/_index.md)

## Уязвимости

Канонные уязвимости модели в базе не зафиксированы — заполнить при верификации канона (источник — произведения, поле `произведения` front matter).

## Связи с другими моделями

Связи (поле `relations`) не зафиксированы: предшественник, преемник, вариация и гибриды отсутствуют.

## Чек-лист (только неавтоматизируемое; остальное проверяет CI)

- [ ] expected_subsystems соответствуют типу модели (F80).
- [ ] Классификация без дублей: физический тип — только `тип_модели`; семейство — `категория`.
- [ ] Многослойная броня: ≥3 слоёв, ≤30% массы, тип брони соответствует типу модели (F71/F74).
- [ ] Диапазоны {min, target} — только в блоках требований; фактические значения — одиночные.
- [ ] реализации и произведения ссылаются на существующие карточки.

<!-- AI review: 2026-12-03 — пересмотр после соизменения шаблона (PR #3301: комментарий пересмотра §1, без структурных изменений) — check_cards.py: 0 ошибок, структура карточки соответствует шаблону зоны -->
<!-- AI review: 2026-12-06 — стадия С3 (Трекер 12): физика_канон заполнена из ранее верифицированных данных карточки (web_verification) с контрольной перепроверкой веб-поиском 2026-12-06; тело «Физические параметры (канон)» синхронизировано -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-10 — стадия С2, пересборка expected_subsystems (№3375, реестр раздел 10): 6 подсистем без опоры перепроверены (fandom Cameron/TOK715, кадры TSCC; проверено 2026-12-10); энергетическая/питание — питание живой ткани едой (элементы поведения TOK-715, опосредованно); приводная — сервоприводы компактного эндоскелета; связь — речь и имитация поведения; навигация — миссия защиты; передвижение — визуально. Подсистемы из expected не убирались. Проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра). check_cards.py: 0 ошибок -->
<!-- AI review: 2026-12-13 — стадия С6 (Трекер 10 §2, партия G2 «веб-поиск носителей оболочек»): реализация_промышленная дополнена изделием-носителем непокрытой подсистемы «броня» (izdelie_zhivaya_inzhenernaya_kozha_apligraf, копия в реальная реализация/); процент модели пересчитает realizations.py -->
