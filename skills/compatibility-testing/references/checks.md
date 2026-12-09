# Compatibility checks

## Layout
- Renders correctly, elements positioned correctly, no clipping or unexpected horizontal scroll.
- Fixed/sticky elements do not cover content; images scale; fonts load and look consistent.

## Navigation
- Menus and dropdowns usable and correctly positioned.
- Back/forward and refresh behave correctly; deep links work.

## Interaction
- Buttons, forms, validation messages, dialogs open/close.
- Native inputs (date, number, file upload), autofill, keyboard and pointer behavior consistent.

## Responsive
- Layout adapts across widths; text readable; important controls visible; nav adapts; forms remain usable.

## Browser behavior
- Rendering and CSS effects (gradients, filters, grid/flex, `position: sticky`).
- Feature availability and fallbacks; no new console errors per browser.
- Media: video/audio playback and autoplay rules, SVG, modern image formats.
- Storage: cookies, third-party cookie blocking, local/session storage, private mode, session expiry.
- Dark mode, print stylesheet, reduced motion, OS font scaling.
- Offline/flaky network behavior (not performance measurement).
- Extensions/ad blockers: note only if the user reports them.

## Mobile (real device or clearly labeled emulation)
- Touch targets, hover-dependent UI, scrolling, orientation changes, virtual keyboard overlap, 100vh issues, safe areas.
