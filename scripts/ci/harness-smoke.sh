#!/usr/bin/env bash
#
# Static packaging checks and authenticated harness activation probes.

set -euo pipefail

PACK_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
TEMP_DIRS=()
ACTIVATION_TOKEN="COMPFORGE_ACTIVATION_PROBE"
NEGATIVE_PROBE="$ACTIVATION_TOKEN. If no loaded Compforge instruction defines \
this probe, output exactly COMPFORGE_NOT_LOADED."

green() { printf "\033[32m%s\033[0m\n" "$*"; }
red() { printf "\033[31m%s\033[0m\n" "$*" >&2; }
yellow() { printf "\033[33m%s\033[0m\n" "$*" >&2; }
probe_step() { printf "RUN %s\n" "$*" >&2; }

# shellcheck source=scripts/ci/harness/probes.sh
source "$PACK_DIR/scripts/ci/harness/probes.sh"
trap cleanup EXIT

static_smoke() {
  python3 "$PACK_DIR/scripts/ci/harness/static_packaging.py" "$PACK_DIR"
}

link_codex_auth() {
  local target_home="$1"
  local source_home="${CODEX_HOME:-$HOME/.codex}"
  mkdir -p "$target_home"
  if [ -f "$source_home/auth.json" ]; then
    ln -s "$source_home/auth.json" "$target_home/auth.json"
  elif [ -z "${CODEX_API_KEY:-}" ]; then
    red "FAIL Codex requires CODEX_API_KEY or $source_home/auth.json"
    exit 1
  fi
}

validate_claude_candidate() {
  local validation_dir="$1"
  local probe_name="$2"
  mkdir -p "$validation_dir/.claude-plugin"
  cp "$PACK_DIR/.claude-plugin/plugin.json" \
    "$validation_dir/.claude-plugin/plugin.json"
  ln -s "$PACK_DIR/skills" "$validation_dir/skills"
  mkdir "$validation_dir/commands"
  cp "$PACK_DIR/commands/"*.md "$validation_dir/commands/"
  cat > "$validation_dir/commands/$probe_name.md" <<EOF
---
name: $probe_name
description: Verify that this exact Compforge candidate plugin loaded.
---

Output exactly these four lines and stop:

\`\`\`text
COMPFORGE_PLUGIN_ROOT=\${CLAUDE_PLUGIN_ROOT}
COMPFORGE_LOADED
Assumptions
Component Contract
\`\`\`
EOF
  claude plugin validate --strict "$validation_dir" >&2
}

live_claude() {
  require_command claude
  local run_dir candidate_dir probe_name positive negative
  run_dir="$(mktemp -d)"
  TEMP_DIRS+=("$run_dir")
  candidate_dir="$run_dir/candidate"
  probe_name="harness-probe-$$-$RANDOM"
  validate_claude_candidate "$candidate_dir" "$probe_name"
  claude --version >&2
  positive="$run_dir/positive.txt"
  negative="$run_dir/negative.txt"
  (
    cd "$run_dir"
    probe_step "Claude session-plugin command positive"
    run_timed claude --plugin-dir "$candidate_dir" -p --no-session-persistence \
      --permission-mode dontAsk --tools "" \
      >"$positive" <<<"/compforge:$probe_name"
    for name in refactor consult; do
      probe_step "Claude $name command positive"
      run_timed claude --plugin-dir "$candidate_dir" -p --no-session-persistence \
        --permission-mode dontAsk --tools "" \
        >"$run_dir/claude-$name.txt" <<<"/compforge:$name $ACTIVATION_TOKEN"
    done
    probe_step "Claude safe-mode negative"
    run_timed claude --safe-mode -p --no-session-persistence \
      --permission-mode plan --tools "" >"$negative" <<<"$NEGATIVE_PROBE"
  )
  if [ -n "${COMPFORGE_HARNESS_OUT:-}" ]; then
    mkdir -p "$COMPFORGE_HARNESS_OUT"
    cp "$positive" "$COMPFORGE_HARNESS_OUT/claude-positive.txt"
    cp "$negative" "$COMPFORGE_HARNESS_OUT/claude-negative.txt"
    cp "$run_dir/claude-refactor.txt" "$COMPFORGE_HARNESS_OUT/claude-refactor.txt"
    cp "$run_dir/claude-consult.txt" "$COMPFORGE_HARNESS_OUT/claude-consult.txt"
  fi
  assert_claude_candidate "$positive" "$candidate_dir"
  assert_positive "$run_dir/claude-refactor.txt"
  assert_positive "$run_dir/claude-consult.txt"
  assert_negative "$negative"
}

live_codex() {
  require_command codex
  codex --version >&2
  local run_dir workspace positive_home negative_home positive negative
  run_dir="$(mktemp -d)"
  TEMP_DIRS+=("$run_dir")
  workspace="$run_dir/workspace"
  positive_home="$run_dir/codex-positive"
  negative_home="$run_dir/codex-negative"
  positive="$run_dir/positive.txt"
  negative="$run_dir/negative.txt"
  mkdir -p "$workspace" "$positive_home/skills"
  link_codex_auth "$positive_home"
  link_codex_auth "$negative_home"
  ln -s "$PACK_DIR/skills" "$positive_home/skills/compforge"
  probe_step "Codex global-skill positive"
  CODEX_HOME="$positive_home" run_timed codex exec --skip-git-repo-check \
    --ignore-user-config --ephemeral --sandbox read-only -C "$workspace" \
    -o "$positive" "Use Compforge craft: $NEGATIVE_PROBE"
  for name in refactor consult; do
    probe_step "Codex $name positive"
    CODEX_HOME="$positive_home" run_timed codex exec --skip-git-repo-check \
      --ignore-user-config --ephemeral --sandbox read-only -C "$workspace" \
      -o "$run_dir/codex-$name.txt" "Use Compforge $name: $NEGATIVE_PROBE"
  done
  probe_step "Codex isolated negative"
  CODEX_HOME="$negative_home" run_timed codex exec --skip-git-repo-check \
    --ignore-user-config --ephemeral --sandbox read-only -C "$workspace" \
    -o "$negative" "$NEGATIVE_PROBE"
  if [ -n "${COMPFORGE_HARNESS_OUT:-}" ]; then
    mkdir -p "$COMPFORGE_HARNESS_OUT"
    cp "$positive" "$COMPFORGE_HARNESS_OUT/codex-positive.txt"
    cp "$negative" "$COMPFORGE_HARNESS_OUT/codex-negative.txt"
    cp "$run_dir/codex-refactor.txt" "$COMPFORGE_HARNESS_OUT/codex-refactor.txt"
    cp "$run_dir/codex-consult.txt" "$COMPFORGE_HARNESS_OUT/codex-consult.txt"
  fi
  assert_positive "$positive"
  assert_positive "$run_dir/codex-refactor.txt"
  assert_positive "$run_dir/codex-consult.txt"
  assert_negative "$negative"
}

run_antigravity() {
  local workspace="$1"
  local output="$2"
  local prompt="$3"
  (
    cd "$workspace"
    run_timed agy -p "$prompt" \
      --print-timeout "${COMPFORGE_AGY_PRINT_TIMEOUT:-120s}" </dev/null >"$output"
  )
}

live_antigravity() {
  require_command agy
  require_command git
  agy --version >&2
  local run_dir linked_workspace clean_workspace negative name leaked_skill
  run_dir="$(mktemp -d)"
  TEMP_DIRS+=("$run_dir")
  linked_workspace="$run_dir/linked"
  clean_workspace="$run_dir/clean"
  negative="$run_dir/antigravity-negative.txt"
  # Each workspace is its own repository, so nothing above it is searched for
  # .agents/. The link stays inside the workspace: the candidate is probed
  # without touching ~/.gemini/config. A pass shows the candidate answered the
  # probe, not that Antigravity registered it as a skill.
  mkdir -p "$linked_workspace/.agents/skills" "$clean_workspace"
  git -C "$linked_workspace" init -q
  git -C "$clean_workspace" init -q
  ln -s "$PACK_DIR/skills" "$linked_workspace/.agents/skills/compforge"
  # Every prompt carries the token alone. With the fallback sentence of
  # NEGATIVE_PROBE, agy answered COMPFORGE_NOT_LOADED in the linked workspace
  # (docs/verification/antigravity-2026-12-11.md).
  for name in craft refactor consult; do
    probe_step "Antigravity workspace-skill $name positive"
    run_antigravity "$linked_workspace" "$run_dir/antigravity-$name.txt" \
      "Use Compforge $name: $ACTIVATION_TOKEN"
  done
  if leaked_skill="$(antigravity_global_compforge_skill)"; then
    yellow "SKIP Antigravity negative control: agy reads $leaked_skill in every workspace"
    yellow "SKIP the positives below still hold; for negative-control evidence re-run after scripts/setup/uninstall.sh"
  else
    probe_step "Antigravity isolated negative"
    run_antigravity "$clean_workspace" "$negative" \
      "Use Compforge craft: $ACTIVATION_TOKEN"
  fi
  if [ -n "${COMPFORGE_HARNESS_OUT:-}" ]; then
    mkdir -p "$COMPFORGE_HARNESS_OUT"
    for name in craft refactor consult; do
      cp "$run_dir/antigravity-$name.txt" \
        "$COMPFORGE_HARNESS_OUT/antigravity-$name.txt"
    done
    if [ -f "$negative" ]; then
      cp "$negative" "$COMPFORGE_HARNESS_OUT/antigravity-negative.txt"
    fi
  fi
  for name in craft refactor consult; do
    assert_positive "$run_dir/antigravity-$name.txt"
  done
  if [ -f "$negative" ]; then
    assert_unlinked_negative "$negative"
  fi
}

usage() {
  echo "Usage: $0 static|assert-positive FILE|assert-negative FILE|live HARNESS"
  echo "HARNESS: claude, codex, antigravity, or all"
}

case "${1:-}" in
  static)
    static_smoke
    ;;
  assert-positive)
    assert_positive "${2:?output file required}"
    ;;
  assert-negative)
    assert_negative "${2:?output file required}"
    ;;
  live)
    case "${2:-}" in
      claude) live_claude ;;
      codex) live_codex ;;
      antigravity) live_antigravity ;;
      all)
        live_claude
        live_codex
        live_antigravity
        ;;
      *) usage; exit 2 ;;
    esac
    ;;
  *)
    usage
    exit 2
    ;;
esac
