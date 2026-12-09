# Consolidation rules

## Finding validation
For every finding check: based on an actual observation; sufficient evidence; reproduction steps; expected behavior documented or justified; severity reasonable; confidence appropriate; correct category.

Classify as:
- **Confirmed defect:** supported by sufficient evidence.
- **Potential risk:** suspicious behavior that needs more verification.
- **Recommendation:** an improvement, not necessarily a defect.

Never convert an assumption or recommendation into a confirmed defect.

## Duplicate detection
Different skills can find the same underlying problem (a menu is hard to use *and* not keyboard-accessible). Compare affected components, reproduction conditions and root causes (where known). Merge only when appropriate, keep every relevant testing reference, and **never drop a distinct accessibility, usability, compatibility or localization impact** merely because the component is the same. Link related findings instead of merging when impacts differ.

A problem seen in every environment (found by compatibility testing) is a general defect; assign it to the category that fits its nature.

## Severity and confidence
Severity (user and business impact, not technical category): Critical / High / Medium / Low. Keep the specialist skill's severity unless evidence justifies a correction, and note any change.
Confidence: High = directly observed and reproducible; Medium = observed but reproduction or interpretation incomplete; Low = potential issue needing verification. Confidence is not severity.

## Metrics aggregation
- Preserve each skill's metric definitions and report counts (x of y), not percentages.
- Do not combine incompatible denominators; do not compute from missing data; do not count untested scenarios as passed; avoid double-counting duplicates.
- Separate application-quality indicators (defects) from test-execution coverage.
- Explain the calculation basis. Never create an overall quality score without a defined, justified scoring model.

## Overall risk assessment
Summarize the main risks from findings and coverage: impact on essential journeys, accessibility barriers, environment-specific failures, localization-related data misinterpretation, number and severity of confirmed defects, untested areas. Support every statement with findings or coverage data. Do not declare release readiness.

## Final assessment outcomes
No confirmed defects in the tested scope / Defects identified / Significant risks identified / Assessment incomplete / Additional testing required.

## Mapping specialist classes to the shared Type
The consolidated report uses one set of types: **confirmed defect / potential risk / recommendation**. Keep the specialist class as a sub-label in the title or notes.

| Specialist class | Shared Type |
|------------------|-------------|
| Compatibility: confirmed defect | confirmed defect |
| Compatibility: unverified observation | potential risk |
| Compatibility: expected browser-specific difference | recommendation (or no finding) |
| Compatibility: environment limitation | not a finding: list under Testing limitations |
| Localization: confirmed translation / formatting / layout defect | confirmed defect (sub-label: translation, formatting or layout) |
| Localization: potential linguistic concern | potential risk |
| Localization: improvement recommendation | recommendation |
| Accessibility: criterion violation with evidence | confirmed defect |
| Accessibility: suspected or not measured | potential risk |
| Usability: confirmed defect / usability risk / improvement recommendation | same names |
