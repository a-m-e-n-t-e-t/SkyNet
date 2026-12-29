# 2026-12-28 (запись 5 «проблемы/нерешенные проблемы.md» — «реестр 5 единого трекера в папке проблемы почти полностью является дублем данных других разделов единого трекера почему то это не было найдено», issue №3375; вместе с ней — остаток записи 2, директива 2026-12-24 «1 трекер на стадию»): Реестр 5 ДЕМОНТИРОВАН — сводка стадий дублировала таблицу дайджеста, очереди (в т.ч. срезами «первые 15» и полные — «долги сверки» 33 поз. С5) — тематические разделы и аудиты дайджеста. Данные без потери: НОВЫЕ тела стадей TELA_STADII (С1/С4/С8/Б1/Б3 — свои разделы по директиве) + DOPOLNENIYA_RAZDELOV (С2/С6/С7 — очереди «Трекер 7 §4, ЗОНА …» полным списком — их единственный дом после консолидации) + «Полный цикл по моделям» — раздел С8; правило дедупликации _ochered_stadii (отсылка к трекеру/аудиту — указатель, уникальная очередь — полный список); reestr_md/MARKER_REESTRA удалены, --check упразднён (актуальность проверяет ediny_treker.py --check); сборы sobrat_dannye не менялись (кэш, F26). Соизменения тем же коммитом: konstanty.py, ediny_treker.py, issue_trackers.py (Трекер 12 §2), AGENTS.md, алгоритмы/00_единый_алгоритм.md, R12 ediny-treker.yml, scripts/README.md; запись 5 удалена решившим её коммитом (раздел 10 правил коммитов).
# 2026-12-28 (запись 4 «проблемы/нерешенные проблемы.md» — «веб-сверка декомпозиции не проводилась более чем в 150 карточках, проблем же веб-сверки декомпозиции в едином трекере всего 2 — долг проверки декомпозиции не находится или не отображаются», issue №3375): ВНЕСЕНО в st_s5 — метрика «полнота не требует сверки (не_проверено с причиной)» РАЗНЕСЕНА: причина с маркером «долг поиска» (п. 7 §4 правил полноты, сбор — fond_bazy.py sobrat_dolgi_sverki) — НОВАЯ метрика «долги сверки (teardown/BOM)» + НОВАЯ очередь С5 «долги сверки — сверка полного перечня не выполнена» (партии сессий с веб-поиском; при нахождении источника — сверка по §3, не найдено за разумное число запросов — причина с перечнем пробованных запросов); прежняя метрика переименована в «не_проверено: терминальное/поиск был — причина закрыта» (сумма 146 + 33 = 179 прежних — числа сходятся); оружейные (граница §3.1) — вне очереди дологов, числа С5 и Трекера 2 согласованы (33). CLI не менялся.
# 2026-12-26 (запись владельца № 2 «проблемы/нерешенные проблемы.md» — «при работе с карточками всегда вначале проверять не является ли карточка дублем чтобы не проводить лишних вебпоисков, перестроить алгоритм и генератор единого трекера», issue №3375): пересмотрен вместе с fond_bazy.py (НОВЫЙ сборщик sobrat_flagi_dubley + ПЕРВАЯ очередь ст_б2 «кандидаты дублей — ПРОВЕРКА ДО ВЕБ-ПОИСКА» + метрика + флаги/сортировка кандидатов в очередях заполнения) — «Следующий шаг» (первая непустая очередь в порядке EDINYI_TSIKL) автоматически указывает на очередь дублей, пока она непуста, затем — на вторую очередь «вещества без CAS» (расширение записи коммитом владельца 6ec020063 — первый веб-поиск по карточке: поиск CAS-номера); правка текста шапки реестра: «дубли CAS — фоновые, не блокируют „Следующий шаг“» заменена на первую очередь Б2 (cas null остался фоновым); CLI и вычисление очередей master_cycle.py не менялись. Соизменения тем же коммитом: fond_bazy.py, issue_trackers.py, konstanty.py (EDINYI_TSIKL Б2), алгоритмы/00_единый_алгоритм.md (1.5, 2.2, 4.7), scripts/README.md, R12 ediny-treker.yml; запись удалена решившим её коммитом (раздел 10 правил коммитов).
# 2026-12-23 (дедубликация трекера — запись «углубленно проверить после
# выполнения преведущей задачи обновленный единый трекер на дублирование
# в нем данных и изменить генератор единого трекера так чтобы он
# генерировался без дублирования данных» — проблемы/нерешенные
# проблемы.md, issue №3375): reestr_md (Реестр 5) — очереди с отсылкой «(Трекер …)» рендерятся числом + указателем на тематический раздел (были срезом «первые 15» — частичный дубль полных списков Трекеров 1/3; политика F26); очереди без отсылки — списком как раньше — правка ТОЛЬКО рендера
# вывода (данные, сборщики и CLI не менялись); критерии и конвейеры
# соответствуют единому алгоритму — пересмотр против
# алгоритмы/00_единый_алгоритм.md: правки алгоритма не требуются.
# 2026-12-23 (слияние генераторов И ФАЙЛОВ — запись «…слить эти файлы с
# единым трекером без потерь данных», проблема/нерешенные проблемы.md,
# issue №3375): текст шапки реестра (reestr_md) переведён на единый
# ночной прогон «Единый трекер базы» (ediny_treker.py --out); реестр
# встраивается РАЗДЕЛОМ «Реестр 5» в файл трекера (бывший файл
# результаты/_полный_цикл.md удалён); --check сверяет свой РАЗДЕЛ
# трекера (razdel_reestra), запись отдельного файла убрана;
# sobrat_dannye кэшируется @kesh_sobralki — единый прогон пишет раздел
# тем же reestr_md(d_cikl).
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SkyNet — реестр полного цикла базы (единый алгоритм, стадии С1–С8 + Б1–Б3).

Запрос пользователя 2026-12-05: общий алгоритм работы базы (произведения →
модели → функции/ограничения → реальные изделия → декомпозиция → реализации →
улучшения → повтор) — конкретизировать, улучшить и интегрировать в него
существующие алгоритмы, скрипты, воркфлоу и задачи. Конвейер (линия
следования — одним коммитом):

  С1 произведения (тип: произведение; фантастические данные/произведения)
  С2 модели (тип: модель_SkyNet; expected_subsystems — realizations.py;
    канон_изделия — изделия канона, части моделей на уровне устройств —
    запрос 2026-12-07: состав канона не только материалы и технологии)
  С3 функции и ограничения (функции, физика_канон.масса_kg)
  С4 пул реальных изделий (тип: изделие; категории KATEGORII_IZDELI)
  С5 декомпозиция (дочерние_части, полнота_состава)
  С6 реализации моделей (realizations.py: процент = |покрыто ∩ expected| /
    |expected| × 100; check_requirements.py: Т01–Т13)
  С7 ии-улучшения изделий (ai_improvements.py: «альтернативы» × BOM)
  С8 итерация цикла (метаданные.вариант = «ии-улучшенный»: повтор С6
    на улучшенных изделиях — цикл С6→С7→С8 до сходимости)
    → дайджест и разделы стадий единого трекера (ediny_treker.py;
      тела С1/С4/С8/Б1/Б3 и дополнения С2/С6/С7 — этот скрипт)
    → очереди по стадиям — разделы стадий единого трекера.

Скрипт НЕ создаёт карточки и НЕ ищет материалы: это снимок ПРОГРЕССА цикла по
машиночитаемым полям, не генератор (граница автоматизации — единый алгоритм, раздел 1.4).
Идемпотентен: повторный прогон даёт те же данные.

Использование:
  python3 scripts/master_cycle.py [КОРЕНЬ]        # сводка цикла в stdout
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ai_improvements as aim  # noqa: E402 — С7: кандидаты ИИ-улучшений
import cascade_invalidate as kaskad  # noqa: E402 — С8: аудиты (осиротевшие, каскадная)
import check_requirements as treq  # noqa: E402 — С6: соответствие Т01–Т12
import dependency_map as dm  # noqa: E402 — С0/С8: даты файлов (линия следования; R7 — Трекер 6 §5)
import fond_bazy as fb  # noqa: E402 — Б1–Б3: фундамент (единый алгоритм)
import issue_trackers as it  # noqa: E402 — С8/Б2: razbor_shablona/razdely_tela
#   (Трекеры 7.3–7.5 — дрейф схемы; Трекер 7 §4 — разделы тела материалов).
#   2026-12-10 (аудит скриптов — анализ/2026-12-10_анализ_слияния_
#   воркфлоу.md): комментарий «issue_trackers не зависит от master_cycle —
#   дерево импортов ациклично» был устаревшим (с Трекера 12,
#   commit 3bd3bc154): issue_trackers импортирует master_cycle для
#   build_12 — цикл ЕСТЬ, но разрешается лениво (каждое перекрёстное
#   использование — внутри тел функций, не на уровне модуля), поэтому
#   работает; осторожнее при рефакторинге импортов
import realizations as rlz  # noqa: E402 — С6/С8: проценты выполнения моделей
import sync_materials as sm  # noqa: E402 — С5: ref_to_stem/resolve_alias (F62)
# 2026-12-10 (П6 — мемоизация сборщиков; аудит скриптов,
# анализ/2026-12-10_анализ_слияния_воркфлоу.md): сбор
# кэшируется декоратором baza.kesh_sobralki — один прогон
# ediny_treker.py звал sobrat_dannye дважды (напрямую и из
# build_12 Трекера 12), каждый вызов пересчитывал и всех
# вложенных сборщиков (aim/rlz/treq/fb/кaskad).
from baza import Baza, kesh_sobralki  # noqa: E402 — единый скан базы
from konstanty import (segodnya,  # единая инъекция (запись 4.2)
          # noqa: E402 — единый источник констант
    EDINYI_TSIKL,
    KATEGORII_IZDELI,
    PRICHINA_NEZAPOLNENIYA,
    SHABLONY_SOOTVETSTVIYA,
)

TODAY = segodnya()   # единая инъекция даты (запись 4.2)
# бывший файл реестра — УДАЛЁН из репозитория (слит в единый трекер без
# потерь 2026-12-23, раздел «Реестр 5» файла трекера); константа — история
PUT_REESTRA = pathlib.Path("результаты") / "_полный_цикл.md"
GENERATOR = "scripts/master_cycle.py"


def _chislo(v) -> bool:
    """Значение — число (bool не считается)."""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _spisok(v) -> list:
    """Непустой список без пустых значений."""
    if not isinstance(v, list):
        return []
    return [str(x).strip() for x in v if str(x).strip()]


def _eto_chast(c: dict) -> bool:
    """Часть дерева изделия (§12.6, как в generate_lists.py): id-префикс
    «часть_», родитель, уровень_номер > 1 или маркер «_часть_» в имени
    плоского файла (типы карточек зоны — изделие|часть|сборка)."""
    fm = c["fm"] or {}
    rid = str(c["id"] or "")
    ur = fm.get("уровень_номер")
    try:
        ur = int(ur) if ur is not None else 0
    except (TypeError, ValueError):
        ur = 0
    return bool(rid.startswith("часть_") or fm.get("родитель") or ur > 1
                or "_часть_" in c["path"].name)


# ═══════════════════════ сбор данных (Трекер 12 + реестр) ═══════════════════════

@kesh_sobralki
def sobrat_dannye(b: Baza) -> dict:
    """Снимок единого цикла базы по стадиям С1–С8 + Б1–Б3 (EDINYI_TSIKL).

    Возвращает словарь:
      стадии  — [{id, стадия, шаг, метрика, очередь, алгоритмы, значения:
                 [(метрика, число)], очереди: [(заголовок, [строки])]}] —
                 порядок EDINYI_TSIKL (С1→С5 → Б1→Б3 → С6→С8: фундамент
                 внутри цикла, между С5 и С6 — запрос 2026-12-07);
                 значения и очереди — снимок факта по машиночитаемым полям
                 карточек;
      модели  — [{id, процент, карточек_ии, статус_цикла}] — С8 по каждой
                 модели (полный цикл / повтор С6 / в работе С6 / канон С2);
      сводка  — скалярные счётчики для шапки реестра и Трекера 12
                 (ключи с «_»; _следующий_шаг — первая стадия в порядке
                 С1→С5 → Б1→Б3 → С6→С8 с непустой очередью).
    """
    # ── Б1–Б3: фундамент (сборщик fond_bazy.py, единый алгоритм) ──
    d_fond = fb.sobrat_dannye(b)
    st_b1, st_b2, st_b3 = d_fond["б1"], d_fond["б2"], d_fond["б3"]

    # ── С1: произведения × ссылки моделей ──
    proizvedeniya = b.tip("произведение")
    po_stemam = {c["path"].stem: c for c in proizvedeniya}
    visyachie: list[str] = []          # (модель → work_id без карточки)
    ssylki_na: set[str] = set()
    for m in b.tip("модель_SkyNet"):
        for w in _spisok((m["fm"] or {}).get("произведения")):
            if w in po_stemam:
                ssylki_na.add(w)
            else:
                visyachie.append(f"`{m['id'] or m['path'].stem}` → `{w}`")
    bez_modeley = sorted(set(po_stemam) - ssylki_na)

    # ── С1 (дополнение 2026-12-09 — аудит «все очереди трекера в
    #    оптимальные стадии»): модели без карточки в
    #    «модели_в_произведении» (Трекер 3 §4) — произведение называет
    #    модель, карточки которой нет (создать по 3.4 или поправить
    #    ссылку) ──
    vse_modeli = b.model_ids()
    modeli_v_proizvedeniyah: dict[str, int] = {}
    for c in proizvedeniya:
        for m in _spisok((c["fm"] or {}).get("модели_в_произведении")):
            if m not in vse_modeli:
                modeli_v_proizvedeniyah[m] = \
                    modeli_v_proizvedeniyah.get(m, 0) + 1
    stroki_modeley_bez_kart = [
        f"`{m}` — {n} упоминаний" for m, n in
        sorted(modeli_v_proizvedeniyah.items(), key=lambda kv: -kv[1])]

    # ── С2/С3: модели × функции и ограничения ──
    modeli = b.tip("модель_SkyNet")
    bez_funkciy: list[str] = []
    bez_kanona_massy: list[str] = []
    null_kanon_massa = 0      # терминальное «нет в каноне» (раздел 3.4, этап 3)
    for m in modeli:
        mid = m["id"] or m["path"].stem
        fm = m["fm"] or {}
        if not _spisok(fm.get("функции")):
            bez_funkciy.append(mid)
        fk = fm.get("физика_канон")
        if isinstance(fk, dict) and fk.get("масса_kg") is None \
                and str(fk.get("примечание") or "").strip():
            # алгоритм 04, этап 3: «нет в каноне → null (обоснование в
            # примечании)» — исследование канона завершено: терминальное
            # состояние, НЕ очередь (прецедент П1: очередь = сигнал, не шум)
            null_kanon_massa += 1
        elif not (isinstance(fk, dict) and _chislo(fk.get("масса_kg"))
                  and fk["масса_kg"] > 0):
            bez_kanona_massy.append(mid)

    # ── С2: канон_изделия (изделия канона — части моделей на уровне
    # устройств; запрос 2026-12-07: «в С2 ищутся и оцениваются только
    # материалы и технологии, но не изделия — как части модели, например
    # сервоприводы T-800, аудио и видео датчики»; изменение 2026-12-09:
    # expected выводится из найденного канона — очередь пересборки
    # «expected без опоры на канон») ──
    bez_kanona_izdeliy: list[str] = []
    kanon_izdeliy_po_prichine = 0   # терминальное «не заполняется по
    # причине» (канон устройства не описывает) — не очередь
    for m in modeli:
        mid = m["id"] or m["path"].stem
        ki = (m["fm"] or {}).get("канон_изделия")
        if isinstance(ki, str) and ki.strip().startswith(PRICHINA_NEZAPOLNENIYA):
            kanon_izdeliy_po_prichine += 1
        elif isinstance(ki, dict) and ki:
            # непустой dict подсистема → [изделия канона]
            continue
        else:
            bez_kanona_izdeliy.append(mid)

    # ── С2 (директива 2026-12-10 — ДВА поля подсистем): модели без
    # критически_необходимых_подсистем (логический минимум типа:
    # мобильные 7 подсистем, стационарные 5 — раздел 3.4 этап 2 п. 4) ──
    bez_kriticheskikh: list[str] = []
    for m in modeli:
        mid = m["id"] or m["path"].stem
        if not _spisok((m["fm"] or {}).get(
                "критически_необходимые_подсистемы")):
            bez_kriticheskikh.append(mid)

    # ── С4/С5: изделия (типы зоны: изделие|часть|сборка, §12.6) ──
    izdeliya_vse = [c for c in b.zone("реальные данные/изделия")
                    if c["тип"] in ("изделие", "часть", "сборка")]
    verhnie = [c for c in izdeliya_vse if not _eto_chast(c)]
    chasti = [c for c in izdeliya_vse if _eto_chast(c)]

    # ── С5 (дополнение 2026-12-09 — аудит «все очереди трекера в
    #    оптимальные стадии»): целостность BOM-дерева и очереди состава
    #    (Трекер 0 §4–§6 + Трекер 2; сбор — как в сборщиках разделов
    #    трекера, формулировки строк — verbatim) ──
    uzly = [c for c in b.zone("реальные данные/изделия", "работа и и/изделия")
            if c["тип"] in it.TIPY_UZLOV]
    id_uzla = {c["id"]: c for c in uzly if c["id"]}
    bom_visyachie: list[str] = []      # §4: карточки нет
    bom_rassinhrony: list[str] = []    # §4: двусторонние рассинхроны
    for c in uzly:
        for d in _spisok((c["fm"] or {}).get("дочерние_части")):
            child = id_uzla.get(d)
            if child is None:
                bom_visyachie.append(f"`{c['id']}` числит `{d}`, "
                                     "но такой карточки нет")
            elif str((child["fm"] or {}).get("родитель")) != c["id"]:
                bom_rassinhrony.append(
                    f"`{d}`: родитель `{(child['fm'] or {}).get('родитель')}`, "
                    f"а `{c['id']}` числит его в дочерних")
    for c in uzly:
        rod = str((c["fm"] or {}).get("родитель") or "")
        if rod in ("", "None", "null"):
            continue
        parent = id_uzla.get(rod)
        if parent is None:
            bom_visyachie.append(f"`{c['id']}` ссылается на несуществующего "
                                  f"родителя `{rod}`")
        elif c["id"] not in _spisok((parent["fm"] or {}).get("дочерние_части")):
            bom_rassinhrony.append(f"`{c['id']}`: родитель `{rod}` "
                                   "не числит его в дочерних")
    bom_cikly: set[tuple[str, str]] = set()   # §5: циклы в иерархии
    for start in uzly:
        seen, cur = set(), start
        while True:
            rod = str((cur["fm"] or {}).get("родитель") or "")
            if rod in ("", "None", "null"):
                break
            if rod in seen:
                bom_cikly.add((start["id"], rod))
                break
            seen.add(rod)
            nxt = id_uzla.get(rod)
            if nxt is None:
                break
            cur = nxt
    bom_urovni: list[str] = []        # §6: уровень_номер ≠ родитель + 1
    for c in uzly:
        rod = str((c["fm"] or {}).get("родитель") or "")
        if rod in ("", "None", "null"):
            continue
        parent = id_uzla.get(rod)
        if not parent:
            continue
        try:
            u_cur = int((c["fm"] or {}).get("уровень_номер"))
            u_rod = int((parent["fm"] or {}).get("уровень_номер"))
        except (TypeError, ValueError):
            continue
        if u_cur != u_rod + 1:
            bom_urovni.append(f"`{c['id']}`: уровень {u_cur}, "
                              f"у родителя `{rod}` — {u_rod}")

    # Трекер 2: части/массы/доли/F62/наследуемые/технологии/неделимость
    izd_r = b.tip("изделие", zones={"реальные данные/изделия"})
    sborki_r = b.tip("сборка", zones={"реальные данные/изделия"})
    chasti_r = b.tip("часть", zones={"реальные данные/изделия"})
    chasti_bez_massy = [c for c in chasti_r
                        if not (((c["fm"] or {}).get("основные") or {})
                                .get("масса_kg") not in (None, "", "null"))]
    nedo_doli: list[str] = []         # сумма долей < 0.95
    pere_doli: list[str] = []         # сумма долей > 1.05
    f62_bez_varianta: list[str] = []  # записи BOM без вариант_id (F62)
    f62_visyachie: list[str] = []     # вариант_id не резолвится (F62)
    nechisl_doli: list[str] = []      # доля_массы не числом
    for c in izd_r + sborki_r:
        mf = (c["fm"] or {}).get("материалы_частей") or []
        if not mf:
            continue
        try:
            s_doli = sum(float(x.get("доля_массы") or 0) for x in mf)
        except (TypeError, ValueError):
            continue
        if s_doli < 0.95:
            nedo_doli.append(f"`{c['id']}` — сумма {s_doli:.2f} "
                             f"по {len(mf)} записям")
        elif s_doli > 1.05:
            pere_doli.append(f"`{c['id']}` — сумма {s_doli:.2f} "
                             f"по {len(mf)} записям")
        n_bad = sum(1 for x in mf
                    if not (isinstance(x.get("оптимальная_структура"), dict)
                            and x["оптимальная_структура"].get("вариант_id")))
        if n_bad:
            f62_bez_varianta.append(f"`{c['id']}` — {n_bad} из {len(mf)} записей")
        for x in mf:
            if not isinstance(x, dict):
                continue
            d = x.get("доля_массы")
            if d in (None, "", "null"):
                continue
            try:
                float(d)
            except (TypeError, ValueError):
                nechisl_doli.append(f"`{c['id']}`: {d!r}")
    vary_po_stemu: dict[str, set[str]] = {}
    for c in b.zone("реальные данные/материалы"):
        ids_var = {str(v.get("id"))
                   for v in (c["fm"] or {}).get("структурные_варианты") or []
                   if isinstance(v, dict) and v.get("id")}
        if ids_var:
            vary_po_stemu[c["path"].stem] = ids_var
    for c in izd_r + sborki_r:
        for x in (c["fm"] or {}).get("материалы_частей") or []:
            if not isinstance(x, dict):
                continue
            opt = x.get("оптимальная_структура")
            mat = str(x.get("материал") or "")
            vid = str((opt or {}).get("вариант_id") or "")
            if not vid or not mat:
                continue
            stem = sm.ref_to_stem(mat)
            vary = vary_po_stemu.get(sm.resolve_alias(stem))
            if vary is not None and vid not in vary:
                f62_visyachie.append(f"`{c['id']}`: `{mat}` → `{vid}`")
    bez_nasleduemyh = [c["id"] for c in izd_r
                       if (c["fm"] or {}).get("материалы_частей")
                       and not (c["fm"] or {}).get("наследуемые_материалы")]
    bez_tehnologiy = [c["id"] for c in izd_r
                      if (c["fm"] or {}).get("дочерние_части")
                      and not (c["fm"] or {}).get("технологии_частей")]
    # неделимость v11.1: листья-«промежуточные» + записи BOM о сборках
    listya_promezhutochnye = [c for c in chasti_r + sborki_r
                              if not (c["fm"] or {}).get("дочерние_части")
                              and (c["fm"] or {}).get("уровень_иерархии")
                              == "промежуточный"]
    by_id_izd = {c["id"]: c for c in izd_r + sborki_r + chasti_r}
    bom_na_sborkah: list[str] = []
    for c in izd_r + sborki_r + chasti_r:
        for z in (c["fm"] or {}).get("материалы_частей") or []:
            if not isinstance(z, dict):
                continue
            t = by_id_izd.get(str(z.get("часть") or ""))
            if t is not None and (t["fm"] or {}).get("дочерние_части"):
                bom_na_sborkah.append(f"`{c['id']}` → `{z.get('часть')}` "
                                      "(состав сборки — в её неделимых потомках)")
    bez_otbrasyvaniya = [c for c in chasti_r
                         if not (c["fm"] or {}).get("дочерние_части")
                         and "отбрасывание_при_интеграции" not in (c["fm"] or {})]

    def _ves_korpusa(c: dict) -> int:
        n = str(c["id"]).lower()
        return 0 if ("korpus" in n or "case" in n or "package" in n
                     or "enclosure" in n) else 1
    bez_otbrasyvaniya.sort(key=lambda c: (_ves_korpusa(c), str(c["id"])))

    # ── С4: пул реальных изделий (верхний уровень, по категориям) ──
    po_kategoriyam: dict[str, int] = {}
    for c in verhnie:
        kat = str((c["fm"] or {}).get("категория") or "без категории")
        po_kategoriyam[kat] = po_kategoriyam.get(kat, 0) + 1
    pustye_kategorii = [k for k in KATEGORII_IZDELI
                        if po_kategoriyam.get(k, 0) == 0]
    modeli_s_izdeliyami: set[str] = set()
    for rc in b.zone("результаты/модели"):
        if rc["тип"] != "реализация_модели":
            continue
        if _spisok((rc["fm"] or {}).get("используемые_изделия")):
            bm = str((rc["fm"] or {}).get("базовая_модель") or "").strip()
            if bm and bm != "None":
                modeli_s_izdeliyami.add(bm)

    # ── С5: декомпозиция (директива 2026-12-14: настоящие без разбора —
    # ВИДНЫ в очереди; подсистема «компоненты» — штатно неделимые) ──
    bez_dekompozitsii: list[str] = []   # настоящие — требуют разбора
    komponenty_shtatno = 0              # подсистема «компоненты» (Трекер 2)
    ne_provereno: list[str] = []
    provereno = 0
    svereno_tolko_materialy: list[str] = []  # охват «материалы»/без поля —
    # сверка по редакции правил до 2026-12-06 (только материалы, база →
    # источник): неполная — пересверка (материалы и технологии, от перечня
    # источника) — правила_полноты_состава.md п. 4.6, запрос 2026-12-06
    ne_trebuet_sverki = 0   # терминальное «не_проверено с обоснованием» —
    # правила_полноты_состава.md п. 2/4: составные сущности SkyNet,
    # прототипы без публичных данных, фантастические производные —
    # сверка необязательма, причина фиксирует осознанное состояние;
    # сюда же — честные «не нашёл с перечнем пробованных запросов»
    # (§2 п. 3): поиск был, полного состава нет — закрыто честно
    dolgi_sverki: list[str] = []   # запись 4 (2026-12-28): признанный
    # долг сверки — маркер «долг поиска» в причине (п. 7 §4 правил
    # полноты): сверка полного перечня ОБЯЗАТЕЛЬНА, но не проводилась —
    # раньше растворялся в «не требует сверки» без очереди работы
    for c in verhnie:
        cid = c["id"] or c["path"].stem
        fm = c["fm"] or {}
        if not _spisok(fm.get("дочерние_части")):
            # директива 2026-12-14 (issue №3375: «появились изделия без
            # декомпозиции которые не отображаются в с5»): классификация
            # по подсистеме (как в Трекере 2) — «компоненты» штатно
            # неделимые; настоящие изделия (подсистема ≠ «компоненты»)
            # без декомпозиции — ОЧЕРЕДЬ С5 (требуют разбора на части,
            # веб-поиск разборок; уровень «неделимый» у настоящего
            # недекомпозированного изделия — маскировка недоделки:
            # v11.1 «лист без дочерних — только „неделимый““ ставился
            # и на ожидавшие разбора серийные сборки)
            if str(fm.get("подсистема") or "") == "компоненты":
                komponenty_shtatno += 1
            else:
                bez_dekompozitsii.append(cid)
        ps = fm.get("полнота_состава")
        # охват: материалы_и_технологии — полная сверка по текущей
        # редакции правил; «материалы» и пропуск поля — сверка по редакции
        # до 2026-12-06 (только материалы): пересверка
        oxvat = str((ps or {}).get("охват") or "материалы")
        if isinstance(ps, dict) and str(ps.get("статус")) == "проверено":
            if oxvat == "материалы_и_технологии":
                provereno += 1
            else:
                svereno_tolko_materialy.append(cid)
        elif isinstance(ps, dict) and str(ps.get("статус")) == "не_проверено" \
                and str(ps.get("причина") or "").strip():
            # запись 4 (2026-12-28): причина с маркером «долг поиска» —
            # признанный долг сверки (teardown/BOM), а НЕ «не требует
            # сверки»: ОЧЕРЕДЬ для партий сессий с веб-поиском;
            # запись 3 (2026-12-29): сбор — по всем карточкам, включая
            # оружейные (граница опциональна, списки §3 растворены
            # записью 2 2026-12-29, раунд 51; согласование чисел
            # очереди С5 и Трекера 2 сохранено — оба читают все карточки)
            if fb.DOLG_POISKA_RE.search(str(ps.get("причина"))):
                dolgi_sverki.append(cid)
            else:
                ne_trebuet_sverki += 1
        else:
            ne_provereno.append(cid)

    # ── С6/С8: реализации и требования (сборщики-конвейеры) ──
    d_rlz = rlz.sobrat_dannye(b)
    d_treq = treq.sobrat_dannye(b)
    s_rlz, s_treq = d_rlz["сводка"], d_treq["сводка"]

    # ── С6: нарушители Т01–Т12 по категориям (ворота С6/С8 — §4.9/§4.11;
    # агрегация очередей требований; полные перечни — реестр
    # _требования_реализаций.md и раздел «Трекер 11» единого трекера;
    # дополнение 2026-12-09 — аудит «все очереди трекера в оптимальные
    # стадии»: прежде вычислялся только «критический», очереди «высокий»/
    # «средний»/«низкий» (порядок устранения 4.11) были невидимы циклу) ──
    narushiteli_po_kategoriyam: dict[str, dict[str, list[str]]] = {}
    for t in d_treq["требования"]:
        for rel, _detal in t["очередь"]:
            narushiteli_po_kategoriyam.setdefault(
                t["категория"], {}).setdefault(rel, []).append(t["id"])
    kat_top = {kat: sorted(k.items(), key=lambda kv: (-len(kv[1]), kv[0]))
               for kat, k in narushiteli_po_kategoriyam.items()}
    krit_top = kat_top.get("критический", [])

    # ── С7: кандидаты ИИ-улучшений ──
    d_aim = aim.sobrat_dannye(b)
    kandidaty = d_aim["кандидаты"] or []
    obertki = d_aim["обёртки"] or {}
    izdeliya_kandidaty = {k["изделие"] for k in kandidaty}
    bez_obertok = sorted(izdeliya_kandidaty - set(obertki))
    bez_parametrov = d_aim.get("без_параметров") or []
    # уточнение 2026-12-10 (гейт кандидата, интеграция анализа Алисы п. 10):
    # кандидаты, чья пара материалов не заполнена — ожидают Б2
    net_dannyh = [k for k in kandidaty
                  if k["прогноз"] == "нет данных по значимым"]

    # ── С8: цикл по моделям ──
    po_modelyam: list[dict] = []
    for m in d_rlz["модели"]:
        pr, ii = m["процент"], m["карточек_ии"]
        if pr is None:
            status = "канон (С2 — раздел 4.9, этап 2)"
        elif pr < 100:
            status = "в работе (С6)"
        elif ii:
            status = "полный цикл (С6+С7+С8)"
        else:
            status = "повтор С6 (итерация С8 — улучшенные изделия)"
        po_modelyam.append({"id": m["id"], "процент": pr,
                            "карточек_ии": ii, "статус_цикла": status})
    s_polnym_tiklom = [m for m in po_modelyam if m["процент"] == 100
                       and m["карточек_ии"] > 0]
    na_povtor = [m for m in po_modelyam if m["процент"] == 100
                 and m["карточек_ии"] == 0]

    # ── дополнение 2026-12-09 (аудит «все очереди трекера в оптимальные
    #    стадии»): очереди Трекеров 9/10 для С6/С7, битые md-ссылки
    #    (Трекер 3 §5 — по зонам-источникам: Б1 — стандарты/группы,
    #    С5 — изделия), аудиты С8 (осиротевшие/каскадная — разделы 3–4
    #    единого трекера) и дрейф схемы (Трекеры 6.5/7.3–7.5) ──
    # С6/Трекер 10: непокрытые подсистемы (веб-поиск кандидатов —
    # конвейер 4.9, этап 4), подсистемы вне expected (ошибка ⊆),
    # карточки без подсистемы_покрыты
    nepokrytye_podsis = [f"`{m['id']}` — {len(m['непокрыто'])}: "
                         + ", ".join(f"`{p}`" for p in m["непокрыто"])
                         for m in d_rlz["модели"] if m["непокрыто"]]
    vne_expected = [f"`{m['id']}` — "
                     + ", ".join(f"`{p}`" for p in m["вне_expected"])
                     for m in d_rlz["модели"] if m["вне_expected"]]
    kartochki_bez_podsistem = [f"`{mid}`: `{rel}`"
                               for m in d_rlz["модели"]
                               for rel in m["карточки_без_подсистем"]]
    # С7/Трекер 9: материалы без поля «альтернативы» (приоритет —
    # использований в BOM), некорректные значения, изделия без кандидатов
    bez_polya_alt = sorted(
        d_aim["без_поля"] or [],
        key=lambda t: -len((d_aim["использований"] or {}).get(t[1], ())))
    stroki_bez_polya_alt = [
        f"`{stem}` — использований в BOM: "
        f"{len((d_aim['использований'] or {}).get(stem, ()))}"
        for _rel, stem in bez_polya_alt]
    stroki_nekorrektnyh_alt = [
        f"`{rel}` — `{raw}` ({pon})"
        for rel, raw, pon in (d_aim["некорректные"] or [])]
    stroki_bez_kandidatov = [
        f"`{z['изделие']}` — материалов BOM без поля: {len(z['материалы'])}"
        for z in sorted(d_aim["без_кандидатов"] or [],
                        key=lambda x: x["изделие"])]

    # Трекер 3 §5: битые Markdown-ссылки (вне зоны реализаций — очереди
    # стадий по зонам карточек-источников; в зоне реализаций —
    # перегенерация путей при пересборке С6, не стадийная очередь)
    RE_MD = re.compile(r"\]\(([^)#\s]+?\.md)\)")
    md_po_zonam: dict[str, list[str]] = {}
    md_v_realizaciyah = 0
    for c in b.cards:
        try:
            txt = c["path"].read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for m in RE_MD.finditer(txt):
            if m.group(1).lower().startswith(("http://", "https://", "/")):
                continue
            tgt = (c["path"].parent / m.group(1)).resolve()
            try:
                tgt.relative_to(b.root)
            except ValueError:
                continue
            if not tgt.exists():
                if b.in_rezultaty(c):
                    md_v_realizaciyah += 1
                else:
                    md_po_zonam.setdefault(c["zone"], []).append(
                        f"`{m.group(1)}` ← `{c['rel']}`")
    md_b1 = (md_po_zonam.get("реальные данные/стандарты", [])
             + md_po_zonam.get("реальные данные/исследовательские_группы", []))
    md_s5 = (md_po_zonam.get("реальные данные/изделия", [])
             + md_po_zonam.get("работа и и/изделия", []))

    # С8: аудиты единого трекера (разделы 3–4) — осиротевшие карточки
    # (по зонам) и каскадная перепроверка (top оснований; полные
    # перечни — cascade_invalidate.py --report / единый трекер)
    d_kaskad = kaskad.sobrat_dannye(b)
    osirotevshie = [c for c in b.cards
                    if c["zone"] != "результаты/модели"
                    and d_kaskad["vhozhdeniya"].get(c["rel"], 0) == 0]
    osirotevshie_po_zonam: dict[str, int] = {}
    for c in osirotevshie:
        osirotevshie_po_zonam[c["zone"]] = \
            osirotevshie_po_zonam.get(c["zone"], 0) + 1
    stroki_osirotevshih = [
        f"`{zona}` — {n} карточек"
        for zona, n in sorted(osirotevshie_po_zonam.items(),
                              key=lambda kv: -kv[1])]
    stroki_kaskada = [f"`{osn}` — {n} устаревших зависимых"
                      for osn, n in d_kaskad["svodka"]["top_osnovaniy"][:15]]

    # С8: дрейф схемы (Трекеры 6.5/7.3/7.5) — сверка карточек с
    # шаблонами зон (razbor_shablona — как в Трекере 7) и свежесть R7
    shablony_zon = {}
    for zona, imja in SHABLONY_SOOTVETSTVIYA.items():
        put_sh = b.root / "шаблоны" / imja
        if put_sh.exists():
            shablony_zon[zona] = it.razbor_shablona(put_sh)
    polya_vne: dict[str, dict[str, int]] = {}   # зона → поле → карточек
    kartochek_vne: dict[str, int] = {}          # зона → карточек с ними
    versiya_drift: list[str] = []               # версия_схемы ≠ шаблону
    # Трекер 7 §4 по ЗОНАМ (директива владельца 2026-12-17: «трекер 7
    # пункт 4 нужно не просто перенести в б2 а разделить по нескольким
    # шагам в зависимости в каком каталоги нашли незаполненность» —
    # запись 24 «проблемы/нерешенные проблемы.md»): зона → строки долга
    # текстовой части; маршрутизация в стадии конвейера — ниже (Б2
    # материалы, С4 изделия, Б1 стандарты, Б3 технологии, С6 реализации)
    razdely_net_po_zonam: dict[str, list[str]] = {}
    razdely_net_mat = []                        # легаси-псевдоним Б2: материалы
    for c in b.cards:
        zona = c["zone"]
        sh = shablony_zon.get(zona)
        if sh is None:
            continue
        if zona == "реальные данные/изделия" and c["тип"] in ("часть", "сборка"):
            continue                  # плоский формат v9 — вне сверки (Трекер 7)
        ozhidaemye = set(sh["ключи"])
        vers_tipa = None          # версия_схемы шаблона типа предка (§12.7)
        if zona.startswith("работа и и/"):
            # 2026-12-17 (аудит реальности, issue №3375): в «работа и и/
            # изделия» второй класс — ПОЛНЫЕ ИИ-сборки без поля «предок»
            # (SkyNet-LegActuator, SkyNet-PowerBackpack, halve, tsa) —
            # сверяются как карточки реальных данных: части/сборки —
            # плоский v9-формат, вне сверки; изделие — шаблон_изделия.
            if zona == "работа и и/изделия" and "предок" not in (c["fm"] or {}):
                if c["тип"] in ("часть", "сборка"):
                    continue                  # плоский формат v9 — вне сверки
                put_iz = b.root / "шаблоны" / "шаблон_изделия.md"
                if put_iz.exists():
                    razbor_iz = it.razbor_shablona(put_iz)
                    sh = razbor_iz            # полная замена шаблона зоны
                    ozhidaemye = set(sh["ключи"])
                    vers_tipa = sh["версия_схемы"]
                else:
                    continue
            # обёртка §12.7 = поля обёртки + полная карточка предка
            imja_tipa = {"материал": "шаблон_материала.md",
                         "изделие": "шаблон_изделия.md",
                         "технология": "шаблон_технологии.md",
                         "часть": "шаблон_изделия.md",
                         "сборка": "шаблон_изделия.md"}.get(
                            str((c["fm"] or {}).get("тип") or ""))
            if imja_tipa:
                put_tipa = b.root / "шаблоны" / imja_tipa
                if put_tipa.exists():
                    razbor_tipa = it.razbor_shablona(put_tipa)
                    ozhidaemye |= set(razbor_tipa["ключи"])
                    vers_tipa = razbor_tipa["версия_схемы"]
        fm = c["fm"] or {}
        lish = set(map(str, fm.keys())) - ozhidaemye
        if lish:
            kartochek_vne[zona] = kartochek_vne.get(zona, 0) + 1
            for k in lish:
                polya_vne.setdefault(zona, {})[k] = \
                    polya_vne.setdefault(zona, {}).get(k, 0) + 1
        meta = fm.get("метаданные")
        vers = meta.get("версия_схемы") if isinstance(meta, dict) else None
        if vers in (None, "", "None"):
            versiya_drift.append(f"`{c['rel']}` — версия_схемы: нет")
        elif sh["версия_схемы"] not in (None, "", "None") \
                and str(vers) != str(sh["версия_схемы"]) \
                and not (vers_tipa not in (None, "", "None")
                         and str(vers) == str(vers_tipa)):
            # 2026-12-14 (волна С0): обёртки §12.7 живут по ДВУМ шаблонам
            # (зоны и типа предка) — версия законна при совпадении с любым
            # (копии частей — по шаблону изделия v11.1); соизменено с
            # issue_trackers.py §5 — одно правило в двух сборщиках.
            versiya_drift.append(f"`{c['rel']}` — версия_схемы: {vers} "
                                 f"(шаблон: {sh['версия_схемы']})")
        # разделы тела — все зоны (Трекер 7 §4; части/сборки изделий —
        # вне сверки, как в build_7); логика — ЕДИНЫЙ хелпер
        # it.net_razdely_kartochki (условные исключения — там же).
        # 2026-12-17 (аудит реальности, issue №3375): части/сборки ПОЛНЫХ
        # ИИ-сборок в «работа и и/изделия» (без поля «предок») — вне сверки,
        # как части «реальные данные/изделия».
        if zona == "реальные данные/изделия" and c.get("тип") in ("часть",
                                                                "сборка"):
            continue_bez_razdelov = True   # читаемость: пропуск ниже
        elif zona == "работа и и/изделия" and "предок" not in (c["fm"] or {})                 and c.get("тип") in ("часть", "сборка"):
            continue_bez_razdelov = True
        else:
            continue_bez_razdelov = False
        if not continue_bez_razdelov:
            try:
                text = c["path"].read_text(encoding="utf-8")
            except OSError:
                text = ""
            net_razd, _usl = it.net_razdely_kartochki(
                zona, sh, c["fm"] or {}, text)
            if net_razd:
                stroka = f"`{c['path'].stem}` — нет разделов: " \
                    + ", ".join(net_razd)
                razdely_net_po_zonam.setdefault(zona, []).append(stroka)
                if zona == "реальные данные/материалы":
                    razdely_net_mat.append(stroka)
    stroki_polya_vne = [
        f"**{zona}** ({kartochek_vne[zona]} карточек): "
        + ", ".join(f"`{k}` ({n})"
                    for k, n in sorted(v.items(), key=lambda kv: -kv[1])[:6])
        for zona, v in sorted(polya_vne.items())]
    # R7: карточки старее шаблона зоны (Трекер 6 §5; протокол дат;
    # протоколы пересмотра — запись 19: покрытые реестром карточки
    # не считаются непересмотренными)
    daty = dm.daty_failov(b.root)
    stroki_r7 = []
    r7_vsego = 0
    for sh_put, zony in sorted(dm.TEMPLATY_ZONY.items()):
        d_sh = daty.get(sh_put, "")
        if not d_sh:
            continue
        kart = sorted({r for z in zony
                       for r in dm.kartochki_zony(b.root, z)})
        stalevshie = [r for r in kart
                      if daty.get(r, "") and daty[r] < d_sh
                      and not dm.pokryto_protokolom(b.root, "R7", sh_put, r)]
        r7_vsego += len(stalevshie)
        if stalevshie:
            stroki_r7.append(f"`{sh_put.split('/')[-1]}` — не пересматривалось "
                              f"{len(stalevshie)} из {len(kart)} карточек")

    # ── С0: соизменения (бывшие Трекеры 6 и 7 — директива 2026-12-14) ──
    # звенья линии следования (Трекер 6 §1–§4): пары несинхронных дат —
    # сбор дублирует свёрку issue_trackers.build_6 только до факта «звено
    # несвежее» (полные таблицы пар с коммитами — раздел «Трекер 6»);
    # протоколы пересмотра (запись 19, 2026-12-17): пара подтверждена
    # реестром «проблемы/протоколы_пересмотров.md» — НЕ нарушение
    # (пересмотр без правок без волны; даточно-волновая модель закрыта);
    # дрейф схемы (stroki_polya_vne/versiya_drift) и R7 (stroki_r7) —
    # вычислены выше, в С8/Б2 не рендерятся с 2026-12-14 (перенесены
    # сюда — соизменения не хвост цикла, а голова конвейера)
    zv1: list[str] = []   # §1 шаблоны ↔ алгоритмы (синхронизация)
    for sh, alg in sorted(dm.SHABLON_ALGORITM.items()):
        pa = f"алгоритмы/{alg}"
        dsh, dal = daty.get(sh, ""), daty.get(pa, "")
        if dsh and dal and dsh != dal:
            yakor, pokrytyy = (sh, pa) if dsh > dal else (pa, sh)
            if not dm.pokryto_protokolom(b.root, "звено1", yakor, pokrytyy):
                zv1.append(f"`{sh.split('/')[-1]}` ↔ `{alg}` — даты "
                           f"{dsh[:10]} ≠ {dal[:10]} (звено не соизменено)")
    zv2: list[str] = []   # §2 алгоритмы ↔ скрипты (синхронизация)
    for alg, skripty in sorted(dm.ALGORITM_SKRIPTY.items()):
        pa = f"алгоритмы/{alg}"
        for skr in sorted(skripty):
            dal, dsk = daty.get(pa, ""), daty.get(skr, "")
            if dal and dsk and dal != dsk:
                yakor, pokrytyy = (pa, skr) if dal > dsk else (skr, pa)
                if not dm.pokryto_protokolom(b.root, "звено2", yakor,
                                             pokrytyy):
                    zv2.append(f"`{alg}` ↔ `{skr.split('/')[-1]}` — даты "
                               f"{dal[:10]} ≠ {dsk[:10]} (звено не соизменено)")
    zv3: list[str] = []   # §3 R11: скрипты-потребители старее шаблонов
    for sh in sorted(dm.SHABLON_SKRIPTY):
        for skr in sorted(dm.SHABLON_SKRIPTY[sh]):
            if daty.get(sh, "") and daty.get(skr, "") \
                    and daty[skr] < daty[sh] \
                    and not dm.pokryto_protokolom(b.root, "R11", sh, skr):
                zv3.append(f"`{skr.split('/')[-1]}` старее "
                           f"`{sh.split('/')[-1]}` (R11)")
    zv4: list[str] = []   # §4 R12: скрипты новее запускающих воркфлоу
    wf_na_skripty: dict[str, set[str]] = {}
    for skr, gde in dm.wf_skripty(b.root).items():
        for wf in gde:
            wf_na_skripty.setdefault(wf, set()).add(skr)
    for wf in sorted(wf_na_skripty):
        for s in sorted(wf_na_skripty[wf]):
            if daty.get(wf, "") and daty.get(s, "") \
                    and daty[s] > daty[wf] \
                    and not dm.pokryto_protokolom(b.root, "R12", s, wf):
                zv4.append(f"`{s.split('/')[-1]}` новее "
                           f"`{wf.split('/')[-1]}` (R12)")

    # ── Трекер 0 §1–§3: конфликты структуры — С0-гейт (улучшение 34,
    # фаза 1; запись владельца 2026-12-19 в «проблемы/нерешенные
    # проблемы.md»: ошибки Трекера 0 не видны ни в одном шаге цикла —
    # теперь первая очередь «Следующего шага» показывает их вместе с
    # соизменениями; сбор — baza.Baza.konflikty_struktury (единое
    # место логики, правило 9.1), рендер — issue_trackers.build_0;
    # §4–§6 Трекера 0 (иерархия BOM) уже в С5 — дублирования нет)
    konf = b.konflikty_struktury()
    stroki_konf = ([f"повреждённый YAML: `{p}` — {err}"
                    for p, err in konf["povrezhdenija"]]
                   + [f"дубликат id `{mid}`: " +
                      ", ".join(f"`{c['rel']}`" for c in cs)
                      for mid, cs in konf["konflikty_id"]]
                   + konf["rassinhron"])

    # ── сборка стадий (порядок и формулировки — EDINYI_TSIKL: С0 соизменения → канон С1–С3 → С6 → снабжение С4–С5 → Б2 → С7–С8 → Б1/Б3) ──
    st_s0 = {"значения": [("конфликтов id вне механизма реализаций (Трекер 0 §2)",
                           len(konf["konflikty_id"])),
                         ("повреждённых карточек (Трекер 0 §1)",
                          len(konf["povrezhdenija"])),
                         ("рассинхронов id ↔ файл/тип (Трекер 0 §3)",
                          len(konf["rassinhron"])),
                         ("звеньев §1 (шаблоны ↔ алгоритмы) несвежих — "
                          "Трекер 6 §1", len(zv1)),
                         ("звеньев §2 (алгоритмы ↔ скрипты) несвежих — "
                          "Трекер 6 §2", len(zv2)),
                         ("скриптов старее шаблонов (R11 — Трекер 6 §3)",
                          len(zv3)),
                         ("скриптов новее воркфлоу (R12 — Трекер 6 §4)",
                          len(zv4)),
                         ("карточек с дрейфом полей (Трекер 7 §3)",
                          sum(kartochek_vne.values())),
                         ("карточек с расхождением версии (Трекер 7 §5)",
                          len(versiya_drift)),
                         ("R7 — несвежих карточек (Трекер 6 §5)", r7_vsego)],
             "очереди": [fb.och("конфликты структуры базы (Трекер 0 §1–§3): "
                          "дубликаты id, повреждённый YAML, рассинхрон "
                          "id ↔ файл/тип — слияние/правка партиями "
                          "(полные таблицы — раздел «Трекер 0»; фаза 1 "
                          "улучшения 34 — горизонталь конфликты, "
                          "полное пере-структурирование разделов "
                          "трекера по стадиям — остаток улучшения)",
                          stroki_konf, top=None),
                         fb.och("линия следования §1: шаблоны ↔ алгоритмы — "
                          "звенья с неравными датами (Трекер 6 §1; анализ "
                          "прежде соизменения — директива 2026-12-08: "
                          "коммиты и полные таблицы — раздел «Трекер 6»; "
                          "вывод «правки не требуются, потому что …» "
                          "обязателен)", zv1),
                         fb.och("линия следования §2: алгоритмы ↔ скрипты — "
                          "звенья с неравными датами (Трекер 6 §2; "
                          "анализ прежде соизменения)", zv2),
                         fb.och("свежесть R11: скрипты-потребители старее "
                          "шаблонов (Трекер 6 §3 — пересмотр потребителей)",
                          zv3),
                         fb.och("свежесть R12: скрипты новее запускающих "
                          "воркфлоу (Трекер 6 §4 — пересмотр запусков)",
                          zv4),
                         fb.och("дрейф схемы: поля front matter вне шаблона "
                          "зоны (Трекер 7 §3 — наследие v9; закрытие — "
                          "соизменение шаблонов или миграция карточек "
                          "партиями; полный разбор по зонам — раздел "
                          "«Трекер 7»)", stroki_polya_vne, top=None),
                         fb.och("дрейф схемы: версия_схемы карточек ≠ шаблону "
                          "зоны (Трекер 7 §5; полные перечни — раздел "
                          "«Трекер 7»)", versiya_drift),
                         fb.och("свежесть R7: карточки, не пересматривавшиеся "
                          "после изменения шаблона зоны (Трекер 6 §5; "
                          "задачи R7 не закрываются, пока есть "
                          f"непересмотренные карточки; всего — {r7_vsego})",
                          stroki_r7, top=None)]}
    st_s1 = {"значения": [("карточек произведений", len(proizvedeniya)),
                           ("ссылок моделей резолвится", len(ssylki_na))],
             "очереди": [fb.och("висячие ссылки моделей на произведения",
                          visyachie, top=None),
                         fb.och("произведения без ссылок от моделей",
                          [f"`{w}`" for w in bez_modeley], top=None),
                         fb.och("модели без карточки в «модели_в_произведении» "
                          "(Трекер 3 §4 — произведение называет модель, "
                          "карточки которой нет; создать по разделу 3.4 "
                          "или поправить ссылку)",
                          stroki_modeley_bez_kart, top=None)]}
    st_s2 = {"значения": [("моделей (тип: модель_SkyNet)", len(modeli)),
                           ("с expected_subsystems", s_rlz["_с_ожидаемыми"]),
                           ("с критически_необходимые_подсистемы "
                            "(директива 2026-12-10 — логический минимум)",
                            len(modeli) - len(bez_kriticheskikh)),
                           ("с канон_изделия (изделия канона — части "
                            "моделей: устройства)",
                            len(modeli) - len(bez_kanona_izdeliy)
                            - kanon_izdeliy_po_prichine),
                           ("канон-изделия по причине (канон устройства "
                            "не описывает)", kanon_izdeliy_po_prichine),
                           ("фантастических материалов (канон, раздел 3.9)",
                            len(d_fond["детально"]["фант_материалы"]))],
             "очереди": [fb.och("модели без критически_необходимых_подсистем "
                          "(директива 2026-12-10: логический минимум типа "
                          "— мобильные 7 подсистем, стационарные 5; "
                          "отклонения с обоснованием)",
                          [f"`{x}`" for x in bez_kriticheskikh], top=None),
                         fb.och("модели, где критически необходимые подсистемы "
                          "НЕ включены в expected (директива 2026-12-10: "
                          "«при несовпадении попытка найти источники» — "
                          "веб-поиск по ВСЕМ произведениям модели и "
                          "иерархии 2.3.1; полный список и названия — "
                          "Реестр 3 §12 единого трекера)",
                          [f"`{m['id']}` — критических вне expected: "
                           f"{len(m['критические_вне_expected'])}"
                           for m in d_rlz["модели"]
                           if m["критические_вне_expected"]], top=None),
                         fb.och("модели без expected_subsystems (канон)",
                          [f"`{m['id']}`" for m in d_rlz["модели"]
                           if not m["ожидаемые"]], top=None),
                         fb.och("модели без канон_изделия (веб-поиск изделий "
                          "канона — устройств-частей модели: сервоприводы, "
                          "аудио/видео датчики и так далее; состав канона — "
                          "не только материалы и технологии — запрос "
                          "2026-12-07)",
                          [f"`{x}`" for x in bez_kanona_izdeliy], top=None),
                         fb.och("модели, где expected_subsystems НЕ подтверждены "
                          "канонными изделиями (пересборка expected из "
                          "найденного канона — изменение 2026-12-09: "
                          "expected выводится из канон_изделия, канон "
                          "расширяет — подсистемы без подтверждения: "
                          "перепроверка канона или причина; полный список "
                          "и названия подсистем — Реестр 3 "
                          "§10 единого трекера)",
                          [f"`{m['id']}` — подсистем без опоры на канон: "
                           f"{len(m['expected_без_канона'])}"
                           for m in d_rlz["модели"]
                           if m["expected_без_канона"]], top=None),
                         fb.och("карточки реализаций без карточки модели (сироты)",
                          [f"`{x}`" for x in d_rlz["сироты"]], top=None),
                         fb.och("фантастические материалы не извлечены из "
                          "произведений (канон — раздел 3.9)",
                          ["канон: материалы, упомянутые в произведениях, — "
                           "карточки по единому алгоритму, раздел 3.9 (сейчас их "
                           f"{len(d_fond['детально']['фант_материалы'])}); "
                           "например миметический полисплав T-1000"]
                          if not d_fond["детально"]["фант_материалы"] else [],
                          top=None)]}
    st_s3 = {"значения": [("моделей с «функции»", len(modeli) - len(bez_funkciy)),
                           ("с канонной массой", len(modeli) - len(bez_kanona_massy)
                            - null_kanon_massa),
                           ("масса null по канону (обоснование)",
                            null_kanon_massa),
                           ("с expected_subsystems", s_rlz["_с_ожидаемыми"])],
             "очереди": [fb.och("модели без «функции»",
                          [f"`{x}`" for x in bez_funkciy], top=None),
                         fb.och("модели без канонной массы (физика_канон)",
                          [f"`{x}`" for x in bez_kanona_massy], top=None)]}
    st_s4 = {"значения": [("карточек изделий (верхний уровень)", len(verhnie)),
                           ("занято категорий",
                            f"{len(KATEGORII_IZDELI) - len(pustye_kategorii)}"
                            f" из {len(KATEGORII_IZDELI)}"),
                           ("моделей со ссылками на изделия в реализациях",
                            len(modeli_s_izdeliyami))],
             "очереди": [fb.och("категории изделий без карточек",
                          [f"`{k}`" for k in pustye_kategorii], top=None),
                         fb.och("модели без используемых_изделий в реализациях",
                          [f"`{m['id']}`" for m in d_rlz["модели"]
                           if m["id"] not in modeli_s_izdeliyami], top=None)]}
    st_s5 = {"значения": [("изделий верхнего уровня", len(verhnie)),
                           ("из них с декомпозицией (дочерние_части)",
                            len(verhnie) - len(bez_dekompozitsii)
                            - komponenty_shtatno),
                           ("компонентов (штатно неделимых — подсистема "
                            "«компоненты»; Трекер 2)", komponenty_shtatno),
                           ("настоящих без декомпозиции (в очереди — "
                            "требуют разбора; Трекер 2; директива "
                            "2026-12-14)", len(bez_dekompozitsii)),
                           ("карточек частей", len(chasti)),
                           ("полнота состава проверена (материалы и "
                            "технологии, охват)", provereno),
                           ("сверено только по материалам (охват "
                            "«материалы» — пересверка)",
                            len(svereno_tolko_materialy)),
                           ("полнота не требует сверки (не_проверено: "
                            "терминальное/поиск был — причина закрыта)",
                            ne_trebuet_sverki),
                           ("долги сверки (teardown/BOM — маркер "
                            "«долг поиска» в причине; запись 4 "
                            "2026-12-28)", len(dolgi_sverki)),
                           ("частей без отбрасывания_при_интеграции",
                            len(bez_otbrasyvaniya)),
                           ("записей BOM без вариант_id (F62)",
                            len(f62_bez_varianta))],
             "очереди": [fb.och("изделия без декомпозиции — настоящие "
                          "(не компоненты: подсистема ≠ «компоненты», "
                          "дочерних_частей нет — требуют разбора на части "
                          "по веб-поиску; Трекер 2; уровень «неделимый» у "
                          "недекомпозированного настоящего изделия — "
                          "маскировка недоделки, директива 2026-12-14)",
                          [f"`{x}`" for x in bez_dekompozitsii], top=None),
                         fb.och("долги сверки — сверка полного перечня "
                          "не выполнена (teardown/BOM): маркер "
                          "«долг поиска» в причине полнота_состава "
                          "(запись 4 2026-12-28, п. 7 §4 правил полноты; "
                          "сбор — fond_bazy.py sobrat_dolgi_sverki, Трекер 2) — "
                          "партии сессий с веб-поиском; при нахождении "
                          "источника — сверка по §3 (статус «проверено»), "
                          "не найдено за разумное число запросов — причина "
                          "с перечнем пробованных запросов",
                          [f"`{x}`" for x in sorted(dolgi_sverki)], top=None),
                         fb.och("полнота состава не проверена (сверка с внешним "
                          "источником; без поля или без причины)",
                          [f"`{x}`" for x in ne_provereno], top=None),
                         fb.och("сверены только материалы (охват «материалы» или "
                          "без поля — редакция правил до 2026-12-06; "
                          "пересверка: материалы и технологии, от перечня "
                          "источника)",
                          [f"`{x}`" for x in svereno_tolko_materialy],
                          top=None),
                         fb.och("рассинхроны иерархии BOM: родитель ↔ "
                          "дочерние_части (Трекер 0 §4 — висячие связи "
                          "и двусторонние рассинхроны)",
                          bom_visyachie + bom_rassinhrony),
                         fb.och("циклы в иерархии BOM (Трекер 0 §5)",
                          [f"цикл достигается из `{s}` через `{r}`"
                           for s, r in sorted(bom_cikly)], top=None),
                         fb.och("номера уровней: уровень_номер ≠ родительский + 1 "
                          "(Трекер 0 §6)",
                          bom_urovni),
                         fb.och("части без массы — основные.масса_kg (Трекер 2)",
                          [f"`{c['id']}`" for c in chasti_bez_massy]),
                         fb.och("сумма долей массы вне 0.95–1.05 (Трекер 2; "
                          "недоучёт + переучёт)",
                          nedo_doli + pere_doli),
                         fb.och("записи материалы_частей без оптимальная_структура."
                          "вариант_id — связь F62 (Трекер 2)",
                          f62_bez_varianta),
                         fb.och("висячие вариант_id — не резолвятся в варианты "
                          "материала, F62 (Трекер 2)",
                          f62_visyachie),
                         fb.och("доля_массы не числом — молча выпадает из суммы "
                          "(Трекер 2)",
                          nechisl_doli),
                         fb.och("изделия с материалами частей, но без "
                          "наследуемых_материалов (Трекер 2)",
                          [f"`{x}`" for x in bez_nasleduemyh]),
                         fb.och("изделия с частями, но без технологий обработки "
                          "(Трекер 2)",
                          [f"`{x}`" for x in bez_tehnologiy]),
                         fb.och("материалы у промежуточных (не неделимых) узлов — "
                          "неделимость v11.1 (Трекер 2: листья-"
                          "«промежуточные» + записи BOM о сборках)",
                          [f"`{c['id']}` — лист с меткой «промежуточный»"
                           for c in listya_promezhutochnye]
                          + bom_na_sborkah),
                         fb.och("неделимые части без отбрасывания_при_интеграции "
                          "(Трекер 2; сверху — корпуса korpus/case/package/"
                          "enclosure — типовой случай «да»; несущие/защитные "
                          "— «нет» с причиной; раздел 3.2, этап 3a)",
                          [f"`{c['id']}`" for c in bez_otbrasyvaniya]),
                         fb.och("битые Markdown-ссылки в зонах изделий (Трекер 3 "
                          "§5 — правка тел карточек зоны; в зоне "
                          "реализаций — перегенерация путей при пересборке "
                          "С6, не стадийная очередь)",
                          md_s5)]}
    st_s6 = {"значения": [("средний процент выполнения", s_rlz["_средний_процент"]),
                           ("моделей со 100% подсистем", s_rlz["_моделей_100"]),
                           ("карточек реализаций", s_rlz["_карточек"]),
                           ("карточек с привязкой реализует_канонное_изделие",
                            s_rlz["_карточек_с_привязкой"]),
                           ("нарушений Т01–Т13", s_treq["_нарушений"]),
                           ("— из них критических", s_treq["_критический"]),
                           ("— высокий / средний / низкий",
                            f"{s_treq['_высокий']} / "
                            f"{s_treq['_средний']} / {s_treq['_низкий']}")],
             "очереди": [fb.och("модели без expected_subsystems (возврат к С2 — "
                          "канон, разделы 3.4/4.9: процент неопределим, "
                          "сначала разбор канона)",
                          [f"`{m['id']}`" for m in d_rlz["модели"]
                           if not m["ожидаемые"]], top=None),
                         fb.och("модели с минимальным процентом (первые 10)",
                          [f"`{m['id']}` — {m['процент']}%"
                           for m in d_rlz["модели"]
                           if m["процент"] is not None
                           and m["процент"] < 100], top=10),
                         # 2026-12-15: фильтр «< 100» — сошедшиеся модели
                         # (100%) не работа С6 (ворота §4.9 «100% подсистем»;
                         # статус «в работе» — процент < 100; «повтор С6» —
                         # очередь С8): до фикса непустая очередь из 10 строк
                         # «100%» ложно делала С6 «Следующим шагом» при
                         # 41/41 моделей на 100%
                         fb.och("нарушители категории «критический» (Т02/Т03/Т12 — "
                          "ворота С6: сходимость = ноль критических; порядок "
                          "устранения — критический → высокий → средний → "
                          "низкий; полные перечни — реестр "
                          "_требования_реализаций.md и раздел «Трекер 11» "
                          "единого трекера)",
                          [f"`{rel}` — {len(ids)} критических "
                           f"({', '.join(sorted(set(ids)))})"
                           for rel, ids in krit_top]),
                         fb.och("нарушители категории «высокий» (Т01/Т04/Т05 — "
                          "Трекер 11 §3; порядок устранения 4.11; полные "
                          "перечни — реестр _требования_реализаций.md)",
                          [f"`{rel}` — {len(ids)} высоких "
                           f"({', '.join(sorted(set(ids)))})"
                           for rel, ids in kat_top.get("высокий", [])]),
                         fb.och("нарушители категории «средний» (Т06/Т07/Т08 — "
                          "Трекер 11 §4; Т07-агрегат — масса против "
                          "канона)",
                          [f"`{rel}` — {len(ids)} средних "
                           f"({', '.join(sorted(set(ids)))})"
                           for rel, ids in kat_top.get("средний", [])]),
                         fb.och("нарушители категории «низкий» (Т09/Т10/Т11 — "
                          "Трекер 11 §5; закрываются вместе с "
                          "верификацией)",
                          [f"`{rel}` — {len(ids)} низких "
                           f"({', '.join(sorted(set(ids)))})"
                           for rel, ids in kat_top.get("низкий", [])]),
                         fb.och("непокрытые подсистемы по моделям — веб-поиск "
                          "кандидатов (Трекер 10 §2; конвейер 4.9, этап 4: "
                          "сначала база, затем веб-поиск; полный перечень "
                          "— реестр _реализации_моделей.md, раздел 3)",
                          nepokrytye_podsis),
                         fb.och("подсистемы вне expected_subsystems — ошибка ⊆ "
                          "(Трекер 10 §4: подсистемы_покрыты обязаны быть "
                          "подмножеством expected — сначала expected, "
                          "потом покрытие)",
                          vne_expected),
                         fb.och("карточки реализаций без подсистемы_покрыты "
                          "(Трекер 10 §5 — не участвуют в проценте модели)",
                          kartochki_bez_podsistem),
                         fb.och("канонные устройства без реального покрытия "
                          "(изменение 2026-12-09: привязка карточек полем "
                          "реализует_канонное_изделие — одна фантастическая "
                          "часть → набор реальных изделий; полный список "
                          "устройств — реестр _реализации_моделей.md, "
                          "раздел 11)",
                          [f"`{m['id']}` — канонных устройств без покрытия: "
                           f"{len(m['канон_не_покрыто'])} из "
                           f"{m['канонных_устройств']}"
                           for m in d_rlz["модели"] if m["канон_не_покрыто"]],
                          top=None),
                         fb.och("заглушки материалов в реализациях (используемые "
                          "материалы со статусом «пустой_шаблон»/"
                          "«заглушка» — состав не подтверждён данными "
                          "карточки; заполнение — Б2, приоритет "
                          "Трекера 1)",
                          [f"`{m['id']}`: {len(m['заглушки'])}"
                           for m in d_rlz["модели"] if m["заглушки"]],
                          top=None)]}
    st_s7 = {"значения": [("кандидатов в очереди", len(kandidaty)),
                           ("изделий-предков с обёртками §12.7", len(obertki)),
                           ("кандидатов без обёрток", len(bez_obertok)),
                           ("кандидатов с прогнозом «нет данных по значимым» "
                            "(ожидают Б2 — гейт кандидата, уточнение "
                            "2026-12-10)", len(net_dannyh)),
                           ("материалов без поля «альтернативы»",
                            len(bez_polya_alt)),
                           ("изделий без кандидатов", len(stroki_bez_kandidatov))],
             "очереди": [fb.och("изделия с кандидатами улучшений, но без обёрток",
                          [f"`{x}`" for x in bez_obertok], top=None),
                         fb.och("записи BOM без значимые_параметры (прогноз "
                          "заблокирован)",
                          [f"`{ch}` — материал `{st}`"
                           for ch, st, _izd in bez_parametrov], top=None),
                         fb.och("материалы без поля «альтернативы» — очередь "
                          "заполнения (Трекер 9 §1; приоритет — "
                          "использований в BOM изделий: чем больше изделий "
                          "применяют материал, тем раньше заполнение даёт "
                          "кандидатов)",
                          stroki_bez_polya_alt),
                         fb.och("некорректные значения поля «альтернативы» "
                          "(Трекер 9 §1 — канонический формат: CAS-номер "
                          "или стем файла)",
                          stroki_nekorrektnyh_alt),
                         fb.och("изделия без кандидатов — материалы BOM без "
                          "«альтернатив» (Трекер 9 §3)",
                          stroki_bez_kandidatov)]}
    st_s8 = {"значения": [("моделей с ии-вариантом реализаций",
                           sum(1 for m in po_modelyam if m["карточек_ии"] > 0)),
                           ("моделей с полным циклом (100% + ии)",
                            len(s_polnym_tiklom)),
                           ("моделей на повторной сборке С6", len(na_povtor)),
                           ("осиротевших карточек (аудит)", len(osirotevshie)),
                           ("устаревших пар перепроверки (аудит)",
                            d_kaskad["svodka"]["ustarevshih_par"])],
             "очереди": [fb.och("модели со 100% подсистем без ии-варианта — "
                          "повторная сборка С6 на улучшенных изделиях",
                          [f"`{m['id']}`" for m in na_povtor], top=None),
                         fb.och("осиротевшие карточки по зонам (аудит единого "
                          "трекера, раздел 3: без входящих ссылок — не "
                          "приговор, а сигнал «кто должен был сослаться и "
                          "не сослал»; заполнить недостающие связи или "
                          "осознать одиночество; полный список — "
                          "cascade_invalidate.py --report)",
                          stroki_osirotevshih, top=None),
                         fb.och("каскадная перепроверка зависимых (аудит единого "
                          "трекера, раздел 4: основание новее зависимого — "
                          "пересверить партиями; топ-15 оснований, полный "
                          "отчёт — cascade_invalidate.py --report)",
                          stroki_kaskada, top=None)]}
    # дрейф схемы (Трекер 7 §3/§5) и R7 (Трекер 6 §5) — перенесены
    # в С0 соизменения (директива 2026-12-14): С8 — хвост цикла,
    # соизменения не накапливаются. Разделы тела материалов (Трекер 7
    # §4) — запись 23 «проблемы/нерешенные проблемы.md» закрыта
    # 2026-12-17: возвращены из С0 в Б2 — это контентная работа
    # (заполнение тел заглушек материалов), не соизменение: С0
    # удерживалась непустой текстовым долгом и не пускала конвейер
    # в контентные стадии

    sborki = {"С0": st_s0, "Б1": st_b1, "Б2": st_b2, "Б3": st_b3,
              "С1": st_s1, "С2": st_s2, "С3": st_s3, "С4": st_s4,
              "С5": st_s5, "С6": st_s6, "С7": st_s7, "С8": st_s8}
    # Б1: битые md-ссылки зон стандартов/групп (Трекер 3 §5 — правка тел
    # карточек-источников зоны справочников; дополнение 2026-12-09)
    st_b1["очереди"].append(
        fb.och("битые Markdown-ссылки в зонах стандартов/групп (Трекер 3 §5 — "
               "правка тел карточек зоны)", md_b1))
    # Б2: материальная очередь — fond_bazy.py (тот же коммит); карточки
    # материалов без разделов тела шаблона (Трекер 7 §4) — запись 23
    # закрыта 2026-12-17: возвращены из С0 в Б2 (контентная работа
    # — заполнение тел заглушек, не соизменение)
    st_b2["значения"].append(
        ("карточек материалов без разделов тела (Трекер 7 §4 — "
         "текстовая часть заглушек; запись 23 закрыта 2026-12-17: "
         "перенесено из С0 в Б2 — долг тела карточки, не соизменение)",
         len(razdely_net_mat)))
    st_b2["очереди"].append(
        fb.och("карточки материалов без разделов тела шаблона — заполнение "
               "заглушек (Трекер 7 §4, ЗОНА материалы; долг ТЕКСТОВОЙ части "
               "карточки, не ошибка данных и не соизменение; запись 23 "
               "«нерешенные проблемы.md» закрыта 2026-12-17: текстовый долг "
               "не должен перегружать С0; запись 24 (директива владельца "
               "2026-12-17): §4 делится по шагам-зонам — прочие зоны — "
               "в своих стадиях ниже)",
               razdely_net_mat))
    # Трекер 7 §4 по зонам (запись 24 — директива владельца 2026-12-17):
    # текстовый долг тел маршрутизируется по стадиям зон конвейера.
    # Запись 2 «проблемы/нерешенные проблемы.md» 2026-12-27: разделение
    # было неполным — зоны произведений/фантастики/групп/ИИ-обёрток не
    # маршрутизировались (очереди С1/С2 показывали «чисто» при непустом
    # долге тел произведений) — добавлены недостающие зоны.
    ZONY_STADII_T7P4 = {
        "реальные данные/изделия": ("С4", "изделий"),
        "реальные данные/стандарты": ("Б1", "стандартов"),
        "реальные данные/исследовательские_группы": ("Б1", "исследовательских групп"),
        "реальные данные/технологии": ("Б3", "технологий"),
        "результаты/модели": ("С6", "реализаций"),
        "фантастические данные/произведения": ("С1", "произведений"),
        "фантастические данные/модели": ("С2", "моделей"),
        "фантастические данные/материалы": ("С2", "фантастических материалов"),
        "работа и и/изделия": ("С7", "ии-изделий"),
        "работа и и/материалы": ("С7", "ии-материалов"),
        "работа и и/технологии": ("С7", "ии-технологий"),
    }
    for zona, (id_st, imya) in ZONY_STADII_T7P4.items():
        stroki = razdely_net_po_zonam.get(zona, [])
        if not stroki:
            continue
        sborki[id_st]["очереди"].append(
            fb.och(f"карточки {imya} без разделов тела шаблона — заполнение "
                   f"(Трекер 7 §4, ЗОНА {zona}; текстовый долг тела, не "
                   f"соизменение; запись 24 — директива владельца 2026-12-17: "
                   f"§4 разделяется по зонам-шагам конвейера)",
                   stroki))
    # верификация — последняя очередь Б2 (директива владельца
    # 2026-12-19, запись «проблемы/нерешенные проблемы.md»: порядок
    # проблем внутри шага — под оптимальное решение; сверка со вторыми
    # источниками финальна по финальным данным: контентные очереди
    # заполнения, включая добавляемые сюда (например Трекер 7 §4),
    # закрываются раньше сверки). Стабильная перестановка — одно место
    # для всех добавляемых очередей (сбор — fond_bazy.py, добавления —
    # здесь): очередь с именем «верификация: …» ставится в конец.
    st_b2["очереди"] = ([q for q in st_b2["очереди"]
                         if not q[0].startswith("верификация:")]
                        + [q for q in st_b2["очереди"]
                           if q[0].startswith("верификация:")])
    stadii: list[dict] = []
    for opis in EDINYI_TSIKL:
        s = dict(opis)                       # id, стадия, шаг, метрика,
        s.update(sborki[opis["id"]])         # очередь, алгоритмы + значения
        stadii.append(s)

    # ── следующий шаг: первая стадия EDINYI_TSIKL с непустой очередью ──
    # (порядок — konstanty.py EDINYI_TSIKL, директива 2026-12-14: С0 соизменения
    # → С1→С2→С3 → С6 → С4→С5 → Б2 → С7→С8 → Б1→Б3; внутри стадии — первая
    # НЕПУСТАЯ очередь: имя пустой очереди
    # вводило в заблуждение — «изделия без декомпозиции» при 0 строк)
    sleduyushchiy = next((f"{s['id']} — {s['стадия']}: {q[0]}"
                          for s in stadii
                          for q in s["очереди"] if q[2]), None)

    svodka = {
        "_дата": TODAY,
        "_standardov": d_fond["сводка"]["_standardov"],
        "_grupp": d_fond["сводка"]["_grupp"],
        "_visyachih_na_standarty": d_fond["сводка"]["_visyachih_na_standarty"],
        "_visyachih_na_gruppy": d_fond["сводка"]["_visyachih_na_gruppy"],
        "_materialov": d_fond["сводка"]["_materialov"],
        "_zaglushek": d_fond["сводка"]["_zaglushek"],
        "_zaglushek_s_sylkami": d_fond["сводка"]["_zaglushek_s_sylkami"],
        "_cas_bez_nomera": d_fond["сводка"]["_cas_bez_nomera"],
        "_cas_zapolnen": d_fond["сводка"]["_cas_zapolnen"],
        "_null_dolg_poley": d_fond["сводка"]["_null_dolg_poley"],
        "_null_dolg_kartochek": d_fond["сводка"]["_null_dolg_kartochek"],
        "_dubley_cas_grupp": d_fond["сводка"]["_dubley_cas_grupp"],
        "_tehnologiy": d_fond["сводка"]["_tehnologiy"],
        "_visyachih_na_tehnologii": d_fond["сводка"]["_visyachih_na_tehnologii"],
        "_fant_materialov": d_fond["сводка"]["_fant_materialov"],
        "_произведений": len(proizvedeniya),
        "_висячих_ссылок": len(visyachie),
        "_произведений_без_моделей": len(bez_modeley),
        "_моделей": len(modeli),
        "_моделей_без_критических": len(bez_kriticheskikh),
        "_моделей_с_критическими": len(modeli) - len(bez_kriticheskikh),
        "_критических_вне_expected_моделей":
            s_rlz["_критических_вне_expected_моделей"],
        "_критических_вне_expected_подсистем":
            s_rlz["_критических_вне_expected_подсистем"],
        "_моделей_без_expected": s_rlz["_без_ожидаемых"],
        "_моделей_с_канон_изделий": len(modeli) - len(bez_kanona_izdeliy)
        - kanon_izdeliy_po_prichine,
        "_моделей_без_канон_изделий": len(bez_kanona_izdeliy),
        "_expected_без_канона_моделей": s_rlz["_expected_без_канона_моделей"],
        "_expected_без_канона_подсистем": s_rlz["_expected_без_канона_подсистем"],
        "_моделей_без_функций": len(bez_funkciy),
        "_моделей_без_канона_массы": len(bez_kanona_massy),
        "_моделей_null_канона_массы": null_kanon_massa,
        "_изделий": len(verhnie),
        "_частей": len(chasti),
        "_категорий_с_изделиями": len(KATEGORII_IZDELI) - len(pustye_kategorii),
        "_моделей_с_изделиями": len(modeli_s_izdeliyami),
        "_изделий_без_декомпозиции": len(bez_dekompozitsii),
        "_изделий_полнота_проверена": provereno,
        "_изделий_полнота_tolko_materialy": len(svereno_tolko_materialy),
        "_изделий_полнота_ne_trebuet": ne_trebuet_sverki,
        "_средний_процент": s_rlz["_средний_процент"],
        "_моделей_100": s_rlz["_моделей_100"],
        "_нарушений": s_treq["_нарушений"],
        "_нарушений_критических": s_treq["_критический"],
        "_нарушений_высоких": s_treq["_высокий"],
        "_нарушений_средних": s_treq["_средний"],
        "_нарушений_низких": s_treq["_низкий"],
        "_кандидатов": len(kandidaty),
        "_изделий_с_обёртками": len(obertki),
        "_кандидатов_без_обёрток": len(bez_obertok),
        "_моделей_с_ии": sum(1 for m in po_modelyam if m["карточек_ии"] > 0),
        "_моделей_полный_цикл": len(s_polnym_tiklom),
        "_моделей_повтор_с6": len(na_povtor),
        # ── дополнение 2026-12-09 (аудит «все очереди трекера — в стадии»):
        # счётчики новых очередей — сверяются с разделами единого трекера ──
        "_моделей_без_карточки_в_произведении": len(modeli_v_proizvedeniyah),
        "_битых_md_ссылок_вне_реализаций": sum(len(v) for v in
                                                md_po_zonam.values()),
        "_битых_md_ссылок_в_реализациях": md_v_realizaciyah,
        "_bom_рассинхронов": len(bom_visyachie) + len(bom_rassinhrony),
        "_bom_циклов": len(bom_cikly),
        "_bom_уровней_несогласовано": len(bom_urovni),
        "_частей_без_массы": len(chasti_bez_massy),
        "_сумм_долей_вне_нормы": len(nedo_doli) + len(pere_doli),
        "_записей_bom_без_варианта_f62": len(f62_bez_varianta),
        "_висячих_вариантов_f62": len(f62_visyachie),
        "_нечисловых_долей": len(nechisl_doli),
        "_изделий_без_наследуемых": len(bez_nasleduemyh),
        "_изделий_без_технологий": len(bez_tehnologiy),
        "_листьев_промежуточных": len(listya_promezhutochnye),
        "_bom_записей_о_сборках": len(bom_na_sborkah),
        "_частей_без_отбрасывания": len(bez_otbrasyvaniya),
        "_моделей_с_непокрытыми": len(nepokrytye_podsis),
        "_подсистем_вне_expected": len(vne_expected),
        "_карточек_без_подсистем_покрыты": len(kartochki_bez_podsistem),
        "_материалов_без_альтернатив": len(bez_polya_alt),
        "_некорректных_альтернатив": len(stroki_nekorrektnyh_alt),
        "_изделий_без_кандидатов": len(stroki_bez_kandidatov),
        "_осиротевших": len(osirotevshie),
        "_устаревших_пар": d_kaskad["svodka"]["ustarevshih_par"],
        "_konfliktov_id": len(konf["konflikty_id"]),
        "_povrezhdennyh_kartochek": len(konf["povrezhdenija"]),
        "_rassinhronov_id_fajl": len(konf["rassinhron"]),
        "_дрейф_полей_вне_шаблона": sum(kartochek_vne.values()),
        "_дрейф_версий_схемы": len(versiya_drift),
        "_r7_несвежих": r7_vsego,
        "_soizmeneniy_zvenev_1": len(zv1),
        "_soizmeneniy_zvenev_2": len(zv2),
        "_r11_staryh": len(zv3),
        "_r12_novyh": len(zv4),
        "_komponentov_shtatno": komponenty_shtatno,
        "_следующий_шаг": sleduyushchiy or "все очереди пусты",
    }
    return {"стадии": stadii, "модели": po_modelyam, "сводка": svodka}


# ═══════════════ тела стадий единого трекера (С1/С4/С8/Б1/Б3) ═══════════════
#
# Демонтаж Реестра 5 (запись 5 «проблемы/нерешенные проблемы.md» 2026-12-28 —
# «реестр 5 единого трекера в папке проблемы почти полностью является дублем
# данных других разделов единого трекера», issue №3375): его сводка стадий
# дублировала таблицу стадий дайджеста, очереди — полные списки тематических
# разделов (С0/С2/С3/С6/С5/Б2/С7) и аудитов дайджеста. Данные без потери:
# метрики и УНИКАЛЬНЫЕ очереди стадий — разделы стадий этого же файла
# (С1/С4/С8/Б1/Б3 — свои разделы по директиве 2026-12-24 «1 трекер на
# стадию», запись 2), «Полный цикл по моделям» — раздел С8; очереди с
# отсылкой к трекеру — указатели на тематические разделы (число + где
# полный список), не срезы-дубли (F26).

def _ochered_stadii(zagolovok: str, ochered: list, vsego: int) -> list[str]:
    """Очередь стадии: полный список ИЛИ указатель — по правилу
    дедупликации (запись 5 2026-12-28).

    Указатель (число + где полный список): очередь называет бывший
    трекер («Трекер N», «Трекеры N») — полный список уже рендерит
    тематический раздел стадии/горизонталь этого же файла; аудит
    единого трекера — разделы дайджеста (3 «Осиротевшие», 4 «Каскадная
    перепроверка»). Полный список — очередь БЕЗ таких отсылок
    (уникальная для файла) и очереди «Трекер 7 §4, ЗОНА …»: после
    консолидации 2026-12-28 раздел стадии — их единственный дом
    (запись 24: §4 разделяется по зонам-шагам конвейера)."""
    pokaz = f" — {vsego} всего"
    dom_t7p4 = "Трекер 7 §4, ЗОНА" in zagolovok
    ukazatel = (("Трекер" in zagolovok and re.search(r"Трекер[ыа]? \d",
                                                      zagolovok))
                or "аудит единого трекера" in zagolovok) \
        and not dom_t7p4
    if ukazatel:
        return [f"**Очередь: {zagolovok}**{pokaz}; полный список — "
                "тематический раздел этого же файла (указан в скобках "
                "заголовка).", ""]
    stroki = [f"**Очередь: {zagolovok}**{pokaz}"
              + (f" (показаны первые {len(ochered)})"
                 if len(ochered) < vsego else ""), ""]
    if ochered:
        stroki += [f"- {x}" for x in ochered]
    else:
        stroki.append("Нарушений нет — стадия чистая.")
    stroki.append("")
    return stroki


def _telo_stadii(d: dict, id_stadii: str) -> str:
    """Тело раздела стадии БЕЗ бывшего трекера (С1/С4/С8/Б1/Б3): шаг,
    метрики, очереди (дедупликация записи 5 2026-12-28)."""
    st = next(s for s in d["стадии"] if s["id"] == id_stadii)
    ch: list[str] = [
        f"**Шаг:** «{st['шаг']}». Алгоритмы стадии: "
        + ", ".join(f"`{a}`" for a in st["алгоритмы"]) + ".",
        "",
        "| Метрика | Значение |",
        "|---|---:|",
    ]
    ch += [f"| {k} | {v} |" for k, v in st["значения"]]
    ch.append("")
    v_ocheredi = sum(q[2] for q in st["очереди"])
    ch.append(f"**В очереди стадии: {v_ocheredi} позиций** (полные "
              "списки — ниже; указатели — на тематические разделы).")
    ch.append("")
    for zagolovok, ochered, vsego in st["очереди"]:
        ch += _ochered_stadii(zagolovok, ochered, vsego)
    return "\n".join(ch)


def telo_s1(b: Baza) -> str:
    """Тело стадии С1 — канон произведений (раздел единого трекера;
    консолидация 2026-12-28 — директива «1 трекер на стадию»)."""
    return _telo_stadii(sobrat_dannye(b), "С1")


def telo_s4(b: Baza) -> str:
    """Тело стадии С4 — пул реальных изделий (раздел единого трекера)."""
    return _telo_stadii(sobrat_dannye(b), "С4")


def telo_b1(b: Baza) -> str:
    """Тело стадии Б1 — справочники базы (раздел единого трекера)."""
    return _telo_stadii(sobrat_dannye(b), "Б1")


def telo_b3(b: Baza) -> str:
    """Тело стадии Б3 — технологии (раздел единого трекера)."""
    return _telo_stadii(sobrat_dannye(b), "Б3")


def telo_s8(b: Baza) -> str:
    """Тело стадии С8 — итерация цикла + «Полный цикл по моделям»
    (таблица переехала из демонтированного Реестра 5 — запись 5
    2026-12-28: единственное место — этот раздел)."""
    d = sobrat_dannye(b)
    ch = [_telo_stadii(d, "С8"),
          "## Полный цикл по моделям",
          "",
          "Статус цикла каждой модели: «канон» — без expected_subsystems "
          "(сначала С2); «в работе» — С6 (процент < 100); «повтор С6» — "
          "100% подсистем без ии-варианта (итерация С8); «полный цикл» — "
          "100% + ии-вариант (С6+С7+С8).",
          "",
          "| Модель | Процент | Карточек ии-варианта | Статус цикла |",
          "|---|---:|---:|---|"]
    for m in d["модели"]:
        pr = f"{m['процент']}%" if m["процент"] is not None else "—"
        ch.append(f"| `{m['id']}` | {pr} | {m['карточек_ии']} | "
                  f"{m['статус_цикла']} |")
    ch.append("")
    return "\n".join(ch)


# Карта тел стадий БЕЗ бывших трекеров (id раздела карты стадий →
# билдер; директива 2026-12-24 «1 трекер на стадию», запись 2,
# консолидация 2026-12-28): единый трекер рендерит С1/С4/С8/Б1/Б3
# отдельными разделами (ediny_treker.tela_razdelov); данные — те же
# сборы sobrat_dannye (кэш, F26).
TELA_STADII: dict[str, object] = {
    "С1-канон-произведений": telo_s1,
    "С4-пул": telo_s4,
    "С8-итерация": telo_s8,
    "Б1-справочники": telo_b1,
    "Б3-технологии": telo_b3,
}


def telo_t7p4_stadii(b: Baza, id_stadii: str) -> str:
    """Дополнение раздела стадии с тематическим телом (С2/С6/С7):
    очереди «Трекер 7 §4, ЗОНА …» ПОЛНЫМ списком — маршрутизация записи
    24 (§4 по зонам-шагам конвейера); после демонтажа Реестра 5 (запись
    5 2026-12-28) раздел стадии — единственный дом этих списков. Пусто
    (очередь не собирается при 0 позиций) — пустая строка, разделение
    не меняется."""
    d = sobrat_dannye(b)
    st = next(s for s in d["стадии"] if s["id"] == id_stadii)
    ch: list[str] = []
    for zagolovok, ochered, vsego in st["очереди"]:
        if "Трекер 7 §4, ЗОНА" not in zagolovok:
            continue
        imya = zagolovok.split("(")[0].strip()
        ch += [f"## {imya[0].upper() + imya[1:]} — {vsego} всего", ""]
        if ochered:
            ch += [f"- {x}" for x in ochered]
        else:
            ch.append("Нарушений нет — стадия чистая.")
        ch.append("")
    return "\n".join(ch)


# Дополнения разделов стадий с тематическими телами (id раздела →
# билдер дополнения; ediny_treker.tela_razdelov присоединяет ПОСЛЕ
# основного тела): С2 — фант-модели и фант-материалы, С6 — реализации,
# С7 — ИИ-обёртки (работа и и/) — зоны маршрутизации Трекера 7 §4
# (запись 24), не покрытые собственными разделами стадий.
DOPOLNENIYA_RAZDELOV: dict[str, object] = {
    "С2-канон": lambda b: telo_t7p4_stadii(b, "С2"),
    "С6-реализации": lambda b: telo_t7p4_stadii(b, "С6"),
    "С7-ии": lambda b: telo_t7p4_stadii(b, "С7"),
}


# ═══════════════════════ CLI ═══════════════════════

def main() -> int:
    """Точка входа: MelkiiKlon (мелкий клон) — человекочитаемая
    диагностика без трейсбека (запись 2.1 «нерешенные проблемы.md»,
    2026-12-29)."""
    try:
        return _main()
    except dm.MelkiiKlon as e:
        print(f"! {e}")
        return 2


def _main() -> int:
    """Диагностика: сводка единого цикла в stdout (текст) или JSON (--json).

    CLI — argparse (запись 3.8 «проблемы/нерешенные проблемы.md»,
    2026-12-29: прежде sys.argv разбирался вручную, «--»-аргументы
    молча игнорировались); контракт прежнего вызова (позиционный
    корень опционально) сохранён; --json — машиночитаемая сводка
    (ключи snake_case — конвенция У2), стыкуется с golden set №9.

    Реестр 5 демонтирован (запись 5 «проблемы/нерешенные проблемы.md»
    2026-12-28 — почти полный дубль других разделов единого трекера):
    отдельного файла/раздела нет; данные стадий рендерит единый трекер
    (дайджест + разделы стадий — ediny_treker.py), --check прежнего
    реестра упразднён вместе с ним; актуальность трекера проверяет
    python3 scripts/ediny_treker.py --check."""
    import argparse  # noqa: PLC0415 — только точке входра нужен
    import json as _json  # noqa: PLC0415
    ap = argparse.ArgumentParser(
        description="Сводка единого цикла базы (диагностика; полные данные "
                    "рендерит ediny_treker.py)")
    ap.add_argument("koren", nargs="?",
                    help="корень базы (по умолчанию — родитель scripts/)")
    ap.add_argument("--json", action="store_true",
                    help="машиночитаемая сводка JSON (ключи snake_case)")
    ap.add_argument("--daty-nedostovereny", action="store_true",
                    help="обход мелкого клона (записи 2.1/3.3, как у "
                         "ediny_treker.py): сводка БЕЗ карты дат git — "
                         "звенья свежести R7 не проверяются")
    args = ap.parse_args()

    root = pathlib.Path(args.koren).resolve() if args.koren else \
        pathlib.Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"! Корень не найден: {root}")
        return 2

    # обход мелкого клона (запись 2.1): пустая карта дат + честная
    # деградация R7-блока (симметрия CLI с ediny_treker.py/proverka)
    if args.daty_nedostovereny:
        dm.obezredit_melkii_klon(root)
        print("Обход мелкого клона: --daty-nedostovereny — даты "
              "недостоверны, звенья свежести R7 не проверяются",
              file=sys.stderr)

    b = Baza(root)
    d = sobrat_dannye(b)
    s = d["сводка"]
    if args.json:
        dan = {
            "root": str(root),
            "cards_total": len(b.cards),
            "broken": len(b.broken),
            "works": s["_произведений"],
            "models": s["_моделей"],
            "avg_percent": s["_средний_процент"],
            "models_full_cycle": s["_моделей_полный_цикл"],
            "products": s["_изделий"],
            "improvement_candidates": s["_кандидатов"],
            "next_step": s["_следующий_шаг"],
            "stages": [
                {"id": st["id"], "name": st["стадия"],
                 "metrics": st["значения"],
                 "in_queue": sum(o[2] for o in st["очереди"])}
                for st in d["стадии"]],
        }
        print(_json.dumps(dan, ensure_ascii=False, indent=1))
        return 0
    print(f"Сводка (единый цикл) — стадий {len(d['стадии'])} "
          f"(конвейер: С0 соизменения → цикл → Б2; Б1/Б3 — последние); произведений {s['_произведений']}, "
          f"моделей {s['_моделей']} (средний процент "
          f"{s['_средний_процент']}%, полный цикл "
          f"{s['_моделей_полный_цикл']}), изделий {s['_изделий']}, "
          f"кандидатов улучшений {s['_кандидатов']}; следующий шаг: "
          f"{s['_следующий_шаг']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# 2026-12-15 — волна соизменений С0 (партия 12, issue №3375) (волна С0): пересмотрен против правок партии 12 (00_единый_алгоритм.md — протокол пересмотра в шапке алгоритма; выравнивание BOM — данные) — анализ: конвейеры этого скрипта и его CLI не менялись — правки не требуются.
# 2026-12-16 (звено 2 «алгоритмы ↔ скрипты», волна С0 — партия 23, issue №3375): пересмотрен против алгоритмы/00_единый_алгоритм.md (правка — директива полного подбора §3.1 этап 4 / §4.8 этап 2: аналоги без карточек стемами, стандарты не отсекают ИИ-альтернативы) — анализ: конвейеры и структуры этого скрипта от конвенции заполнения поля «альтернативы» и правил отбора С7 не зависят — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партий 1–2, issue №3375) (волна С0): пересмотрен против правок партии (унификация долгов поиска (запись 1: единый маркер «долг поиска» — NET_DANNYH_RE ловит маркер) и повторяющийся аудит упоминаний стандартов без карточек (запись 9: _upomyanutye_standarty — Трекер 3 §6, заглушки по п. 5.1)) — анализ: правки алгоритма — разделы 2.12 (маркер в причинах-долгах полей) и 1.5 (повторяющийся аудит фонда Б1): конвейеры карточек, структура шаблонов и обязательные поля не менялись (маркер — конвенция текста причин, не схема; аудит — скрипт сбора, не шаблон) — правки не требуются.

# 2026-12-17 — волна соизменений С0 (замыкание после партии 3, issue №3375) (волна С0): протокол соизменения звена 2 — этот скрипт правился в партии (разгрузка С0 от Трекера 7 §4 — разделы тела материалов возвращены в Б2 (запись 23: текстовый долг — контентная работа, не соизменение; С0 — только звенья линии следования и дрейф полей/версий)); против 00_единый_алгоритм.md (разделы 2.12 и 1.5): конвейер и CLI согласованы с новой формулировкой — правки алгоритма не требуются.
