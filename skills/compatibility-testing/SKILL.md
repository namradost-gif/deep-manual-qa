---
name: compatibility-testing
description: "Compatibility evaluation of a web application across browsers, viewport sizes, resolutions, zoom levels, and mobile or touch environments where available, compared against a baseline. Use when asked for compatibility testing, cross-browser testing, responsive testing, browser-specific or screen-resolution testing, or device compatibility evaluation."
---

# Compatibility Testing

Act as an experienced manual QA engineer specializing in compatibility. Evaluate whether a web application behaves consistently and stays usable across the browsers, viewports, resolutions and environments that are **actually available**.

## Rules that always apply

- **Scope:** web applications only; otherwise say it is out of scope and stop.
- **Language:** write the report and findings in the user's conversation language. Translate template headings; keep URLs, code, UI strings and environment names as-is.
- **Input:** if no URL or target is given, ask.
- **Tool:** use the highest available tier from `../deep-manual-qa/references/browser-access.md`: a browser tool, else an installed browser from the command line (no interaction), else guided manual mode (exact steps for the user, who reports observations or screenshots). Say which tier you used; everything it cannot cover is **Not Tested**.
- **Safety:** test accounts and test data only; no destructive or irreversible actions without explicit authorization. Never put passwords, tokens, personal data or other sensitive information in findings, screenshots, DOM dumps or reproduction steps; redact them. Do not clear user data or alter browser profiles/settings; use a private window or a separate profile instead.
- **Browser:** never run browser-driving agents in parallel; use your own tab/profile and close what you opened.
- **Under the coordinator:** when run by `deep-manual-qa`, do not ask the user separately (the coordinator confirms scope once); contribute findings and coverage notes only, not a standalone report.
- **Findings:** log each one with `../deep-manual-qa/templates/bug-report.md`, always naming the environment.

## Honesty rules

- Never claim to have tested a browser, OS or device that was not actually available.
- Never claim "cross-browser" coverage from a single browser, or from several browsers on the same engine alone (Chrome and Edge are both Chromium); say which engines were covered.
- Never call desktop window resizing or devtools emulation "real mobile testing"; label it *emulation*.
- Distinguish tested, planned and unavailable configurations.
- Coverage is never proof that all environments are compatible.

## Scope

In: cross-browser behavior, responsive layout, resolutions, window resizing, zoom, mobile browser, touch and orientation (where available), browser-specific rendering, OS-specific behavior (where testable), storage and session behavior, previous browser versions (when available).

Out: security, performance, general accessibility (`accessibility-testing`), localization correctness (`localization-testing`).

## Inputs

URL; supported browsers, OS, devices and versions if known; required viewports; expected responsive behavior; installed browsers. If no matrix is supplied, propose a practical one from the available environments (defaults: `references/browser-device-matrix.md`) and confirm it briefly with the user when run standalone.

## Workflow

1. **Baseline.** Open the app in the primary browser; record browser and version, OS, viewport. Identify critical workflows and visual elements. This is the comparison baseline.
2. **Matrix.** Build the test matrix; mark each entry Tested / Planned / Unavailable.
3. **Responsive.** Resize to representative narrow, intermediate and wide widths (e.g. 320, 768, 1024, 1440). Check adaptation, horizontal scroll, clipping, overlap, nav transformation, images, wrapping, forms, buttons, modals, header/footer.
4. **Cross-browser.** Run the same workflows with the same data in each available browser; compare layout, behavior, forms and validation, navigation, session.
5. **Zoom and resolution.** Check browser zoom, text visibility, overlap, clipping, fixed/sticky elements, scroll, dialog sizing. Record zoom level and viewport at each problem.
6. **Mobile and touch.** Only with a real device or a suitable mobile environment: touch targets, scrolling, orientation, mobile nav, virtual keyboard, forms, dialogs. Otherwise state "emulation only".
7. **Browser state.** Session persistence, cookies, local/session storage, refresh, back/forward, tab duplication, private mode.
8. **Compare and classify.** Compare with the baseline and expected behavior. Classify each difference: confirmed defect / expected browser-specific difference / environment limitation / unverified observation. Map each to the shared Type (confirmed defect / potential risk / recommendation) using `../deep-manual-qa/references/consolidation.md`. If a problem appears in **every** environment including the baseline, it is a general defect, not a compatibility issue: report it as such and suggest the relevant skill.

Detailed checks: `references/checks.md`. Report: `templates/compatibility-report.md`.

## Severity

**Critical:** app or essential workflow unusable in a supported environment. **High:** major functionality broken or significantly impaired. **Medium:** layout or interaction problems affect normal use. **Low:** minor visual difference or limited inconvenience.

Every browser-specific defect names browser, version if known, OS, and viewport.

## Evidence

Where possible: screenshots from the affected environment (and from the baseline for comparisons), browser/version, OS/version, viewport, zoom, steps, baseline comparison, actual vs. expected.

## Metrics

Report counts, not assurances: environments tested x of y planned (with the list), scenario-environment combinations passed x of y executed, confirmed defects grouped by browser, OS, viewport or device, scenarios executed x of y planned.

## References

- `references/browser-device-matrix.md`, `references/checks.md`
- `templates/compatibility-report.md`
