#!/usr/bin/env bash
# Синхронизация задач-issues по взаимосвязям файлов базы знаний SkyNet.
#
# Взаимосвязь = правило «при изменении файла X требуется изменить файлы Y»
# (алгоритмы/12_алгоритм_взаимосвязей.md). Анализатор scripts/dependency_map.py
# формирует каталог задач (task-*.md + manifest.json + keep_keys.json +
# resolved.txt); этот скрипт приводит issues в соответствие каталогу:
#
#   • задача из manifest.json: issue не существует → создать (метка
#     «взаимосвязь»); закрыт → переоткрыть (взаимосвязь всё ещё нарушена);
#     открыт → обновить тело при изменении;
#   • открытый issue с меткой, которого НЕТ в manifest.json и keep_keys.json:
#     ключ в resolved.txt → «взаимосвязь восстановлена», иначе → «задача
#     снята анализатором» — закрыть с комментарием;
#   • keep_keys.json — задачи, подтверждённые перепроверкой как всё ещё
#     нарушенные, но не порождённые текущим прогоном (например, id-задача
#     в state-режиме): не трогать, остаются открытыми.
#
# Issue ищется по маркеру <!-- skynet-dep:КЛЮЧ --> в теле (название можно
# менять; ключ может содержать пробелы — имена зон с пробелами). В отличие
# от постоянных трекеров (issue-trackers.yml) задачи ЗАКРЫВАЮТСЯ
# автоматически при восстановлении взаимосвязи.
#
# Использование: scripts/sync_dependency_issues.sh <каталог_с_task-*.md_и_manifest.json>
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
set -euo pipefail

OUT_DIR="${1:?укажите каталог с task-*.md, manifest.json, keep_keys.json, resolved.txt}"
REPO="${GITHUB_REPOSITORY:?нужен GITHUB_REPOSITORY}"
LABEL="взаимосвязь"
LABEL_DESC="Задачи по взаимосвязям файлов: изменён X — требуется изменить Y. Создаются и закрываются автоматически (file-dependencies.yml)"
LABEL_COLOR="0E8A16"

echo "==> Репозиторий: $REPO; каталог задач: $OUT_DIR"

# ── 1. метка «взаимосвязь» ──────────────────────────────────────────────
if gh label create "$LABEL" --repo "$REPO" --description "$LABEL_DESC" \
     --color "$LABEL_COLOR" 2>/dev/null; then
  echo "==> Метка «$LABEL» создана"
else
  gh label edit "$LABEL" --repo "$REPO" --description "$LABEL_DESC" \
    --color "$LABEL_COLOR" 2>/dev/null || true
fi

# ── 2. существующие issues с меткой (любого состояния) ────────────────────
: "${RUNNER_TEMP:=/tmp}"          # локальный запуск без Actions
ISSUES_JSON="$RUNNER_TEMP/dep_issues.json"
gh issue list --repo "$REPO" --label "$LABEL" --state all \
  --json number,state,title,body --limit 500 > "$ISSUES_JSON"
echo "==> Issues с меткой «$LABEL»: $(jq 'length' "$ISSUES_JSON")"

# ключ маркера из тела issue (scan не падает на теле без маркера)
key_of_body() {
  jq -r --arg n "$1" '
    .[] | select(.number == ($n|tonumber)) | .body // ""
    | scan("skynet-dep:(.+) -->") | .[0]
  ' "$ISSUES_JSON" 2>/dev/null | head -1
}

# ── 3. задачи из manifest.json: создать / переоткрыть / обновить ──────────
# ключи могут содержать пробелы — итерируем построчно, без word-splitting
jq -r 'keys[]' "$OUT_DIR/manifest.json" | while IFS= read -r KEY; do
  TITLE=$(jq -r --arg k "$KEY" '.[$k].title' "$OUT_DIR/manifest.json")
  BODY="$OUT_DIR/$(jq -r --arg k "$KEY" '.[$k].file' "$OUT_DIR/manifest.json")"

  # 3а. поиск issue по маркеру «skynet-dep:КЛЮЧ » (пробел отсекает префиксы),
  #     затем — по названию
  NUMBER=$(jq -r --arg m "skynet-dep:$KEY " \
    '.[] | select((.body // "") | contains($m)) | .number' \
    "$ISSUES_JSON" | head -1)
  if [[ -z "$NUMBER" ]]; then
    NUMBER=$(jq -r --arg t "$TITLE" \
      '.[] | select(.title == $t) | .number' "$ISSUES_JSON" | head -1)
  fi

  if [[ -z "$NUMBER" ]]; then
    URL=$(gh issue create --repo "$REPO" --title "$TITLE" \
      --body-file "$BODY" --label "$LABEL")
    echo "==> Задача создана #${URL##*/}: $TITLE"
  else
    STATE=$(jq -r --arg n "$NUMBER" \
      '.[] | select(.number == ($n|tonumber)) | .state' "$ISSUES_JSON")
    if [[ "$STATE" == "CLOSED" ]]; then
      gh issue reopen "$NUMBER" --repo "$REPO"
      echo "==> Задача #$NUMBER была закрыта — переоткрыта (взаимосвязь нарушена)"
    fi
    CURRENT=$(jq -r --arg n "$NUMBER" \
      '.[] | select(.number == ($n|tonumber)) | .body // ""' "$ISSUES_JSON")
    if [[ "$CURRENT" != "$(cat "$BODY")" ]]; then
      if gh issue edit "$NUMBER" --repo "$REPO" --body-file "$BODY" >/dev/null; then
        echo "==> Задача #$NUMBER обновлена"
      else
        echo "::warning::не удалось обновить тело задачи #$NUMBER"
      fi
    fi
  fi
done

# ── 4. решённые и снятые задачи: закрыть ────────────────────────────────
# Открытые issues с меткой, чьего ключа нет ни в manifest.json,
# ни в keep_keys.json (перепроверка подтвердила нарушение — оставить).
KEEP=$(cat "$OUT_DIR/keep_keys.json" 2>/dev/null || echo "[]")
RESOLVED=$(grep -v '^[[:space:]]*$' "$OUT_DIR/resolved.txt" 2>/dev/null || true)

jq -r '.[] | select(.state == "OPEN") | .number' "$ISSUES_JSON" \
| while IFS= read -r NUMBER; do
  KEY=$(key_of_body "$NUMBER" || true)
  KEY="${KEY:-}"
  IN_MANIFEST="false"; IN_KEEP="false"
  if [[ -n "$KEY" ]]; then
    IN_MANIFEST=$(jq -r --arg k "$KEY" 'has($k)' "$OUT_DIR/manifest.json")
    IN_KEEP=$(jq -rn --arg k "$KEY" --argjson keep "$KEEP" '$keep | index($k) != null')
  fi
  if [[ "$IN_MANIFEST" == "true" || "$IN_KEEP" == "true" ]]; then
    continue
  fi

  if [[ -n "$KEY" && "$RESOLVED" == *"$KEY"* ]]; then
    gh issue close "$NUMBER" --repo "$REPO" \
      --comment "Взаимосвязь восстановлена — обязательные соизменения выполнены. Задача закрыта автоматически (file-dependencies.yml)."
    echo "==> Задача #$NUMBER закрыта: взаимосвязь восстановлена ($KEY)"
  elif [[ -z "$KEY" ]]; then
    gh issue close "$NUMBER" --repo "$REPO" \
      --comment "Метка «взаимосвязь» зарезервирована за автоматическими задачами воркфлоу file-dependencies.yml; маркер анализатора в теле отсутствует. Задача закрыта автоматически."
    echo "==> Задача #$NUMBER закрыта: нет маркера анализатора"
  else
    gh issue close "$NUMBER" --repo "$REPO" \
      --comment "Задача снята: анализатор взаимосвязей больше не обнаруживает это нарушение (правило изменено либо нарушение устранено вне перепроверки)."
    echo "==> Задача #$NUMBER закрыта: снята анализатором ($KEY)"
  fi
done

echo "==> Синхронизация задач завершена."
