# Stable v1.0 Release Readiness Checklist

Use this checklist to collect repeatable evidence before promoting the public `v0.1.0` pre-release to stable `v1.0`. Keep automated CI, manual production QA, portfolio capture, and release approval as separate gates.

## 1. Automated verification

- [ ] Confirm the intended release commit is on `main`.
- [ ] Run the complete GitHub Actions workflow on that exact commit.
- [ ] Confirm backend/API/Playwright tests and frontend JavaScript syntax checks pass.
- [ ] Review warnings and test artifacts; investigate failures rather than treating a green partial job as a full pass.
- [ ] Confirm the test fixtures and uploaded artifacts contain synthetic data only.

**Evidence to record:** commit SHA, workflow run URL, test count, job results, and any non-blocking warnings.

## 2. Manual production browser and accessibility QA

Perform this pass in a real browser against the public deployment. Automated Playwright smoke tests are useful regression coverage, but do not substitute for this check.

### Environment record

- [ ] Record date and time, browser/version, operating system, and display/viewport dimensions.
- [ ] Confirm the public homepage loads and `/api/health` reports a healthy service.
- [ ] Use a clean browser profile and synthetic inputs only.
- [ ] Note cold-start delay separately from application errors.

### Functional journeys

- [ ] Navigate into and out of all five studios without losing the application shell.
- [ ] Data: upload synthetic CSV and XLSX files, inspect preview, run cleanup/transformation, and verify downloaded outputs.
- [ ] Documents: upload synthetic TXT, DOCX, and PDF samples where available; verify extracted content, metadata, limits, and downloaded output.
- [ ] Research: submit labeled sample notes, generate a brief, inspect references and limitation language, and export Markdown.
- [ ] Automation: preview a valid allowlisted workflow, verify the approval checkpoint, execute it, inspect logs/output, and export workflow JSON.
- [ ] Development: generate a static starter, download the ZIP, and inspect its expected files.
- [ ] Exercise representative invalid/empty inputs and confirm errors are understandable and do not break navigation.
- [ ] Verify downloads open and contain the expected synthetic output.

### Accessibility and responsive review

- [ ] Complete the primary journeys using keyboard-only navigation; check visible focus and logical focus order.
- [ ] Check form labels, names, instructions, and error announcements with an accessibility tree or screen reader.
- [ ] Inspect headings, landmarks, contrast, zoom/reflow, and controls at desktop, tablet, and mobile widths.
- [ ] Confirm dialogs, menus, upload controls, and download actions remain usable without a pointer.
- [ ] Record defects with a reproducible step, expected result, actual result, and screenshot where safe.

**Evidence to record:** environment details, each journey's pass/fail result, accessibility observations, defects/issues, and the QA date. Do not mark this gate complete based only on CI.

## 3. Portfolio assets

- [ ] Capture a clean overview image and focused screenshots for the most demonstrable studios.
- [ ] Check every image for private browser data, notifications, credentials, personal information, or accidental real data.
- [ ] Record the 75–100 second walkthrough using the [portfolio demo guide](portfolio-demo-guide.md).
- [ ] Verify narration and captions describe only implemented behavior; do not imply independent web research, arbitrary automation, or generated-site deployment.
- [ ] Review the exported video for legibility, clipping, loading delays, and privacy before publishing.

## 4. Release decision

- [ ] Confirm README, roadmap, changelog, API/setup instructions, and known limitations match the shipped behavior.
- [ ] Confirm no unresolved critical/high-severity defects remain; document accepted lower-priority issues.
- [ ] Review the final commit and CI evidence.
- [ ] Confirm the release notes describe the actual scope and limitations.
- [ ] Publish stable `v1.0` only after the manual QA and portfolio gates are complete; otherwise keep `v0.1.0` marked as a pre-release.

## Release record

| Field | Value |
|---|---|
| Candidate commit | Pending |
| CI run | Pending |
| Manual QA date / environment | Pending |
| Functional journey results | Pending |
| Accessibility findings | Pending |
| Screenshot/video links | Pending |
| Open release-blocking issues | Pending |
| Release decision / approver | Pending |

