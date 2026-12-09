# Pseudo-localization

Use only if the app or its build supports a pseudo-locale (or the user can enable one); otherwise skip and say so. Never claim to have run it otherwise.

- **Accented:** "Account" -> "[Àççòûñţ !!!]" reveals hardcoded strings and non-Unicode handling.
- **Expanded:** pad strings ~30-40% to find truncation.
- **RTL:** mirror or wrap with RTL marks to test mirroring.

Brackets at both ends show clipped text; strings that stay plain are hardcoded or not externalized.

Without a pseudo-locale, approximate expansion with the longest real translation available.
