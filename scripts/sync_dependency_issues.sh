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
# Надёжность (инцидент 2026-11-30): метка «взаимосвязь» создавалась только
# через `gh label create` с подавлением ошибок — при сбое gh метки не было,
# каждый `gh issue create --label` валился, шаг падал, задачи не создавались.
# Теперь: метка — scripts/lib_labels.sh ensure_label (gh → REST-резерв,
# без метки скрипт не продолжается), отказы создания/закрытия задач —
# ::error + счётчик, шаг падает в конце (остальные задачи обрабатываются).
#
# Использование: scripts/sync_dependency_issues.sh <каталог_с_task-*.md_и_manifest.json>
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib_labels.sh
source "$SCRIPT_DIR/lib_labels.sh"

OUT_DIR="${1:?укажите каталог с task-*.md, manifest.json, keep_keys.json, resolved.txt}"
REPO="${GITHUB_REPOSITORY:?нужен GITHUB_REPOSITORY}"
LABEL="взаимосвязь"
# ЛИМИТ GitHub: описание метки ≤ 100 символов (422 «description is too long» —
# инцидент 2026-11-30: описание в 126 символов валило создание метки, а с ней
# и создание всех задач «could not add label»).
LABEL_DESC="Задачи соизменений файлов: изменён X — требуется изменить Y. Автоматика file-dependencies.yml"
LABEL_COLOR="0E8A16"
NEUDACHI=0

echo "==> Репозиторий: $REPO; каталог задач: $OUT_DIR"

# ── 1. метка «взаимосвязь» (без неё создание задач гарантированно падает) ──
ensure_label "$LABEL" "$LABEL_DESC" "$LABEL_COLOR"

# ── 1а. метка даты-времени последнего обновления задач ────────────────────
# серия «задача обновлена …» (updated.txt пишет scripts/dependency_map.py,
# то же время — в телах задач «последнее обновление: …»); у каждого прогона —
# своя метка, устаревшие серии удаляются в конце (lib_labels.sh).
UPD_LABEL="$(head -n1 "$OUT_DIR/updated.txt" 2>/dev/null || true)"
if [[ -n "$UPD_LABEL" ]]; then
  ensure_label "$UPD_LABEL" \
    "Дата-время последнего обновления/проверки задачи (автоматика file-dependencies.yml)" \
    "1D76DB"
  echo "==> Метка последнего обновления: $UPD_LABEL"
else
  echo "::warning::$OUT_DIR/updated.txt нет — метка обновления не ставится"
fi

# ── 2. существующие issues: открытые (ВСЕ) + закрытые с меткой ─────────────
# Гонка индекса метки 2026-11-30: свежесозданный task с меткой НЕ Виден в
# листинге по метке первые секунды — повторный прогон (workflow_run-ы ложатся
# вплотную) создавал дубли. Листинг открытых без фильтра по метке видит их
# сразу; идентичность задачи — маркер skynet-dep: в теле, а не метка.
: "${RUNNER_TEMP:=/tmp}"          # локальный запуск без Actions
ISSUES_JSON="$RUNNER_TEMP/dep_issues.json"
OPEN_JSON="$RUNNER_TEMP/dep_open.json"
CLOSED_JSON="$RUNNER_TEMP/dep_closed.json"
gh issue list --repo "$REPO" --state open \
  --json number,state,title,body,labels --limit 500 > "$OPEN_JSON"
gh issue list --repo "$REPO" --label "$LABEL" --state closed \
  --json number,state,title,body,labels --limit 500 > "$CLOSED_JSON" \
  || echo '[]' > "$CLOSED_JSON"
jq -s 'add | unique_by(.number) | sort_by(.number)' \
  "$OPEN_JSON" "$CLOSED_JSON" > "$ISSUES_JSON"
echo "==> Issues (открытые + закрытые с меткой «$LABEL»): $(jq 'length' "$ISSUES_JSON")"

# ключ маркера из тела issue (scan не падает на теле без маркера)
key_of_body() {
  jq -r --arg n "$1" '
    .[] | select(.number == ($n|tonumber)) | .body // ""
    | scan("skynet-dep:(.+) -->") | .[0]
  ' "$ISSUES_JSON" 2>/dev/null | head -1
}

# ── 3. задачи из manifest.json: создать / переоткрыть / обновить ──────────
# ключи могут содержать пробелы — итерируем построчно, без word-splitting;
# process substitution (не pipe): счётчик NEUDACHI остаётся в этом шелле
while IFS= read -r KEY; do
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
  # последняя попытка: поиск по маркеру в теле любого issue
  # (метку могли снять — идентичность задачи в маркере, не в метке)
  if [[ -z "$NUMBER" ]]; then
    NUMBER=$(gh issue list --repo "$REPO" --state all \
      --search "\"skynet-dep:$KEY\" in:body" --json number --limit 20 2>/dev/null \
      | jq -r '.[].number' | head -1) || true
  fi

  if [[ -z "$NUMBER" ]]; then
    URL=$(gh issue create --repo "$REPO" --title "$TITLE" \
      --body-file "$BODY" --label "$LABEL" 2>&1) || {
      echo "::error::задача не создана «$TITLE»: ${URL:0:300}"
      NEUDACHI=$((NEUDACHI + 1))
      continue
    }
    echo "==> Задача создана #${URL##*/}: $TITLE"
    if [[ -n "${UPD_LABEL:-}" ]]; then
      refresh_update_label "${URL##*/}" "$UPD_LABEL" "задача обновлена"
    fi
  else
    STATE=$(jq -r --arg n "$NUMBER" \
      '.[] | select(.number == ($n|tonumber)) | .state' "$ISSUES_JSON")
    if [[ "$STATE" == "CLOSED" ]]; then
      gh issue reopen "$NUMBER" --repo "$REPO" 2>&1 \
        | head -1 || echo "::warning::не удалось переоткрыть #$NUMBER"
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
    # метка даты-времени последнего обновления — на каждой задаче, всегда
    if [[ -n "${UPD_LABEL:-}" ]]; then
      refresh_update_label "$NUMBER" "$UPD_LABEL" "задача обновлена"
    fi
  fi
done < <(jq -r 'keys[]' "$OUT_DIR/manifest.json")

# ── 4. решённые и снятые задачи: закрыть ────────────────────────────────────
# Открытые issues с меткой, чьего ключа нет ни в manifest.json,
# ни в keep_keys.json (перепроверка подтвердила нарушение — оставить).
KEEP=$(cat "$OUT_DIR/keep_keys.json" 2>/dev/null || echo "[]")
RESOLVED="$OUT_DIR/resolved.txt"

while IFS= read -r NUMBER; do
  KEY=$(key_of_body "$NUMBER" || true)
  KEY="${KEY:-}"
  IN_MANIFEST="false"; IN_KEEP="false"
  if [[ -n "$KEY" ]]; then
    IN_MANIFEST=$(jq -r --arg k "$KEY" 'has($k)' "$OUT_DIR/manifest.json")
    IN_KEEP=$(jq -rn --arg k "$KEY" --argjson keep "$KEEP" '$keep | index($k) != null')
  fi
  if [[ "$IN_KEEP" == "true" && "$IN_MANIFEST" != "true" ]]; then
    # задача подтверждена перепроверкой (keep_keys) — остаётся открытой;
    # обновляем только метку даты-времени последнего обновления/проверки
    if [[ -n "${UPD_LABEL:-}" ]]; then
      refresh_update_label "$NUMBER" "$UPD_LABEL" "задача обновлена"
    fi
    continue
  fi
  if [[ "$IN_MANIFEST" == "true" ]]; then
    continue
  fi

  if [[ -n "$KEY" ]] && grep -Fxq -- "$KEY" "$RESOLVED" 2>/dev/null; then
    if gh issue close "$NUMBER" --repo "$REPO" \
        --comment "Взаимосвязь восстановлена — обязательные соизменения выполнены. Задача закрыта автоматически (file-dependencies.yml)."; then
      echo "==> Задача #$NUMBER закрыта: взаимосвязь восстановлена ($KEY)"
    else
      echo "::error::не удалось закрыть задачу #$NUMBER (восстановлена)"
      NEUDACHI=$((NEUDACHI + 1))
    fi
  elif [[ -z "$KEY" ]]; then
    if gh issue close "$NUMBER" --repo "$REPO" \
        --comment "Метка «взаимосвязь» зарезервирована за автоматическими задачами воркфлоу file-dependencies.yml; маркер анализатора в теле отсутствует. Задача закрыта автоматически."; then
      echo "==> Задача #$NUMBER закрыта: нет маркера анализатора"
    else
      echo "::error::не удалось закрыть задачу #$NUMBER (без маркера)"
      NEUDACHI=$((NEUDACHI + 1))
    fi
  else
    if gh issue close "$NUMBER" --repo "$REPO" \
        --comment "Задача снята: анализатор взаимосвязей больше не обнаруживает это нарушение (правило изменено либо нарушение устранено вне перепроверки)."; then
      echo "==> Задача #$NUMBER закрыта: снята анализатором ($KEY)"
    else
      echo "::error::не удалось закрыть задачу #$NUMBER (снята анализатором)"
      NEUDACHI=$((NEUDACHI + 1))
    fi
  fi
done < <(jq -r --arg l "$LABEL" \
  '.[] | select(.state == "OPEN"
                and ([.labels[].name] | index($l))) | .number' "$ISSUES_JSON")

if [[ "$NEUDACHI" -gt 0 ]]; then
  echo "::error::операций с отказами: $NEUDACHI — синхронизация завершена с ошибками"
  exit 1
fi

# ── 5. устаревшие метки серии обновления — удалить из репозитория ──
if [[ -n "${UPD_LABEL:-}" ]]; then
  cleanup_update_labels "$UPD_LABEL" "задача обновлена"
fi

echo "==> Синхронизация задач завершена без отказов."
