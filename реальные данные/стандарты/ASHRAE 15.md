---
id: standart_ashrae_15
тип: стандарт
категория: промышленный_стандарт
обозначение: 'ANSI/ASHRAE 15'
название: 'Safety Standard for Refrigeration Systems'
организация: 'ASHRAE'
год_введения: 1919
издание: '2022 (аддендум q — 2024-09-30)'
статус_действия: действует
заменён_на: null
метаданные:
  версия_схемы: 11.0
  реальность: реальный
  доступность: 'промышленный'
  статус: 'извлечено'
  источник:
    тип: 'веб_поиск'
    url: 'https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/15_2022_q_20240930.pdf'
    проверено: '2026-12-07'
  ии_перепроектирован: нет
  создано: '2026-12-07'
  обновлено: '2026-12-07'
проверка_на_галлюцинации: 2026-12-09   # проверка на галлюцинации — отдельный цикл (не цикл свежести/пересмотра)
---
# ASHRAE 15

> **Единый источник данных.** Идентификационные поля (`обозначение`, `название`, `организация`, `год_введения`, `издание`, `статус_действия`, блок `метаданные`) — в YAML front matter вверху файла; GitHub отрендерит его таблицей в начале страницы. Тело карточки — повествование и ссылки; повторять значения из front matter запрещено (правило «одно значение — одно место», F26).

## Описание

Американский национальный стандарт безопасности холодильных систем — требования к безопасному проектированию, строительству, монтажу и эксплуатации холодильных установок. История: в 1919 году Американское общество инженеров-холодильщиков (ASRE) предложило предварительный кодекс «Tentative Code for the Regulation of Refrigerating Machines and Refrigerants» в ответ на потребность городов и штатов в регулировании; в октябре 1930 года кодекс признан американским стандартом B9; современная линия редакций завершается ANSI/ASHRAE 15-2022 с аддендумом q (30.09.2024). Редакция 2022 года добавила требования для слабогорючих хладагентов класса A2L: прямые системы, коммерческое холодоснабжение, машинные отделения. Стандарт сопровождает ASHRAE 34 (обозначения и классификация безопасности хладагентов) — вместе они составляют основу регулирования безопасности холодильной техники в США.

## Организация

Издана Американским обществом отопления, холодильной техники и кондиционирования воздуха — профессиональной ассоциацией, разрабатывающей стандарты через консенсусный процесс и признание Американским национальным институтом стандартов (ANSI); аддендумы утверждаются ежегодным циклом пересмотров.

## Область применения

Холодильные системы и тепловые насосы всех масштабов — от коммерческого холодоснабжения до промышленных установок: безопасность монтажа, вентиляция машинных отделений, ограничения по хладагентам. В базе на стандарт опираются карточки изделий (холодильные установки, системы терморегулирования электроники, климатические подсистемы).

## Связанные карточки

Карточки, где значение «ASHRAE 15» указано в поле `стандарты` (снимок 2026-12-07; всего 13 ссылок):

**Изделия (13):**

- [`izdelie_kapillyarnaya_teplovaya_trubka`](../изделия/kapillyarnaya_teplovaya_trubka.md)
- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_kryshki_zavarka`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_kryshki_zavarka.md)
- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_obolochka_s_fitlem`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_obolochka_s_fitlem.md)
- [`часть_kapillyarnaya_teplovaya_trubka_kapillyarnaya_trubka_rabochee_telo`](../изделия/kapillyarnaya_teplovaya_trubka_часть_kapillyarnaya_trubka_rabochee_telo.md)
- [`izdelie_loop_heat_pipe`](../изделия/loop_heat_pipe.md)
- [`часть_loop_heat_pipe_lhp_isparitel_s_fitlem`](../изделия/loop_heat_pipe_часть_lhp_isparitel_s_fitlem.md)
- [`часть_loop_heat_pipe_lhp_kondensator`](../изделия/loop_heat_pipe_часть_lhp_kondensator.md)
- [`часть_loop_heat_pipe_lhp_parovaya_i_zhidkostnaya_linii`](../изделия/loop_heat_pipe_часть_lhp_parovaya_i_zhidkostnaya_linii.md)
- [`часть_loop_heat_pipe_lhp_rabochee_telo`](../изделия/loop_heat_pipe_часть_lhp_rabochee_telo.md)
- [`izdelie_mikrokanalnye_ohlazhdayuschie_plastiny`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_kryshka_kollektory`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_kryshka_kollektory.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_plastina_s_kanalyami`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_plastina_s_kanalyami.md)
- [`часть_mikrokanalnye_ohlazhdayuschie_plastiny_mikrokanalnye_shtucery`](../изделия/mikrokanalnye_ohlazhdayuschie_plastiny_часть_mikrokanalnye_shtucery.md)

> Список обратных ссылок собирается по полю `стандарты` карточек; дублировать его в теле карточек-источников не нужно (F26). Актуальность ссылок пересчитывает CI: `generate_lists.py` ведёт счётчик N_ссылок списка стандартов, `fond_bazy.py` — очередь Б1 Трекера 12.

## Источники

Первичный источник — блок `метаданные.источник` front matter. Дополнительные источники и что каждый подтвердил:

- ASHRAE — аддендум q к редакции 15-2022 (утверждён ASHRAE и ANSI, 2024-09-30): https://www.ashrae.org/file%20library/technical%20resources/standards%20and%20guidelines/standards%20addenda/15_2022_q_20240930.pdf (проверено 2026-12-07)
- ASHRAE — назначение стандарта 15: требования к безопасному проектированию, монтажу и эксплуатации; связь со стандартом 34: https://www.ashrae.org/technical-resources/bookstore/ashrae-refrigeration-resources (проверено 2026-12-07)
- ASHRAE Madison (презентация) — обзор изменений редакции 2022: новые требования для хладагентов A2L: https://ashraemadison.org/images/meeting/090924/Meeting_presentations/ashrae_15__2022____a_review___update_for_chapters__9_24_.pdf (проверено 2026-12-07)
- ICC Safe (оглавление 15-2013) — история: предложен ASRE в 1919, признан американским стандартом B9 в 1930: https://shop.iccsafe.org/media/wysiwyg/material/8950P810-toc.pdf (проверено 2026-12-07)

## Чек-лист перед коммитом

- [ ] id совпадает со ссылками из карточек (поле `стандарты`).
- [ ] `обозначение` и `название` заполнены; `статус_действия` указан; при «заменён» заполнен `заменён_на`.
- [ ] Данные не дублируются: идентификационные поля — только в front matter; тело — повествование и ссылки.
- [ ] Обратные ссылки указывают на существующие карточки.

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра шаблонов против 00_единый_алгоритм.md); структура соответствует, соизменений полей не требуется -->

<!-- AI review: 2026-12-08 — волна соизменений R7 (свежесть против шаблона после пересмотра алгоритма §1.5/§5.1 — консолидация статуса: единый трекер + аудиты каскадной перепроверки/осиротевших); структура соответствует, соизменений полей не требуется -->
<!-- AI review: 2026-12-14 — волна соизменений R7 — свежесть против шаблона зоны после добавления опц. поля «проверка_на_галлюцинации» (отдельный цикл проверки, не цикл свежести/пересмотра; С0 — дрейф схемы Трекера 7 §3); поле присутствует; структура соответствует, соизменений полей не требуется -->
