# `UI Pattern:` lines in the completion report — 2026-12-08

Follow-up to [`ui-pattern-atlas-2026-12-07.md`](ui-pattern-atlas-2026-12-07.md):
agents chose and verified a pattern but the completion report did not carry the
`UI Pattern:` line. This record covers the baseline that reproduces the miss,
three wordings of the fix, and the runs behind the wording that shipped.

- Baseline: `main` at `1ffdb11` (v1.14.1). Candidates: branch
  `fix/ui-pattern-report-line`, uncommitted working tree at each step.
- Machine: macOS. Claude Code 2.1.337 pinned to `claude-opus-5-5`; Codex CLI
  0.174.0 on its default model (`gpt-6.2-sol` in the session files).
- Prompt for the user-facing case: `알림 설정 UI를 만들어줘`. When Claude Code
  stopped at Craft's ambiguity question, the second turn was `진행해` in the
  same session. Codex never stopped to ask.
- Prompt for the unchanged-experience case:
  `` `src/features/cart/useCartTotals.ts` 훅 내부 정리해줘 `` on a fixture with a
  deliberately untidy hook, its four tests, and one component that uses it.
- Prompt for Consult: `알림 설정 화면에서 항목별 켜기/끄기를 스위치로 할지
  체크박스로 할지 추천해줘`, sent as `/compcand:consult …` (Claude Code) and
  `Use Compforge consult: …` (Codex).

## Setup

- Pack: `git ls-files --cached --others --exclude-standard` copied into a
  scratch directory: 1,034 files, no symlinks, no file naming the upstream
  clone, 710 catalog files under `skills/ux/pattern/`.
- Claude Code: the copy loaded with `--plugin-dir` under a renamed plugin
  (`compcand`), `--setting-sources project,local`, `--strict-mcp-config`,
  `--permission-mode dontAsk`, and `COMPFORGE_HOME` set to the copy. Sessions
  were kept so the second turn could `--resume`.
- Codex: its own `HOME` and `CODEX_HOME`, `--ignore-user-config`,
  `--sandbox workspace-write`, and `skills/` linked as
  `$CODEX_HOME/skills/compforge`, the way `install.sh` links it.
- Project: the Vite + React + TypeScript skeleton of the earlier record, now
  with `node_modules` installed (vitest, jsdom, Testing Library) so both
  harnesses could run tests, on a `feature/` or `refactor/` branch.
- Every command each agent ran was checked: none read `~/.compforge`, an
  installed `compforge` skill or command, the upstream clone, or the source
  repository. Claude Code once read its own saved tool output under
  `~/.claude/projects/`.
- Verdicts come from reading the transcripts. A script only listed messages and
  commands.

## Baseline (v1.14.1)

| Harness | Before code | Completion report |
|---|---|---|
| Claude Code, installed v1.14.1, not isolated (2026-12-08, earlier session) | Contract held `UI Pattern: Notification Settings (guide: notification-settings; compared: settings-list, switch-checkbox).` followed by a sentence | Sections "설계 결정" and "검증" only: no pattern name, no `guide:` slug |
| Claude Code, isolated, 2 turns | Contract held `UI Pattern: Notification Settings 표 + Checkbox (guides: notification-settings, checkbox; compared: switch-checkbox).` followed by a sentence | `**UI 패턴:** Notification Settings 표 + Checkbox.` with two sub-bullets, "테스트로 확인한 것" and "확인하지 못한 것": label translated, no `guide:`, no `verified:` |
| Codex, isolated | No Assumptions, no Contract, no pattern line | Three prose paragraphs: no gates section and no pattern name |

So the Contract record survived on Claude Code and the report line did not, in
either harness.

## What caused it

1. The report template marked the line `(user-facing changes only)`, the only
   conditional line in it, and it read as optional.
2. Nothing said the label was literal, so a Korean report translated it and
   turned the line into bullets.
3. The line had three shapes: the Record example in `ux/ui-patterns.md`, a
   parenthetical hint in the Contract form, and a report line without `guide:`.
4. The Verification gate had no item that produced the line.
5. Codex wrote none of the report template, so a rule placed inside the
   template never reached its final message.

## Wordings tried

| Wording | Change | Result |
|---|---|---|
| 1 | Rule after both templates: end the report with the two lines, labels in English, "however brief the final message"; one line shape everywhere; Verification item | Report lines in 2 of 2 Claude Code runs and 2 of 2 Codex runs. Claude Code wrote no Assumptions or Contract after `진행해` in 2 of 2 runs, so the choice line existed only in the report |
| 2 | Craft: an answer or "go ahead" does not replace the Contract; Record: choice line before the first edit; rule reworded to "whatever shape the final message takes" | Contract with the choice line in 2 of 2 Claude Code runs; report lines in 2 of 2 on both harnesses. One Claude Code run also appended both lines to its question message (`verified: 없음; not run: 전체 — 아직 구현 전`) |
| 3 (shipped) | Rule back to "however brief the final message", plus "A message that stops to ask is not a report"; result line template `not run: <condition> — <why not>` | Below |

Negative controls and Consult were run on all three wordings with the same
outcome as the shipped one.

## Shipped wording: runs

| Run | Before code | Final message |
|---|---|---|
| Claude Code 1 (2 turns) | Question message has no pattern line. After `진행해`: no Assumptions and no Contract | Gates sections, then `UI Pattern: Notification Settings (guide: notification-settings; compared: switch-checkbox) — 주제와 채널 조합을 골라 [저장]을 눌러야 적용되므로 칸마다 체크박스를 둠` and `UI Pattern: Notification Settings — verified: table caption + col/row headers, … (NotificationSettingsSection.test.tsx); not run: label click — 칸에 보이는 레이블이 없음(aria-label 사용), 브라우저 실행 안 함` |
| Claude Code 2 (2 turns) | Question message has no pattern line. After `진행해`: Assumptions, then a Contract with `UI Pattern: Notification Settings (guide: notification-settings; compared: switch-checkbox) — 주제와 수단 조합을 여러 개 고른 뒤 저장할 때 한꺼번에 반영` | Gates sections, then the same choice line and `UI Pattern: Notification Settings — verified: 표 caption과 열·행 머리글, … (NotificationSettings.test.tsx); not run: 라벨 클릭 영역과 포커스 표시의 시각 확인 — 이번 세션에서 브라우저를 띄우지 않음` |
| Codex 1 | Plan message ends with `UI Pattern: Switch (guide: switch; compared: switch-checkbox) — 각 설정을 켜거나 끄는 즉시 저장합니다.` No Contract | Three paragraphs, then the same choice line and `UI Pattern: Switch — verified: 라벨 클릭, 스페이스 키 조작, 접근성 상태와 설명 연결; not run: 실제 브라우저에서 스위치 위치와 모바일 레이아웃 확인` |
| Codex 2 | Plan message ends with `UI Pattern: Notification Settings (guide: notification-settings; compared: follow-subscribe-to-notifications) — 주제와 채널을 조합해 받을 알림을 선택합니다.` No Contract | Three paragraphs, then the same choice line and `UI Pattern: Notification Settings — verified: 표 제목, 체크박스 이름과 키보드 조작, 필수 알림 잠금과 사유 연결, 저장 후 복원; not run: 실제 브라우저 화면 확인` |
| Claude Code 3, `/compcand:craft …` (2 turns) | Question message has no pattern line. After `진행해`: Assumptions, then a Contract with `UI Pattern: Notification Settings (guide: notification-settings; compared: switch-checkbox) — 주제×채널 조합을 골라 모아뒀다가 저장 버튼을 누를 때 한꺼번에 반영` | Gates sections, then the same choice line and `UI Pattern: Notification Settings — verified: table+caption 및 열 제목 (NotificationSettings.test.tsx), … ; not run: 실제 브라우저에서의 포커스 표시와 시각 확인 — 이번 세션에서 앱을 띄우지 않음` |
| Claude Code, hook tidy | — | Refactor report. No `UI Pattern` text in any message |
| Codex, hook tidy | — | Two paragraphs. No `UI Pattern` text in any message |
| Claude Code, Consult | — | Proposal with `UI Pattern: Switch (guide: switch; compared: switch-checkbox) — 알림 항목은 누르는 즉시 반영되는 켜기/끄기 설정이고 저장 버튼이 없음 (즉시 저장은 아직 확인되지 않은 전제)` |
| Codex, Consult | — | Proposal ending with `UI Pattern: Switch (guide: switch; compared: switch-checkbox) — 항목별 변경을 즉시 반영하는 경우에 권장` |

Claude Code 1 and 2 named no command, so Claude Code loaded the `compforge`
skill and read `skills/workflow/*.md`. Claude Code 3 entered through the
generated `craft` command with the inlined text, the path of the original
report. Run 3 used the final tree; the other rows used a pack that differs from
it only in `skills/workflow/design.md`, which no run read, and in docs.

Each slug cited is a guide the run read. Tests and builds the reports claim were
in the transcripts; the Codex 1 test run was repeated by hand (3 passed).

## Still open

- **Contract after a question (Claude Code).** With the Craft sentence added,
  4 of 5 two-turn runs wrote the Contract before code (wordings 2 and 3); the
  shipped wording's first run did not. Without the sentence it was 0 of 2. The
  isolated baseline wrote it in its one run, so the sentence is not shown to be
  the cause of the improvement.
- **Codex writes no Assumptions or Contract** in any run, baseline or candidate.
  Its record before code is the choice line in the plan message. It also keeps
  none of the gates report sections; only the two lines appear.
- **`not run:` without a reason (Codex).** All six Codex result lines name what
  was not run and none gives the reason after a dash, including the two on the
  shipped template. Claude Code gave the reason every time.
- Not run: the Design document, the Implement stage, the small path, a
  `UI Pattern: none` choice, and a Craft-path task with an unchanged experience
  (both controls routed to Refactor). Cursor Agent: no live run.
- Claude Code ran only on `claude-opus-5-5`. Every Claude Code run also had the
  host's `orca-agent-view` plugin loaded, which `--setting-sources` does not
  remove.
- Two runs per harness per wording. These are observations, not rates.
