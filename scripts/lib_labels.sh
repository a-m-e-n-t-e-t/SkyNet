#!/usr/bin/env bash
# Общая библиотека меток для sync-скриптов (sync_dependency_issues.sh,
# sync_issue_trackers.sh). Источник: инцидент 2026-11-30 — `gh label create`
# в Actions падал (ошибка глоталась `2>/dev/null || true`), метка «взаимосвязь»
# не создавалась, из-за чего `gh issue create --label` валил шаг синхронизации
# и задачи-issues не создавались вовсе.
#
# ensure_label <имя> <описание> <цвет>
#   Надёжное доведение метки до существования, без молчаливых отказов:
#     1. gh label create      — обычный путь;
#     2. gh label edit        — метка уже есть (обновить описание/цвет);
#     3. REST POST (curl)     — резерв, если подкоманда gh сломана;
#     4. REST PATCH (curl)    — резерв для существующей метки;
#     5. контрольный список   — метка есть, хотя все правки недоступны.
#   Ни один отказ не глотается молча: при полной недоступности — ::error
#   и код 1 (скрипт обязан упасть, а не продолжать без метки).
#
# Окружение: GH_TOKEN, GITHUB_REPOSITORY (в Actions задаются автоматически).
# Источник для сорса: "$(dirname "${BASH_SOURCE[0]}")/lib_labels.sh"
set -euo pipefail

ensure_label() {
  local name="$1" desc="$2" color="$3"
  local out tmp enc code
  tmp="$(mktemp)"; trap 'rm -f "$tmp"' RETURN

  if out="$(gh label create "$name" --repo "$GITHUB_REPOSITORY" \
             --description "$desc" --color "$color" 2>&1)"; then
    echo "==> Метка «$name» создана"
    return 0
  fi
  if out="$(gh label edit "$name" --repo "$GITHUB_REPOSITORY" \
             --description "$desc" --color "$color" 2>&1)"; then
    echo "==> Метка «$name» существует — описание/цвет обновлены"
    return 0
  fi
  # ── резервы: REST напрямую (подкоманды gh бывают недоступны) ──
  code="$(curl -sS -o "$tmp" -w '%{http_code}' -X POST \
    -H "Authorization: Bearer $GH_TOKEN" \
    -H "Accept: application/vnd.github+json" \
    -H "Content-Type: application/json" \
    --data "$(jq -n --arg n "$name" --arg d "$desc" --arg c "$color" \
             '{name:$n, description:$d, color:$c}')" \
    "https://api.github.com/repos/$GITHUB_REPOSITORY/labels" 2>&1 || true)"
  if [[ "$code" == "201" ]]; then
    echo "==> Метка «$name» создана через REST (gh label недоступен)"
    return 0
  fi
  enc="$(jq -rn --arg n "$name" '$n | @uri')"
  code="$(curl -sS -o "$tmp" -w '%{http_code}' -X PATCH \
    -H "Authorization: Bearer $GH_TOKEN" \
    -H "Accept: application/vnd.github+json" \
    -H "Content-Type: application/json" \
    --data "$(jq -n --arg d "$desc" --arg c "$color" \
             '{description:$d, color:$c}')" \
    "https://api.github.com/repos/$GITHUB_REPOSITORY/labels/$enc" 2>&1 || true)"
  if [[ "$code" == "200" ]]; then
    echo "==> Метка «$name» существует — REST-обновление описания/цвета"
    return 0
  fi
  # ── контрольный список: возможно, метка уже есть, но правки недоступны ──
  if curl -sS -H "Authorization: Bearer $GH_TOKEN" \
       -H "Accept: application/vnd.github+json" \
       "https://api.github.com/repos/$GITHUB_REPOSITORY/labels/$enc" \
       -o "$tmp" 2>/dev/null && jq -e --arg n "$name" \
       'has("id") and (.name == $n)' "$tmp" >/dev/null 2>&1; then
    echo "==> Метка «$name» существует (правки описания недоступны — оставляем)"
    return 0
  fi
  echo "::error::метка «$name» не создаётся ни одним способом:" \
       "${out:0:300}; REST POST=$code; ответ REST: $(head -c 400 "$tmp")"
  return 1
}
