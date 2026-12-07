---
id: 'standart_jedec_jesd47'
тип: стандарт
категория: промышленный_стандарт
обозначение: 'JESD47N'
название: 'Stress-Test-Driven Qualification of Integrated Circuits'
статус_действия: действует
организация: 'JEDEC Solid State Technology Association'
год_введения: 1995
издание: 'N (2026-08)'
заменён_на: null

метаданные:
  версия_схемы: 11.0
  реальность: реальный
  доступность: 'промышленный'
  статус: 'извлечено'
  источник:
    тип: 'веб_поиск'
    url: 'https://www.jedec.org/standards-documents/docs/jesd-47g'
    проверено: '2026-12-07'
  ии_перепроектирован: нет
  создано: '2026-12-07'
  обновлено: '2026-12-07'
---
# JEDEC JESD47

> **Единый источник данных.** Идентификационные поля (`обозначение`, `название`, `организация`, `год_введения`, `издание`, `статус_действия`, блок `метаданные`) — в YAML front matter вверху файла; GitHub отрендерит его таблицей в начале страницы. Тело карточки — повествование и ссылки; повторять значения из front matter запрещено (правило «одно значение — одно место», F26).

## Описание

Базовый набор приёмочных стресс-тестов для квалификации интегральных схем: новых продуктов, продуктовых семейств или изменений процесса/материалов. Неразрушающая программа включает оценку ранних отказов (ELFR), параметрическую оценку, внешний осмотр, системные soft-error, физические размеры; разрушающие и environmental-стрессы задаются по семействам JESD22/JESD74. Ревизии маркируются буквами (K — 2018, L — 2022, M — 2025-08, N — 2026-08).

## Организация

JEDEC Solid State Technology Association — независимый орган стандартизации полупроводниковой промышленности (США, глобальные члены). Стандарт опубликован JEDEC и свободно доступен.

## Область применения

Квалификация микросхем и полупроводниковых компонентов. В базе — поле «стандарты» карточек электронных компонентов и технологий сборки.

## Связанные карточки

### Изделия (7)

- [`izdelie_brainchip_akida_2`](../изделия/brainchip_akida_2.md)
- [`izdelie_nvidia_jetson_orin_nano`](../изделия/nvidia_jetson_orin_nano.md)
- [`izdelie_pcm`](../изделия/pcm.md)
- [`izdelie_reversivnye_pelte`](../изделия/reversivnye_pelte.md)
- [`izdelie_sic_mosfet`](../изделия/sic_mosfet.md)
- [`izdelie_sot-mram`](../изделия/sot-mram.md)
- [`izdelie_termomoduli_pelte`](../изделия/termomoduli_pelte.md)

### Части изделий (15)

- [`часть_4h-sic_betavoltaik_encapsulant`](../изделия/4h-sic_betavoltaik_часть_encapsulant.md)
- [`часть_betavoltaiki_encapsulant`](../изделия/betavoltaiki_часть_encapsulant.md)
- [`часть_brainchip_akida_2_die`](../изделия/brainchip_akida_2_часть_die.md)
- [`часть_brainchip_akida_2_encapsulant`](../изделия/brainchip_akida_2_часть_encapsulant.md)
- [`часть_brainchip_akida_2_pins_balls`](../изделия/brainchip_akida_2_часть_pins_balls.md)
- [`часть_gr801_noel-v_risc-v_die`](../изделия/gr801_noel-v_risc-v_часть_die.md)
- [`часть_halve_die`](../изделия/halve_часть_die.md)
- [`часть_halve_encapsulant`](../изделия/halve_часть_encapsulant.md)
- [`часть_halve_pins_balls`](../изделия/halve_часть_pins_balls.md)
- [`часть_ibm_northpole_die`](../изделия/ibm_northpole_часть_die.md)
- [`часть_intel_loihi_2_die`](../изделия/intel_loihi_2_часть_die.md)
- [`часть_intel_loihi_2_encapsulant`](../изделия/intel_loihi_2_часть_encapsulant.md)
- [`часть_intel_loihi_2_pins_balls`](../изделия/intel_loihi_2_часть_pins_balls.md)
- [`часть_ni-63_betavoltaik_4h-sic_encapsulant`](../изделия/ni-63_betavoltaik_4h-sic_часть_encapsulant.md)
- [`часть_nvidia_jetson_orin_nano_jetson_orin_nano_radiator_korpus`](../изделия/nvidia_jetson_orin_nano_часть_jetson_orin_nano_radiator_korpus.md)

> Список обратных ссылок собран по полю `стандарты` карточек базы; дублировать его в теле карточек-источников не нужно (F26).

## Источники

- JEDEC — карточка стандарта Stress Test Driven Qualification of Integrated Circuits (JESD47N, авг. 2026): https://www.jedec.org/standards-documents/docs/jesd-47g (проверено 2026-12-07)
- GlobalSpec — JEDEC JESD47: первое издание 1 января 1995: https://standards.globalspec.com/std/14579554/jesd47l (проверено 2026-12-07)

## Чек-лист перед коммитом

- [ ] id совпадает со ссылками из карточек (поле `стандарты`).
- [ ] `обозначение` и `название` заполнены; `статус_действия` указан; при «заменён» заполнен `заменён_на` (значение-причина — осознанное решение).
- [ ] Данные не дублируются: идентификационные поля — только в front matter; тело — повествование и ссылки.
- [ ] Обратные ссылки указывают на существующие карточки.
