---
id: material_nickel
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

# nickel (пустой шаблон)

> **Пустой шаблон, создан автоматически** скриптом `scripts/sync_materials.py`:
> материал упомянут в других карточках базы, но карточки с данными ещё нет.
> Заполните по `шаблоны/шаблон_материала.md` (v10.3) и смените
> `метаданные.статус`: `пустой_шаблон` → `извлечено`.

## Упомянут в (обратные ссылки, авто)

- `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md` — материалы_частей, часть `часть_kondensatory_keramicheskie_inner_electrodes`
- `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md` — материалы_для_процесса
- `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md` — наследуемые_материалы
- `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_inner_electrodes/_index.md` — материалы_частей, часть `часть_kondensatory_keramicheskie_inner_electrodes`
- `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/часть_kondensatory_keramicheskie_inner_electrodes/_index.md` — материалы_для_процесса
- `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/_index.md` — материалы_для_процесса
- `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator/_index.md` — материалы_частей, часть `часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator`
- `реальные данные/изделия/сенсоры/kaskadnyi_stirling-kriokuler/часть_kaskadnyi_stirling-kriokuler_stirling_kriokuler_displacer_regenerator/_index.md` — материалы_для_процесса
- `реальные данные/изделия/система_охлаждения/loop_heat_pipe/_index.md` — материалы_для_процесса
- `реальные данные/изделия/система_охлаждения/loop_heat_pipe/часть_loop_heat_pipe_lhp_isparitel_s_fitlem/_index.md` — материалы_частей, часть `часть_loop_heat_pipe_lhp_isparitel_s_fitlem`
- `реальные данные/изделия/система_охлаждения/loop_heat_pipe/часть_loop_heat_pipe_lhp_isparitel_s_fitlem/_index.md` — материалы_для_процесса
- `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/_index.md` — материалы_частей, часть `часть_SkyNet-PowerBackpack_cells_шины`
- `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/_index.md` — наследуемые_материалы
- `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/часть_SkyNet-PowerBackpack_cells_шины/_index.md` — материалы_частей, часть `часть_SkyNet-PowerBackpack_cells_шины`
- `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/часть_SkyNet-PowerBackpack_cells/часть_SkyNet-PowerBackpack_cells_шины/_index.md` — материалы_для_процесса
- `реальные данные/изделия/энергетическая/mptm/_index.md` — материалы_для_процесса

## Чек-лист заполнения

- [ ] `класс`: заменить `прочее` на фактический (металл|сплав|керамика|композит|полупроводник|полимер|радиоизотоп|газ|жидкость|углерод|электролит|ионная_жидкость|кристаллогидрат|прочее — enum 14, v10.2; синхронно с `KLASSY_MATERIALOV` в check_cards.py, правило R11)
- [ ] `структурные_варианты`: ≥1 вариант, ровно один `основной: да` (F5)
- [ ] свойства варианта: механические/термические/электрические + `химическая_стойкость` (v10.3: 9 сред — значения ТОЛЬКО ЧИСЛА 0–5, НЕ текст; миграция высокая→4, средняя→3, низкая→1, нестойкий→0)
- [ ] `экономика` варианта: `цена_usd_kg`, `форма_поставки`
- [ ] `исследовательская_группа`: верифицировать
- [ ] `метаданные.статус`: `пустой_шаблон` → `извлечено`
