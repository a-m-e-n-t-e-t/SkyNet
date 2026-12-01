#!/usr/bin/env bash
# Синхронизация постоянных трекер-issues базы знаний SkyNet.
#
# Для каждого трекера из manifest.json (сгенерирован scripts/issue_trackers.py):
#   • issue не существует → создать (тело tracker-N.md), добавить метку, закрепить;
#   • issue закрыт        → переоткрыть и закрепить (трекеры незакрываемые);
#   • issue открыт        → обновить тело (если изменилось), закрепить.
#
# Метка даты-времени последнего обновления: на каждом трекере — GitHub-метка
# «трекер обновлён ГГГГ-ММ-ДД ЧЧ:ММZ» (UTC, из manifest.json «обновлено_метка»;
# то же время — в теле «Последнее обновление: …»); у каждого прогона — своя
# метка, устаревшие метки серии удаляются в конце (refresh_update_label/
# cleanup_update_labels, lib_labels.sh). Дата-время обновления видно в
# списке issues, не открывая трекер.
#
# Трекер ищется по маркеру <!-- skynet-tracker:N --> в теле (заголовок можно
# менять), затем — по названию. Issues с меткой «трекер» исключены из
# close-all-issues.yml.
#
# Использование: scripts/sync_issue_trackers.sh <каталог_с_tracker-N.md_и_manifest.json>
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
#
# Надёжность метки (инцидент 2026-11-30 в sync_dependency_issues.sh): метка
# «трекер» тоже создавалась с подавлением ошибок — при сбое gh label все
# создания трекеров валились бы. Теперь — scripts/lib_labels.sh ensure_label
# (gh → REST-резерв, без метки скрипт не продолжает).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib_labels.sh
source "$SCRIPT_DIR/lib_labels.sh"

OUT_DIR="${1:?укажите каталог с tracker-N.md и manifest.json}"
REPO="${GITHUB_REPOSITORY:?нужен GITHUB_REPOSITORY}"
LABEL="трекер"
LABEL_DESC="Постоянные трекеры базы знаний — не закрывать (issue-trackers.yml)"
LABEL_COLOR="5319E7"

echo "==> Репозиторий: $REPO; отчёты: $OUT_DIR"

# ── 1. метка «трекер» (без неё создание трекеров гарантированно падает) ──
ensure_label "$LABEL" "$LABEL_DESC" "$LABEL_COLOR"

# ── 1а. метка даты-времени последнего обновления (серия «трекер обновлён …») ──
UPD_LABEL="$(jq -r '[.[]."обновлено_метка"][0] // empty' "$OUT_DIR/manifest.json")"
if [[ -n "$UPD_LABEL" ]]; then
  ensure_label "$UPD_LABEL" \
    "Дата-время последнего обновления трекера (автоматика issue-trackers.yml)" \
    "1D76DB"
  echo "==> Метка последнего обновления: $UPD_LABEL"
else
  echo "::warning::в manifest.json нет «обновлено_метка» — метка обновления не ставится"
fi

# ── 2. существующие issues с меткой (любого состояния) ──────────────────────
: "${RUNNER_TEMP:=/tmp}"          # локальный запуск без Actions
ISSUES_JSON="$RUNNER_TEMP/labelled_issues.json"
gh issue list --repo "$REPO" --label "$LABEL" --state all \
  --json number,state,title,body --limit 300 > "$ISSUES_JSON"
echo "==> Issues с меткой «$LABEL»: $(jq 'length' "$ISSUES_JSON")"

# ── 3. обход трекеров из manifest.json ──────────────────────────────────────
for N in $(jq -r 'keys[]' "$OUT_DIR/manifest.json" | sort -n); do
  TITLE=$(jq -r --arg n "$N" '.[$n].title' "$OUT_DIR/manifest.json")
  MARKER=$(jq -r --arg n "$N" '.[$n].marker' "$OUT_DIR/manifest.json")
  BODY="$OUT_DIR/tracker-$N.md"

  # 3а. поиск по маркеру в теле, затем по названию
  NUMBER=$(jq -r --arg m "$MARKER" \
    '.[] | select((.body // "") | contains($m)) | .number' "$ISSUES_JSON" | head -1)
  if [[ -z "$NUMBER" ]]; then
    NUMBER=$(jq -r --arg t "$TITLE" \
      '.[] | select((.title // "") == $t) | .number' "$ISSUES_JSON" | head -1)
  fi
  if [[ -z "$NUMBER" ]]; then
    # последняя попытка: маркер в теле любого issue (метку могли снять)
    NUMBER=$(gh issue list --repo "$REPO" --state all \
      --search "\"$MARKER\" in:body" --json number --limit 20 2>/dev/null \
      | jq -r '.[].number' | head -1) || true
  fi

  # 3б. создать / переоткрыть / обновить
  if [[ -z "$NUMBER" ]]; then
    URL=$(gh issue create --repo "$REPO" --title "$TITLE" \
      --body-file "$BODY" --label "$LABEL" 2>&1) || {
      echo "::error::трекер $N ($MARKER) не создан: ${URL:0:300}"
      continue
    }
    NUMBER="${URL##*/}"
    echo "==> Трекер $N ($MARKER): создан issue #$NUMBER — $TITLE"
    if [[ -n "${UPD_LABEL:-}" ]]; then
      refresh_update_label "$NUMBER" "$UPD_LABEL" "трекер обновлён"
    fi
  else
    STATE=$(jq -r --arg n "$NUMBER" '.[] | select(.number == ($n|tonumber)) | .state' \
      "$ISSUES_JSON")
    if [[ "$STATE" == "CLOSED" ]]; then
      gh issue reopen "$NUMBER" --repo "$REPO"
      echo "==> Трекер $N ($MARKER): issue #$NUMBER был закрыт — переоткрыт"
    fi
    gh issue edit "$NUMBER" --repo "$REPO" --add-label "$LABEL" >/dev/null
    CURRENT=$(jq -r --arg n "$NUMBER" \
      '.[] | select(.number == ($n|tonumber)) | .body // ""' "$ISSUES_JSON")
    if [[ "$CURRENT" != "$(cat "$BODY")" ]]; then
      if gh issue edit "$NUMBER" --repo "$REPO" --body-file "$BODY" >/dev/null; then
        echo "==> Трекер $N ($MARKER): issue #$NUMBER обновлён"
      else
        echo "::warning::не удалось обновить тело issue #$NUMBER"
      fi
    else
      echo "==> Трекер $N ($MARKER): issue #$NUMBER уже актуален"
    fi
    # метка даты-времени последнего обновления — на каждом трекере, всегда
    if [[ -n "${UPD_LABEL:-}" ]]; then
      refresh_update_label "$NUMBER" "$UPD_LABEL" "трекер обновлён"
    fi
  fi

  # 3в. закрепить через GraphQL pinIssue (REST-эндпоинта закрепления нет);
  #     «уже закреплён» и лимит (3 pinned issues на репозиторий) — штатно
  NODE_ID=$(gh api "repos/$REPO/issues/$NUMBER" --jq .node_id)
  PIN_RESP=$(gh api graphql \
    -f query='mutation($id: ID!) { pinIssue(input: {issueId: $id}) { issue { number } } }' \
    -f id="$NODE_ID" 2>/dev/null || echo '{}')
  if echo "$PIN_RESP" | jq -e '.data.pinIssue.issue.number' >/dev/null 2>&1; then
    echo "==> Трекер $N: issue #$NUMBER закреплён"
  elif echo "$PIN_RESP" | jq -e '[.errors[]?.message | test("pinned|Maximum"; "i")] | any' >/dev/null 2>&1; then
    echo "==> Трекер $N: issue #$NUMBER уже закреплён либо достигнут лимит закреплений"
  else
    echo "::warning::закрепление issue #$NUMBER: $(echo "$PIN_RESP" | head -c 200)"
  fi
done

echo "==> Готово: трекеров обработано — $(jq 'length' "$OUT_DIR/manifest.json")"

# ── 4. устаревшие метки серии обновления — удалить из репозитория ──
if [[ -n "${UPD_LABEL:-}" ]]; then
  cleanup_update_labels "$UPD_LABEL" "трекер обновлён"
fi
