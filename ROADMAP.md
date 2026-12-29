# Roadmap

Status reflects implemented work and checks completed to date. The integrated automated suite contains 86 tests, including Playwright browser smoke checks, and GitHub Actions runs backend tests and frontend JavaScript syntax checks. An initial manual production browser pass for all five studios and cross-studio navigation was completed on 2026-12-01; a fresh production/accessibility pass remains open under issue #19. See the [README QA record](README.md#tests-and-browser-qa).

## Phase 0 — Repository foundation
- [x] Establish public repository and license
- [x] Define project purpose, architecture and delivery principles
- [x] Add local setup instructions, CI and test configuration

## Phase 1 — Core application foundation
- [x] Create FastAPI backend and lightweight JavaScript frontend
- [x] Add health/version endpoints and same-origin hosting
- [x] Add automated backend tests and frontend JavaScript syntax checks

## Phase 2 — Data Studio
- [x] CSV/XLSX upload, validation, inspection and preview
- [x] Infer column types and report missing/inconsistent values
- [x] Clean whitespace, blank rows and duplicates
- [x] Rename, normalize, select and reorder columns
- [x] Export cleaned/transformed CSV and XLSX
- [x] Cover CSV upload, inspection, cleanup and export through API-level tests
- [x] Complete manual browser CSV and XLSX upload, inspection, cleanup, transformation and download QA
- [ ] Add richer profiling, explicit type conversion and analysis

## Phase 3 — Research Studio
- [x] Build source-aware reports from user-supplied notes
- [x] Generate executive summaries, key points and linked references
- [x] Explain verification limits and uncertainty
- [x] Export reports as Markdown
- [x] Complete manual browser brief-generation and source-reference QA
- [ ] Add optional web research and AI-assisted synthesis adapters

## Phase 4 — Document Studio
- [x] Extract text and metadata from PDF, DOCX and TXT
- [x] Add upload size, PDF page, DOCX expansion and output-length limits
- [x] Add downloadable text export and automated API tests for TXT extraction
- [x] Verify production upload controls, accepted file types and stated limits
- [x] Complete manual browser DOCX upload, processing and download QA
- [ ] Add PDF/DOCX conversion and structured transformations

## Phase 5 — Automation Studio
- [x] Define allowlisted workflow steps and ordered execution
- [x] Add preview, approval checkpoint and execution logs
- [x] Export workflow definitions and output
- [x] Complete manual browser preview, approval, execution, output and workflow JSON export QA
- [ ] Add optional webhook/API connectors and n8n integration
- [ ] Add persistent schedules, notifications and retry queues

## Phase 6 — Development Studio
- [x] Generate responsive static business website starters
- [x] Package HTML, CSS and setup notes as a downloadable ZIP
- [x] Validate inputs and escape user-supplied content
- [x] Complete manual browser website generation and ZIP download QA
- [ ] Add reusable dashboard and internal-tool templates
- [ ] Document client customization and handoff

## Phase 7 — Release and portfolio readiness
- [x] Integrate all five first-version studios on the main branch
- [x] Add backend automated tests and frontend JavaScript syntax checks to CI
- [x] Review security boundaries and address identified XLSX archive-expansion risk
- [x] Deploy the application to Render and verify the public homepage and health endpoint
- [x] Verify production browser layout, API-connected state, five studio sections, labels and visible controls
- [x] Complete manual browser workflows for all five studios using synthetic data
- [x] Complete manual browser file-picker upload/download QA for Data and Documents
- [x] Verify navigation between all five studios and return navigation
- [x] Add synthetic CSV and TXT demonstration fixtures
- [x] Document setup, API endpoints, safeguards, test coverage and known limitations
- [ ] Add polished screenshots and client handoff examples
- [x] Prepare a portfolio demo recording guide with a 75–100 second storyboard, narration prompts, and a synthetic-data preflight checklist
- [x] Publish the v0.1.0 initial public demo as a GitHub pre-release with scope and QA notes
- [x] Add Solution Studio to the Aster portfolio with a dedicated case study and verified repository/demo links
- [ ] Publish stable v1.0 after release review, screenshots and any remaining polish

## Next priorities

1. Complete [issue #19](https://github.com/matteojose3112-bit/solution-studio/issues/19): follow the [stable v1.0 release readiness checklist](docs/release-readiness-checklist.md) to record fresh manual production/accessibility QA; then capture polished screenshots and a short end-to-end demo using [the recording guide](docs/portfolio-demo-guide.md).
2. [x] Reproduce the Automation word-count result with a fixed input and add a focused regression test.
3. Decide whether optional web research, document conversion, external automation integrations or additional website templates offer the strongest next value.
4. Complete a stable v1.0 release review; retain the v0.1.0 tag as a pre-release until that review is complete.

## Scope rule

Prioritize complete, reliable demonstrations over feature counts. Keep paid APIs and hosted services optional where practical. Distinguish manual browser verification from automated tests, and do not claim unsupported capabilities.

## Maintenance follow-up — 2026-12-20

- [x] Preserve the completed five-studio browser QA record and 58-test backend suite result.
- [ ] Capture polished screenshots and a concise end-to-end portfolio demo.
- [x] Reproduce the Automation word-count behavior with a fixed fixture and add a focused regression assertion.
- [ ] Complete stable v1.0 release review; retain v0.1.0 as a pre-release until that review is complete.

## Dependency maintenance — 2026-12-20

- [x] Configure weekly Dependabot checks for backend Python dependencies and GitHub Actions.
- [x] Group compatible Python minor/patch updates to reduce review noise.
- [x] Review dependency update PRs #10, #13, #14 and #16. Merge validated checkout/pypdf updates; consolidate the openpyxl/uvicorn requirement changes directly on main after branch conflicts; close the superseded PRs.

## Maintenance review — 2026-12-21

- Reviewed the FastAPI route/service layout, CSV/XLSX/document handling paths, dependency constraints, and CI workflow.
- The current `main` baseline `4bbda0f` has a successful GitHub Actions CI run. The existing five-studio MVP, 58-test backend suite, and documented manual browser QA remain the verified scope.
- Research continues to organize supplied material rather than independently browse/verify sources; automation remains local and allowlisted; document conversion/editing and persistent uploaded-file storage are not claimed.
- Nine dependency-update PRs remain open for individual compatibility review. No dependency PR was merged and no Render configuration, production service, or client data was changed.
- No additional application-code change was justified by this review; preserve the current bounded modules and test coverage.

## Follow-up code cleanup — 2026-12-21

- [x] Remove the redundant `BadZipFile` import and simplify the DOCX extraction exception handler without changing its error boundary.
- [x] Confirm the post-cleanup `main` commit passes GitHub Actions CI (58 backend tests and frontend syntax checks): [run #50901561274](https://github.com/matteojose3112-bit/solution-studio/actions/runs/50901561274).

## Remaining release work

- [ ] Capture polished screenshots and a concise end-to-end portfolio demo.
- [x] Reproduce and validate the Automation word-count result with a fixed input; the regression fixture confirms two extracted email addresses produce a count of two.
- [ ] Review the nine open Dependabot pull requests individually; do not merge solely because the main-branch CI is green.
- [ ] Complete stable v1.0 release review; keep v0.1.0 marked as a pre-release until then.

## Maintenance review — 2026-12-25

- [x] Confirm latest main-branch CI run #178 passed on commit `9ac7827`: [GitHub Actions](https://github.com/matteojose3112-bit/solution-studio/actions/runs/51076129953).
- [x] Reconfirm documented verification scope: 58 backend tests, frontend JavaScript syntax checks, and manual five-studio browser QA dated 2026-12-01 using synthetic data.
- [x] Recheck dependency maintenance queue: nine Dependabot pull requests remain open for individual compatibility review.
- [ ] Review and validate dependency PRs individually before merging.
- [ ] Capture polished screenshots and a concise end-to-end portfolio demo.
- [ ] Reproduce and validate the Automation word-count result with a fixed input.
- [ ] Complete stable v1.0 release review; keep v0.1.0 marked as a pre-release until then.

No application-code change was justified by this maintenance pass. No production service, deployment configuration, credentials, or client data was changed.


## Maintenance review — 2026-12-28

- [x] Review the four outstanding dependency-update PRs and their individual CI runs.
- [x] Merge the validated GitHub Actions checkout and pypdf updates (#10 and #16).
- [x] Apply the validated openpyxl and uvicorn requirement updates together on `main`; close superseded PRs #13 and #14 after their branches conflicted with the updated requirements file.
- [x] Confirm the resulting `main` commit `4bba642` passes GitHub Actions CI (backend tests and frontend JavaScript syntax checks): [run #199](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408556285).
- [x] Confirm no dependency-update pull requests remain open.
- [x] Expand automated API/browser regression coverage tracked in [issue #19](https://github.com/matteojose3112-bit/solution-studio/issues/19); all 86 tests and frontend syntax checks pass in [CI run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- [ ] Capture a concise end-to-end portfolio demo and complete stable v1.0 release review.

No hosted Render configuration, production service, credentials, or client data was changed.


## API regression coverage — 2026-12-28

- [x] Expand backend API regression coverage from 58 to 73 passing tests using synthetic fixtures.
- [x] Cover malformed/empty CSV, invalid UTF-8, exact and oversized upload boundaries, duplicate headers, document upload limits, PDF page limits, DOCX archive expansion, extracted-text caps, and Automation allowlist/approval boundaries.
- [x] Verify GitHub Actions CI on test commit `80ff43c`: [run #204](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408930984).
- [ ] Add automated browser smoke tests for the five studios, file picker/download flows, and navigation.
- [ ] Add keyboard-focus, accessible-label, and responsive-layout smoke checks.
- [ ] Add explicit temporary-upload lifecycle assertions and CI failure artifacts.
- [ ] Schedule and complete a fresh manual browser/accessibility QA pass before stable v1.0; the current documented manual pass remains dated 2026-12-01.


## Browser regression coverage — 2026-12-28

- [x] Add Playwright Chromium smoke tests for all five studio sections and navigation.
- [x] Exercise synthetic CSV/TXT file-picker, processing and download flows.
- [x] Exercise Research brief generation/download, Automation preview/approval/download, and Development ZIP generation.
- [x] Add keyboard focus, accessible form-label and mobile/tablet/desktop horizontal-overflow smoke checks.
- [x] Verify rolled multipart upload temporary files are closed after request completion.
- [x] Add JUnit XML test-report artifact upload with seven-day retention; fixtures contain synthetic data only.
- [x] Keep Playwright in development-only requirements, outside Render's production dependency set.
- [ ] Schedule and complete a fresh manual production browser/accessibility QA pass before stable v1.0. The last documented manual pass remains 2026-12-01.


## Automation word-count regression — 2026-12-28

- [x] Reproduce the previously observed count of two with a fixed synthetic input containing two email addresses on separate lines.
- [x] Add a regression test for the ordered `extract_emails` then `count_words` workflow; expected output is `Word count: 2`.
- [x] Clarify that `count_words` counts whitespace-delimited tokens in the current step output, so step order affects the result.
- [x] Confirm the regression test and frontend syntax checks pass in GitHub Actions: 86 tests passed on commit `278399f` in [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).


## Final regression verification — 2026-12-28

- [x] Confirm the latest application/test commit `278399f` passes GitHub Actions CI: [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509). Subsequent commits update portfolio documentation only.
- [x] Confirm all 86 backend/API/Playwright tests pass and frontend JavaScript syntax checks pass.
- [x] Confirm the synthetic JUnit XML report is retained as a seven-day CI artifact.
- [ ] Schedule and complete a fresh manual production browser/accessibility QA pass; the last documented manual pass remains 2026-12-01.
- [ ] Capture a concise end-to-end portfolio demo and complete stable v1.0 release review.


## Portfolio presentation preparation — 2026-12-28

- [x] Add a concise demo recording guide with a five-studio storyboard, suggested narration, synthetic-data requirements, and pre-recording checklist.
- [x] Link the guide from the README and remove the redundant standalone live-demo URL.
- [ ] Complete a fresh manual production/accessibility QA pass before recording; the last documented manual pass remains 2026-12-01.
- [ ] Capture polished screenshots and publish the short portfolio walkthrough.
- [ ] Complete stable v1.0 release review; retain v0.1.0 as a pre-release until all release gates are satisfied.


## Maintenance review — 2026-12-29

- [x] Verify current `main` commit `178fd7c0c6a903a146106c7f2a775f2bc975bf80` passed CI [run #249](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52415442307).
- [x] Retain the 86-test API/Playwright regression suite and frontend syntax validation; the full 86-test run is [#232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- [x] Reconcile the Aster portfolio case study with the current 86-test status and the fresh manual QA release gate.
- [ ] Complete fresh manual production and accessibility QA using `docs/release-readiness-checklist.md`.
- [ ] Capture polished portfolio assets and complete the final release review before stable v1.0.

The previous 2026-12-01 manual browser pass remains historical evidence; it does not replace the fresh production/accessibility release gate.
