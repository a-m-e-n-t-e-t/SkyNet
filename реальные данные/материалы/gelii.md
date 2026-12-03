---
id: material_gelii
тип: материал
класс: прочее                    # авто: класс не установлен при создании — уточнить
химический_состав: null          # заполнить (реальный состав; НЕ выдумывать)
исследовательская_группа: требует_верификации
стандарты: []
метаданные:
  версия_схемы: 10.3
  версия_данных: реальная
  реальность: реальный
  доступность_tlr: null
  статус: пустой_шаблон          # заполнить: извлечено | верифицировано | оптимизировано
  ии_перепроектирован: нет
  источник:
    тип: вывод_ии
    разбор: автоссылка           # карточка создана автоматически из ссылок базы
    url: null
    проверено: null
  создано: 2026-12-03
  обновлено: 2026-12-03
---

# gelii (пустой шаблон)

> **Пустой шаблон, создан автоматически** скриптом `scripts/sync_materials.py`:
> материал упомянут в других карточках базы, но карточки с данными ещё нет.
> Заполните по `шаблоны/шаблон_материала.md` (v10.3) и смените
> `метаданные.статус`: `пустой_шаблон` → `извлечено`.

## Упомянут в (обратные ссылки, авто)

- `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/_index.md` — материалы_для_процесса
- `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi/_index.md` — материалы_частей, часть `часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi`
- `реальные данные/изделия/приводная_система/gidrostaticheskie_gazovye_podshipniki_na_gelii/часть_gidrostaticheskie_gazovye_podshipniki_na_gelii_gidrostaticheskie_gazovye_sistema_podachi/_index.md` — материалы_для_процесса
- `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/_index.md` — материалы_для_процесса
- `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco/_index.md` — материалы_частей, часть `часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco`
- `реальные данные/изделия/приводная_система/vysokotemperaturnyi_sverhprovodyaschii_podshipnik/часть_vysokotemperaturnyi_sverhprovodyaschii_podshipnik_vsp_podshipnik_kriostat_ybco/_index.md` — материалы_для_процесса
- `реальные данные/изделия/энергетическая/mptm/_index.md` — материалы_для_процесса

## Чек-лист заполнения

- [ ] `класс`: заменить `прочее` на фактический (металл|сплав|керамика|композит|полупроводник|полимер|радиоизотоп|газ|жидкость|углерод|электролит|ионная_жидкость|кристаллогидрат|прочее — enum 14, v10.2; синхронно с `KLASSY_MATERIALOV` в check_cards.py, правило R11)
- [ ] `структурные_варианты`: ≥1 вариант, ровно один `основной: да` (F5)
- [ ] свойства варианта: механические/термические/электрические + `химическая_стойкость` (v10.3: 9 сред — значения ТОЛЬКО ЧИСЛА 0–5, НЕ текст; миграция высокая→4, средняя→3, низкая→1, нестойкий→0)
- [ ] `экономика` варианта: `цена_usd_kg`, `форма_поставки`
- [ ] `исследовательская_группа`: верифицировать
- [ ] `метаданные.статус`: `пустой_шаблон` → `извлечено`
