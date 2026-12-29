## 2026-12-29 — Latest CI and release-gate reconciliation

- Verified current `main` commit `178fd7c0c6a903a146106c7f2a775f2bc975bf80` passed CI [run #249](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52415442307).
- Retained the 86-test API/Playwright result from [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- Clarified that the 2026-12-01 manual browser pass is historical and that a fresh production/accessibility review remains required before stable v1.0.
- No Render configuration or production deployment was changed.

# Changelog

Only implemented changes and verified deployment facts are recorded here.

## 2026-12-01 — Manual browser QA completion and documentation refresh

### Verified
- Completed real browser CSV and XLSX file selection in Data Studio, including inspection, cleanup, download, column transformations and downloaded-file verification.
- Completed real browser DOCX upload, document processing and downloaded-output verification in Documents Studio.
- Generated a Research Studio working brief from supplied source notes and verified its executive summary, extracted key points, linked source and explicit source-verification limitations.
- Completed an Automation Studio workflow through ordered actions, preview/approval, execution log, output download and workflow JSON export. The test extracted two unique email addresses.
- Generated a static business website starter in Development Studio and verified the ZIP download.
- Confirmed navigation between all five studios and return navigation work without breaking the interface.

### Documentation
- Updated README with the current product scope, safeguards and a dated manual QA record.
- Updated ROADMAP to mark the Data and Documents browser file-picker checks complete and reflect the current release priorities.
- Closed issue #7 after the user-reported manual browser upload, processing and download checks passed.

### Notes
- QA used synthetic test data. Browser/OS details and automated browser traces were not captured.
- The Automation test displayed a word count of 2. Treat this as a follow-up validation item: reproduce with a fixed input and confirm expected tokenization before changing implementation.
- No application code, runtime configuration or deployment was changed during this documentation and QA closeout.
- The published v0.1.0 tag remains a GitHub pre-release. Stable v1.0 is still gated on release review and portfolio polish.

## Documentation maintenance — 2026-11-27

- Reconciled README and roadmap around the v0.1.0 pre-release status and remaining manual browser file-picker QA for Data and Documents (issue #7).
- Preserved the distinction between passing API-level upload tests and unverified browser file-picker upload/download behavior.
- No application code, Render configuration, or deployment was changed.

## [Unreleased]

### Release
- Published [Solution Studio v0.1.0 — Initial Public Demo](https://github.com/matteojose3112-bit/solution-studio/releases/tag/v0.1.0) as a GitHub pre-release targeting `main`.
- Added Solution Studio to the Aster portfolio's six-project collection with a verified project card and dedicated case study.
- Release notes describe all five studios, the public Render demo, passing backend/CI checks, live smoke-tested workflows, and the outstanding Data/Document browser file-picker QA. This is explicitly a pre-release, not stable v1.0.

### Production QA update — 2026-11-12/13
- Repeated the live browser visual review: API connection confirmed, all five studio cards and detail sections present, labels clear, and no visible layout defects, broken controls or console errors reported.
- Confirmed studio card numbering is sequential 01–05 directly in the deployed page source. The visual review's suspected numbering inconsistency was a false positive; no numbering code change was necessary.
- Dismissed the separate SVG logo asset warning as non-reproducible in the rendered header; the brand/header displayed normally.
- Re-tested Research Studio with synthetic source notes: report generated with executive summary, key points, source references and limitations; Markdown download control appeared.
- Re-tested Automation Studio with synthetic contact text: preview and step log appeared, two email addresses were extracted, and approval/output/export controls were available.
- Executed Development Studio with synthetic business details: the success message appeared and the website ZIP download was triggered. The generated site was not published or deployed.
- Data and Document upload controls, accepted types and size/page limits were visible and clear. Actual browser file-picker attachment and download verification remained uncompleted at that time.
- Updated README and roadmap to distinguish passed live workflows from the outstanding file-picker QA. No application code or runtime configuration was changed.

### Verification update — 2026-11-12
- Rechecked the public Render homepage and `/api/health`; both responded successfully. The health endpoint returned `{"status":"ok","service":"solution-studio"}`.
- Confirmed the Render service remains configured for the `main` branch with automatic deployment enabled.
- Created [issue #7](https://github.com/matteojose3112-bit/solution-studio/issues/7) to track the outstanding manual browser upload/download QA for Data Studio and Document Studio.
- Updated README and roadmap to link the blocker and distinguish API-level test coverage from real browser file-picker verification.

### Verification update — 2026-11-10
- Re-ran the public production smoke test: Render homepage loaded, API-connected indicator was visible, all five studios rendered and no visible application errors appeared.
- Passed live Research report generation and Markdown download-control check.
- Passed live Automation preview, approval and execution; output and workflow JSON controls were present.
- Inspected Data and Documents upload controls and limits. Actual browser file-picker uploads were not attempted at that time; API-level CSV and TXT upload coverage remained covered by the existing passing backend tests.

### Added
- Five functional first-version studios: Research, Documents, Data, Automation and Development.
- Research briefs from up to eight user-provided source notes, with key points, linked references, limitations and Markdown export.
- In-memory PDF, DOCX and UTF-8 TXT text/metadata extraction with downloadable text output.
- CSV/XLSX inspection, validation, cleanup, column transformations and export.
- Allowlisted deterministic text workflows with preview, approval checkpoint, execution logs, output download and JSON workflow export.
- Static responsive business website starter generation with validated inputs and ZIP packaging.
- Backend automated tests and frontend JavaScript syntax checks in CI.

### Changed
- Updated project documentation to describe implemented functionality, setup, API routes, safeguards and remaining work.
- Hardened spreadsheet processing with archive-expansion limits and regression coverage.
- Integrated all five studio modules into the main application.
- Added a dedicated issue and explicit acceptance checklist for manual Data/Document browser upload QA.

### Deployment
- Published the application as a public Render web service: https://solution-studio-secb.onrender.com
- Verified that the public homepage loads and `/api/health` returns `{"status":"ok","service":"solution-studio"}`.
- Render free-tier instances may sleep after inactivity, which can increase first-request latency.

### Verification
- The integrated backend test suite passed 58 tests, including API-level CSV upload/inspection/cleanup/export and TXT upload/extraction coverage.
- GitHub Actions CI passed for documentation updates; the workflow runs the backend test suite and frontend JavaScript syntax checks.
- Public homepage and health endpoint smoke checks passed.
- Live browser regression checks passed for Research report generation/Markdown export, Automation preview/approval/execution and output controls, and Development website ZIP generation.
- The live header correctly reports “API connected”; all five studio sections and the Automation approval guidance were verified after deployment.
- Data and Documents API-level upload/processing behavior is covered by passing automated tests; the live browser file-picker checks were completed later as recorded above.

### Known limitations
- Research Studio organizes supplied notes only; automatic web research and independent source verification are not implemented.
- Document Studio extracts text and metadata only; conversion and editing are not implemented.
- Automation Studio runs local allowlisted text actions only; external integrations, persistence and scheduling are not implemented.
- Development Studio generates a static one-page starter; custom backend development and hosting are outside its current scope.
- Uploaded files and workflow inputs are processed in memory and are not persisted.

## 2026-12-20 — Portfolio maintenance review

- Reconfirmed the existing release boundary: five first-version studios are deployed, the 58-test backend suite and 2026-12-01 manual browser QA are documented, and v0.1.0 remains a pre-release.
- Retained the known product limitations and next priorities; no runtime code, Render configuration, or deployment was changed in this documentation-only review.

## 2026-12-20 — Dependency maintenance setup

- Added weekly Dependabot coverage for backend Python dependencies and GitHub Actions, with compatible Python minor/patch updates grouped for review.
- Confirmed the current `main` baseline has a successful GitHub Actions CI run.
- Left generated dependency pull requests open for individual review; no dependency versions, application code, Render settings, or production data were changed.

## Maintenance review — 2026-12-21

- Reviewed the FastAPI route/service layout, CSV/XLSX/document handling paths, dependency constraints, and CI workflow.
- The current `main` baseline `4bbda0f` has a successful GitHub Actions CI run. The existing five-studio MVP, 58-test backend suite, and documented manual browser QA remain the verified scope.
- Research continues to organize supplied material rather than independently browse/verify sources; automation remains local and allowlisted; document conversion/editing and persistent uploaded-file storage are not claimed.
- Nine dependency-update PRs remain open for individual compatibility review. No dependency PR was merged and no Render configuration, production service, or client data was changed.
- No additional application-code change was justified by this review; preserve the current bounded modules and test coverage.

## Follow-up code cleanup — 2026-12-21

- Removed a redundant `BadZipFile` import and simplified the DOCX extraction handler from `except (BadZipFile, Exception)` to `except Exception`.
- Preserved the existing DOCX archive-entry and uncompressed-size limits, error boundary, and user-facing error message.
- The cleanup is included in `main` at commit `5e2fb2b`; the subsequent documentation commit is `f6911c5`.
- Post-cleanup GitHub Actions CI completed successfully: backend tests and frontend syntax checks passed in [run #50901561274](https://github.com/matteojose3112-bit/solution-studio/actions/runs/50901561274).
- No dependency-update PR was merged, and no Render configuration, production service, or client data was changed.

## 2026-12-25 — Maintenance review

### Verified
- Confirmed latest main-branch CI run [#178](https://github.com/matteojose3112-bit/solution-studio/actions/runs/51076129953) passed on commit `9ac7827`.
- Reconfirmed the documented baseline of 58 backend tests, frontend JavaScript syntax checks, and manual browser QA for all five studios dated 2026-12-01 using synthetic data.
- Confirmed nine Dependabot dependency-update pull requests remain open for individual review.

### Notes
- No dependency PR was merged; dependency compatibility remains pending individual review.
- The v0.1.0 release remains a pre-release. Stable v1.0 is still gated on release review and portfolio polish.
- No application-code change was justified by this maintenance pass. No Render configuration, production service, credentials, or client data was changed.


## 2026-12-28 — Dependency maintenance closeout

### Changed
- Merged Dependabot PR #10 to update `actions/checkout` from v4 to v7.
- Merged Dependabot PR #16 to update the `pypdf` requirement to `>=7.4.2,<8.0`.
- Updated `openpyxl` to `>=3.1.5,<4.0` and `uvicorn[standard]` to `>=0.58.0,<1.0` together on `main` after their individual PR branches conflicted with the requirements file changed by the first merge. Closed superseded PRs #13 and #14.

### Verified
- The individual Dependabot PR CI runs completed successfully before integration.
- GitHub Actions CI passed on the consolidated dependency commit `4bba642`: [run #199](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408556285). Backend tests and frontend JavaScript syntax checks passed.
- No open dependency-update PRs remain.

### Notes
- The existing five-studio product scope, 58-test documented baseline, and 2026-12-01 manual browser QA record remain unchanged.
- Broader automated API/browser regression work remains tracked in [issue #19](https://github.com/matteojose3112-bit/solution-studio/issues/19).
- No Render configuration, hosted service, credentials, or client data was changed.


## 2026-12-28 — API regression coverage

### Added
- Added 12 API/document-upload regression tests for empty and malformed CSV, invalid UTF-8, exact and oversized upload limits, duplicate headers, oversized documents, PDF page limits, DOCX archive expansion, extracted-text truncation, and filename basename handling.
- Added three Automation API regression tests for unsupported actions, empty input/steps, and the explicit approval-disabled path for allowlisted actions.

### Verified
- Expanded the backend suite from 58 to 73 passing tests.
- GitHub Actions CI passed on commit `80ff43c` in [run #204](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408930984), including frontend JavaScript syntax checks.

### Remaining
- Browser-level smoke tests, accessibility checks, explicit temporary-upload lifecycle assertions, and a fresh manual browser QA pass remain outstanding.
- The documented manual browser QA record remains 2026-12-01; no new browser QA was performed during this API-focused pass.
- No hosted Render configuration, credentials, or client data was changed.


## 2026-12-28 — Browser regression coverage

### Added
- Added Playwright Chromium browser smoke tests for the five studio sections, navigation, synthetic CSV/TXT file selection and processing, downloads, Research generation, Automation approval, and Development ZIP generation.
- Added keyboard-focus, accessible-label, and responsive-layout checks at mobile, tablet and desktop widths.
- Added a regression test confirming multipart temporary upload files are closed after request completion.
- Added `backend/requirements-dev.txt` to isolate Playwright from production dependencies.
- Added JUnit XML reporting and a seven-day CI artifact for synthetic test results.

### Notes
- The full automated suite now contains 86 tests; all 86 passed on commit `278399f` in [CI run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- Automated browser tests do not replace a fresh manual production/accessibility review. The next manual QA date is not scheduled; complete it before stable v1.0.
- No Render configuration, hosted service, credentials, or client data was changed.


## 2026-12-28 — Automation word-count regression

### Changed
- Clarified that the Automation `count_words` action counts whitespace-delimited tokens in the current step output.
- Added a fixed synthetic regression fixture: extracting two email addresses on separate lines and then counting words returns `Word count: 2`.

### Verification
- The regression test passed in the main-branch CI suite: all 86 tests passed on commit `278399f` in [CI run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).


## 2026-12-28 — Final regression verification

### Verified
- GitHub Actions CI passed on `main` at commit `278399f` in [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- All 86 backend/API/Playwright tests passed; frontend JavaScript syntax checks passed.
- CI uploaded the synthetic JUnit XML test report with seven-day retention.
- The Automation word-count regression is now covered by the fixed two-address fixture and expected output `Word count: 2`.

### Remaining
- A fresh manual production browser/accessibility review is still unscheduled. The last documented manual QA remains 2026-12-01.
- Portfolio demo capture and stable v1.0 release review remain open.


## 2026-12-28 — Portfolio presentation preparation

### Added
- Added `docs/portfolio-demo-guide.md` with a 75–100 second five-studio storyboard, narration prompts, synthetic-data requirements, and a pre-recording checklist.
- Linked the guide from the README and removed a redundant standalone live-demo URL.

### Remaining
- A fresh manual production browser/accessibility review must be completed before recording; the last documented manual QA remains 2026-12-01.
- Polished screenshot capture, the actual walkthrough recording, and stable v1.0 release review remain outstanding.
- No Render configuration, production deployment, credentials, or client data was changed.

## 2026-12-28 — Stable release readiness

### Added
- Added `docs/release-readiness-checklist.md` to separate automated CI evidence, hands-on production/browser/accessibility QA, portfolio capture, and final release approval.
- Included functional journey checks for all five studios, keyboard/accessibility and responsive review prompts, privacy safeguards for demo assets, and a release evidence record.
- Linked the checklist from the README and roadmap.

### Remaining
- The checklist is a preparation aid, not evidence that manual QA has been performed. The last documented manual production browser QA remains 2026-12-01.
- Fresh manual QA, polished screenshots, the walkthrough recording, and stable v1.0 approval remain open.
- No production deployment, Render configuration, credentials, or client data was changed.

