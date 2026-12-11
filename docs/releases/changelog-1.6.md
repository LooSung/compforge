# Compforge changelog — 1.6.0 to 1.6.1

Archived from the root changelog. Newest release first.

## [1.6.1] — 2026-10-28

State placement and workflow wording fixes. Craft stays the default entry point.

### Fixed

- **상태 배치** — `react/state-placement.md`에서 멀리 떨어진 컴포넌트가
  공유하는 상태는 composition 먼저, 그다음 context나 store다.
  `component-discipline`과 Hard Rules와 같은 순서다.
- **문구** — 지원 스택을 "Supported: TypeScript + React"로 적는다.
  `CLAUDE.md`의 워크플로가 Test 단계까지 포함한다.

## [1.6.0] — 2026-10-27

Jira children and a backlog card. Craft stays the default entry point.

### Added

- **Jira backlog** — `/compforge:jira`에 백로그 템플릿이 있다. 본문은
  배경·결과·범위·미결·참고다. Jira에 백로그 이슈 타입은 없으므로, 같이 말한
  스토리·작업·버그로 만들고 말이 없으면 스토리다. 스프린트는 비운다.
- **Jira children** — `/compforge:jira`로 이미 있는 에픽이나 스토리의 자식
  작업을 한 번에 쓴다. 제목은 `[F.E]` `[B.E]` `[AI]` `[DOC]` 중 하나다. 문서나
  리포트 자체가 결과일 때만 `[DOC]`이다. 이 저장소의
  트랙이 아닌 자식은 다른 저장소가 어떻게 연결해서 작업하는지를 적는다. 부모
  본문은 바꾸지 않는다.
