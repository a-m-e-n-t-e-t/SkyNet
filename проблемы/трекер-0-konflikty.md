<!-- skynet-tracker:0 — полный список проблемных файлов -->

# Трекер 0 — конфликты между файлами базы знаний: дубликаты id, рассинхрон иерархии, повреждённые карточки

> **Полный список файлов с проблемами: без усечения и без прозы —**
> **только списки, таблицы и короткие статусы.**
> Пояснения и порядок работ — в теле issue-трекера; этот файл —
> дубликат-выжимка для grep и больших списков (лимит тела GitHub 65536).
> Пересоздаётся каждым прогоном `scripts/issue_trackers.py` (воркфлоу
> «Трекеры базы — постоянные issues» коммитит его в main) вместе с телом
> issue-трекера; вручную не редактировать — правки затираются.
> **Метка генерации:** 2026-12-08 03:21:58 UTC

## 1. Повреждённый front matter (YAML)

- `реальные данные/стандарты/ASTM C1259.md` — YAML не парсится: while parsing a block mapping

## 2. Дубликаты id

**Копии реализаций моделей (штатный механизм, не ошибка): 22 id × 617 копий.** Карточка изделия копируется в `результаты/модели/<модель>/реальная реализация/` с сохранением id — это заявленный дизайн ведомости реализаций.

- `izdelie_flat-face_couplings_iso_16028` — 41 копий (оригинал: `реальные данные/изделия/flat-face_couplings_iso_16028.md`)
- `izdelie_nasa_asc-e_srsc` — 41 копий (оригинал: `реальные данные/изделия/nasa_asc-e_srsc.md`)
- `izdelie_radiatsionno-stoikii_neiromorfnyi_tmr` — 41 копий (оригинал: `реальные данные/изделия/radiatsionno-stoikii_neiromorfnyi_tmr.md`)
- `izdelie_razryvnye_mufty_iso_16028` — 41 копий (оригинал: `реальные данные/изделия/razryvnye_mufty_iso_16028.md`)
- `izdelie_superkondensatory` — 41 копий (оригинал: `реальные данные/изделия/superkondensatory.md`)
- `izdelie_tverdooksidnyi_toplivnyi_element` — 41 копий (оригинал: `реальные данные/изделия/tverdooksidnyi_toplivnyi_element.md`)
- `izdelie_halve` — 39 копий (оригинал: `реальные данные/изделия/halve.md`)
- `izdelie_elektroflyuidnye_volokna_mit` — 38 копий (оригинал: `реальные данные/изделия/elektroflyuidnye_volokna_mit.md`)
- `izdelie_hasel` — 38 копий (оригинал: `реальные данные/изделия/hasel.md`)
- `izdelie_lidar_robosense_ac1` — 38 копий (оригинал: `реальные данные/изделия/lidar_robosense_ac1.md`)
- `izdelie_metalinza` — 38 копий (оригинал: `реальные данные/изделия/metalinza.md`)
- `izdelie_mwir_nbn_640` — 38 копий (оригинал: `реальные данные/изделия/mwir_nbn_640.md`)
- `izdelie_povorotnoe_uplotnenie` — 38 копий (оригинал: `реальные данные/изделия/povorotnoe_uplotnenie.md`)
- `izdelie_reshetchatyi_karkas` — 21 копий (оригинал: `реальные данные/изделия/reshetchatyi_karkas.md`)
- `izdelie_kondensatory_keramicheskie` — 20 копий (оригинал: `реальные данные/изделия/kondensatory_keramicheskie.md`)
- `izdelie_sic_mosfet` — 20 копий (оригинал: `реальные данные/изделия/sic_mosfet.md`)
- `izdelie_ads-b_priemnik` — 18 копий (оригинал: `реальные данные/изделия/ads-b_priemnik.md`)
- `izdelie_kapillyarnaya_teplovaya_trubka` — 9 копий (оригинал: `реальные данные/изделия/kapillyarnaya_teplovaya_trubka.md`)
- `izdelie_SkyNet-LegActuator` — 6 копий (оригинал: `реальные данные/изделия/SkyNet-LegActuator.md`)
- `izdelie_SkyNet-PowerBackpack` — 4 копий (оригинал: `реальные данные/изделия/SkyNet-PowerBackpack.md`)
- `izdelie_loop_heat_pipe` — 3 копий (оригинал: `реальные данные/изделия/loop_heat_pipe.md`)
- `izdelie_mikrokanalnye_ohlazhdayuschie_plastiny` — 3 копий (оригинал: `реальные данные/изделия/mikrokanalnye_ohlazhdayuschie_plastiny.md`)

**Настоящие конфликты id (один id — несколько карточек вне механизма реализаций):**

Конфликтов нет.

## 3. Рассинхрон: id ↔ имя файла (плоская зона), тип ↔ префикс id

Рассинхрона нет.

## 4. Иерархия BOM: родитель ↔ дочерние_части

Узлов иерархии (изделие/часть/сборка): **760**.

**Висячие связи (карточки нет):**
Висячих связей нет.

**Двусторонние рассинхроны:**
Рассинхронов нет.

## 5. Циклы в иерархии

Циклов нет.

## 6. Номера уровней (уровень_номер ≠ родительский + 1)

Уровни согласованы.
