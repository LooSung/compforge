# Upload Queue · 파일 업로드 대기열

- Slug: `upload-queue` · Kind: component · Category: `special-input` (Special input)
- Summary: Per-file upload progress, retrying only the files that failed.
- Summary (ko): 여러 파일의 업로드 진행을 줄마다 보여 주고 실패한 것만 다시 시도

An upload queue gives each file its own row with progress and outcome. A failed file shows why with its own retry button; retrying restarts only that row, and finished files stay finished.

## When to use

- Several files go up at once and some of them may fail.
- Files are large enough that uploads take more than a few seconds.
- Retrying only the failed files saves re-uploading everything.

## When not to use

- Only one file is uploaded and one progress indicator is enough (use file upload).
- Uploads finish instantly, leaving no time to read progress.
- Only the progress of one overall job matters, not each file (use a progress bar).

## Accessibility

- Give each row a role="progressbar" named after the file and report progress with aria-valuenow.
- Write failures in text ("! Failed · reason"), not red alone.
- Put the file name in each retry button's name so several buttons never share one name.
- Announce the overall summary (done and failed counts) with role="status".

## Alternatives

- [File Upload](file-upload.md) — The first step of choosing or dropping files.
- [Progress Bar](progress-bar.md) — Showing the progress of a single job.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/upload-queue)
