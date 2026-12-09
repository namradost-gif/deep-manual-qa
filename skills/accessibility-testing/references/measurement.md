# Measurement methods

## Contrast
Thresholds: normal text AA 4.5:1 (AAA 7:1); large text (>=24px, or >=18.66px bold) AA 3:1 (AAA 4.5:1); UI components and graphics AA 3:1.
Use a real tool: browser devtools contrast checker or computed styles, axe, Lighthouse, or a color-picker plus a contrast calculator. Record tool, foreground, background, ratio. If you can only see a screenshot, you may sample it with `scripts/png_contrast.py` in this skill's directory (use the skill's base directory shown when the skill loads: `python -I <skill base directory>/scripts/png_contrast.py shot.png x0 y0 x1 y1`): the result is an **approximate** estimate (anti-aliased small text rarely reaches its true colour, backgrounds may be gradients), so report it as "approx. N:1, pixel-sampled, confirm with DevTools" and never as a conformance measurement. With no tool at all, report "suspected low contrast, not measured".

## Zoom and reflow
Browser zoom to 200% and 400% (equivalent to 320 CSS px width): no loss of content or function, no two-dimensional scrolling except for data tables, maps, images.

## Text spacing (1.4.12)
Line height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em: no clipping or overlap.

## Structure
Prefer the browser accessibility tree or DOM; record that this was used. Check headings outline, landmarks, names/roles/states, form label associations, `lang`.

## Screen reader
Only if actually run. Record: NVDA/JAWS/VoiceOver/TalkBack, version, browser, OS, flow tested, what was announced. Otherwise "Not Tested".
