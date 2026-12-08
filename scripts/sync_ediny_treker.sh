#!/usr/bin/env bash
# sync_ediny_treker.sh — синхронизация issue «Единый трекер базы»
# (ЕДИНСТВЕННЫЙ трекер: разделы 0–12 + единый цикл + аудиты).
#
# Директива 2026-12-08: «единый трекер должен был стать заменой
# существующим трекерам а не агрегатором. исправь» — единый трекер
# заменил трекеры 0–12 (их issues закрываются этим скриптом, полные
# данные — разделы файла проблемы/единый_трекер.md):
#   • issue не существует → создать (тело — дайджест из
#     scripts/ediny_treker.py --report), добавить метку «трекер»,
#     закрепить;
#   • issue закрыт → переоткрыть и закрепить (трекер незакрываемый);
#   • issue открыт → обновить тело, закрепить;
#   • открытые issues с маркерами skynet-tracker:0 … skynet-tracker:12
#     (бывшие трекеры) → ЗАКРЫТЬ с комментарием-миграцией: полные данные
#     перенесены в раздел «Трекер N» файла проблемы/единый_трекер.md;
#     актуальный статус — issue «Единый трекер» (skynet-tracker:13).
#     Idempotent: повторный прогон закрывает только открытые.
#
# Тело дайджеста генерируется ЗДЕСЬ (ediny_treker.py --report) во
# временный файл — файл проблемы/единый_трекер.md (полная форма:
# дайджест + полные данные всех разделов 0–12) слишком велик для тела
# issue (лимит GitHub 65536).
#
# Метка даты-времени последнего обновления — серия «трекер обновлён …»
# (устаревшие метки серии удаляются в конце). Маркер передаётся с
# конечным пробелом: «skynet-tracker:13 » — приём lib_issues.sh (пробел
# отсекает числовые префиксы маркеров: «skynet-tracker:1 » не совпадает
# с «skynet-tracker:13 -->»).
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
LABEL_DESC="Единый трекер базы знаний — не закрывать (ediny-treker.yml)"
LABEL_COLOR="5319E7"

MARKER="skynet-tracker:13"
TITLE="Единый трекер — единственный трекер базы: разделы 0–12 (замена трекеров) + единый цикл + аудиты"

# метка времени обновления (UTC)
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

# ── 5. ЗАМЕНА трекеров 0–12: закрыть их открытые issues ──────────────
# Полные данные — разделы «Трекер N» файла проблемы/единый_трекер.md;
# комментарии-миграции ссылаются на единый issue #$NUMBER. Idempotent.
NEUDACHI=0
while IFS=$'\t' read -r N STARYJ; do
  [[ -z "$N" || -z "$STARYJ" ]] && continue
  KOMMENTARIY="Трекер $N заменён единым трекером (директива 2026-12-08: единый трекер — замена, не агрегатор): полные данные этого трекера перенесены в раздел «Трекер $N» файла [проблемы/единый_трекер.md](https://github.com/$REPO/blob/main/проблемы/единый_трекер.md); этот issue больше не ведётся и не обновляется. Актуальный статус базы — issue #$NUMBER «Единый трекер» (маркер skynet-tracker:13, метка «трекер»)."
  if gh issue close "$STARYJ" --repo "$REPO" --comment "$KOMMENTARIY"; then
    echo "==> Трекер $N заменён: issue #$STARYJ закрыт (данные — раздел «Трекер $N» единого трекера)"
  else
    echo "::error::не удалось закрыть issue #$STARYJ (трекер $N — заменён единым)"
    NEUDACHI=$((NEUDACHI + 1))
  fi
done < <(jq -r '
  # маркеры skynet-tracker:0 … skynet-tracker:12 в телах ОТКРЫТЫХ issues
  # («skynet-tracker:1 -->» не матчится с «skynet-tracker:11 -->»;
  # единый трекер :13 не входит в диапазон 0–12)
  .[] | select(.state == "OPEN")
  | .number as $n | (.body // "") as $b
  | (range(0; 13) | tostring) as $m
  | select($b | contains("skynet-tracker:" + $m + " -->"))
  | [ $m, ($n | tostring) ]
  | @tsv' "$ISSUES_JSON" | sort -u)

# ── 6. устаревшие метки серии обновления — удалить ────────────────────
cleanup_update_labels "$UPD_LABEL" "трекер обновлён"

if [[ "$NEUDACHI" -gt 0 ]]; then
  echo "::error::незакрытых замещённых трекеров: $NEUDACHI — синхронизация завершена с ошибками"
  exit 1
fi

echo "==> Единый трекер синхронизирован: issue #$NUMBER ($MARKER)"
