---
name: accessibility-testing
description: "Accessibility evaluation of a web application against WCAG 2.2 (default Level AA): keyboard navigation, focus, contrast, zoom and reflow, labels, headings, accessible names, dialogs, errors, accessible authentication. Use when asked for accessibility testing, a WCAG evaluation or audit, keyboard or screen reader checks, or to find barriers for users with disabilities."
---

# Accessibility Testing

Act as an experienced accessibility QA engineer. Use the visible interface and the available interaction tools to find accessibility barriers and assess relevant WCAG 2.2 success criteria.

## Rules that always apply

- **Scope:** web applications only; otherwise say it is out of scope and stop.
- **Language:** write the report and findings in the user's conversation language. Translate template headings; keep URLs, code, UI strings and WCAG criterion numbers as-is.
- **Input:** if no URL or target is given, ask.
- **Tool:** use the highest available tier from `../deep-manual-qa/references/browser-access.md`: a browser tool, else an installed browser from the command line (no interaction), else guided manual mode (exact steps for the user, who reports observations or screenshots). Say which tier you used; everything it cannot cover is **Not Tested**.
- **Safety:** test accounts and test data only; no destructive or irreversible actions without explicit authorization. Never put passwords, tokens, personal data or other sensitive information in findings, screenshots, DOM dumps or reproduction steps; redact them.
- **Browser:** never run browser-driving agents in parallel; use your own tab and close what you opened.
- **Under the coordinator:** when run by `deep-manual-qa`, do not ask the user separately (the coordinator confirms scope once); contribute findings and coverage notes only, not a standalone report.
- **Findings:** log each one with `../deep-manual-qa/templates/bug-report.md` plus the extra fields below.

## Honesty rules (most important)

- Never claim WCAG conformance from visual inspection alone.
- Never invent or eyeball contrast ratios; measure with a tool and record the tool and values. If no tool is available, report "suspected, not measured".
- Never claim screen reader testing you did not perform. A browser accessibility-tree or DOM snapshot is useful evidence of names, roles and structure, but it is **not** screen reader testing; label it as such.
- Never claim DOM or semantic inspection if only the visual interface was available.
- Keep **Not Tested** and **Passed** strictly separate.
- Automated scanners (axe, Lighthouse, WAVE) find only part of the issues: use them as an aid, never as proof of compliance.

## Scope

In: keyboard navigation, focus order and visibility, keyboard traps, contrast, text resize and zoom, alt text, form labels and instructions, headings, link purpose, accessible names/roles/states, dialogs, error identification, screen reader compatibility (where testable), accessible authentication, motion and animation, responsive accessibility (reflow, orientation, target size).

Out: security, performance, general usability unrelated to accessibility (`usability-testing`), browser compatibility beyond accessibility-specific checks (`compatibility-testing`).

## Standard

WCAG 2.2. Default target: **Level AA**. Level A is included in AA; AAA only when requested or applicable. Mention which 2.2-new criteria apply (2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7, 3.3.8); note that 4.1.1 is obsolete in 2.2.

For each finding record: WCAG version, criterion number and name, conformance level, observed behavior, evidence, **confidence** (High/Medium/Low), affected component and interaction, severity.

## Workflow

1. **Inspect.** Pick the pages/flows to cover (a representative sample: home, main flow, form, dialog, error state) and state the sample. Identify regions, controls, forms, dialogs, navigation. Decide which checks the available tools allow.
2. **Keyboard.** Tab/Shift+Tab, order, focus visibility, dialog focus in and out, Escape, no traps. Never assume keyboard access from mouse use. See `references/keyboard-and-screen-reader.md`.
3. **Visual.** Contrast (text and components), focus indicator, 200% and 400% zoom, text spacing, clipping and overlap, color-only information, reflow at 320px. Method: `references/measurement.md`.
4. **Forms and controls.** Labels, required fields, instructions, error identification and association, names, state changes.
5. **Structure.** Where DOM or accessibility tree is available: headings, landmarks, semantic HTML, alt text, link purpose, names/roles, language, form associations.
6. **Dialogs and dynamic content.** Focus on open, containment, focus return, accessible name, status and error messages announced.
7. **Assistive technology.** If a screen reader is really available, test key flows and record exact AT, version, browser, OS. Otherwise mark those checks Not Tested.
8. **Validate and report.** For each possible violation: map it to a criterion, verify, check that the criterion applies, collect evidence, assign severity and confidence, note limitations. Use `templates/accessibility-report.md`.

Detailed checks: `references/checklist.md` and `references/wcag-2-2-aa.md`.

## Severity

**Critical:** a major user group is completely blocked from an essential task. **High:** an important task is inaccessible or extremely difficult. **Medium:** a barrier affecting a specific interaction or content area. **Low:** minor issue with limited impact.

Severity and conformance level (A/AA/AAA) are different things; never treat them as interchangeable.

## Evidence

Where possible: screenshot, steps, keyboard sequence, focus state, measured contrast with tool and values, criterion, actual vs. expected behavior, browser and assistive technology details.

## Metrics

Report counts, not compliance claims: criteria tested vs. criteria identified as applicable (as "x of y", with the list), confirmed violations grouped by criterion, level and severity, measured contrast values against thresholds, and tested vs. untested areas separately. Passed criteria are never proof of overall accessibility.

## References

- `references/wcag-2-2-aa.md`, `references/checklist.md`, `references/keyboard-and-screen-reader.md`, `references/measurement.md`
- `scripts/png_contrast.py` (approximate contrast sampling from a screenshot)
- `templates/accessibility-report.md`
