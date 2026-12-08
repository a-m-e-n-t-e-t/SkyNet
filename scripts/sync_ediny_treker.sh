#!/usr/bin/env bash
# sync_ediny_treker.sh — синхронизация issue «Единый трекер базы»
# (консолидированный статус: трекеры 0–12 + единый цикл + аудиты).
#
# По образцу sync_issue_trackers.sh (унификация — общие функции
# lib_issues.sh/lib_labels.sh), но ОДИН трекер с маркером
# «skynet-tracker:13»:
#   • issue не существует → создать (тело — дайджест из
#     scripts/ediny_treker.py --report), добавить метку «трекер»,
#     закрепить;
#   • issue закрыт → переоткрыть и закрепить (трекер незакрываемый);
#   • issue открыт → обновить тело, закрепить.
#
# Тело дайджеста генерируется ЗДЕСЬ (ediny_treker.py --report) во
# временный файл — файл проблемы/единый_трекер.md (полная форма с
# выжимками) слишком велик для тела issue (лимит GitHub 65536).
#
# Метка даты-времени последнего обновления — серия «трекер обновлён …»,
# как у трекеров 0–12 (устаревшие метки серии удаляются в конце).
# Маркер передаётся с конечным пробелом: «skynet-tracker:13 » —
# приём lib_issues.sh (пробел отсекает числовые префиксы маркеров).
#
# Использование: scripts/sync_ediny_treker.sh [корень_базы]
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib_issues.sh
source "$SCRIPT_DIR/lib_issues.sh"

KOREN="${1:-$(cd "$SCRIPT_DIR/.." && pwd)}"
REPO="${GITHUB_REPOSITORY:?нужен GITHUB_REPOSITORY}"
LABEL="трекер"
LABEL_DESC="Постоянные трекеры базы знаний — не закрывать (issue-trackers.yml)"
LABEL_COLOR="5319E7"

MARKER="skynet-tracker:13"
TITLE="Единый трекер — консолидированный статус базы: трекеры 0–12 + единый цикл + аудиты"

# метка времени обновления — как у трекеров 0–12 (UTC)
UPD_LABEL="трекер обновлён $(date -u +%Y-%m-%d\ %H:%MZ)"

echo "==> Репозиторий: $REPO; корень базы: $KOREN"

# ── 1. метки (без метки создание issue падает — инцидент 2026-11-30) ──
ensure_label "$LABEL" "$LABEL_DESC" "$LABEL_COLOR"
ensure_label "$UPD_LABEL" \
  "Дата-время последнего обновления трекера (автоматика ediny-treker.yml)" \
  "1D76DB"
echo "==> Метка последнего обновления: $UPD_LABEL"

# ── 2. дайджест тела issue (полная форма не влезает в лимит GitHub) ──
: "${RUNNER_TEMP:=/tmp}"
BODY="$RUNNER_TEMP/ediny_treker_issue.md"
python3 "$SCRIPT_DIR/ediny_treker.py" --report > "$BODY"
echo "==> Дайджест единого трекера: $(wc -c < "$BODY") байт"

# ── 3. существующие issues с меткой (любого состояния) ──────────────
ISSUES_JSON="$RUNNER_TEMP/labelled_issues_ediny.json"
gh issue list --repo "$REPO" --label "$LABEL" --state all \
  --json number,state,title,body --limit 300 > "$ISSUES_JSON"
echo "==> Issues с меткой «$LABEL»: $(jq 'length' "$ISSUES_JSON")"

# ── 4. создать / переоткрыть / обновить; keep-label — метку могли снять ──
REZ=$(upsert_issue "$ISSUES_JSON" "$BODY" "$MARKER " "$TITLE" \
      "$LABEL" "$UPD_LABEL" "трекер обновлён" "keep-label")
NUMBER="${REZ##* }"
echo "$REZ" >&2

# закрепить (лимит 3 pinned issues — штатный исход, lib_issues.sh)
pin_issue "$NUMBER"

# ── 5. устаревшие метки серии обновления — удалить ────────────────────
cleanup_update_labels "$UPD_LABEL" "трекер обновлён"

echo "==> Единый трекер синхронизирован: issue #$NUMBER ($MARKER)"
