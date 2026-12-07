---
id: 'standart_ashrae_15'
тип: стандарт
категория: промышленный_стандарт
обозначение: 'ANSI/ASHRAE Standard 15-2024'
название: 'Safety Standard for Refrigeration Systems'
статус_действия: действует
организация: 'ASHRAE (American Society of Heating, Refrigerating and Air-Conditioning Engineers)'
год_введения: 1930
издание: '2024 (аддендумы: a — 2025-05-30, s — 2026-06-18)'
заменён_на: null

метаданные:
  версия_схемы: 11.0
  реальность: реальный
  доступность: 'промышленный'
  статус: 'извлечено'
  источник:
    тип: 'веб_поиск'
    url: 'https://tpc.ashrae.org/?cmtKey=8bff7852-e286-4c07-813c-08d416eb3a6d'
    проверено: '2026-12-07'
  ии_перепроектирован: нет
  создано: '2026-12-07'
  обновлено: '2026-12-07'
---
# ASHRAE 15

> **Единый источник данных.** Идентификационные поля (`обозначение`, `название`, `организация`, `год_введения`, `издание`, `статус_действия`, блок `метаданные`) — в YAML front matter вверху файла; GitHub отрендерит его таблицей в начале страницы. Тело карточки — повествование и ссылки; повторять значения из front matter запрещено (правило «одно значение — одно место», F26).

## Описание

Требования безопасности холодильных систем: ограничения зарядки хладагентом по занятости помещений, размещение и вентиляция машинных отделений, детекция утечек, защитные ограждения, требования к трубопроводам и предохранительным устройствам. Работает в паре с ANSI/ASHRAE Standard 34 (классификация и обозначения хладагентов по классам опасности). Происходит от первого американского кодекса безопасности механического холода (American Standard B9, октябрь 1930, издан ASRE).

## Организация

Американское общество инженеров отопления, холодильной техники и кондиционирования воздуха (ASHRAE). Стандарт принимается с ANSI и пересматривается непрерывным потоком аддендумов; состояние редакции 2024 пополнялось аддендумами 2025–2026 годов.

## Область применения

Холодильные системы и тепловые насосы любой мощности. В базе — поле «стандарты» карточек криогенной/холодильной техники и её частей.

## Связанные карточки

### Изделия (3)

- [`izdelie_kapillyarnaya_teplovaya_trubka`](../изделия/kapillyarnaya_teplovaya_trubka.md)
- [`izdelie_loop_heat_pipe`](../изделия/loop_heat_pipe.md)
- [`izdelie_mikrokanalnye_ohlazhdayuschie_plastiny`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny.md)

### Части изделий (10)

- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_kryshki_zavarka.md)
- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_obolochka_s_fitlem.md)
- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_rabochee_telo.md)
- [`часть_loop_heat_pipe_lhp_isparitel_s_fitlem`](../изделия/loop_heat_pipe_часть_lhp_isparitel_s_fitlem.md)
- [`часть_loop_heat_pipe_lhp_kondensator`](../изделия/loop_heat_pipe_часть_lhp_kondensator.md)
- [`часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii`](../изделия/loop_heat_pipe_часть_lhp_parovaya_i_zhidkostnaya_linii.md)
- [`часть_loop_heat_pipe_lhp_rabochee_telo`](../изделия/loop_heat_pipe_часть_lhp_rabochee_telo.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_kryshka_kollektory.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_plastina_s_kanalyami.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_shtucery.md)

> Список обратных ссылок собран по полю `стандарты` карточек базы; дублировать его в теле карточек-источников не нужно (F26).

## Источники

- ASHRAE TPC — индекс аддендумов Standard 15 (редакция 2024, аддендум a от 2025-05-30): https://tpc.ashrae.org/?cmtKey=8bff7852-e286-4c07-813c-08d416eb3a6d (проверено 2026-12-07)
- ASHRAE — аддендум s к редакции 2024 (утверждён ANSI 2026-06-18): https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/15_2024_s_20260618.pdf (проверено 2026-12-07)
- SlideServe — история: первый Safety Code for Mechanical Refrigeration, American Standard B9 (окт. 1930): https://www.slideserve.com/yolandae/ashrae-15-and-machinery-rooms-powerpoint-ppt-presentation (проверено 2026-12-07)

## Чек-лист перед коммитом

- [ ] id совпадает со ссылками из карточек (поле `стандарты`).
- [ ] `обозначение` и `название` заполнены; `статус_действия` указан; при «заменён» заполнен `заменён_на` (значение-причина — осознанное решение).
- [ ] Данные не дублируются: идентификационные поля — только в front matter; тело — повествование и ссылки.
- [ ] Обратные ссылки указывают на существующие карточки.
