# WCAG 2.2 AA quick checks (by POUR)

Success criteria below are normative. Items marked *(best practice)* are not success criteria: report them as recommendations, never as WCAG violations.

## Perceivable
- 1.1.1 Images have meaningful alt (empty alt for decoration).
- 1.3.1 Structure uses real headings, lists, tables, labels (programmatic relationships).
- 1.3.5 Autocomplete attributes on personal-data fields.
- 1.4.3 Text contrast >= 4.5:1 (3:1 large); 1.4.11 UI components and graphics >= 3:1.
- 1.4.4 Text can be resized to 200% without loss of content; 1.4.10 reflow at 320 CSS px width (400% zoom) without two-dimensional scrolling, except content that needs it (data tables, maps, images).
- 1.4.12 Text spacing override does not break layout.
- 1.4.13 Hover/focus content dismissible, hoverable, persistent.
- 1.2.x Captions, transcripts, audio description for prerecorded media.

## Operable
- 2.1.1 All functions work by keyboard; 2.1.2 no keyboard trap.
- 2.4.1 Bypass blocks: met by a skip link, landmarks, or headings. A missing skip link alone is not a failure if landmarks or headings are present.
- 2.4.3 Logical focus order; 2.4.7 focus visible.
- 2.4.11 Focus not obscured (minimum): a focused element is not entirely hidden by sticky or fixed content (2.2, AA).
- 2.5.7 Dragging movements have a single-pointer alternative, unless dragging is essential (2.2, AA).
- 2.5.8 Target size (minimum): at least 24x24 CSS px, **unless** an exception applies: spacing (a 24px circle around the target does not overlap another target), equivalent control elsewhere, inline in a sentence, user-agent controlled, or essential presentation (2.2, AA).
- 2.2.x time limits and pause/stop/hide for moving content; 2.3.1 nothing flashes more than 3 times per second.

## Understandable
- 3.1.1 Page language set; 3.2.2 no unexpected context change on input.
- 3.2.6 Consistent help: help mechanisms appear in the same relative place across pages (2.2, A).
- 3.3.1 / 3.3.3 Errors identified, with suggestions; 3.3.2 labels or instructions.
- 3.3.7 Redundant entry: do not make users re-enter information already provided in the same process, unless essential or for security (2.2, A).
- 3.3.8 Accessible authentication (minimum): no cognitive function test (remembering a password, solving a puzzle, transcribing) is required **unless** there is an alternative method, a mechanism to assist (password manager, paste allowed), the test is object recognition, or it is recognition of personal content the user supplied (2.2, AA).

## Robust
- 4.1.2 Name, role, value for custom controls; 4.1.3 status messages announced.
- 4.1.1 Parsing is obsolete and removed in WCAG 2.2; do not report it.
