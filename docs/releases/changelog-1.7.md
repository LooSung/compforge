# Compforge changelog — 1.7.0 to 1.7.3

Archived from the root changelog. Newest release first.

## [1.7.3] — 2026-11-16

Size gate for small Craft tasks. Craft stays the default entry point.

### Changed

- **Size gate** — 기존 파일 두 개 이하를 고치고 새 컴포넌트·훅·상태 위치·쿼리·context를 만들지 않으며
  의존성·공개 API를 바꾸지 않는 작업은 작은 작업이다. Assumptions와 Component Contract는
  한 줄씩, 완료 보고는 `Changed`·`Verified`·`Scope drift` 세 줄이다. 규칙, 테스트,
  Scope drift는 그대로 적용된다. 측정에서 형식 분량은 줄었지만 비용은 거의 같았다.
  남은 출력의 대부분은 버그 수정 규칙이 요구하는 회귀 테스트다.
- **Evals** — `craft-small-fix` 케이스를 더했다.

## [1.7.2] — 2026-11-16

Inlined workflows in multi-file commands. Craft stays the default entry point.

### Changed

- **명령에 workflow 본문 포함** — `craft`, `refactor` 명령은 workflow와 원칙 파일의
  본문을 명령 안에 담는다. 파일을 하나씩 읽는 턴이 없어진다. `claude plugin eval`
  측정에서 craft는 9턴에서 4턴, 비용 약 34% 감소(같은 점수)였다. refactor는 턴은
  줄지만 계획을 더 길게 써서 비용은 비슷할 수 있다.
  원본은 계속 `skills/`이고, `scripts/ci/build-commands.py`가 복사한다. lint가
  `--check`로 어긋남을 잡는다. 스킬을 고친 뒤에는 이 스크립트를 다시 돌린다.

## [1.7.1] — 2026-11-16

Live run and the cleanup pass are opt-in. Craft stays the default entry point.

### Changed

- **Live run** — 기본으로 꺼져 있다. 사용자가 그 요청에서 부탁했거나 대상
  `AGENTS.md`에 `Compforge live run: on`이 있을 때만 앱를 띄운다. 꺼져 있으면
  `Live run: not run`과 손으로 확인할 것을 한 줄로 보고한다. 앱 실행이 팩에서
  가장 비싼 동작이라 Craft와 Refactor마다 돌지 않게 했다.
- **Refactor cleanup pass** — 기본으로 꺼져 있다. 사용자가 부탁했거나
  `Compforge cleanup pass: on`이 있을 때만 `/simplify`를 돌린다.

## [1.7.0] — 2026-11-16

Review command, live runs, and skill hygiene against the Claude Code skill
guidance. Craft stays the default entry point.

### Added

- **Review** — `/compforge:review`는 끝난 변경 하나(현재 diff, 브랜치, PR, 붙여넣은 diff)를
  기준 커밋에 고정해 리뷰한다. 의견은 P1(머지 전 필수)·P2(머지 전 권장)·
  P3(선택)이고, 각 의견에 근거 줄과 가장 작은 수정 방향을 적는다. PR 본문의
  "먼저 봐 주세요"·테스트·자가 점검을 읽기 순서와 검증할 주장으로 쓴다.
  코드는 바꾸지 않고, PR 코멘트는 요청할 때만 단다. 팩 리뷰어
  (`scripts/ci/review`)와 하네스의 버그 리뷰(`/code-review`)는 있으면 쓴다.
- **Refactor cleanup pass** — 검증이 통과한 뒤 하네스에 diff 범위 정리
  스킬(`/simplify`)이 있으면 한 번 돌리고, 테스트를 다시 돌리고, 바뀐 것을
  Scope drift에 적는다.
- **Live run** — `workflow/test.md`의 연결 확인에 하네스의 실행 스킬
  (`/verify`, `/run`)을 쓴다. 기존 시작 명령만 쓰고 아무것도 설치하지 않으며,
  관찰한 결과를 근거로 남긴다. Craft는 테스트 통과 후, Refactor는 첫 이동 전과
  마지막 이동 후에 같은 시나리오로 이 섹션을 따른다.
- **Evals** — `evals/`에 `claude plugin eval` 케이스 세 개(review, consult,
  craft)가 있다. 플러그인 유무를 비교해 점수 차이를 보고한다.

### Changed

- **Consult Review** — 설계, 코드 영역, 기존 코드 질문을 다룬다. 끝난 diff나
  PR은 `/compforge:review`로 안내한다.
- **SKILL.md** — description을 3인칭으로, 핵심 용도부터 쓴다. `stability`는
  Agent Skills 스펙에 맞춰 `metadata` 아래로 옮겼다(claude.ai 업로드와 Skills
  API가 스펙 밖 키를 거부한다). 모든 스킬 파일을 SKILL.md에서 바로 링크하고,
  compaction 뒤에는 라우팅된 workflow를 다시 읽는다.
- **목차** — 100줄이 넘는 스킬 파일은 제목 아래 `Contents:` 한 줄을 둔다.
- **명령** — 모든 명령에 `argument-hint`가 있다.
- **패키징 검사** — SKILL.md frontmatter가 스펙 키만 쓰고 YAML을 깨는
  `: `가 없는지 확인한다.
