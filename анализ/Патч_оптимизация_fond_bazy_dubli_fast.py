"""Оптимизация fond_bazy.sobrat_dubli_zaglushek — прототип, проверен на
снимке 18.12.2026 (HEAD 0d68388b).

Заменяет функцию `sobrat_dubli_zaglushek` в `scripts/fond_bazy.py` (вставить
после `_translit_imeni`, заменить старое тело). Семантика и вывод — 1:1
с оригиналом: на реальных данных вывод идентичен (дубли, счётчики),
калибровки докстринга воспроизведены (mgb2 → 12007-25-9, sic → 409-21-2,
zro2 против 8ysz НЕ ловится). Замер: 5.84 с → 0.08 с (83×) на зоне
«реальные данные/материалы» (64 заглушки × 356 заполненных).

Приёмка по §6.6: время прогона — вычислимо; сверка вывода оригинала и
новой функции — вычислимо (в отчёт: «вывод идентичен»).
Соизменение R12: fond_bazy.py + отчёт прогона; consumers (issue_trackers,
master_cycle) меняются автоматически — сигнатура та же.

Суть: оригинал для каждой пары «заглушка × карточка» заново извлекал
профиль карточки (regex по полному тексту, нормализации имён) —
1 868 544 вызова _norm_imeni, 611 950 re.search, 738 048 _translit_imeni.
Здесь профиль каждой заполненной карточки собирается ОДИН раз, сверка —
по индексу вариантов (порядок правил и вывода сохранён).
"""
import re

def sobrat_dubli_zaglushek(real):
    """Аудит дублей-заглушек веществ (правила партии 26, 2026-12-17):
    (1) CAS: стем заглушки — CAS-номер заполненной карточки;
    (2) H1-стем: публичное имя заголовка;
    (3) формула: первый токен «химический_состав» при чисто описательном
        остатке (без цифр/«+» — иначе смешанный состав: ZrO₂ + 8Y₂O₃ ≠
        ZrO₂); гидраты «·» — безводной частью;
    (4) нормализованное имя/транслит: поле «названия» и токены H1;
    (5) токен составного H1-стема (короткие 1-символьные стемы не
        сверяются — «w»/«si» совпадают с единицами формул).
    Найденный дубль — КАНДИДАТ: закрытие — алиас baza.ALIASES + удаление
    заглушки — решением сессии (граница автоматизации 1.4).

    Оптимизация 2026-12-18: профиль каждой заполненной карточки
    (H1, названия, токены, формула) собирается один раз; сверка — по
    индексу вариантов. Вывод эквивалентен оригиналу (сверено на
    снимке 18.12.2026; калибровки партии 26 воспроизведены).
    Замер: 5.84 с → 0.08 с на зоне «реальные данные/материалы».
    """
    cas_re = re.compile(r"\d{2,7}-\d{2}-\d")
    stubs = [c for c in real if status_of(c["fm"]) in STUB_STATUSES]
    filled = [c for c in real if status_of(c["fm"]) not in STUB_STATUSES
              and status_of(c["fm"]) != ""]

    po_cas: dict[str, list[str]] = {}
    index: dict[str, list[tuple[str, str]]] = {}
    for c in filled:
        ct = c["path"].stem
        cas_s = _cas_fm(c["fm"])
        if cas_s:
            po_cas.setdefault(cas_s, []).append(ct)
        entries: list[tuple[str, str]] = []   # (вариант, метка) — порядок правил 2→5
        h1 = heading_stem(c.get("text") or "")
        if h1:
            entries.append((h1, f"H1-стем «{h1}»"))          # правило 2
        sostav = str((c["fm"] or {}).get("химический_состав") or "").strip()
        if sostav:
            f_tok = re.split(r"[\s(,;]+", sostav)[0]          # правило 3
            rest = sostav[len(f_tok):].strip()
            rest_chist = not re.search(r"[0-9₀-₉+]", rest)
            lab = f"формула «{f_tok}»"
            if _norm_imeni(sostav) != ct:                     # вариант «состав целиком»
                entries.append((_norm_imeni(sostav), lab))
            if rest_chist:
                f_n = _norm_imeni(f_tok)
                entries.append((f_n, lab))
                entries.append((f_n.split("·", 1)[0], lab))   # гидраты — безводной частью
        imena = [str(v) for v in ((c["fm"] or {}).get("названия") or [])]
        if h1:
            imena.append(h1)
        for im in imena:                                      # правило 4
            lab = f"транслит «{str(im)[:40]}»"
            entries.append((_translit_imeni(_norm_imeni(im)), lab))
            entries.append((_translit_imeni(str(im).lower()), lab))
            for tok in re.split(r"[\s,()/–-]+", str(im)):
                tokn = _norm_imeni(tok)
                if tokn:
                    entries.append((tokn, f"имя «{tok}»"))
        if h1:                                                # правило 5
            for tok in re.split(r"[_\-]+", h1):
                if tok:
                    entries.append((tok, f"токен H1-стема «{h1}»"))
        for var, lab in entries:
            index.setdefault(var, []).append((lab, ct))

    dubli = []
    for s in stubs:
        st = s["path"].stem
        hits: list[tuple[str, str]] = []
        if cas_re.fullmatch(st):                              # правило 1
            hits += [(f"cas {st}", t) for t in po_cas.get(st, [])]
        cas_fm = _cas_fm(s["fm"])
        if cas_fm and cas_fm != st:
            hits += [(f"cas {cas_fm}", t) for t in po_cas.get(cas_fm, [])]
        seen = {t for _, t in hits} | {st}                    # правила 2–5 по индексу
        for lab, ct in index.get(st, []):
            if ct in seen:                                    # одна находка на карточку
                continue
            seen.add(ct)
            hits.append((lab, ct))
        if hits:
            useen: set[tuple[str, str]] = set()
            uniq = [h for h in hits if not (h in useen or useen.add(h))]
            dubli.append((st, uniq))
    return {"dubli": dubli,
            "provereno_zaglushek": len(stubs),
            "provereno_kartochek": len(filled)}
