# Compforge changelog — 1.4.0 to 1.5.0

Archived from the root changelog. Newest release first.

## [1.5.0] — 2026-10-26

Existing command. Craft stays the default. Jira writes one task, story, bug, or epic.

### Changed

- **Jira types** — `/compforge:jira` defaults to Task. Story, bug, and epic use their own fixed template when the request names that type, and one invocation writes one issue. An epic body lists only its starting children; later children attach by parent link.

## [1.4.0] — 2026-10-26

Public command. Craft stays the default. Jira writes one card and changes nothing else.

### Added

- **Jira command** — `/compforge:jira`(Codex/Cursor는 `Use Compforge jira: …`)가
  개요·작업 내용·영향 범위·테스트 확인·참고 다섯 절의 고정 템플릿으로 Jira 작업
  카드 하나를 쓴다. 코드는 바꾸지 않고, Jira 쓰기는 명시 요청 때만 HTML
  task-list 로 저장한다.
