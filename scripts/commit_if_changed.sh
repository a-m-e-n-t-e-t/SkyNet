#!/usr/bin/env bash
# commit_if_changed.sh — единый блок «закоммитить и запушить, если есть
# изменения» для воркфлоу базы знаний SkyNet.
#
# Унификация: один и тот же блок (git config от github-actions[bot], git add,
# проверка diff --cached, ::group::-статистика, коммит с маркером [skip ci],
# push с одним ретраем) был скопирован в четыре воркфлоу (lint-cards,
# update-lists, lint-backlog, issue-trackers) — теперь один скрипт; воркфлоу
# зовут его одной строкой. Push от GITHUB_TOKEN не запускает воркфлоу
# повторно (ограничение GitHub); [skip ci] в сообщении — дополнительная
# страховка от циклов.
#
# Использование:
#   scripts/commit_if_changed.sh "сообщение коммита" [путь …] [-- ПЕРЕЗАПУСК…]
#     путь … — что индексировать (git add -- путь …); не задано → git add -A.
#       «git add» до проверки diff: первый прогон создаёт файлы с нуля.
#     -- ПЕРЕЗАПУСК — команда пересоздания изменений (например,
#       «python3 scripts/generate_lists.py»). При отклонении push
#       (гонка с прямым пушем в main / другим прогоном) скрипт:
#         git fetch origin → git reset --hard origin/<ветка> →
#         ПЕРЕЗАПУСК → git add → коммит → push.
#       Пересоздание вместо rebase: два прогона генерируют ОДНИ И ТЕ ЖЕ
#       файлы, rebase по ним конфликтует (инцидент 2026-12-02 03:28:
#       «не удалось применить chore(трекеры): пересозданы полные списки» —
#       шаг «Полные списки — коммит» issue-trackers.yml упал, issues
#       обновились из устаревшего состояния). Без ПЕРЕЗАПУСКА — прежний
#       ретрай через pull --rebase --autostash (одиночные правки).
#   Маркер [skip ci] добавляется к сообщению, если его ещё нет.
#
# ЕДИНОЕ РАЗРЕШЁННОЕ МЕСТО маркера [skip ci]: только авто-коммиты этого
# скрипта (пуш от GITHUB_TOKEN и так не порождает событий push/workflow_run —
# маркер здесь доп. страховка от циклов). Вручную маркеры пропуска писать
# ЗАПРЕЩЕНО — правила: требования к ии/правила_коммитов.md (реальная
# проблема [skip ci]; фильтр branches: списком работает, строка ain] —
# мёртвый триггер, исправлен 2026-12-06 + процедура диагностики CI).
#
# Окружение: обычный git (в Actions — actions/checkout с токеном);
# ПЕРЕЗАПУСК наследует окружение шага (python и зависимости уже установлены).
set -euo pipefail

MSG="${1:?использование: commit_if_changed.sh «сообщение» [путь …] [-- ПЕРЕЗАПУСК]}"
shift || true

PATHS=()
REDO_CMD=()
while [[ $# -gt 0 ]]; do
  if [[ "$1" == "--" ]]; then
    shift
    REDO_CMD=("$@")
    break
  fi
  PATHS+=("$1")
  shift
done

git config user.name  "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

# git add ДО проверки diff --cached: первый запуск создаёт файлы с нуля
if [[ ${#PATHS[@]} -gt 0 ]]; then
  git add -- "${PATHS[@]}"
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

# push; при отклонении — пересоздание поверх свежего origin (см. шапку).
# До 5 попыток с паузой 3-15 с: одновременные push-триггеры нескольких
# воркфлоу (push-фильтры сборщиков оживлены 2026-12-06) коммитят
# регенерируемые файлы конкурентно — единственная повторная попытка
# проигрывала гонку (инцидент issue-trackers.yml 06:36 UTC 2026-12-06).
POPYTKA=0
until git push; do
  POPYTKA=$((POPYTKA + 1))
  if (( POPYTKA > 5 )); then
    echo "::error::push отклонён после 5 попыток — конкурентные коммиты; запустить воркфлоу заново (workflow_dispatch) или дождаться расписания"
    exit 1
  fi
  VETKA="$(git rev-parse --abbrev-ref HEAD)"
  echo "::warning::push отклонён (попытка $POPYTKA) — подтягиваю origin/$VETKA, пересоздаю и повторяю"
  sleep $((3 + RANDOM % 12))
  git fetch origin "$VETKA"
  if [[ ${#REDO_CMD[@]} -gt 0 && "$VETKA" != "HEAD" ]]; then
    git reset --hard "origin/$VETKA"
    "${REDO_CMD[@]}"
    if [[ ${#PATHS[@]} -gt 0 ]]; then
      git add -- "${PATHS[@]}"
    else
      git add -A
    fi
    if git diff --cached --quiet; then
      echo "После пересоздания изменений нет — в origin уже актуальное состояние."
      exit 0
    fi
    git commit -m "$MSG"
  else
    git pull --rebase --autostash
  fi
done
