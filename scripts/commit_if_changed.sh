#!/usr/bin/env bash
# commit_if_changed.sh — единый блок «закоммитить и запушить, если есть
# изменения» для воркфлоу базы знаний SkyNet.
#
# Унификация: один и тот же блок (git config от github-actions[bot], git add,
# проверка diff --cached, ::group::-статистика, коммит с маркером [skip ci],
# push с одним ретраем через pull --rebase) был скопирован в четыре воркфлоу
# (lint-cards, update-lists, lint-backlog, issue-trackers) — теперь один
# скрипт; воркфлоу зовут его одной строкой. Push от GITHUB_TOKEN не
# запускает воркфлоу повторно (ограничение GitHub); [skip ci] в сообщении —
# дополнительная страховка от циклов.
#
# Использование:
#   scripts/commit_if_changed.sh "сообщение коммита" [путь …]
#     путь … — что индексировать (git add -- путь …); не задано → git add -A.
#     «git add» до проверки diff: первый прогон создаёт файлы с нуля.
#   Маркер [skip ci] добавляется к сообщению, если его ещё нет.
#
# Окружение: обычный git (в Actions — actions/checkout с токеном).
set -euo pipefail

MSG="${1:?использование: commit_if_changed.sh «сообщение» [путь …]}"
shift || true

git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

# git add ДО проверки diff --cached: первый запуск создаёт файлы с нуля
if [[ "$#" -gt 0 ]]; then
  git add -- "$@"
else
  git add -A
fi

if git diff --cached --quiet; then
  echo "Изменений нет — коммит не нужен."
  exit 0
fi

echo "::group::Изменения к коммиту"
git diff --cached --stat
echo "::endgroup::"

case "$MSG" in
  *"[skip ci]"*) ;;
  *) MSG="$MSG [skip ci]" ;;
esac
git commit -m "$MSG"

# push с одним ретраем через rebase (на случай гонки с прямым пушем в main)
if ! git push; then
  echo "::warning::push отклонён — подтягиваю изменения и повторяю"
  git pull --rebase --autostash
  git push
fi
