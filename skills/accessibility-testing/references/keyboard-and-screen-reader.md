# Keyboard and screen-reader checklist

Items marked *(best practice)* are not WCAG success criteria: report them as recommendations.

## Keyboard (2.1.1, 2.1.2, 2.4.3, 2.4.7)
- Tab/Shift+Tab reaches every interactive element in logical order.
- Focus indicator always visible and not hidden by sticky content (2.4.11).
- Enter/Space activate buttons; Enter on links; arrows in menus, tabs, radios (expected widget key patterns).
- Esc closes dialogs/menus; focus returns to the trigger.
- Modals trap focus while open and not afterwards; no other keyboard traps.
- Bypass blocks (2.4.1): a skip link, landmarks, or headings.

## Screen reader (NVDA/JAWS on Windows, VoiceOver on Mac/iOS, TalkBack)
Only claim this if a screen reader was actually run; an accessibility-tree snapshot is structure evidence, not screen reader testing.
- Page title present (2.4.2); headings outline makes sense. One `h1` per page is a *(best practice)*.
- Landmarks (header, nav, main, footer) help navigation (1.3.1 / 2.4.1 techniques); their absence is a recommendation unless no other bypass mechanism exists.
- Every control has an accessible name, role and state (4.1.2): expanded, selected, checked.
- Form fields have labels; errors are announced and linked to fields (3.3.1, 3.3.3).
- Dynamic updates use live regions / status roles (4.1.3).
- Images, icons, and links have meaningful text; "click here" is a finding (2.4.4).

## Visual
- Contrast, zoom 200%/400%, text spacing, reduced motion, high-contrast mode.
