#!/usr/bin/env bash
# 2026-12-06 (заголовок issue, единый алгоритм 17): upsert_issue обновляет
# и ЗАГОЛОВОК существующего issue (ранее — только тело: заголовок
# оставался от создания; Трекер 12 переименован в «Единый цикл базы»,
# тело обновилось, заголовок — нет).
# lib_issues.sh — общие функции синхронизации issues базы знаний SkyNet.
#
# Потребители: sync_ediny_treker.sh (единый трекер — замена трекеров
# 0–12, ediny-treker.yml) и sync_dependency_issues.sh (задачи взаимосвязей,
# file-dependencies.yml; бывший sync_issue_trackers.sh удалён 2026-12-08).
# Унификация: поиск issue по маркеру (затем по названию, затем по поиску
# GitHub), создание/переоткрытие/обновление тела и метка даты-времени
# последнего обновления — один и тот же блок в обоих скриптах.
#
# Требует: GH_TOKEN, GITHUB_REPOSITORY; источник lib_labels.sh —
# refresh_update_label (метка «… обновлён ГГГГ-ММ-ДД ЧЧ:ММZ»).
# ВЫЗЫВАЮЩИЙ скрипт обязан: source lib_labels.sh ДО подключения этого файла.
#
# Инцидент 2026-11-30: метки создавались с подавлением ошибок — при сбое
# gh label каждое gh issue create валилось «could not add label». Метки
# создаёт ensure_label (lib_labels.sh); здесь — только функции работы
# с issues, отказы не глотаются молча.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=lib_labels.sh
source "$SCRIPT_DIR/lib_labels.sh"

# ── find_issue_number JSON MARKER TITLE [TITLE_FB] ────────────────────────
# Поиск issue по маркеру в теле (заголовок можно менять), затем — по
# названию, в конце — поиск GitHub по маркеру в теле любого issue (метку
# могли снять). Печатает номер или пустую строку; ошибок не порождает.
# TITLE_FB (по умолчанию "1") — разрешить резервный поиск по названию;
# "0" — запретить: у задач-взаимосвязей ОДНОЙ категории заголовки
# совпадают («шаблон изменён — привести карточки типа в соответствие»),
# и резерв склеивал разные задачи в один issue — 6 из 8 задач R7
# не создавались, их тела перезаписывали чужие issues (инцидент
# 2026-12-08; идентичность задачи — маркер skynet-dep: в теле).
find_issue_number() {
  local json="$1" marker="$2" title="$3" title_fb="${4:-1}"
  local number
  number=$(jq -r --arg m "$marker" \
    '.[] | select((.body // "") | contains($m)) | .number' "$json" | head -1)
  if [[ -z "$number" && "$title_fb" == "1" ]]; then
    number=$(jq -r --arg t "$title" \
      '.[] | select((.title // "") == $t) | .number' "$json" | head -1)
  fi
  if [[ -z "$number" ]]; then
    number=$(gh issue list --repo "$GITHUB_REPOSITORY" --state all \
      --search "\"$marker\" in:body" --json number --limit 20 2>/dev/null \
      | jq -r '.[].number' | head -1) || true
  fi
  echo "${number:-}"
}

# ── upsert_issue JSON BODY_FILE MARKER TITLE LABEL UPD_LABEL SERIYA MODE
#        [TITLE_FB] ─────────────────────────────────────────────────────────
# Синхронизация одного issue по маркеру (TITLE_FB → find_issue_number;
# задачи-взаимосвязи передают "0" — коллизия заголовков, инцидент
# 2026-12-08):
#   нет            → создать (тело из BODY_FILE, метка LABEL), закрепить метку
#                   даты-времени;
#   закрыт         → переоткрыть (взаимосвязь всё ещё нарушена / трекер
#                   незакрываемый);
#   открыт         → обновить тело при изменении.
# Аргументы:
#   JSON     — список существующих issues (gh issue list --json …)
#   BODY_FILE, MARKER, TITLE, LABEL — данные issue;
#   UPD_LABEL — метка даты-времени последнего обновления (серия) или «»;
#   SERIYA   — префикс серии метки («трекер обновлён» / «задача обновлена»);
#   MODE     — «keep-label» — всегда возвращать метку LABEL на существующий
#              issue (трекеры: метку могли снять вручную); иначе метка
#              ставится только при создании (задачи).
# Печатает «create|update|fresh НОМЕР» последней строкой (для закрепления
# и логов вызывающего скрипта). Возвращает 1 при отказе создания.
upsert_issue() {
  local json="$1" body_file="$2" marker="$3" title="$4" label="$5"
  local upd_label="$6" series="$7" mode="${8:-}" title_fb="${9:-1}"
  local number state current action

  number=$(find_issue_number "$json" "$marker" "$title" "$title_fb")

  if [[ -z "$number" ]]; then
    local url
    url=$(gh issue create --repo "$GITHUB_REPOSITORY" --title "$title" \
      --body-file "$body_file" --label "$label" 2>&1) || {
      echo "::error::issue не создан «$title»: ${url:0:300}" >&2
      return 1
    }
    number="${url##*/}"
    echo "==> Создан issue #$number: $title" >&2
    if [[ -n "$upd_label" ]]; then
      refresh_update_label "$number" "$upd_label" "$series"
    fi
    echo "create $number"
    return 0
  fi

  state=$(jq -r --arg n "$number" \
    '.[] | select(.number == ($n|tonumber)) | .state' "$json")
  if [[ "$state" == "CLOSED" ]]; then
    gh issue reopen "$number" --repo "$GITHUB_REPOSITORY" >/dev/null 2>&1 \
      || echo "::warning::не удалось переоткрыть issue #$number" >&2
    echo "==> Issue #$number был закрыт — переоткрыт" >&2
  fi

  if [[ "$mode" == "keep-label" ]]; then
    gh issue edit "$number" --repo "$GITHUB_REPOSITORY" \
      --add-label "$label" >/dev/null
  fi

  # заголовок issue тоже синхронизируется (ревизия 2026-12-06, единый
  # алгоритм 17): заголовок менялся (Трекер 12 — «Единый цикл базы»), а
  # upsert обновлял только тело — заголовок оставался от создания
  current_title=$(jq -r --arg n "$number" \
    '.[] | select(.number == ($n|tonumber)) | .title // ""' "$json")
  if [[ -n "$title" && "$current_title" != "$title" ]]; then
    if gh issue edit "$number" --repo "$GITHUB_REPOSITORY" \
        --title "$title" >/dev/null; then
      echo "==> Issue #$number: заголовок обновлён" >&2
    else
      echo "::warning::не удалось обновить заголовок issue #$number" >&2
    fi
  fi

  current=$(jq -r --arg n "$number" \
    '.[] | select(.number == ($n|tonumber)) | .body // ""' "$json")
  if [[ "$current" != "$(cat "$body_file")" ]]; then
    if gh issue edit "$number" --repo "$GITHUB_REPOSITORY" \
        --body-file "$body_file" >/dev/null; then
      action="update"
      echo "==> Issue #$number обновлён" >&2
    else
      echo "::warning::не удалось обновить тело issue #$number" >&2
      action="fresh"
    fi
  else
    action="fresh"
    echo "==> Issue #$number уже актуален" >&2
  fi

  # метка даты-времени последнего обновления — на каждом issue, всегда
  if [[ -n "$upd_label" ]]; then
    refresh_update_label "$number" "$upd_label" "$series"
  fi
  echo "$action $number"
}

# ── pin_issue NUMBER ─────────────────────────────────────────────────────
# Закрепление через GraphQL pinIssue (REST-эндпоинта нет); «уже закреплён»
# и лимит (3 pinned issues на репозиторий) — штатные исходы.
pin_issue() {
  local number="$1" node_id pin_resp
  node_id=$(gh api "repos/$GITHUB_REPOSITORY/issues/$number" --jq .node_id)
  pin_resp=$(gh api graphql \
    -f query='mutation($id: ID!) { pinIssue(input: {issueId: $id}) { issue { number } } }' \
    -f id="$node_id" 2>/dev/null || echo '{}')
  if echo "$pin_resp" | jq -e '.data.pinIssue.issue.number' >/dev/null 2>&1; then
    echo "==> Issue #$number закреплён"
  elif echo "$pin_resp" | jq -e \
      '[.errors[]?.message | test("pinned|Maximum"; "i")] | any' >/dev/null 2>&1; then
    echo "==> Issue #$number уже закреплён либо достигнут лимит закреплений"
  else
    echo "::warning::закрепление issue #$number: $(echo "$pin_resp" | head -c 200)"
  fi
}
