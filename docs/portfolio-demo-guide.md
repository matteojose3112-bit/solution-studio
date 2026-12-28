# Portfolio Demo Recording Guide

A short, truthful walkthrough for presenting Solution Studio to a prospective client, recruiter, or portfolio visitor.

## Recording target

- **Length:** 75–100 seconds.
- **Format:** 16:9 desktop capture, 1080p or higher.
- **Narration:** concise voiceover or clean captions; avoid long explanations.
- **Data:** synthetic examples only. Never display client files, personal information, credentials, environment variables, or private browser tabs.
- **Environment:** use the public demo only after completing the separate manual production/accessibility QA pass. A recording is not a substitute for that QA.

## Suggested sequence

| Time | Screen/action | Suggested narration |
|---|---|---|
| 0–8s | Show the Solution Studio landing page and five studio choices. | “Solution Studio brings five practical utilities into one lightweight workspace.” |
| 8–22s | Open Data Studio; select a small synthetic CSV, inspect the preview, and show a cleanup/export result. | “The Data Studio helps inspect and prepare spreadsheet data, with downloadable outputs.” |
| 22–35s | Open Documents Studio; process a synthetic TXT or DOCX sample and show extracted text. | “Documents extracts text and metadata from common office formats.” |
| 35–48s | Open Research Studio; enter two or three clearly labeled sample source notes and generate a brief. | “Research organizes supplied notes into a structured brief and makes its source limitations explicit.” |
| 48–65s | Open Automation Studio; preview an allowlisted text workflow, show the approval step, then execute it. | “Automation runs bounded text actions with a preview and human approval checkpoint.” |
| 65–80s | Open Development Studio; generate a static starter and show the ZIP result. | “Development packages a responsive static website starter for further customization.” |
| 80–95s | Return to the five-studio overview; briefly show the repository README or test badge/results. | “The project is built with FastAPI and JavaScript, with automated API and browser regression coverage.” |

Trim or omit any segment that cannot be demonstrated reliably during the recording. Do not imply that Research independently browses or verifies sources, that Automation runs arbitrary code or external integrations, or that Development deploys generated sites.

## Pre-recording checklist

- [ ] Complete a fresh manual production browser/accessibility QA pass and record its date separately.
- [ ] Confirm the public demo and `/api/health` respond before recording.
- [ ] Use a clean browser profile with no personal bookmarks, notifications, or unrelated tabs visible.
- [ ] Prepare small synthetic CSV, TXT/DOCX, research notes, and business-site inputs.
- [ ] Confirm downloads save successfully and contain only the expected synthetic output.
- [ ] Hide the cursor when idle; keep zoom and viewport consistent.
- [ ] Capture a clean opening and closing overview; avoid showing loading delays or editing screens.
- [ ] Review the exported video for private data, inaccurate claims, clipping, and unreadable text.

## Suggested portfolio assets

1. One overview image showing all five studios.
2. One focused image each for Data, Automation, and Development.
3. A 75–100 second narrated or captioned walkthrough.
4. A short caption linking the repository, live demo, and Aster case study.

## Release boundary

The public `v0.1.0` tag remains a pre-release. Publishing a demo video or screenshots does not itself approve stable `v1.0`; complete the release review and all outstanding manual QA first.
