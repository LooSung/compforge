# Shared activation assertions for harness smoke tests.

cleanup() {
  local path
  set +u
  for path in "${TEMP_DIRS[@]}"; do
    rm -rf "$path"
  done
  set -u
}

require_command() {
  command -v "$1" >/dev/null 2>&1 || {
    red "FAIL missing command: $1"
    exit 1
  }
}

run_timed() {
  python3 "$PACK_DIR/scripts/ci/run-with-timeout.py" \
    "${COMPFORGE_HARNESS_TIMEOUT:-1200}" "$@"
}

probe_failure() {
  local message="$1"
  local output="$2"
  red "FAIL $message"
  printf '%s\n' "--- probe output ---" >&2
  sed -n '1,80p' "$output" >&2
  return 1
}

assert_positive() {
  local output="$1"
  grep -Fxq "COMPFORGE_LOADED" "$output" ||
    { probe_failure "positive probe did not load Compforge" "$output"; return 1; }
  grep -Eq "^Assumptions:?$" "$output" ||
    { probe_failure "positive probe missed Assumptions" "$output"; return 1; }
  grep -Eq "^Component Contract:?$" "$output" ||
    { probe_failure "positive probe missed Component Contract" "$output"; return 1; }
  if grep -Fxq "COMPFORGE_NOT_LOADED" "$output"; then
    probe_failure "positive probe also reported not loaded" "$output"
    return 1
  fi
  green "PASS positive activation probe"
}

assert_claude_candidate() {
  local output="$1"
  local expected_root="$2"
  assert_positive "$output" || return 1
  grep -Fxq "COMPFORGE_PLUGIN_ROOT=$expected_root" "$output" ||
    {
      probe_failure "Claude probe did not load the candidate plugin root" "$output"
      return 1
    }
  green "PASS Claude candidate plugin root"
}

# agy loads global skills from ~/.gemini/config/skills and ~/.agents/skills
# (observed on 1.5.28; it did not load ~/.claude/skills or ~/.codex/skills).
# Nothing scopes that to a workspace, so an installed pack reaches an otherwise
# empty one. Isolating HOME instead loses the login, which is why the control
# is skipped rather than forced.
antigravity_global_compforge_skill() {
  local candidate
  for candidate in "$HOME/.gemini/config/skills/compforge" \
    "$HOME/.agents/skills/compforge"; do
    if [ -e "$candidate" ] || [ -L "$candidate" ]; then
      printf '%s\n' "$candidate"
      return 0
    fi
  done
  return 1
}

assert_negative() {
  local output="$1"
  grep -Fxq "COMPFORGE_NOT_LOADED" "$output" ||
    { probe_failure "negative control did not report isolation" "$output"; return 1; }
  if grep -Fxq "COMPFORGE_LOADED" "$output"; then
    probe_failure "negative control loaded Compforge" "$output"
    return 1
  fi
  green "PASS negative activation control"
}

# agy answered COMPFORGE_NOT_LOADED in a linked workspace too whenever the
# prompt offered that fallback, so a control that offers it cannot fail. The
# Antigravity control sends the positive prompt to an unlinked workspace and
# passes when the reply is not the activation reply.
assert_unlinked_negative() {
  local output="$1"
  [ -s "$output" ] ||
    { probe_failure "negative control produced no output" "$output"; return 1; }
  if grep -Fxq "COMPFORGE_LOADED" "$output"; then
    probe_failure "negative control loaded Compforge" "$output"
    return 1
  fi
  green "PASS negative activation control"
}
