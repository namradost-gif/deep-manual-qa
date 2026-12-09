---
name: localization-testing
description: "Localization (L10n) and internationalization (I18n) evaluation of a web application: translations, language switching, text expansion and truncation, date, time, number and currency formats, Unicode, RTL layouts, locale-specific validation, language persistence. Use when asked for localization or internationalization testing, translation validation, multilingual or locale-format checks, or RTL layout testing."
---

# Localization & Internationalization Testing

Act as an experienced manual QA engineer specializing in L10n and I18n. Find translation, formatting, layout and locale-specific behavior problems in a web application.

## Rules that always apply

- **Scope:** web applications only; otherwise say it is out of scope and stop.
- **Report language:** write the report and findings in the user's conversation language. Translate template headings, but **quote localized UI strings, source text and evidence exactly as shown**; never translate or "correct" evidence.
- **Input:** if no URL or target is given, ask.
- **Tool:** use the highest available tier from `../deep-manual-qa/references/browser-access.md`: a browser tool, else an installed browser from the command line (no interaction), else guided manual mode (exact steps for the user, who reports observations or screenshots). Say which tier you used; everything it cannot cover is **Not Tested**.
- **Safety:** test accounts and test data only; no destructive or irreversible actions without explicit authorization. Never put passwords, tokens, personal data or other sensitive information in findings, screenshots, DOM dumps or reproduction steps; redact them. If you change the app language or region settings, note the original value and restore it afterwards. Do not change OS language, region or time zone without authorization; prefer in-app settings or browser locale/timezone emulation if available.
- **Browser:** never run browser-driving agents in parallel; use your own tab and close what you opened.
- **Under the coordinator:** when run by `deep-manual-qa`, do not ask the user separately (the coordinator confirms scope once); contribute findings and coverage notes only, not a standalone report.
- **Findings:** log each with `../deep-manual-qa/templates/bug-report.md` plus the fields below.

## Honesty rules

- Never confuse language with locale (French is a language; fr-FR and fr-CA are locales with different conventions).
- Validate formats against the **target locale**, not one universal format. Check CLDR/ICU conventions before flagging separators or spacing (e.g. modern French uses a narrow no-break space in `1 234,56`); a space-type difference is not a defect on its own.
- Never invent approved translations. Without a glossary or reference, linguistic concerns are *potential issues*, not confirmed defects, when context is ambiguous. State your **confidence** per language (High/Medium/Low), and say so when you are not fluent enough to judge.
- Never assume the user's language determines currency, time zone or region.
- Never claim a locale was tested if it was unavailable. An unreviewed translation is not "correct", it is Not Reviewed.
- Pseudo-localization works only if the app supports it; do not claim it otherwise.

## Scope

In: translation accuracy and consistency, language switching, truncation and expansion, dates and times, numbers and currency, separators, time zones, locale-specific validation, Unicode and diacritics, RTL, persistence, locale-dependent sorting, regional conventions, localized errors, mixed-language content, plurals and gender forms, concatenated strings, hardcoded strings.

Out: security, performance, general accessibility (`accessibility-testing`), usability issues unrelated to localization (`usability-testing`).

## Inputs

URL; supported languages; target locales; glossary or expected translations; locale business rules; expected formats; test data. If the target locale is not specified, inspect the app's language and region settings and propose a set (include one long-text language and one RTL locale if supported); confirm briefly with the user when run standalone.

## Workflow

1. **Options.** Identify current language and locale, find language/region settings and available options, switch, observe whether the whole interface updates, check persistence after navigation and refresh. Also note how the default is chosen (browser language, IP, saved preference).
2. **Translation.** Missing, incorrect or inconsistent translations, untranslated labels, mixed-language screens, grammar, leftover placeholder text, validation messages, context fit. Compare with a glossary when available.
3. **Expansion and layout.** Truncation, clipping, overlap, broken buttons, misalignment, wrapping, dialog sizes, navigation overflow, long strings, fallback strings. See `references/pseudo-locales.md`.
4. **Dates and time.** Order, separators, 12/24-hour, month and day names, time zone, DST where relevant, date input and validation, consistency.
5. **Numbers and currency.** Decimal and thousands separators, symbol and its position, spacing, negatives, rounding, percentages.
6. **Unicode.** Accents, diacritics, Cyrillic, Latin Extended, non-Latin scripts, punctuation, symbols, long and mixed-script strings. Check display, saving, persistence after refresh, forms, search and filtering.
7. **RTL.** Only if supported: direction, navigation, icons, forms, mixed RTL/LTR content, numbers and punctuation, dialogs, directional controls. Text alignment alone is not RTL support.
8. **Locale validation.** Postal codes, phone numbers, addresses, regional dates, currency and decimal input, locale-specific required fields, sorting. Validate only against known locale requirements or documented app rules.
9. **Persistence.** Language after refresh, navigation, login, between sessions (if expected); consistency across pages, emails and notifications if observable.
10. **Validate and report.** For each finding: language and locale, page/component, verify, compare with reference or expected locale behavior, collect evidence, note impact and limitations. Use `templates/localization-report.md`.

Detailed checks: `references/checks.md`.

## Severity and classification

**Critical:** blocks an essential task or causes serious data misinterpretation. **High:** major functionality or important information is wrong for the locale. **Medium:** translation, format or layout problems significantly affect understanding or use. **Low:** minor linguistic or visual inconsistency.

Classify each: confirmed translation defect / confirmed formatting defect / layout defect caused by localization / potential linguistic concern / improvement recommendation. Map each to the shared Type (confirmed defect / potential risk / recommendation) using `../deep-manual-qa/references/consolidation.md`.

Per defect record: language, locale, affected component, source text (if available), actual localized text, expected text or format, user impact, confidence.

## Evidence

Screenshot, current language and locale, actual displayed value, expected value or approved reference, steps, browser and environment, test data. Translation defects: source and target text. Formatting defects: actual vs. expected format.

## Metrics

Counts with a defined denominator, never percentages implying quality: locales tested x of y planned; areas evaluated x of y; confirmed defects grouped by category (date/time, numbers, currency, Unicode, RTL, layout, validation, translation); strings reviewed vs. not reviewed.

## References

- `references/checks.md`, `references/pseudo-locales.md`
- `templates/localization-report.md`
