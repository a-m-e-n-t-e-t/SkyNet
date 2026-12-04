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
# менять), затем — по названию (lib_issues.sh find_issue_number). Issues с
# меткой «трекер» исключены из close-all-issues.yml.
#
# Пробел после маркера (2026-12-04, инцидент): поиск по ПОДСТРОКЕ
# «skynet-tracker:1» совпадал и с «skynet-tracker:11» (jq contains) —
# Трекер 1 находил свежий issue Трекера 11 (#3316) и затирал его тело
# телом Трекера 1; восстановление — только поиском по заголовку. Приём
# sync_dependency_issues.sh («пробел отсекает префиксы», «skynet-dep:КЛЮЧ »):
# маркер передаётся с конечным пробелом — «skynet-tracker:1 » не совпадает
# с «skynet-tracker:11 -->».
#
# Использование: scripts/sync_issue_trackers.sh <каталог_с_tracker-N.md_и_manifest.json>
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
#
# Надёжность метки (инцидент 2026-11-30): метка «трекер» создаётся через
# scripts/lib_labels.sh ensure_label (gh → REST-резерв, без метки скрипт не
# продолжает). Поиск/создание/обновление — общие функции lib_issues.sh
# (унификация с sync_dependency_issues.sh).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib_issues.sh
source "$SCRIPT_DIR/lib_issues.sh"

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
NEUDACHI=0
for N in $(jq -r 'keys[]' "$OUT_DIR/manifest.json" | sort -n); do
  TITLE=$(jq -r --arg n "$N" '.[$n].title' "$OUT_DIR/manifest.json")
  MARKER=$(jq -r --arg n "$N" '.[$n].marker' "$OUT_DIR/manifest.json")
  BODY="$OUT_DIR/tracker-$N.md"

  # создать / переоткрыть / обновить тело; keep-label — метку могли снять.
  # Маркер — с конечным пробелом: «skynet-tracker:1 » не совпадает с
  # «skynet-tracker:11 -->» (пробел отсекает числовые префиксы — приём
  # sync_dependency_issues.sh «skynet-dep:КЛЮЧ »); без него Трекер 1
  # затирал тело свежего issue Трекера 10/11 (подстрока маркера)
  if ! REZ=$(upsert_issue "$ISSUES_JSON" "$BODY" "$MARKER " "$TITLE" \
        "$LABEL" "${UPD_LABEL:-}" "трекер обновлён" "keep-label"); then
    echo "::error::трекер $N ($MARKER) не создан"
    NEUDACHI=$((NEUDACHI + 1))
    continue
  fi
  NUMBER="${REZ##* }"
  echo "$REZ" >&2      # логи upsert_issue (refresh меток) — в журнал

  # закрепить (GraphQL pinIssue; REST-эндпоинта закрепления нет);
  # «уже закреплён» и лимит (3 pinned issues) — штатные исходы (lib_issues.sh)
  pin_issue "$NUMBER"
done

echo "==> Готово: трекеров обработано — $(jq 'length' "$OUT_DIR/manifest.json")"

if [[ "$NEUDACHI" -gt 0 ]]; then
  echo "::error::трекеров не создано: $NEUDACHI — синхронизация завершена с ошибками"
  exit 1
fi

# ── 4. устаревшие метки серии обновления — удалить из репозитория ──
if [[ -n "${UPD_LABEL:-}" ]]; then
  cleanup_update_labels "$UPD_LABEL" "трекер обновлён"
fi
