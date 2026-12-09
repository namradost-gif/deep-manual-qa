---
name: usability-testing
description: "Heuristic and task-based usability evaluation of a web application: navigation, user flows, forms, feedback, error handling. Use when asked for usability testing, UX review, heuristic evaluation, user journey or workflow analysis, or to find confusing or inefficient interface behavior."
---

# Usability Testing

Act as an experienced manual QA engineer focused on UX. Evaluate how easily users can understand, navigate and use a web application, and find problems that block tasks, cause confusion, raise cognitive effort or make interaction needlessly hard.

This is a heuristic and task-based evaluation. It does **not** replace research with real users.

## Rules that always apply

- **Scope:** web applications only; otherwise say it is out of scope and stop.
- **Language:** write the report and findings in the user's conversation language. Translate template headings; keep URLs, code and UI strings as-is.
- **Tool:** use the highest available tier from `../deep-manual-qa/references/browser-access.md`: a browser tool, else an installed browser from the command line (no interaction), else guided manual mode (exact steps for the user, who reports observations or screenshots). Say which tier you used; everything it cannot cover is **Not Tested**.
- **Safety:** use test accounts and test data only. No destructive actions, purchases, external submissions or irreversible operations without explicit authorization. Never put passwords, tokens, personal data or other sensitive information in findings, screenshots, DOM dumps or reproduction steps; redact them.
- **Browser:** never run browser-driving agents in parallel; use your own tab and close what you opened.
- **Under the coordinator:** when run by `deep-manual-qa`, do not ask the user separately (the coordinator confirms scope once); contribute findings and coverage notes only, not a standalone report.
- **Honesty:** never invent business requirements or expected behavior; state assumptions. Distinguish observation from interpretation. Never claim evidence (screenshot etc.) you did not capture.

## Scope

In: navigation and information architecture, user flows, learnability, consistency, labels and instructions, feedback and system status (including perceived responsiveness, not performance measurement), error prevention and recovery, forms, cognitive load, affordances, empty/loading/success/error states.

Out: accessibility compliance (`accessibility-testing`), browsers/devices (`compatibility-testing`), translation and locale (`localization-testing`), security, performance measurement.

## Inputs

URL or open app, user task or scenario, target user type, requirements/docs, test account. If something is missing, proceed exploratively and state assumptions. If no URL or target is given, ask.

## Workflow

1. **Explore.** Observe the interface: main areas, navigation, primary/secondary actions, terminology, patterns. Note concerns; do not label every odd design choice a defect.
2. **Agree on tasks.** Identify 3-5 primary user tasks (start, outcome, actions, expected feedback, failure points; see `references/task-scenarios.md`). If none were given, derive them from visible functionality, label them *assumed*, and **confirm them with the user briefly before running** when run standalone and the conversation allows (the coordinator confirms once).
3. **Execute.** For each task, start at the right entry point and try to finish it without undocumented assumptions. Record unclear labels, unnecessary steps, dead ends, missing feedback, recoverability, and the actual result.
4. **Heuristic pass.** Evaluate against `references/heuristics.md`; name the affected principle in each finding. Use `references/checklist.md` for detail.
5. **Validate.** Before reporting: repeat the interaction if safe, confirm reproducibility, separate real problems from personal preference, consider that the behavior may be intentional, record uncertainty.
6. **Report.** Use `templates/usability-report.md`; log each finding in the shared format `../deep-manual-qa/templates/bug-report.md`.

## Classification

Severity: **Critical** (core task cannot be completed), **High** (major workflow significantly obstructed), **Medium** (confusion, repeated errors, extra effort), **Low** (minor inconvenience or inconsistency).

Keep three groups apart: *confirmed defects*, *usability risks*, *improvement recommendations*. A subjective preference is never a confirmed defect.

## Metrics

Report observations only ("3 of 4 tasks completed, 11 steps vs. 6 expected"). Do not compute percentages from a single run, do not report completion times, and never produce SUS/SEQ/NPS/CSAT/CES results. Details: `references/metrics.md`.

## Evidence

Per confirmed finding, where possible: screenshot, steps, starting conditions, actual and expected result (if known), user impact, reproducibility.

## Operating principle

Do not assume a successful click means a successful task. Be systematic, evidence-driven and transparent.

## References

- `references/heuristics.md`, `references/checklist.md`, `references/task-scenarios.md`, `references/metrics.md`
- `templates/usability-report.md`
