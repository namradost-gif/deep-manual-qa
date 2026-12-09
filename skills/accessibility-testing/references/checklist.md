# Accessibility checklist

## Keyboard
- All interactive controls reachable? Focus visible? Logical order?
- Any keyboard traps? Dialogs operable by keyboard? Focus returns correctly?
- Custom widgets (menus, tabs, comboboxes) follow expected key patterns?

## Visual
- Text contrast sufficient? Controls and focus indicators distinguishable?
- Color the only way information is conveyed?
- Layout works at 200% zoom and reflows at 320px? Usable at increased text size/spacing?

## Content
- Headings logical? Images have appropriate alternatives? Links understandable out of context?
- Page language identified? Instructions clear?
- Media: captions/transcripts for prerecorded video/audio; no content flashing more than 3 times per second; auto-playing media can be paused.

## Forms
- Labels present? Required fields communicated? Errors identified, with suggestions, and associated with fields?
- Instructions programmatically associated where applicable? Validation results accessible?
- Authentication: no cognitive-function test required; paste and password managers allowed (3.3.8).

## Interactive components
- Buttons/controls named correctly? Roles and states exposed? Dialogs accessible?
- Dynamic status messages communicated? Custom widgets keyboard-operable?

## Motion and responsiveness
- Animations can be paused; `prefers-reduced-motion` respected?
- No orientation lock; targets at least 24x24 CSS px (2.5.8); drag has an alternative (2.5.7).
