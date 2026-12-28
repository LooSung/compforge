# Changelog

All notable changes to Compforge are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/); versions follow [SemVer](https://semver.org/).

## [Unreleased]

## [1.21.0] - 2026-12-28

### Changed

- **Jira 부모와 하위를 한 번에** — 한 요청에서 에픽이나 스토리와 그 하위 작업을 함께 말하면, 물어볼 것을 먼저 묻고 부모를 쓴 뒤 같은 차례에 하위 작업까지 쓴다. 전에는 부모만 쓰고 하위는 다음 차례로 미뤘다. 요청하지 않은 이슈는 만들지 않고, 하위는 최대 6개다. 트랙만 말하면 그 트랙의 하위만 쓴다.
- **실패한 수정의 뜻을 넓힘** — 버그 수정 플레이북에서, 재현 테스트가 통과해도 리뷰가 전에는 맞던 다른 입력에서 틀린 결과를 보이면 실패한 수정으로 센다. 덧붙이지 않고 빼고 다시 하며, 세 번이면 멈춘다.

### Fixed

- **새 카드와 부모 키 구분** — 에픽 키를 주고 그 아래 새 스토리를 부탁하면, 그 에픽을 고쳐 쓰지 않고 새 스토리를 쓴다.
- **리뷰 체크리스트 경로** — `consult`와 `craft`가 체크리스트를 찾는 팩 경로를 적었다. 전에는 설치본에서 파일을 못 찾아 그 단계가 빠질 수 있었다.

## [1.20.2] - 2026-12-23

### Changed

- **반복 문구 정리** — `craft`, `refactor`, `crucible`, `continuity`, `SKILL.md`에서 같은 규칙을 두 번 말하던 문장을 한 곳으로 모았다. 규칙은 빼지 않았다. 설치 안내도 `docs/setup/install.md` 한 곳에 모았다.
- **`compforge init` 자체 점검** — 프로젝트에 설치된 ESLint·steiger를 `npx` 없이 바로 실행한다. 없으면 전처럼 `npx`를 쓴다.

### Removed

- **비교 실험 도구와 기록** — `docs/proof/`, `scripts/proof/`, `docs/project/direction.md`. 지원을 끝낸 하니스에서만 돌던 실험과 옛 방향 문서다. 옛 릴리스 기록은 v1.20.1 태그 링크로 바꿨다.

## [1.20.1] - 2026-12-23

### Added

- **나눈 뒤 중복 확인** — Refactor 체크리스트에 한 줄을 더했다. 파일을 나눈 뒤 같은 상수·타입·함수가 두 곳에 정의된 채 남지 않았는지 확인하고, 남았으면 하나만 두고 가져다 쓴다. 원래 있던 비슷한 구현을 합치는 일은 지금처럼 별도 작업이다.

## [1.20.0] - 2026-12-22

### Added

- **변경 범위 확인(Change reach)** — `workflow/gates.md`에 게이트 하나를 더했다. Craft와 Refactor가 이미 쓰이는 것의 이름·형태·의미를 바꾸기 전에 컴파일러가 못 잡는 연결(문자열로 적은 mock·import 경로, 쿼리·저장소 키, API·IPC 필드, 설정)을 찾고, 이 저장소 밖에서 그것을 쓰는 곳(API, 데스크톱 앱, 형제 앱)을 적는다. 완료 보고에 `Reach: <쓰는 곳> — changed | unaffected | not checked (<이유>)` 줄이 생긴다. 읽지 않은 코드는 `unaffected`로 적지 않는다. 새 코드와 비공개 변경은 건너뛴다. 저장소 밖의 코드는 요청 없이 고치지 않는다.

### Changed

- Refactor의 표면 우선 순서가 "호출자가 드러난다"를 이 저장소 안의 호출자로 한정한다.
- `gates.md`가 통째로 들어가는 네 command의 크기 한도를 올렸다(craft·refactor·test·crucible, 각각 약 650바이트).

## [1.19.0] - 2026-12-21

### Added

- **Review: 두 번 따로 찾고 한 번 더 확인** — 새 스킬 `workflow/review-passes.md`. Review가 새 에이전트 둘에게 서로의 결과를 보여주지 않고 문제를 찾게 한다. 찾기 A는 diff 순서로, 찾기 B는 테스트부터 읽고 나머지는 diff 역순으로 읽는다. 그다음 새 에이전트 하나가 찾은 지적마다 기준 커밋의 코드를 다시 열어 확인하고, 확인된 지적만 P1–P3에 올린다. 떨어진 수는 보고서의 `Passes` 줄(`Dropped after verify`)에 적는다. 하네스가 에이전트마다 모델을 고를 수 있으면 찾기 A와 확인은 가장 강한 모델, 찾기 B는 한 단계 낮은 모델로 돈다(Claude Code 예: Fable과 Opus, Opus와 Sonnet). 기본으로 켜져 있다. 대상 프로젝트 `AGENTS.md`에 `Compforge review passes: single`이 있거나, diff가 1,000줄(추가+삭제, lock·생성 파일 제외)을 넘거나, 에이전트를 띄울 수 없으면 한 번 찾고 같은 세션에서 확인하며, 그 이유를 Not checked에 `Second pass: not run`으로 적는다. 기본 review는 에이전트를 최대 셋 띄운다.

### Changed

- Crucible의 독립 리뷰는 review를 single mode로 돌린다(띄워진 에이전트는 다시 에이전트를 띄우지 못할 수 있다).

## [1.18.0] - 2026-12-18

### Added

- **프로젝트 규칙 우선** — `principles/hard-rules.md`에 "Project rules come first" 절을 더했다. 대상 프로젝트의 `AGENTS.md`·`CLAUDE.md`와 lint 설정이 Compforge 기본값보다 앞선다. 같은 의도의 다른 도구는 충돌이 아니다. 진짜 충돌은 프로젝트마다 표 하나(`## Compforge rule conflicts`, 사용자가 동의한 뒤 `AGENTS.md`에)에만 적고, 다른 문서는 그 행을 인용만 한다. design 출력 틀에 `## Rule conflicts` 줄을 더했다. command에 통째로 들어가는 파일은 바꾸지 않았다.

## [1.17.1] - 2026-12-16

### Changed

- **자매 팩 이름** — 백엔드 팩 OOPforge가 DomainForge 2.0.0으로 이름을 바꿨다. README 두 개, `AGENTS.md`, 프로젝트·참조 문서, `jira-children`의 자매 팩 안내와 `forge` marketplace의 항목(`domainforge`, `LooSung/domainforge`)을 새 이름으로 고쳤다. Compforge의 프론트엔드 지침은 그대로다. 날짜가 붙은 기록은 당시 이름을 그대로 둔다.

## [1.17.0] - 2026-12-16

### Changed

- **안쪽 경계는 쓰면서 확정** — Design은 hook과 내부 API client 호출을 부르는 쪽과 함께 후보로 적고(`## Hooks` → `## Candidates`), 승인된 외부 계약과 따로 둔다. Skeleton은 승인된 slice에 필요한 hook만, 호출하는 쪽에 필요한 가장 작은 시그니처로 만들고 나머지 후보는 문서에만 둔다. OOPforge Skeleton이 port 후보를 메서드 없는 빈 타입으로 모두 만드는 것과 다르다. hook은 시그니처 자체가 계약이라 빈 껍데기로 미리 만들지 않는다. Implement는 query나 mutation에 필요할 때 내부 API client 호출을 더하고, 컴포넌트 결과를 DOM에서 확인한다. 쓰이지 않은 hook 필드·intent 메서드·client 호출 후보는 Design의 뒤 기능이 쓸 수 있는 동안 남기고, 마지막 implement cycle에서 버린다. 장바구니 가이드 2단계도 `## Candidates` 형식으로 바꿨다. props·URL·상태 위치와 외부 계약은 그대로 Design에서 정하고, hook 먼저·컴포넌트 다음 순서도 그대로다.

## [1.16.1] - 2026-12-14

### Changed

- **자매 팩 안내** — 두 README의 자매 팩 표와 `forge` marketplace의 OOPforge 항목에 OOPforge v1.19.0이 추가하는 실험적 Rust Axum 백엔드 스택을 적었다. Compforge의 프론트엔드 지침은 그대로다.

## [1.16.0] - 2026-12-11

지원 하니스가 바뀌었다. Antigravity가 들어왔다. Claude Code와 Codex CLI의 경로와 호출은 그대로다. FuseForge와 함께 쓰려면 FuseForge 0.14.0 이상이 필요하다.

### Added

- **Antigravity 지원** — 설치 스크립트가 `~/.gemini/config`가 있거나 `INSTALL_ANTIGRAVITY=1`이면 `~/.gemini/config/skills/compforge` 링크를 만들고, uninstall·doctor도 그 링크를 다룬다. 앱과 `agy` CLI가 같은 설정을 읽으며 호출은 `Use Compforge craft: …`다. 실측은 `agy` 1.5.28에서 그 전역 링크로 `craft` 활성화 프로브가 통과하고, 링크를 만들기 전과 지운 뒤에는 로드되지 않은 것까지다. `refactor`·`consult`는 워크스페이스 링크로만 응답해 스킬 로드의 증거가 못 되고, 나머지 명령과 앱은 실행하지 않았다. 실패한 첫 프로브를 포함한 전체 기록은 `docs/verification/antigravity-2026-12-11.md`, 설정은 `docs/setup/antigravity.md`, 라이브 검사는 `harness-smoke.sh live antigravity`(워크스페이스 링크만 확인).

## [1.15.0] - 2026-12-11

Crucible이 Build 뒤에 새 에이전트의 리뷰를 한 번 받는다. 계획에는 Review Focus가 생겼고, bug-fix는 수정이 세 번 실패하면 멈춘다.

### Added

- **Crucible의 독립 리뷰** — Build가 commit한 뒤, 이 세션의 맥락이 없는 새 에이전트 하나가 `workflow/review.md`로 그 commit 범위를 한 번 리뷰한다. 리뷰어는 계획 경로와 commit 범위만 받고, 읽기만 한다. P1·P2 지적은 Review가 붙이는 `Next` 줄로 나눈다. `craft`는 실패하는 테스트로 재현될 때만 bug-fix 경로로 따로 commit해 고치고, 재현되지 않으면 미확인으로 보고한다. `refactor`는 Refactor 단계가, `test`는 Test 단계가 받는다. 고친 뒤 다시 리뷰하지 않는다. 고치지 않은 지적은 완료 보고의 Remaining Risks에 `Next` 줄과 함께 남고, `Next` 줄이 없는 P1·P2 지적은 사용자에게 묻는 멈춤이다. 에이전트를 띄울 수 없는 하네스에서는 `Review: not run — <이유>`를 적고 새 세션에서 돌릴 Review 명령을 알려 준다. 프로젝트 `AGENTS.md`에 `Compforge independent review: off`를 적으면 띄우지 않는다. Crucible 한 번에 에이전트 하나가 더 돌고 수정 commit이 생길 수 있다.
- **Delivery Plan의 Review Focus** — 계약이 암시하지만 테스트 전략에 없는 입력(빈 값이나 아주 긴 값, 응답 전에 한 번 더 누른 클릭, 실패하거나 느린 요청, 키보드만으로 도달한 화면)을 적고, 입력마다 기대 결과와 그것을 지킬 테스트를 붙인다. 결과가 정해지지 않은 입력은 Open Questions로 간다. Crucible의 Test 단계가 빠진 테스트를 채우고, Review는 테스트 없는 입력을 P2로 본다.
- **bug-fix의 세 번 실패 규칙** — 재현 테스트가 여전히 실패하거나, 통과했지만 다른 테스트가 깨지면 실패한 수정이다. 실패한 수정은 다음 시도 전에 걷어 낸다. 세 번 실패하면 네 번째를 시도하지 않고 멈춘다. 구조를 다시 보고(상태가 엉뚱한 곳에 있는지, 같은 상태를 두 곳이 쓰는지, 고칠 때마다 실패가 자리를 옮기는지), 세 번의 시도와 각각이 보여 준 것을 보고한 뒤 새 원인으로 계속할지 별도의 Refactor·Design 작업을 열지 묻는다. Crucible의 멈춤 조건에도 넣었다.
- **`docs/verification/crucible-review-2026-12-11.md`** — Claude Code에서 돌린 실측 1회의 기록이다. 계획의 Review Focus 입력 4개가 테스트 4개로 구현됐고, 리뷰어가 한 번 떠서 아무것도 바꾸지 않았으며, P3 3건은 고치지 않고 보고에 남았다. P1·P2 지적, 끄는 줄, 세 번 실패 멈춤, 에이전트를 띄울 수 없는 하네스, Codex는 실행해 보지 않았다.

### Changed

- **Review 대상** — commit 범위(`<base>..<head>`)를 받은 그대로 리뷰한다. 연결된 작업 카드뿐 아니라 승인된 계획도 범위를 판단하는 근거로 읽는다.
- **"에이전트를 시작하지 않는다"의 예외** — `docs/project/positioning.md`. Compforge가 시작하는 에이전트는 Crucible의 Build 끝에 도는 읽기 전용 리뷰어 하나뿐이다. 단계를 다른 에이전트에게 넘기지 않고 동시에 돌리지 않는 것은 그대로다. "읽기 전용"은 프롬프트의 지시이고, 편집 도구가 없는 에이전트 정의를 배포하지는 않는다.
- **명령 예산** — crucible 11050→12600. 늘어난 1,509바이트는 계획의 Review Focus 정의, 리뷰어를 띄우는 방법, 지적을 단계로 나누는 규칙, 멈춤 조건 두 줄, 완료 보고의 Review 줄이다. 만든 에이전트만 자기 결과를 점검하던 것을 바꾸는 값이다.
- **CHANGELOG 보관** — 루트 `CHANGELOG.md`가 300줄 제한을 넘어 1.6.0–1.6.1 기록을 `docs/releases/changelog-1.6.md`로 옮겼다.
- `README.md`·`README.ko.md`의 명령 표와 프로젝트 스위치 표, `docs/reference/methodology.ko.md`, `docs/reference/support-scope.md`, `docs/guides/harness-guardrails.md`, `docs/guides/cart/03-delivery-plan.md`의 예시 계획에 위 내용을 반영했다.

## [1.14.3] - 2026-12-11

README의 시작점을 FuseForge로 옮겼다. 처음 오는 사람은 FuseForge 하나만 설치하면 된다.

### Changed

- **README 시작점** — `README.md`와 `README.ko.md`의 Forge family 표에서 FuseForge 행을 시작점으로 안내하고(실험적), Install 맨 앞에 "Forge가 처음이라면" 안내와 FuseForge 설치 두 줄을 넣었다. 기존 Compforge 설치 줄은 이 팩만 설치하는 방법으로 이름을 붙여 그 뒤에 그대로 두었다. `.claude-plugin/marketplace.json`에서는 FuseForge 항목의 설명을 바꾸고, FuseForge를 설치하면 나머지 두 팩도 함께 설치되게 했다. 스킬, 명령, 스크립트는 바뀌지 않았고 Compforge는 전과 같이 단독으로 설치하고 쓸 수 있다.

## [1.14.2] - 2026-12-08

화면이나 상호작용을 바꾼 작업의 완료 보고에서 `UI Pattern:` 줄이 빠지거나 풀어 쓴 문장으로 바뀌던 문제를 고쳤다.

### Fixed

- **완료 보고의 `UI Pattern:` 두 줄** — 실측에서 Claude Code는 보고의 `UI Pattern` 항목을 `UI 패턴:`으로 번역하고 `guide:` 슬러그와 `verified:` 없이 풀어 썼고, Codex는 보고 양식을 쓰지 않아 줄이 아예 없었다. 원인은 다섯이었다. (1) 양식의 `(user-facing changes only)` 괄호가 선택 항목처럼 읽혔다. (2) 라벨을 그대로 두라는 말이 없어 보고 언어로 옮겨 적었다. (3) 줄 모양이 `ux/ui-patterns.md`, Craft Contract 칸, `gates.md` 보고 줄에서 서로 달랐고 보고 줄에는 `guide:`가 없었다. (4) Verification 게이트에 이 줄을 만드는 확인 항목이 없었다. (5) Codex는 보고 양식 자체를 쓰지 않아서 양식 안에 든 줄이 최종 메시지까지 가지 못했다. 이제 `gates.md`가 양식 두 곳에 끼워 넣었던 줄을 빼고 양식 뒤에 규칙 하나로 둔다: 사람이 보거나 하는 것이 바뀌면 작은 경로든 표준 경로든 보고 끝에 선택 줄과 결과 줄을 적고, `UI Pattern:`, `guide:`, `compared:`, `verified:`, `not run:`은 보고 언어와 관계없이 영어 그대로 둔다. 맞는 패턴이 없으면 `UI Pattern: none — reviewed …` 한 줄, 경험이 그대로면(훅 내부, 리팩터링, 테스트, 도구) 어디에도 적지 않는다. 질문하고 멈추는 메시지는 보고가 아니다. Verification 게이트에는 가이드 조건을 확인하는 항목을 넣었다.
- **줄 모양 통일** — 선택 줄은 `UI Pattern: <이름> (guide: <slug>; compared: <slug>) — <결정한 사용자 행동>`, 결과 줄은 `UI Pattern: <이름> — verified: <확인한 조건>; not run: <조건> — <이유>`다. Craft의 Component Contract 칸과 Size gate, `ux/ui-patterns.md`의 Record와 Implement and verify, Design 문서의 `## UI Patterns` 예시, Consult, Implement, Feature 플레이북, `SKILL.md` Workflow Rule 2가 같은 모양을 쓴다. 경험이 그대로인 작업의 Contract에는 이 칸을 `none`으로 채우지 않고 뺀다. 선택 줄은 첫 수정 전에 적는다.

### Changed

- **질문 뒤의 Contract** — Craft가 빠진 결정을 묻고 멈춘 뒤 "진행해"를 받았을 때 Claude Code가 Assumptions와 Component Contract 없이 바로 구현하는 경우가 있다. 그러면 선택 줄이 Contract에 남지 않고 보고에만 나온다. Ambiguity resolution에 답이나 "진행해"가 Assumptions와 Contract를 대신하지 않는다는 항목을 넣었다. 실측은 표본이 작다: v1.14.1 격리 실측 1회는 Contract를 썼고, 이 항목 없이 보고 줄만 고친 첫 문구에서는 2회 모두 건너뛰었고, 항목을 넣은 뒤에는 5회 중 4회 썼다. 이 항목이 고쳤다고 말할 근거는 아직 없다.
- **명령 예산** — craft 20900→22050, refactor 20400→21200, test 11400→12200, crucible 10300→11050. `gates.md`가 네 명령에 모두 들어가서 함께 늘었다. 늘어난 글은 보고 줄 규칙(조건, 두 줄의 모양, 영어 라벨 유지, 줄을 쓰지 않는 경우)과 Verification 확인 항목, Craft의 Contract 설명 한 줄과 Ambiguity resolution 한 줄이다. 대신 양식 두 곳의 `UI Pattern` 줄은 뺐다. 이 글이 없던 v1.14.1에서는 두 하네스 모두 줄이 빠졌고, 넣은 뒤에는 실측한 Claude Code 3회와 Codex 2회 모두 두 줄이 나왔다([기록](docs/verification/ui-pattern-report-line-2026-12-08.md)).
- **CHANGELOG 보관** — 루트 `CHANGELOG.md`가 300줄 제한을 넘어 1.4.0–1.5.0 기록을 `docs/releases/changelog-1.4-1.5.md`로 옮겼다.
- **`AGENTS.md`·`CLAUDE.md`** — Checks 목록에 CI가 돌리는 셸 문법 검사와 예제 검사를 더했고, `commands/`는 craft·refactor·test·crucible의 인라인 블록만 생성물이라고 고쳤다. Layout에 `scripts/proof/`와 `evals/`를 넣었다. `CLAUDE.md`는 `AGENTS.md`와 겹치던 두 줄을 빼고 `@AGENTS.md`만 남겼다.

## [1.14.1] - 2026-12-07

번들 카탈로그를 외부 제품명이 아니라 역할로 부르게 이름을 바꿨다. 동작은 같다.

### Changed

- **카탈로그 이름** — `skills/ux/atlas/`를 `skills/ux/pattern/`으로, 산출물에 남는 `atlas: <slug>`를 `guide: <slug>`로, 검사 스크립트 `scripts/ci/check-ui-pattern-atlas.py`를 `scripts/ci/check-pattern-catalog.py`로 바꿨다. 스킬과 워크플로는 "bundled UI pattern catalog"로 부르고, 출처 이름(UI Pattern Atlas, MIT, © 2026 ydj515)과 고정 커밋은 카탈로그의 `README.md`·`LICENSE`와 README 라이선스 절에 남긴다. 출처를 가리키는 임포터 `scripts/atlas/import-ui-pattern-atlas.py`는 이름을 유지한다.

## [1.14.0] - 2026-12-07

UI Pattern Atlas를 팩에 넣었다: 화면이나 상호작용이 바뀌면 사용자 행동에서 패턴을 고르고, 그 이유를 기존 산출물에 한 줄 남기고, 가이드의 동작·접근성 조건을 구현하고 확인한다. 인터넷이나 원본 없이 동작하고 따로 요청하지 않아도 된다.

### Added

- **UI Pattern Atlas 내장 (실험적)** — [UI Pattern Atlas](https://github.com/ydj515/ui-pattern-atlas)(MIT, © 2026 ydj515) 커밋 `8e896a3`의 패턴·개념 가이드 594개와 비교 가이드 65개를 `skills/ux/atlas/`에 넣었다. 영어 가이드 본문은 문구를 바꾸지 않고 Markdown으로 옮겼고, 검색용 색인(`index/*.tsv`)에는 한국어 이름·별칭·요약을 함께 담았다. 원본 LICENSE와 커밋을 옆에 두고, 인터넷이나 원본 클론 없이 동작한다. React 데모·컴포넌트 소스는 넣지 않았고 각 가이드에 고정 커밋의 원본 경로만 적었다. `scripts/atlas/import-ui-pattern-atlas.py`로 다시 만들고, `scripts/ci/check-ui-pattern-atlas.py`가 개수·링크·라이선스를 CI에서 확인한다.
- **`ux/ui-patterns.md` (실험적)** — 사람이 보거나 하는 것이 바뀌는 작업이면 작은 변경도 사용자 행동을 한 문장으로 적고, 색인을 검색해 관련 가이드만 읽고, 후보가 겹치면 비교 가이드의 결정 질문에 답한다. 선택 이유는 기존 산출물(Component Contract, Design 문서, Consult 답변)에 `UI Pattern:` 한 줄로 남기고, 맞는 패턴이 없으면 검토한 후보와 이유를 적는다. 가이드에서 그 화면에 중요한 동작·접근성 조건만 골라 구현하고 확인하며, 완료 보고에는 패턴과 실제로 확인한 결과를 적는다. 리뷰는 바뀐 코드가 가이드 조건을 어긴 경우만 지적한다. 패턴은 Atlas가, 코드는 프로젝트의 디자인 시스템과 기존 컴포넌트가 정한다. 훅 내부 정리처럼 경험이 그대로인 작업은 제외한다.

### Changed

- **워크플로 연결** — `SKILL.md` Workflow Rules, Discovery(흐름이 정하는 상호작용마다 비교 가이드의 결정 질문을 사용자 말로 흐름 사실이나 Open Question에 적고, 패턴 이름은 Design이 정한다), Craft(Startup, Size gate, Component Contract의 `UI Pattern` 칸), `gates.md` 완료 보고, Design(체크리스트와 `## UI Patterns` 절), Implement, Consult, Review, Feature 플레이북이 `ux/ui-patterns.md`를 가리킨다. 사용자가 Atlas를 말하지 않아도 적용된다.
- **명령 예산** — `gates.md`의 보고 두 줄과 Craft의 세 줄로 craft 20300→20900, refactor 20200→20400, test 11200→11400, crucible 10100→10300. 일반 요청에서도 패턴 선택과 확인이 빠지지 않게 하는 값이다. Craft Checks에 넣으려던 한 줄은 완료 보고 줄과 겹쳐 뺐다.
- **doctor·정적 패키징 검사** — `skills/ux/ui-patterns.md`와 카탈로그의 README·LICENSE·폴더가 없으면 실패한다.
- **카탈로그 위치** — 카탈로그를 팩 루트가 아니라 `skills/ux/atlas/`에 둔다. Codex 설치는 `skills/`만 `~/.codex/skills/compforge`로 링크하는데, 실측에서 에이전트가 팩 루트 경로를 그 링크 폴더로 잘못 해석해 카탈로그를 찾지 못했다. 스킬 기준 경로(`workflow/…`와 같은 루트)는 세 하네스에서 같게 풀린다. 이 폴더는 스킬이 아니라 데이터라서 `lint-skills.sh`와 stability 검사에서 뺐다.

## [1.13.0] - 2026-12-02

길게 맡기는 작업을 위한 규칙: 기본 브랜치에서는 수정 전에 묻고, 실제로 돈 테스트만 통과로 치고, 맡긴 순서대로 묶음 단위로 진행한다. 공통 코어 추출 플레이북을 넣었다.

### Added

- **Branch 단계 (Startup 게이트)** — `main`, `develop`, 기본 브랜치에서는 첫 수정 전에 멈추고 거기서 작업할지 묻는다. 작업 브랜치가 없으면 에이전트가 만들지(`feature/…`, `refactor/…`, `bugfix/…`) 사용자가 만들지 묻는다. 파일을 고치지 않는 작업은 멈추지 않는다. Crucible은 이 질문을 Build 직전의 계획 승인과 함께 묻고, 다른 에이전트가 위임한 실행은 묻지 않고 프롬프트가 정한 브랜치를 쓴다. 기본 브랜치에서 실행 작업을 시작하면 전에는 없던 질문이 한 번 생긴다. 프로젝트 `AGENTS.md`에 `Compforge branch check: off`를 적으면 묻지 않는다. 사람 없이 도는 실행(headless)은 기본 브랜치에서 수정 전에 멈추므로, 작업 브랜치에서 돌리거나 이 줄을 적어야 한다. `scripts/proof/run-comparison.sh`는 비교 작업 공간을 `proof-run` 브랜치에서 돌리도록 바꿨다.
- **`workflow/long-run.md` (실험적)** — 사용자가 "순서대로 쭉 진행"을 맡겼거나 같은 작업에 세션을 여러 개 열었을 때의 규칙이다. 세션 하나가 묶음 하나(따로 검증하고 문서로 남길 수 있는 가장 작은 단위)를 끝내고, 컨텍스트 예산이 허락하면 다음 묶음으로 간다. 조정 세션 하나가 공유 브랜치·문서·트래커를 맡고, 파일마다 쓰는 세션은 하나다. 트래커 변경은 묶음 끝에 한 번 모아 승인받고, 실제로 한 항목만 체크한다. Compforge가 세션이나 워크트리를 만들지는 않는다. `gates.md` Startup과 `continuity.md`의 "결정 하나로 줄인다" 규칙에는 맡긴 순서가 있을 때 이 파일을 읽으라는 예외를 달았다.
- **`playbooks/extract-to-shared-core.md` (실험적)** — 여러 앱에 복사된 프런트엔드 로직(훅, API·소켓 클라이언트, 순수 함수)을 결과를 바꾸지 않고 공통 라이브러리 하나로 옮기는 플레이북이다. 앱 하나를 끝까지 한 뒤 다음 앱으로 간다. 원본 코드를 고치지 않고 돌려 기대값을 만들고, 옛 코드를 legacy로 둔 채 설정으로 고르고, 설정 조합마다 전체 테스트를 돌리고, 일부러 고쳐 테스트가 잡는지 확인한다. 결과가 바뀌는 수정은 따로 승인받아 낸다. Craft 실행 경로 표와 Refactor의 "Move first, merge later"가 이 파일을 가리킨다.
- **`docs/guides/harness-guardrails.md`** — 프롬프트에만 있는 규칙을 하네스 장치(훅, 권한 목록, 읽기 전용 에이전트 정의, 규칙을 담는 스킬 하나)로 강제하는 방법이다. 문서일 뿐이고 Compforge가 이 설정을 배포하지는 않는다. 이름은 Claude Code 기준이다.
- **`docs/reference/methodology.ko.md`** — "길게, 여러 세션으로 맡길 때"와 "공통 코어로 옮기기" 절.

### Changed

- **Verification 게이트** — 통과로 적기 전에 테스트가 실제로 돌았는지 본다. 테스트 수가 0보다 크고, 기대한 이름이 나오고, 이전 결과 파일을 읽은 것이 아니어야 한다. 변경이 빌드 입력 밖(환경 변수, 실행 옵션)에 있으면 강제로 다시 돌린다. 관찰로 확인하지 못한 원인은 사실이 아니라 추정으로 보고한다.
- **명령 예산** — `gates.md`는 네 명령에 복사된다. Branch 단계, Verification 두 줄, 맡긴 순서 예외로 747바이트가 늘었고, craft에는 실행 경로 한 줄, refactor에는 포인터 두 줄, crucible에는 계획 승인 지점의 두 줄이 더 들어갔다. 예산을 새 크기 바로 위 100단위로 올렸다: craft 19500→20300, refactor 19300→20200, test 10500→11200, crucible 9500→10100. 0개가 돌았는데 통과로 적히는 일과 기본 브랜치에 바로 쌓이는 커밋을 막는 값이다.
- **Jira 쓰기** — 한글은 그대로 보내고 `\uXXXX` 이스케이프를 손으로 쓰지 않는다. 저장 직후와 보고 전에 다시 읽어, 프로젝트 자동화가 본문을 바꿨으면 다시 쓴다.
- **`docs/project/positioning.md`** — 멀티 에이전트 오케스트레이션·워크트리 관리·세션 스케줄링을 하지 않는다는 항목에, Compforge는 에이전트·세션·워크트리를 만들지 않고 `long-run.md`는 사용자가 직접 길게 또는 여러 세션으로 돌릴 때의 행동만 정한다고 덧붙였다.

## [1.12.2] - 2026-12-01

### Changed

- Review comments now explain the impact in a short paragraph and highlight one concrete, respectfully phrased request on its own line.

## [1.12.1] — 2026-11-25

Next.js 서버 코드를 더 이상 OOPforge로 안내하지 않는다.

### Changed

- Next.js 앱의 서버 코드(`src/server/`, route handler, server action)를 더 이상 OOPforge로 안내하지 않는다. OOPforge v1.15.0이 실험적 `typescript-next` 스택을 빼고 TypeScript 백엔드로 NestJS를 넣었다. Next.js 앱 전체가 다시 Compforge 범위이고, 비즈니스 규칙은 OOPforge가 지원하는 별도 백엔드에 둔다. `SKILL.md` 스택 범위, `frontend-stack.md`, 지원 범위 문서를 v1.11.1 문구로 되돌렸고, README의 자매 팩 표와 `forge` 마켓플레이스의 OOPforge 설명을 맞췄다.

## [1.12.0] — 2026-11-25

대상 코드를 좁게 읽는 Startup 규칙, Next.js 서버 코드는 OOPforge로 안내.

### Changed

- 공통 Startup 게이트에 **Read narrowly** 단계를 추가했다: 대상 코드와 로그는 검색으로 위치를 찾아 필요한 범위만 읽고, 명령 출력은 요약과 실패만 받는다. 계획, 작업 문서, 규칙, 스킬 파일은 전체를 읽는다. 요청마다 이미 읽은 내용을 다시 싣는 비용을 줄이기 위한 규칙이며, 효과는 측정하지 않았다. `gates.md`의 목차 줄은 뺐다.
- Next.js 앱의 서버 도메인 코드(`src/server/`, route handler, server action)는 OOPforge의 실험적 `typescript-next` 스택으로 안내한다. 페이지·컴포넌트·클라이언트 상태는 계속 Compforge 몫이다. `SKILL.md` 스택 범위, `frontend-stack.md`, 지원 범위 문서, README의 자매 팩 표와 `forge` 마켓플레이스의 OOPforge 설명을 맞췄다.

## [1.11.1] — 2026-11-19

문서 정리만 있고 동작 변경은 없다.

### Removed

- 2026-07 경쟁 스킬 조사 기록 `docs/research/competitor-skills.md`. Hard Rules의 정본은 `skills/principles/hard-rules.md`이고, 조사 결과는 릴리스 아카이브(`docs/releases/changelog-0.1-0.4.md`)에 남아 있다.

## [1.11.0] — 2026-11-19

주석 규율(쓰기·읽기), Review의 `Next` 명령.

### Added

- Review: 지적마다 바로 실행할 수 있는 `Next:` 명령을 붙인다. 동작 결함은 `/compforge:craft`, 빠지거나 약한 테스트는 `/compforge:test`, 동작을 바꾸지 않는 구조 개선은 `/compforge:refactor`. 보고서 끝 `Next` 묶음은 craft → test → refactor 순서로, 테스트가 동작을 고정한 뒤 refactor한다. Review 자체는 여전히 코드를 바꾸지 않는다.

### Changed

- 주석 규율(`component-discipline` #13)을 쓰기·읽기 두 쪽으로 바꿨다. 쓰기: 의도는 이름 → 타입 → 깨지는 테스트 순으로 담고, 주석은 그걸로 못 담는 why만 이미 있는 테스트나 링크를 근거로 남긴다. 문서 주석과 도구 지시 주석은 대상이 아니다. 읽기: 주석은 주장이지 근거가 아니다. 주석이 코드와 어긋나면 테스트나 어느 쪽이 나중에 바뀌었는지 보여 주는 이력으로만 움직이고, 없으면 둘 다 두고 보고한다. 내 변경이 틀리게 만든 주석만 고치고 나머지는 보고한다.
- Hard Rules: SHOULD 문구를 위와 맞추고 NEVER "주석에만 맞춰 코드를 바꾸지 않는다"를 추가했다. Review는 diff가 틀리게 만든 주석을 P2, 새 서술 주석을 P3로 본다. 버그 수정 플레이북·리뷰어 체크리스트·한국어 방법론도 같은 규칙으로 맞췄다.
- `refactor` 명령 예산을 19000 → 19200바이트로 올렸다. 원칙 파일이 craft·refactor에 통째로 인라인되는데, 위 읽기 규칙이 오래된 주석을 근거로 고쳐진 코드를 되돌리는 실수를 막는 유일한 문장이라 줄이지 않았다. 실제 크기 19175바이트.

## [1.10.0] — 2026-11-19

Forge 마켓플레이스, 짧아진 README·AGENTS·CLAUDE.

### Added

- Claude Code 플러그인 마켓플레이스 `forge` (`.claude-plugin/marketplace.json`, 실험적). `/plugin marketplace add LooSung/compforge` 후 `/plugin install compforge@forge`. 같은 카탈로그에 `oopforge@forge`, `fuseforge@forge`도 있다. 설치·업데이트·제거와 실제 로드 검증: `docs/verification/marketplace-2026-11-19.md`.
- `skills/SKILL.md`: 플러그인으로 로드되면 플러그인 루트를 팩 루트로 본다. `init` 포인터 블록도 `~/.claude/plugins/cache/forge/compforge/<version>`을 마지막 팩 위치로 찾는다.

### Changed

- `README.md`·`README.ko.md`를 설치 한 줄 → 사용 예시 → 명령 표 → 동작 방식 순서의 짧은 문서로 다시 썼다. Forge 패밀리(Compforge·OOPforge·FuseForge) 표와 프로젝트 스위치 표를 추가했다.
- `AGENTS.md`를 이 저장소를 수정하는 에이전트용 지도(구조·CI 체크·규칙)로 줄였다. 명령 라우팅은 `skills/SKILL.md`에만 둔다.
- `CLAUDE.md`는 `@AGENTS.md`와 Claude 전용 두 줄만 남겼다.
- 설치·업데이트·제거 상세는 `docs/setup/install.md`로 옮겼다.
- `init`이 대상 프로젝트 `AGENTS.md`에 쓰는 포인터 블록이 라우팅 출처로 `{pack}/AGENTS.md` 대신 `{pack}/skills/SKILL.md`를 가리킨다. 기존 프로젝트는 `init.sh`를 다시 실행하면 갱신된다.

## [1.9.1] — 2026-11-18

### Fixed

- 루트 `CHANGELOG.md`가 300줄 제한을 넘어 CI가 실패했다. 1.3.x 기록을 `docs/releases/changelog-1.3.md`로 옮겼다.
  기능은 1.9.0과 같다. 1.9.0 태그는 남겨 두고 GitHub Release는 1.9.1로 낸다.

## [1.9.0] — 2026-11-18

Crucible, shared gates, plan input, and command budgets.

### Added

- **`/compforge:crucible`** (experimental) — 한 요청으로 Consult(계획 문서) → Craft → Refactor(필요할 때만)
  → Test(빈 곳 보강)를 차례로 실행한다. 계획 승인에서 한 번 반드시 멈추고, 이후에는 결정이 필요하거나
  검사가 실패할 때만 멈춘다. 자체 규칙은 없고 기존 워크플로를 그대로 쓴다. 보고는 마지막에 한 번.

### Changed

- **Gates** — 시작·이어하기·검증·완료 보고를 `skills/workflow/gates.md` 하나로 옮겼다. Craft·Refactor·Test·Crucible이
  같은 파일을 쓰고, Refactor·Test 명령은 더 이상 Craft 전체를 싣지 않는다. 명령 크기: refactor −23%, test −54%,
  craft +3%(계획 입력 추가).
- **Plan input** — 승인된 계획 문서(Consult가 쓴 Delivery Plan·Design 등)를 지정하면 그 결정은 확정으로 보고 다시 묻지 않는다.
  Assumptions에는 계획이 남긴 것만 쓰고, 계획과 코드가 어긋나면 멈추고 묻는다.
- **Environment Facts** — 알게 된 사실이 있을 때만 쓴다(`none` 줄을 매번 쓰지 않는다).
- **Command budget** — 생성된 명령마다 바이트 예산(`scripts/ci/command-budget.json`)을 두고 넘으면 검사가 실패한다.
- **Test** — 권한 표, 테스트 수준 선택(unit·component), 시작 전 범위 선언, 보고 규칙을 더했다. 이번 실행에서 이미 기록된
  테스트가 있으면 빈 곳만 채운다.

## [1.8.0] — 2026-11-18

Public `test` command, public-versus-internal names, and environment facts.

### Added

- **`/compforge:test`** — 훅·컴포넌트 테스트를 확인·작성·보강한다. Craft 시작·완료 게이트를 쓰고
  프로덕션 동작을 바꾸지 않으며 E2E는 기본값이 아니다. 1.3.0의 "공개 `test` 커맨드 없음" 결정을
  되돌린다. OOPforge와 명령 구성이 달라 FuseForge가 두 팩을 함께 쓸 때 혼동이 생겼다.

### Changed

- **Names** — 구조를 정당화하는 "사용자의 단어" 규칙은 이름마다 묻게 하는 규칙이 아니다.
  공개 이름(경로·엔드포인트·오류 코드·화면 문구·도메인 개념)만 묻고, 내부 이름은 기존 관례를 따른
  기본값으로 정해 목록 하나로 보여준다.
- **Environment Facts** — 완료 보고에 이번 세션에서 알게 된 환경 사실을 적는다. 사용자가 동의하면
  대상 프로젝트 `AGENTS.md`에 덧붙이고, 에이전트 메모리나 `.craft/`에만 두지 않는다.
- **Proof template** — 증명 결과에 걸린 시간, 토큰, 사람에게 물은 결정 수와 추천이 바뀐 수,
  설계 단계에서 잡은 결함과 그 비용을 기록한다. 채점기는 실행 전에 커밋을 기록하고, 이후 수정은
  재채점으로 따로 보고한다.
- **Context budget** — 대화가 한 번 자동 요약되었거나, 단계 둘 이상을 끝냈거나, 같은 상태 질문·같은 파일 읽기가 반복되면 안전한 지점에서 세션을 끊는다.
  안전한 지점은 실행 중인 에이전트·명령·머지가 없고, 변경이 커밋·기록되었고, `next-session-prompt.md` 가 커밋·대화 속 결정·남은 순서를 담은 때다.

## Older releases

1.7.3 and older: [`docs/releases/` at v1.20.1](https://github.com/LooSung/compforge/tree/v1.20.1/docs/releases).
