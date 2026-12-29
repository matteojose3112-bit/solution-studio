# Solution Studio

**A modular workshop for practical digital solutions.**

Solution Studio brings together five focused studios for research, document processing, data work, workflow automation and lightweight website generation. It favors deterministic code where possible, human review at decision points, and optional AI/integrations only where they add value.

## Project overview

**Problem:** Small teams often need practical help with research notes, document extraction, spreadsheet cleanup, repeatable text workflows, and simple website starting points—but these tasks are scattered across separate tools.

**Solution:** Solution Studio combines five focused utilities in one web workspace: Research, Documents, Data, Automation, and Development. Core workflows are deterministic, with review checkpoints and clear boundaries around uploaded files and generated outputs.

**Who benefits:** Freelancers, small-business operators, administrative teams, and analysts who need lightweight tools for document handling, data preparation, and repeatable office workflows.

**Key features:** Source-note briefs; PDF/DOCX/TXT text extraction; CSV/XLSX inspection and cleanup; allowlisted text automation with preview and approval; static website starter generation; downloadable outputs; API health/version endpoints.

**Technologies:** Python, FastAPI, Uvicorn, HTML, CSS, JavaScript, openpyxl, pypdf, python-docx, pytest, GitHub Actions, and Render.

## Screenshots

The screenshots below show the deployed Solution Studio interface and its five focused utilities. The images use demonstration content; do not treat them as real client data. Browse the [screenshots folder](./docs/screenshots/) to open the files individually.

![Solution Studio screenshot 1](docs/screenshots/ss%201.png)

![Solution Studio screenshot 2](docs/screenshots/ss%202.png)

![Solution Studio screenshot 3](docs/screenshots/ss%203.png)

![Solution Studio screenshot 4](docs/screenshots/ss%204.png)

![Solution Studio screenshot 5](docs/screenshots/ss%205.png)

![Solution Studio screenshot 6](docs/screenshots/ss%206.png)

[Open the live application](https://solution-studio-secb.onrender.com). The service may sleep on its free hosting tier.


## Live demo

The application is deployed as a public Render web service. The initial public demo is tagged as [v0.1.0 pre-release](https://github.com/matteojose3112-bit/solution-studio/releases/tag/v0.1.0); it is not a stable v1.0 release. The project is also featured in the [Aster portfolio](https://matteojose3112-bit.github.io/aster/) with a [dedicated case study](https://github.com/matteojose3112-bit/aster/blob/master/docs/case-studies/solution-studio.md). The health endpoint is available at [/api/health](https://solution-studio-secb.onrender.com/api/health).

- Python FastAPI backend and lightweight JavaScript frontend
- Five functional first-version studios
- Automated backend tests and frontend JavaScript syntax checks in GitHub Actions
- Free-tier hosting; the service may take longer to respond after periods of inactivity

For a concise walkthrough, see the [portfolio demo recording guide](docs/portfolio-demo-guide.md). It includes a 75–100 second storyboard, narration prompts, synthetic-data guidance, and a pre-recording checklist. Use the [stable v1.0 release readiness checklist](docs/release-readiness-checklist.md) to record the manual production/accessibility QA evidence, portfolio assets, and final release decision. Complete the separate manual QA before recording.

## The five studios

| Studio | Current capabilities |
|---|---|
| **Research** | Builds structured briefs from up to eight user-provided source notes, with key points, linked references, limitations and Markdown export |
| **Documents** | Extracts text and metadata from PDF, DOCX and UTF-8 TXT files; provides downloadable text output |
| **Data** | Inspects, validates, cleans and transforms CSV/XLSX files; exports processed data |
| **Automation** | Runs allowlisted deterministic text workflows with preview, approval checkpoint, execution logs, output download and JSON workflow export |
| **Development** | Generates a responsive static business website starter ZIP containing HTML, CSS and setup notes |

## Technology

- **Backend:** Python, FastAPI, Uvicorn
- **Frontend:** HTML, CSS and JavaScript
- **Document/data libraries:** openpyxl, pypdf, python-docx
- **Quality:** pytest and GitHub Actions CI
- **Deployment:** Render

Core workflows do not require paid APIs. Optional future integrations may include AI model providers, n8n and Supabase.

## Run locally

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
uvicorn app.main:app --reload --app-dir backend
```

Open http://127.0.0.1:8000. Interactive API documentation is at http://127.0.0.1:8000/docs.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Service health |
| GET | `/api/version` | Application version |
| POST | `/api/research/report` | Create a source-note brief |
| POST | `/api/documents/extract` | Extract document text and metadata |
| POST | `/api/data/inspect` | Inspect CSV/XLSX data |
| POST | `/api/data/clean` | Clean and export data |
| POST | `/api/data/transform` | Transform columns and export |
| POST | `/api/automation/run` | Preview or execute an allowlisted workflow |
| POST | `/api/development/generate` | Generate a static website ZIP |

## Safeguards and known limitations

- Document uploads are limited to 10 MB; PDFs to 100 pages; DOCX archive expansion to 25 MB; extracted output to 100,000 characters.
- Research Studio organizes supplied notes; it does not automatically browse the web or independently verify sources.
- Document Studio extracts text and metadata; document conversion and editing are not implemented.
- Automation Studio supports built-in text actions only. It does not run arbitrary code or shell commands, make outbound requests, persist workflows or schedule jobs.
- Development Studio generates a static one-page starter. It does not create a custom backend, deploy or host the generated site.
- Uploaded files are processed for the request only. Multipart temporary files are closed after completion; uploaded content is not retained as application data. Large uploads may be transiently spooled by the framework before cleanup.
- The public Render free-tier service may sleep when inactive.

## Latest repository verification — 2026-12-29

- Current `main` commit `178fd7c0c6a903a146106c7f2a775f2bc975bf80` passed CI [run #249](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52415442307).
- The 86-test API/Playwright suite and frontend JavaScript syntax checks remain green. The full 86-test result is recorded in [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509).
- A fresh manual production/accessibility pass remains outstanding; keep `v0.1.0` as a pre-release until the release checklist is completed.

## Tests and browser QA

Run the backend test suite from the repository root:

```bash
pytest
```

The integrated automated test suite now includes 86 tests, including Playwright browser smoke tests. API regression coverage includes malformed and empty CSV uploads, UTF-8 validation, exact and over-limit upload sizes, duplicate headers, CSV/XLSX row and archive safeguards, PDF page limits, DOCX archive expansion, extracted-text truncation, temporary-upload cleanup, and Automation approval/allowlist boundaries. Browser tests exercise all five studios, synthetic file selection, processing, downloads, navigation, keyboard focus, form labels, and responsive layouts. GitHub Actions CI runs the full suite and frontend JavaScript syntax checks.

**Manual production browser QA completed on 2026-12-01**, using synthetic test content:

| Studio | Verified workflow | Result |
|---|---|---|
| Data | CSV and XLSX file selection, preview, inspection, cleanup, download, and column transformations | Pass |
| Documents | DOCX file selection, processing, and downloaded output | Pass |
| Research | Supplied-source brief generation, key points, linked reference, limitation notice and output | Pass |
| Automation | Ordered text actions, preview/approval flow, step log, output download and workflow JSON export | Pass |
| Development | Responsive static website starter generation and ZIP download | Pass |
| Navigation | Move between all five studios and return without breaking the interface | Pass |

The Data Studio test used a synthetic workbook/CSV with five columns, six records, one duplicate and two missing values. Research output clearly states that supplied source notes are organized but not independently browsed or verified. The Automation word-count behavior is now pinned by a fixed regression fixture: `Contact: alex@example.com` followed by `Backup: sam@example.org`, processed with `extract_emails` and then `count_words`, produces `Word count: 2`. The count applies to whitespace-delimited tokens in the output of the preceding step.

This was a user-operated browser check. Browser/OS details and automated browser traces were not captured. The completed manual file-picker checks close the scope of [issue #7](https://github.com/matteojose3112-bit/solution-studio/issues/7). The 86-test automated suite and CI results are separate from the manual QA record; automated browser smoke tests do not replace a fresh manual production/accessibility review. The next manual browser QA pass is not yet scheduled and remains a pre-v1.0 requirement.

## Repository structure

- `backend/` — FastAPI routes, processing services and tests
- `frontend/` — browser interface, studio modules and styles
- `docs/` — architecture and project documentation
- `examples/` — synthetic demonstration material
- `.github/` — CI workflows
- `ROADMAP.md` — implementation status and next phases
- `CHANGELOG.md` — project changes

## Principles

1. Start with the client's actual task and required deliverable.
2. Use AI only when it improves the result.
3. Validate inputs and outputs; preserve human oversight.
4. Protect private files, customer data and credentials.
5. Keep modules reusable, testable and independently understandable.
6. Prefer complete, reliable demonstrations over unfinished feature counts.

Never commit API keys, credentials, private client documents or real customer data. Use synthetic or explicitly authorized sample data.

## License

MIT. See [LICENSE](LICENSE).

## Maintenance review — 2026-12-20

The current five-studio release remains deployed on Render. The integrated backend suite is documented at 58 passing tests, and manual browser QA for all five studios, file selection/download paths, and navigation was completed on 2026-12-01 using synthetic data. Research still organizes user-supplied notes rather than independently browsing or verifying sources; Automation remains allowlisted and non-scheduled; generated websites are static starters only.

Dependency maintenance is configured through weekly Dependabot checks for backend Python packages and GitHub Actions. Compatible Python minor/patch updates are grouped for review; generated dependency pull requests remain unmerged until their changes and CI results are reviewed. The latest main-branch CI run for the current maintenance baseline passed.

## Maintenance review — 2026-12-21

- Reviewed the FastAPI route/service layout, CSV/XLSX/document handling paths, dependency constraints, and CI workflow.
- The current `main` baseline `4bbda0f` has a successful GitHub Actions CI run. The existing five-studio MVP, 58-test backend suite, and documented manual browser QA remain the verified scope.
- Research continues to organize supplied material rather than independently browse/verify sources; automation remains local and allowlisted; document conversion/editing and persistent uploaded-file storage are not claimed.
- Nine dependency-update PRs remain open for individual compatibility review. No dependency PR was merged and no Render configuration, production service, or client data was changed.
- No additional application-code change was justified by this review; preserve the current bounded modules and test coverage.

## Follow-up code cleanup — 2026-12-21

A source review found a redundant exception tuple in DOCX extraction: `except (BadZipFile, Exception)` was equivalent to `except Exception`. Removed the redundant `BadZipFile` import and simplified the handler without changing the error boundary or user-facing message. The existing DOCX archive-entry and uncompressed-size limits remain intact. The change is committed as `5e2fb2b`.

The post-cleanup GitHub Actions CI run completed successfully on `main` at commit `f6911c5` (run [#50901561274](https://github.com/matteojose3112-bit/solution-studio/actions/runs/50901561274)). Backend tests and frontend syntax checks passed.

## Maintenance review — 2026-12-25

- Rechecked the repository's documented product scope, five-studio architecture, dependency constraints, CI workflow, and current open dependency pull requests.
- The latest main-branch commit at review time is `9ac7827`; GitHub Actions CI run [#178](https://github.com/matteojose3112-bit/solution-studio/actions/runs/51076129953) completed successfully on that exact commit.
- The documented verification baseline remains 58 backend tests plus frontend JavaScript syntax checks; the manual browser QA record remains dated 2026-12-01 and used synthetic data.
- Nine Dependabot pull requests remain open for individual compatibility review. No dependency PR was merged.
- The v0.1.0 tag remains a pre-release; stable v1.0 still depends on release review and portfolio polish.
- No new application-code change was justified by this maintenance pass. No Render configuration, production service, credentials, or client data was changed.


## Maintenance review — 2026-12-28

- Reviewed the latest `main` state, repository security policy, CI workflow, dependency queue, and existing five-studio verification record.
- Reviewed Dependabot updates for `actions/checkout`, `pypdf`, `openpyxl`, and `uvicorn`. Merged PRs #10 and #16 after their CI checks passed; consolidated the compatible `openpyxl` and `uvicorn` requirement updates directly on `main` after their PR branches conflicted with the updated requirements file. Superseded PRs #13 and #14 were closed.
- The resulting dependency baseline is `actions/checkout@v7`, `pypdf>=7.4.2,<8.0`, `openpyxl>=3.1.5,<4.0`, and `uvicorn[standard]>=0.58.0,<1.0`.
- GitHub Actions CI passed on the dependency consolidation commit `4bba642` (run [#199](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408556285)); the backend test suite and frontend JavaScript syntax checks completed successfully.
- No Render settings, hosted service configuration, credentials, or client data were changed. The existing 58-test and 2026-12-01 manual browser QA records remain the documented verification baseline; no new manual browser QA was performed during this review.


## API regression coverage — 2026-12-28

- Expanded the automated backend suite from 58 to 73 tests with synthetic-only API regression cases.
- Added upload-boundary checks for empty, malformed, invalid-encoding, exact-limit and over-limit CSV content; duplicate headers; and oversized document uploads.
- Added document safeguards for invalid UTF-8, PDF page-count limits, DOCX archive expansion, output-text truncation, and safe filename handling.
- Added Automation API checks for unsupported actions, invalid empty inputs/steps, and explicit approval-disabled execution of allowlisted actions.
- GitHub Actions CI passed on the final test commit `80ff43c` in [run #204](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52408930984), including backend tests and frontend JavaScript syntax checks.
- The documented manual browser QA remains the 2026-12-01 synthetic-data pass. No new browser or accessibility QA was performed; schedule another manual pass before stable v1.0.
- Uploaded files and workflow inputs remain in-memory only. No Render settings, hosted service, credentials, or client data were changed.


## Browser regression coverage — 2026-12-28

- Added Playwright Chromium smoke tests for the five studio sections and navigation, CSV and TXT file-picker processing, output downloads, Research brief generation, Automation preview/approval, and Development ZIP generation.
- Added keyboard-focus, accessible-label presence, and responsive-width smoke checks at mobile, tablet and desktop viewport widths.
- Added an upload lifecycle regression assertion proving a disk-rolled multipart temporary file is closed after request completion.
- Added a separate `backend/requirements-dev.txt` so Playwright is installed for development/CI tests without adding it to the Render runtime dependencies.
- CI stores the JUnit XML test report as a seven-day artifact. Fixtures are synthetic; no user documents are uploaded.
- The current automated test suite contains 86 tests. A fresh manual production browser/accessibility QA date has not yet been scheduled.


## Latest automated verification — 2026-12-28

- The latest application/test commit, `278399f`, passed GitHub Actions CI in [run #232](https://github.com/matteojose3112-bit/solution-studio/actions/runs/52410675509). Subsequent commits only update portfolio documentation.
- The backend/browser job collected and passed all **86 tests** (including Playwright Chromium smoke checks); frontend JavaScript syntax checks also passed.
- CI uploaded the synthetic JUnit test report as a seven-day artifact. The run reported one third-party Starlette/httpx deprecation warning; it did not fail the suite.
- This automated result does not constitute a new manual production browser/accessibility review. The last documented manual pass remains 2026-12-01, and a fresh pass is still required before stable v1.0.
