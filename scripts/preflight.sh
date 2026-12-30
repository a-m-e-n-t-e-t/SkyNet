#!/usr/bin/env bash
# preflight.sh — единая команда БЛОКИРУЮЩИХ проверок перед пушем партии
# карточек + контроль непушенных коммитов (улучшение 23 реестра
# «проблемы/реестр_улучшений.md»; запись 5 «нерешенные проблемы.md»,
# 2026-12-30 — блок 4).
#
# Что запускает (AGENTS.md «Проверки перед коммитом» → правила коммитов
# 13.3/14.1 — блокирующие проверки; диагностические --check конвейера НЕ
# входят: их закрывают воркфлоу после пуша — раздел 14):
#   1. python3 scripts/check_cards.py            — 0 ошибок
#   2. python3 scripts/validate_templates.py      — 0 ошибок
#   3. python3 scripts/sync_materials.py --check — пробелов нет
#   4. непушенные коммиты origin/main..HEAD — маркеры пропуска CI —
#      БЛОКИРАТОР (раздел 1: CI после пуша поймать не может — маркер
#      оглушает воркфлоу до любого прогона, единственный слой проверки
#      локальный); авторство/трейлер §4.6 и накопление партий §13 —
#      предупреждения (блокировка не возвращает уже сделанные коммиты)
#
# Использование (из корня репозитория или с путём корня):
#   scripts/preflight.sh [корень]
# Порядок партии: правка → preflight (форматные) → коммит → preflight
# (полный: блок 4 видит непушенные коммиты) → пуш (раздел 13.1 п. 4).
# Выход:
#   успех  — строка «ГОТОВО К ПУШУ» и exit 0 (предупреждения — если есть);
#   провал — нумерованный список нарушений и exit 1 (вывод упавших проверок
#            сохраняется в preflight.log для разбора).
# Скрипт НЕ правит базу и НЕ зовёт --fix: автоисправление — отдельное решение
# сессии (check_cards.py --fix), префлайт только проверяет.
#
# Контракт слоя (scripts/README.md, правила новых скриптов п. 4): другие
# скрипты зовут его процессом; логика простых прогонов — внутри, без
# дублирования проверок в воркфлоу (CI гоняет форматные прогоны отдельно —
# префлайт для сессии, CI для пуша).

set -u
ROOT="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
cd "$ROOT" || { echo "! Корень не найден: $ROOT"; exit 2; }

PROVERKI=(
    "check_cards.py|python3 scripts/check_cards.py|карточки ↔ шаблоны"
    "validate_templates.py|python3 scripts/validate_templates.py|шаблоны зоны"
    "sync_materials.py --check|python3 scripts/sync_materials.py --check|заглушки материалов (пробелы)"
)
# разделитель массива «имя|команда|пояснение» — bash без ассоциативных
# массивов в старых окружениях; парсинг IFS='|'

NARUSHENIYA=()
PREDUP=()
LOG=preflight.log
: > "$LOG" || { echo "! Нет прав на запись $LOG"; exit 2; }

for opis in "${PROVERKI[@]}"; do
    IFS='|' read -r imya komanda pojasnenie <<< "$opis"
    echo "── $komanda ($pojasnenie)…" | tee -a "$LOG"
    if out="$(eval "$komanda" 2>&1)"; then
        echo "   ок" | tee -a "$LOG"
        printf '%s\n' "$out" >> "$LOG"
    else
        NARUSHENIYA+=("$imya — $pojasnenie: вывод сохранён в $LOG")
        printf '%s\n' "$out" >> "$LOG"
        echo "   ПРОВАЛ" | tee -a "$LOG"
    fi
done

# ── 4. Контроль непушенных коммитов (запись 5 «нерешенные проблемы.md»,
#    2026-12-30). Классы раздела 1 (маркеры пропуска CI) и 4.6 (двойное
#    авторство) закрыты правилами, но повторялись — ПОСЛЕ пуша CI их
#    поймать не может (маркер оглушает воркфлоу до любого прогона):
#    единственный слой проверки — локально, до пуша. Маркер — БЛОКИРАТОР;
#    авторство/трейлер (§4.6) и накопление партий (§13) — предупреждения:
#    блокировка не возвращает уже сделанные коммиты, а пуш их спасает
#    (раздел 13.1 п. 4).
if git rev-parse --verify -q "origin/main" >/dev/null 2>&1; then
    AVANIOS=$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)
    if [ "$AVANIOS" -gt 0 ]; then
        MARKERY=$(git log --format=%B origin/main..HEAD 2>/dev/null \
            | grep -inE 'skip[ -]ci|ci[ -]skip|no[ -]ci|skip[ -]actions|actions[ -]skip' \
            || true)
        if [ -n "$MARKERY" ]; then
            { echo "── маркеры пропуска CI в сообщениях непушенных коммитов (раздел 1):"; printf '%s\n' "$MARKERY"; } >> "$LOG"
            NARUSHENIYA+=("непушенные коммиты: маркер пропуска CI в сообщении — пуш оглушит все воркфлоу (раздел 1 правил коммитов); переформулировать сообщения (amend/rebase) до пуша — вывод в $LOG")
        fi
        PLOHO_AVTOR=$(git log --format='%h %an <%ae>' origin/main..HEAD 2>/dev/null \
            | grep -vF 'a-m-e-n-t-e-t <amentetamentet@yandex.ru>' || true)
        BEZ_TRAILERA=""
        for sha in $(git rev-list origin/main..HEAD 2>/dev/null); do
            git show -s --format=%B "$sha" 2>/dev/null | grep -qF 'Co-authored-by: z-ai' \
                || BEZ_TRAILERA="$BEZ_TRAILERA ${sha:0:9}"
        done
        if [ -n "$PLOHO_AVTOR" ] || [ -n "$BEZ_TRAILERA" ]; then
            { echo "── авторство непушенных коммитов (§4.6):"; printf '%s\n' "${PLOHO_AVTOR:-— автор совпадает с эталоном}"; [ -n "$BEZ_TRAILERA" ] && echo "   без трейлера Co-authored-by: z-ai:${BEZ_TRAILERA}"; } >> "$LOG"
            PREDUP+=("авторство/трейлер непушенных коммитов не по §4.6 (a-m-e-n-t-e-t <amentetamentet@yandex.ru> + Co-authored-by: z-ai) — предупреждение, детали в $LOG")
        fi
        if [ "$AVANIOS" -ge 2 ]; then
            PREDUP+=("непушенных коммитов: $AVANIOS — похоже на накопление партий (раздел 13: пуш в main сразу после каждой партии)")
        fi
    fi
fi

if [ "${#NARUSHENIYA[@]}" -eq 0 ]; then
    echo
    echo "ГОТОВО К ПУШУ — блокирующие проверки пройдены (формат: 0 ошибок / пробелов нет; маркеров пропуска CI в непушенных коммитах нет)."
    if [ "${#PREDUP[@]}" -gt 0 ]; then
        echo "Предупреждения (не блокируют):"
        for w in "${PREDUP[@]}"; do
            echo "  - $w"
        done
    else
        rm -f "$LOG"
    fi
    exit 0
fi

echo
echo "НЕ ГОТОВО К ПУШУ — нарушения (${#NARUSHENIYA[@]}):"
i=1
for n in "${NARUSHENIYA[@]}"; do
    echo "  $i. $n"
    i=$((i + 1))
done
if [ "${#PREDUP[@]}" -gt 0 ]; then
    echo "Предупреждения (не блокируют):"
    for w in "${PREDUP[@]}"; do
        echo "  - $w"
    done
fi
echo "Партия не пушится до устранения нарушений; полный вывод — $LOG."
exit 1
