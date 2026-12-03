<!-- skynet-tracker:0 — полный список проблемных файлов -->

# Трекер 0 — конфликты между файлами базы знаний: дубликаты id, рассинхрон иерархии, повреждённые карточки

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-03 08:45:15 UTC

## 1. Повреждённый front matter (YAML)

Повреждений нет.

## 2. Дубликаты id

**Копии реализаций моделей (штатный механизм, не ошибка): 20 id × 527 копий.** Карточка изделия копируется в `результаты/модели/<модель>/реальная реализация/` с сохранением id — это заявленный дизайн ведомости реализаций.

- `izdelie_flat-face_couplings_iso_16028` — 39 копий (оригинал: `реальные данные/изделия/система_связи/flat-face_couplings_iso_16028/_index.md`)
- `izdelie_nasa_asc-e_srsc` — 39 копий (оригинал: `реальные данные/изделия/энергетическая/nasa_asc-e_srsc/_index.md`)
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` — 39 копий (оригинал: `реальные данные/изделия/система_связи/radiatsionno-stoikii_neiromorfnyi_tmr/_index.md`)
- `izdelie_razryvnye_mufty_iso_16028` — 39 копий (оригинал: `реальные данные/изделия/система_связи/razryvnye_mufty_iso_16028/_index.md`)
- `izdelie_superkondensatory` — 39 копий (оригинал: `реальные данные/изделия/система_питания/superkondensatory/_index.md`)
- `izdelie_tverdooksidnyi_toplivnyi_element` — 39 копий (оригинал: `реальные данные/изделия/энергетическая/tverdooksidnyi_toplivnyi_element/_index.md`)
- `izdelie_elektroflyuidnye_volokna_mit` — 36 копий (оригинал: `реальные данные/изделия/приводная_система/elektroflyuidnye_volokna_mit/_index.md`)
- `izdelie_hasel` — 36 копий (оригинал: `реальные данные/изделия/приводная_система/hasel/_index.md`)
- `izdelie_lidar_robosense_ac1` — 36 копий (оригинал: `реальные данные/изделия/сенсоры/lidar_robosense_ac1/_index.md`)
- `izdelie_metalinza` — 36 копий (оригинал: `реальные данные/изделия/сенсоры/metalinza/_index.md`)
- `izdelie_mwir_nbn_640` — 36 копий (оригинал: `реальные данные/изделия/сенсоры/mwir_nbn_640/_index.md`)
- `izdelie_povorotnoe_uplotnenie` — 36 копий (оригинал: `реальные данные/изделия/приводная_система/povorotnoe_uplotnenie/_index.md`)
- `izdelie_halve` — 20 копий (оригинал: `реальные данные/изделия/вычислительная/halve/_index.md`)
- `izdelie_kondensatory_keramicheskie` — 20 копий (оригинал: `реальные данные/изделия/вычислительная/kondensatory_keramicheskie/_index.md`)
- `izdelie_sic_mosfet` — 20 копий (оригинал: `реальные данные/изделия/вычислительная/sic_mosfet/_index.md`)
- `izdelie_SkyNet-LegActuator` — 4 копий (оригинал: `реальные данные/изделия/система_передвижения/SkyNet-LegActuator/_index.md`)
- `izdelie_SkyNet-PowerBackpack` — 4 копий (оригинал: `реальные данные/изделия/система_питания/SkyNet-PowerBackpack/_index.md`)
- `izdelie_kapillyarnaya_teplovaya_trubka` — 3 копий (оригинал: `реальные данные/изделия/система_охлаждения/kapillyarnaya_teplovaya_trubka/_index.md`)
- `izdelie_loop_heat_pipe` — 3 копий (оригинал: `реальные данные/изделия/система_охлаждения/loop_heat_pipe/_index.md`)
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` — 3 копий (оригинал: `реальные данные/изделия/система_охлаждения/mikrokanalnye_ohlazhdayuschie_plastiny/_index.md`)

**Настоящие конфликты id (один id — несколько карточек вне механизма реализаций):**

Конфликтов нет.

## 3. Рассинхрон: id ↔ имя файла/папки, тип ↔ префикс id

Рассинхрона нет.

## 4. Иерархия BOM: родитель ↔ дочерние_части

Узлов иерархии (изделие/часть/сборка): **757**.

**Висячие связи (карточки нет):**
Висячих связей нет.

**Двусторонние рассинхроны:**
Рассинхронов нет.

## 5. Циклы в иерархии

Циклов нет.

## 6. Номера уровней (уровень_номер ≠ родительский + 1)

Уровни согласованы.
