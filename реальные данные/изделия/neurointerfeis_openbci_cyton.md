---
id: izdelie_neurointerfeis_openbci_cyton
тип: изделие
категория: электроника
уровень_иерархии: верхний
уровень_номер: 1
подсистема: система_связи
подтип: прочее
исследовательская_группа: null
родитель: null
дочерние_части:
- часть_neurointerfeis_openbci_cyton_plata_biosignala
- часть_neurointerfeis_openbci_cyton_usb_dongl
- часть_neurointerfeis_openbci_cyton_obruch
- часть_neurointerfeis_openbci_cyton_zhgut_elektrodov
- часть_neurointerfeis_openbci_cyton_batareya_lipo
материалы_частей:
- часть: часть_neurointerfeis_openbci_cyton_plata_biosignala
  материал: fr4
  форма: восьмиугольная четырёхслойная PCB 61x61 мм
  доля_массы: 0.165
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'несущая подложка платы биоусилителя: FR4-ламинат стабилен по КТР, стандартная технология четырёхслойных плат'
    источник_обоснования: web_search
- часть: часть_neurointerfeis_openbci_cyton_usb_dongl
  материал: fr4
  форма: PCB донгла с RFduino и FT231XQ-R
  доля_массы: 0.065
  оптимальная_структура:
    вариант_id: fr4-ламинат
    обоснование_выбора: 'несущая подложка платы донгла: FR4 — стандартная двухслойная технология BLE-приёмника'
    источник_обоснования: web_search
- часть: часть_neurointerfeis_openbci_cyton_obruch
  материал: rubber
  форма: эластичная лента обруча
  доля_массы: 0.265
  оптимальная_структура:
    вариант_id: rubber-amorfnyi-vulkanizat
    обоснование_выбора: 'эластичная лента обруча: растяжимость посадки на голове, диэлектрик, мягкий контакт с кожей'
    источник_обоснования: web_search
- часть: часть_neurointerfeis_openbci_cyton_zhgut_elektrodov
  материал: 7440-50-8
  форма: жилы кабелей и snap-контакты
  доля_массы: 0.335
  оптимальная_структура:
    вариант_id: cu-etp-polikristallichesnnyi
    обоснование_выбора: 'токопроводящие жилы и snap-контакты жгута: ETP-медь — минимальное сопротивление тонких жил и стабильный контакт'
    источник_обоснования: web_search
- часть: часть_neurointerfeis_openbci_cyton_batareya_lipo
  материал: nmc_graphite
  форма: pouch-ячейки Li-po 3.7 В
  доля_массы: 0.17
  оптимальная_структура:
    вариант_id: nmc_graphite-композиц
    обоснование_выбора: 'активная пара Li-po ячейки: NMC-катод + графитовый анод — штатный состав перезаряжаемых литий-полимерных аккумуляторов'
    источник_обоснования: web_search
наследуемые_материалы:
- материал: fr4
  форма: PCB-сборка
  суммарная_доля_массы: 0.23
  источники_частей:
  - часть_neurointerfeis_openbci_cyton_plata_biosignala
  - часть_neurointerfeis_openbci_cyton_usb_dongl
- материал: rubber
  форма: эластичные детали
  суммарная_доля_массы: 0.265
  источники_частей:
  - часть_neurointerfeis_openbci_cyton_obruch
- материал: 7440-50-8
  форма: жилы и snap-контакты
  суммарная_доля_массы: 0.335
  источники_частей:
  - часть_neurointerfeis_openbci_cyton_zhgut_elektrodov
- материал: nmc_graphite
  форма: pouch-ячейки
  суммарная_доля_массы: 0.17
  источники_частей:
  - часть_neurointerfeis_openbci_cyton_batareya_lipo
технологии_частей:
- часть: часть_neurointerfeis_openbci_cyton_plata_biosignala
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы
  - материал: 7440-50-8
    роль: проводники и полигоны
  - материал: lead_free_solder
    роль: пайка выводов
- часть: часть_neurointerfeis_openbci_cyton_usb_dongl
  технология: smd_montazh_oplavleniem
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: fr4
    роль: подложка платы донгла
- часть: часть_neurointerfeis_openbci_cyton_obruch
  технология: vyrubka_listovyh_elastomerov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: rubber
    роль: вырубаемая эластичная лента
- часть: часть_neurointerfeis_openbci_cyton_zhgut_elektrodov
  технология: obzhim_kontaktov
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: 7440-50-8
    роль: жилы и snap-контакты
- часть: часть_neurointerfeis_openbci_cyton_batareya_lipo
  технология: termosvarka_plenok
  доля_использования: 1.0
  материалы_для_процесса:
  - материал: nmc_graphite
    роль: активная пара в pouch-корпусе
количество: 1
scaling_type: количественный
соединители: []
основные:
  масса_kg: 0.3
  габариты_mm:
    l: 100
    w: 70
    h: 20
  выработка_энергии_W: 0
  выработка_тепла_W: 2
дополнительные:
  класс_компонента: электронные
  цена_usd: 1249
  каналы: 8
  частота_дискретизации_Гц: 250
  интерфейс: 'USB / Bluetooth (совместим с Arduino; 32-битный процессор)'
  конструктор: 'OpenBCI Cyton Biosensing Board — 8-канальная плата нейроинтерфейса'
полнота_состава:
  статус: проверено
  охват: материалы_и_технологии
  источник: 'https://docs.openbci.com/Cyton/CytonSpecs; https://docs.openbci.com/GettingStarted/Boards/CytonGS; https://docs.openbci.com/AddOns/Headwear/HeadBand'
  проверено: '2026-12-14'
метаданные:
  версия_схемы: 11.1
  версия: реальная
  статус_реальности: real
  доступность: промышленный
  статус: извлечено
  ии_перепроектирован: нет
  источник:
    тип: web_search
    url: https://shop.openbci.com/products/cyton-biosensing-board-8-channel
    дата: '2026-12-14'
  создано: '2026-12-14'
  обновлено: '2026-12-14'
проверка_на_галлюцинации: 2026-12-14   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---

# Изделие: Платформа нейроинтерфейса (класс OpenBCI Cyton)

> **Единый источник данных.** Все числовые и enum-значения — в YAML front matter. Тело — повествование и ссылки (F26).

## Описание

8-канальная плата биосигнального интерфейса OpenBCI Cyton: регистрация ЭЭГ/ЭМГ/ЭКГ (снятие сигналов мозга/мышц/сердца) с частотой дискретизации 250 Гц, 32-битный процессор, совместимость с Arduino, связь по USB/Bluetooth. Открытая платформа интерфейса «мозг ↔ машина»: электроды → усиление → оцифровка → поток в компьютер для декодирования команд. Масса комплекта платы — порядка 0,3 кг (плата с обручем-шлемом и жгутом электродов).

## Состав

Декомпозиция 2026-12-14 (партия 6 С5, issue №3375) — 5 неделимых частей (уровень 2):

- `часть_neurointerfeis_openbci_cyton_plata_biosignala` — плата биосигнального интерфейса: ADS1299 + PIC32 + RFduino + LIS3DH + слот microSD + регуляторы — несущий функциональный узел;
- `часть_neurointerfeis_openbci_cyton_usb_dongl` — USB-донгл (RFduino BLE + FT231XQ-R) — мост радиоканала в компьютер;
- `часть_neurointerfeis_openbci_cyton_obruch` — головной обруч (headband) — фиксация электродных точек 10-20;
- `часть_neurointerfeis_openbci_cyton_zhgut_elektrodov` — жгут snap-кабелей электродов — подвод биопотенциалов к плате;
- `часть_neurointerfeis_openbci_cyton_batareya_lipo` — аккумулятор Li-po 3.7 В — автономное питание платы.

Материалы у частей — в front matter (v11.1, F62); промежуточных узлов нет.

## Декомпозиция

```mermaid
graph TD
    izdelie_neurointerfeis_openbci_cyton["izdelie_neurointerfeis_openbci_cyton"]
    n1["часть_neurointerfeis_openbci_cyton_plata_biosignala"]
    izdelie_neurointerfeis_openbci_cyton --> n1
    n2["часть_neurointerfeis_openbci_cyton_usb_dongl"]
    izdelie_neurointerfeis_openbci_cyton --> n2
    n3["часть_neurointerfeis_openbci_cyton_obruch"]
    izdelie_neurointerfeis_openbci_cyton --> n3
    n4["часть_neurointerfeis_openbci_cyton_zhgut_elektrodov"]
    izdelie_neurointerfeis_openbci_cyton --> n4
    n5["часть_neurointerfeis_openbci_cyton_batareya_lipo"]
    izdelie_neurointerfeis_openbci_cyton --> n5
```

## Используемые технологии

- [`smd_montazh_oplavleniem`](../технологии/smd_montazh_oplavleniem.md) — платы биосигнального интерфейса и USB-донгла
- [`vyrubka_listovyh_elastomerov`](../технологии/vyrubka_listovyh_elastomerov.md) — эластичная лента обруча
- [`obzhim_kontaktov`](../технологии/obzhim_kontaktov.md) — snap-контакторы жгута
- [`termosvarka_plenok`](../технологии/termosvarka_plenok.md) — pouch-корпус Li-po батареи

## Используемые материалы

- [`fr4`](../материалы/fr4.md) — платы биосигнального интерфейса и USB-донгла (суммарная доля 0,23)
- [`rubber`](../материалы/rubber.md) — эластичная лента обруча (0,265)
- [`7440-50-8`](../материалы/7440-50-8.md) — жилы и snap-контакты жгута (0,335)
- [`nmc_graphite`](../материалы/nmc_graphite.md) — активная пара Li-po батареи (0,17)

## Принцип работы

Микроэлектроды/одноразовые электроды снимают биопотенциалы; входной каскад усиливает и фильтрует, АЦП оцифровывает с 250 Гц; поток передаётся в компьютер (USB/Bluetooth), где программный конвейер декодирует паттерны в команды — канал «мозг → машина» (для канала «машина → мозг» используются стимуляционные цепи тех же платформ).

## Ограничения

- 8 каналов (16 с Daisy-модулем) — покрытие моторной коры, не всего мозга.
- Качество сигнала зависит от контакта электродов (гель/сухие).
- Канал машинного направления требует внешней стимуляции (tDCS и т. п.), в базовый комплект не входит.

## Источники

- OpenBCI — Cyton Biosensing Board (8-канальный нейроинтерфейс, $1,249) — https://shop.openbci.com/products/cyton-biosensing-board-8-channel
- OpenBCI Docs — Cyton Specs (компоненты платы: ADS1299, PIC32MX250F128B, LIS3DH, RFduino BLE; Dongle: RFduino BLE + FT231XQ-R, питание USB; размеры платы 2.41"×2.41"; питание 3–6 В DC, разъём JST; кнопки RST/PROG, тумблер BLE/OFF/PC) — https://docs.openbci.com/Cyton/CytonSpecs (проверено 2026-12-14)
- OpenBCI Docs — Getting Started Guide (шаги: USB-dongle, LiPo battery или 6V AA pack, JST-разъём батареи) — https://docs.openbci.com/GettingStarted/Boards/CytonGS (проверено 2026-12-14)
- OpenBCI Docs — EEG Headband Kit Guide (кит: headband + pack of snap electrode cables; до 8 каналов с Cyton; Li-po 3.7 В в поставке плат) — https://docs.openbci.com/AddOns/Headwear/HeadBand (проверено 2026-12-14)
- OpenBCI Docs — Cyton Data Format (радиоканал RFDuino плата↔донгл) — https://docs.openbci.com/Cyton/CytonDataFormat (проверено 2026-12-14)

**Строка сверки полноты состава (2026-12-14, охват: материалы и технологии).** Полный перечень источника по пунктам разборки: (1) плата Cyton — PCB 2.41"×2.41" с ADS1299 (аналоговый фронтенд), PIC32MX250F128B (МК), LIS3DH (акселерометр), RFduino BLE, слот microSD, регуляторы 3.3/+2.5/−2.5 В, кнопки RST/PROG, тумблер BLE/OFF/PC, JST-разъём, электродные пины — покрыта частью «plata_biosignala»; (2) USB-dongle (RFduino BLE + FT231XQ-R, питание по USB) — «usb_dongl»; (3) headband (эластичная лента с креплениями) — «obruch»; (4) pack of snap electrode cables (жгут кабелей с snap-клипсами) — «zhgut_elektrodov»; (5) Li-po 3.7 В rechargeable (или 6 В AA pack как альтернатива комплекта) — «batareya_lipo». Осознанные решения: электроды (сухие/гелевые) — НЕ в комплекте платы (shop.openbci: «The Cyton board does not include electrodes»), сама электродная колба — принадлежность Headband Kit/ Ultracortex — не часть платы; microSD-карта — съёмный носитель данных, не часть изделия; Daisy-модуль (расширение до 16 каналов) — опциональный отдельный продукт, не входит. Упущенных материалов/технологий источника нет; материалы частей — по классу узлов (марки производителем не публикуются, классы обоснованы в F62 записях).

## Чек-лист (только неавтоматизируемое; остальное — CI по схеме и инвариантам)

- [ ] подсистема и подтип заполнены (F8; классификатор — поле подсистема).
- [ ] Декомпозиция согласована: родитель ↔ дочерние_части; лист дерева помечен «неделимый» (v11.1).
- [ ] материалы_частей — записи только о неделимых частях (v11.1); сумма долей ≈ 1.0.
- [ ] оптимальная_структура.вариант_id для каждой части ссылается на существующий вариант в карточке материала (F62).
- [ ] материалы_частей / технологии_частей ссылаются на существующие карточки.
- [ ] Полнота состава сверена с внешним источником (веб-поиск teardown/BOM) — охват материалы_и_технологии.

<!-- AI review: 2026-12-14 — стадия С5 (Трекер 2 «Изделия без декомпозиции», партия 6, issue №3375): изделие разобрано на 5 неделимых частей (plata_biosignala, usb_dongl, obruch, zhgut_elektrodov, batareya_lipo) по веб-ресёрчу декомпозиции (CytonSpecs/CytonGS/HeadBand — полный перечень источника в строке сверки); материалы частей — существующие карточки базы с F62-выбором варианта; технологии — smd_montazh_oplavleniem/vyrubka_listovyh_elastomerov/obzhim_kontaktov/termosvarka_plenok; сумма долей 0.165+0.065+0.265+0.335+0.17 = 1.0; массы частей Σ = 0.30 кг = масса родителя; полнота_состава: проверено (охват материалы_и_технологии); причины «неделимый материальный продукт» (маскировка недоделки по директиве 2026-12-14) снята -->
<!-- AI review: 2026-12-15 — волна соизменений R7 — свежесть против шаблона зоны после пересмотра алгоритма (уточнение очереди С6: «процент < 100» — фикс ложного срабатывания С6; порядок EDINYI_TSIKL в шапке); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (равные даты звеньев, issue №3375): свежесть против шаблона зоны после расширения enum классов материалов (+ «липид», партия Б2); конвейер типа не менялся, структура соответствует, соизменений не требуется -->

<!-- AI review: 2026-12-15 — волна соизменений С0 (партия 12, issue №3375): свежесть против шаблона зоны после правок партии 12 (выравнивание 13 записей BOM изделий по собственным записям частей, фикс пометки очереди значимых); структура этой карточки не менялась, пересмотр против шаблона зоны — соизменений не требуется -->
