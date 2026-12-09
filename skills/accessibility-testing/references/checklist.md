# Accessibility checklist

Details and exceptions per criterion: `wcag-2-2-aa.md`.

## Keyboard
- All interactive controls reachable? Focus visible and not obscured? Logical order?
- Any keyboard traps? Dialogs operable by keyboard? Focus returns correctly?
- Custom widgets (menus, tabs, comboboxes) follow expected key patterns?

## Visual
- Text contrast sufficient? Controls and focus indicators distinguishable?
- Color the only way information is conveyed?
- Layout works at 200% zoom and reflows at 320px? Usable at increased text size/spacing?

## Content
- Headings logical? Images have appropriate alternatives? Links understandable out of context?
- Page language identified? Instructions clear?
- Media: captions/transcripts for prerecorded video/audio; nothing flashing more than 3 times per second; auto-playing media can be paused.

## Forms
- Labels present? Required fields communicated? Errors identified, with suggestions, and associated with fields?
- Instructions programmatically associated where applicable? Validation results accessible?
- Authentication (3.3.8): a cognitive function test is only acceptable with an alternative, an assist mechanism (paste, password manager), object recognition, or personal-content recognition.
- Redundant entry (3.3.7): information already entered in the same process is not requested again unless essential or for security.

## Interactive components
- Buttons/controls named correctly? Roles and states exposed? Dialogs accessible?
- Dynamic status messages communicated? Custom widgets keyboard-operable?

## Motion and responsiveness
- Animations can be paused; `prefers-reduced-motion` respected?
- No orientation lock; targets at least 24x24 CSS px unless an exception applies (2.5.8); drag has a single-pointer alternative (2.5.7).
