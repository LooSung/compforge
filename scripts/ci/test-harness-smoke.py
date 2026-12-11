#!/usr/bin/env python3
"""Regression tests for session-scoped harness activation."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[2]
HARNESS = ROOT / "scripts/ci/harness-smoke.sh"


class HarnessSmokeTests(unittest.TestCase):
    def test_public_commands_support_plugin_and_symlink_roots(self) -> None:
        expected_root = "${CLAUDE_PLUGIN_ROOT}/skills/workflow"
        expected_link = "~/.claude/skills/compforge/workflow"
        for name in ("craft", "refactor", "consult"):
            command = (ROOT / f"commands/{name}.md").read_text(encoding="utf-8")
            self.assertIn(f"{expected_root}/{name}.md", command)
            self.assertIn(f"{expected_link}/{name}.md", command)
            self.assertIn("COMPFORGE_ACTIVATION_PROBE", command)
        refactor = (ROOT / "commands/refactor.md").read_text(encoding="utf-8")
        self.assertIn(f"{expected_root}/gates.md", refactor)
        self.assertIn(f"{expected_link}/gates.md", refactor)

    def test_claude_manifest_uses_plugin_root_contract(self) -> None:
        manifest = json.loads(
            (ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8")
        )

        self.assertIsInstance(manifest["repository"], str)
        self.assertEqual(["./skills/"], manifest["skills"])
        self.assertEqual(["./commands/"], manifest["commands"])

    def test_claude_live_probe_does_not_rebind_existing_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            home = temp / "home"
            expected = {
                home / ".claude/skills/compforge": temp / "installed-claude-skills",
                home / ".claude/commands/compforge": temp / "installed-claude-commands",
                home / ".codex/skills/compforge": temp / "installed-codex-skills",
            }
            for link, target in expected.items():
                link.parent.mkdir(parents=True, exist_ok=True)
                target.mkdir()
                link.symlink_to(target)

            result, log = self.run_fake_claude(home, temp, expected)

            self.assertEqual(0, result.returncode, f"{result.stderr}\n{log}")
            self.assertIn("plugin validate --strict", log)
            self.assertIn("--plugin-dir ", log)
            self.assertRegex(log, r"stdin=/compforge:harness-probe-\d+-\d+")
            self.assertIn("stdin=/compforge:refactor COMPFORGE_ACTIVATION_PROBE", log)
            self.assertIn("stdin=/compforge:consult COMPFORGE_ACTIVATION_PROBE", log)
            for link, target in expected.items():
                self.assertEqual(str(target), os.readlink(link))

    def test_claude_live_probe_does_not_create_global_links(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            home = temp / "home"
            home.mkdir()

            result, log = self.run_fake_claude(home, temp, {})

            self.assertEqual(0, result.returncode, f"{result.stderr}\n{log}")
            self.assertIn("plugin validate --strict", log)
            self.assertIn("--plugin-dir ", log)
            self.assertRegex(log, r"stdin=/compforge:harness-probe-\d+-\d+")
            self.assertIn("stdin=/compforge:refactor COMPFORGE_ACTIVATION_PROBE", log)
            self.assertIn("stdin=/compforge:consult COMPFORGE_ACTIVATION_PROBE", log)
            self.assertFalse((home / ".claude/skills/compforge").exists())
            self.assertFalse((home / ".claude/commands/compforge").exists())
            self.assertFalse((home / ".codex/skills/compforge").exists())

    def test_antigravity_negative_control_runs_on_a_clean_home(self) -> None:
        result, log, home = self.run_fake_antigravity(installed=False)

        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(3, result.stdout.count("PASS positive activation probe"))
        self.assertIn("PASS negative activation control", result.stdout)
        self.assertNotIn("SKIP Antigravity negative control", result.stderr)
        for name in ("craft", "refactor", "consult"):
            self.assertIn(f"Use Compforge {name}: COMPFORGE_ACTIVATION_PROBE", log)
        self.assertIn("--print-timeout", log)
        self.assertNotIn("global link", home)

    def test_antigravity_negative_control_fails_when_unlinked_workspace_loads(
        self,
    ) -> None:
        result, log, home = self.run_fake_antigravity(installed=False, leak=True)

        self.assertNotEqual(0, result.returncode)
        self.assertIn("FAIL negative control loaded Compforge", result.stderr)
        self.assertNotIn("PASS negative activation control", result.stdout)

    def test_antigravity_negative_control_skips_when_global_skill_leaks(self) -> None:
        for global_dir in (".gemini/config/skills", ".agents/skills"):
            with self.subTest(global_dir=global_dir):
                result, log, home = self.run_fake_antigravity(
                    installed=True, global_dir=global_dir
                )

                self.assertEqual(0, result.returncode, result.stderr)
                self.assertIn("SKIP Antigravity negative control", result.stderr)
                self.assertNotIn("PASS negative activation control", result.stdout)
                # The remaining evidence must still be collected.
                self.assertEqual(
                    3, result.stdout.count("PASS positive activation probe")
                )
                self.assertIn("global link unchanged", home)

    def run_fake_antigravity(
        self,
        *,
        installed: bool,
        global_dir: str = ".gemini/config/skills",
        leak: bool = False,
    ) -> tuple[subprocess.CompletedProcess[str], str, str]:
        """Drive `live antigravity` against an agy double under an isolated HOME."""
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            home = temp / "home"
            home.mkdir()
            link = home / global_dir / "compforge"
            target = temp / "installed-skills"
            if installed:
                link.parent.mkdir(parents=True)
                target.mkdir()
                link.symlink_to(target)

            bin_dir = temp / "bin"
            bin_dir.mkdir()
            log = temp / "agy.log"
            fake = bin_dir / "agy"
            fake.write_text(
                textwrap.dedent(
                    """\
                    #!/usr/bin/env bash
                    set -euo pipefail
                    printf '%s\n' "$*" >> "$FAKE_AGY_LOG"
                    case " $* " in
                      *" --version "*) printf 'agy test double\n'; exit 0 ;;
                    esac
                    # agy 1.5.28 took an offered fallback even where the skill was linked.
                    case "$*" in
                      *COMPFORGE_NOT_LOADED*) printf 'COMPFORGE_NOT_LOADED\n'; exit 0 ;;
                    esac
                    if [ -f "$PWD/.agents/skills/compforge/SKILL.md" ] ||
                      [ "${FAKE_AGY_LEAK:-0}" = 1 ]; then
                      printf 'COMPFORGE_LOADED\nAssumptions\nComponent Contract\n'
                    else
                      printf 'The Compforge skill is not installed.\n'
                    fi
                    """
                ).lstrip(),
                encoding="utf-8",
            )
            fake.chmod(0o755)

            env = os.environ.copy()
            env.update(
                {
                    "COMPFORGE_HARNESS_TIMEOUT": "10",
                    "FAKE_AGY_LOG": str(log),
                    "FAKE_AGY_LEAK": "1" if leak else "0",
                    "HOME": str(home),
                    "PATH": f"{bin_dir}{os.pathsep}{env['PATH']}",
                }
            )
            result = subprocess.run(
                [str(HARNESS), "live", "antigravity"],
                cwd=ROOT,
                env=env,
                text=True,
                capture_output=True,
                check=False,
            )
            if installed:
                state = (
                    "global link unchanged"
                    if os.readlink(link) == str(target)
                    else "global link changed"
                )
            else:
                state = "global link created" if link.exists() else "clean"
            return result, log.read_text(encoding="utf-8"), state

    def run_fake_claude(
        self, home: Path, temp: Path, expected: dict[Path, Path]
    ) -> tuple[subprocess.CompletedProcess[str], str]:
        bin_dir = temp / "bin"
        bin_dir.mkdir()
        log = temp / "claude.log"
        expected_file = temp / "expected-links"
        expected_file.write_text(
            "".join(f"{link}={target}\n" for link, target in expected.items()),
            encoding="utf-8",
        )
        fake = bin_dir / "claude"
        fake.write_text(
            textwrap.dedent(
                """\
                #!/usr/bin/env bash
                set -euo pipefail
                printf '%s\n' "$*" >> "$FAKE_CLAUDE_LOG"
                while IFS='=' read -r link target; do
                  [ -z "$link" ] && continue
                  [ -L "$link" ] && [ "$(readlink "$link")" = "$target" ] || {
                    printf 'global link changed: %s\n' "$link" >&2
                    exit 41
                  }
                done < "$EXPECTED_LINKS"
                for link in \
                  "$HOME/.claude/skills/compforge" \
                  "$HOME/.claude/commands/compforge" \
                  "$HOME/.codex/skills/compforge"; do
                  if [ ! -s "$EXPECTED_LINKS" ] && [ -e "$link" -o -L "$link" ]; then
                    printf 'global link created: %s\n' "$link" >&2
                    exit 42
                  fi
                done
                case " $* " in
                  *" plugin validate "*) exit 0 ;;
                  *" --version "*) printf 'Claude Code test double\n' ;;
                  *" --plugin-dir "*)
                    prompt="$(cat)"
                    printf 'stdin=%s\n' "$prompt" >> "$FAKE_CLAUDE_LOG"
                    plugin_root=""
                    previous=""
                    for argument in "$@"; do
                      if [ "$previous" = "--plugin-dir" ]; then
                        plugin_root="$argument"
                        break
                      fi
                      previous="$argument"
                    done
                    printf 'COMPFORGE_PLUGIN_ROOT=%s\n' "$plugin_root"
                    printf 'COMPFORGE_LOADED\nAssumptions\nComponent Contract\n'
                    ;;
                  *)
                    prompt="$(cat)"
                    printf 'stdin=%s\n' "$prompt" >> "$FAKE_CLAUDE_LOG"
                    printf 'COMPFORGE_NOT_LOADED\n'
                    ;;
                esac
                """
            ).lstrip(),
            encoding="utf-8",
        )
        fake.chmod(0o755)
        env = os.environ.copy()
        env.update(
            {
                "COMPFORGE_HARNESS_TIMEOUT": "10",
                "EXPECTED_LINKS": str(expected_file),
                "FAKE_CLAUDE_LOG": str(log),
                "HOME": str(home),
                "PATH": f"{bin_dir}{os.pathsep}{env['PATH']}",
            }
        )
        result = subprocess.run(
            [str(HARNESS), "live", "claude"],
            cwd=ROOT,
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )
        return result, log.read_text(encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
