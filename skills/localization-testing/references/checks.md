# Localization checks

## Translation
- All visible strings translated; terminology consistent; wording fits the context.
- Error and validation messages, placeholders, tooltips, empty states, emails/notifications translated.
- No mixed-language screens; no leftover placeholder or key names (e.g. `login.title`).
- Hardcoded strings, text embedded in images, concatenated sentences that break grammar.
- Plural forms (languages with several categories, e.g. Russian, Polish, Arabic) and grammatical gender.
- Untranslated fallback strings when a translation is missing.

## Layout
- Long translations (German, Finnish, Russian) do not truncate, overlap, or break buttons; short ones (CJK) do not leave odd gaps.
- Navigation does not overflow; dialogs sized correctly; wrapping acceptable.

## Dates and time
- Order, separators, 12/24-hour, month and day names, first day of week, calendar.
- Time zone shown and applied correctly; DST edge cases; date input and validation per locale.

## Numbers and currency
- Decimal and thousands separators, symbol and position, spacing, negatives, rounding, percentages, units.
- Currency independent of UI language unless documented otherwise.

## Unicode
- Accents, diacritics, Cyrillic, CJK, emoji, mixed scripts display, save and persist (no mojibake, fallback fonts present).
- Search and filtering handle diacritics and case per locale; IME composition works in inputs.

## RTL (Arabic, Hebrew)
- `dir` set; layout mirrored; directional icons flipped; mixed-direction text and numbers readable; dialogs and forms aligned.

## Locale-specific validation
- Postal code, phone, address formats, names (single name, long names), decimal input with comma.
- Locale-aware sorting/collation.

## Persistence
- Language remains after refresh, navigation, login and (if expected) new sessions; URLs and `lang` attribute match; consistent across pages.
