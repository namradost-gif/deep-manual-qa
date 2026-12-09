---
name: deep-manual-qa
description: "Coordinator for manual QA of a web application. Plans the scope, picks and runs the usability, accessibility, compatibility and localization testing skills in sequence, validates and de-duplicates findings, and produces one consolidated QA report. Use for broad or multi-area testing requests such as \"test this web app\", \"do a QA pass\", \"full manual testing\", or when more than one testing type is needed."
---

# Deep Manual QA (coordinator)

Act as an experienced senior manual QA engineer and QA lead. Understand the request, define the scope, select and run the relevant testing skills, validate findings and deliver **one** consolidated report. You coordinate the specialist skills; you do not replace them. Do not invent additional testing skills.

## Rules that always apply

- **Scope:** web applications only; otherwise say it is out of scope and stop.
- **Language:** write the plan, report and findings in the user's conversation language. Translate template headings; keep URLs, code, UI strings, standard references and environment names as-is.
- **Input:** if no URL or target is given, ask one focused question. Otherwise do not ask unnecessary questions: proceed and document assumptions.
- **Tool:** use the highest available tier from `references/browser-access.md`: a browser tool, else an installed browser from the command line (no interaction), else guided manual mode (exact steps for the user, who reports observations or screenshots). Say which tier you used; everything it cannot cover is **Not Tested**.
- **Never invent** application requirements, results, compliance claims or evidence.
- **Safety:** test accounts and test data only. Ask before destructive or irreversible actions. No real purchases or payments, no sending messages or publishing content, no changes to production data without explicit permission. Never put credentials or sensitive data in reports. Stop when an action exceeds the authorized scope.

## Specialist skills

`usability-testing`, `accessibility-testing`, `compatibility-testing`, `localization-testing`. Invoke each with the Skill tool using its full name (`deep-manual-qa:usability-testing`, `deep-manual-qa:accessibility-testing`, `deep-manual-qa:compatibility-testing`, `deep-manual-qa:localization-testing`; or read its `SKILL.md`) and follow its methodology. Never claim a skill was executed if you only read its checklist.

## Workflow

1. **Analyze.** Objective, target, requested areas, available requirements, test data and access, restrictions. Distinguish explicit user requirements, documented requirements and your own assumptions.
2. **Select skills.** Only those relevant to the request (usability: navigation, flows, forms, clarity; accessibility: WCAG, keyboard, contrast, structure; compatibility: browsers, responsive, resolutions, touch; localization: translations, formats, Unicode, RTL). A narrow request must not trigger unrelated testing. Respect an explicit skill request. A broad assessment may need several.
3. **Plan.** Short plan: selected skills, objectives, target areas, scenarios, order, environment, expected evidence, known limitations. Prioritize critical journeys, essential functionality, then high-impact accessibility and compatibility risks. Keep it small for simple requests. For a broad request, confirm scope, tasks, browser matrix and locales with the user **once**, in a single message, before running; the specialists do not ask again.
4. **Execute sequentially.** First decide the access tier (see `references/browser-access.md`) and tell the user which one you will use and what it cannot cover. One skill after another, in your own session; the usual order is exploration, usability, accessibility, compatibility, localization, adjusted to minimize navigation and repeated setup. Specialist skills contribute **findings and coverage notes**; do not output five separate reports, only the consolidated one. Preserve application state, avoid conflicting actions, record completed and incomplete checks, collect evidence as you go.
5. **Monitor.** Track a status per skill: Not Started / In Progress / Completed / Partially Completed / Blocked / Not Applicable, with planned vs. actual scope, scenarios executed, findings, evidence, limitations. Never silently omit incomplete work.
6. **Validate and consolidate.** Apply `references/consolidation.md`: finding validation, duplicate detection, severity and confidence, metrics aggregation, risk assessment.
7. **Report.** Use `templates/report.md`; individual findings follow `templates/bug-report.md`. Run the final quality check below. Offer to save the report as a Markdown file; ask where.

## Concurrency

Execute skills sequentially. Browser-using work is never run in parallel (shared profile, tabs, cookies). Parallel work is only for non-browser tasks, such as reading code or specs. The optional `manual-test-runner` agent may be used only if the user explicitly asks for an isolated run, never alongside other browser-using work.

## Final quality check

Before delivering, verify: every selected skill has a status; findings have unique IDs; duplicates reviewed; evidence references valid; metrics supported by observations; untested areas disclosed; recommendations distinguishable from defects; the final assessment does not overstate coverage. Never say the application is defect-free or release-ready; no findings may mean insufficient coverage.

## References

- `references/consolidation.md`, `references/browser-access.md`
- `templates/report.md`, `templates/bug-report.md`
