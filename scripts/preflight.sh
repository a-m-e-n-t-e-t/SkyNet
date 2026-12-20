#!/usr/bin/env bash
# preflight.sh — единая команда трёх БЛОКИРУЮЩИХ проверок перед пушем партии
# карточек (улучшение 23 реестра «проблемы/реестр_улучшений.md»: «закрывает
# риск "сессия забыла одну из трёх проверок"»; источник — анализ/
# Отчет_анализ_SkyNet.md, №2).
#
# Что запускает (AGENTS.md «Проверки перед коммитом» → правила коммитов
# 13.3 — блокирующие проверки партии карточек; диагностические --check
# конвейера НЕ входят: их закрывают воркфлоу после пуша — раздел 14):
#   1. python3 scripts/check_cards.py            — 0 ошибок
#   2. python3 scripts/validate_templates.py      — 0 ошибок
#   3. python3 scripts/sync_materials.py --check — пробелов нет
#
# Использование (из корня репозитория или с путём корня):
#   scripts/preflight.sh [корень]
# Выход:
#   успех  — строка «ГОТОВО К ПУШУ» и exit 0;
#   провал — нумерованный список нарушений и exit 1 (вывод упавших проверок
#            сохраняется в preflight.log для разбора).
# Скрипт НЕ правит базу и НЕ зовёт --fix: автоисправление — отдельное решение
# сессии (check_cards.py --fix), префлайт только проверяет.
#
# Контракт слоя (scripts/README.md, правила новых скриптов п. 4): другие
# скрипты зовут его процессом; логика простых прогонов — внутри, без
# дублирования проверок в воркфлоу (CI гоняет те же три прогона отдельно —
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

if [ "${#NARUSHENIYA[@]}" -eq 0 ]; then
    echo
    echo "ГОТОВО К ПУШУ — три блокирующие проверки пройдены (0 ошибок / пробелов нет)."
    rm -f "$LOG"
    exit 0
fi

echo
echo "НЕ ГОТОВО К ПУШУ — нарушения (${#NARUSHENIYA[@]} из 3 проверок):"
i=1
for n in "${NARUSHENIYA[@]}"; do
    echo "  $i. $n"
    i=$((i + 1))
done
echo "Полный вывод упавших проверок — $LOG (партия не пушится, пока 0 ошибок не достигнуто)."
exit 1
