# Deep Manual QA

Claude Code plugin for manual testing of **web applications**: 1 plugin, 5 skills, 1 optional subagent.

## Skills
- `deep-manual-qa` - coordinator: plans scope, picks and runs the specialist skills in order, validates and de-duplicates findings, produces one consolidated report
- `usability-testing` - heuristic and task-based evaluation (Nielsen heuristics)
- `accessibility-testing` - WCAG 2.2 (default AA), keyboard, contrast, structure
- `compatibility-testing` - browsers, viewports, zoom, mobile/touch, baseline comparison
- `localization-testing` - translations, formats, Unicode, RTL, persistence

Each specialist skill has a `references/` folder (checklists, methods) and a `templates/` folder (report format).

## Optional subagent
`manual-test-runner` runs a full session in its own context and returns one report. Use it only on request, and never alongside other browser-using agents.

## Requirements: browser access

The plugin provides the **method** (checklists, rules, report formats). It does **not** open or drive a browser itself and bundles no MCP server, so it never conflicts with a browser tool you already use.

For a full interactive run you need one browser-driving tool already available in Claude Code, for example the Claude in Chrome extension, Playwright MCP, or computer use. Use only one at a time.

The skills pick the best tier available and always say which one was used:

1. **Browser tool:** full testing (clicks, keyboard, forms, screenshots, DOM, several browsers if supported).
2. **Installed Chrome or Edge from the command line:** rendered DOM and screenshots at several widths, no interaction (no keyboard, clicks, audio). See `skills/deep-manual-qa/references/browser-access.md`.
3. **No browser at all - guided manual mode:** Claude fetches static HTML if the URL is reachable, gives you exact manual steps, and you report observations, paste screenshots or paste DOM/Lighthouse/axe output. Claude analyzes them and writes the report, labelling the evidence as user-reported.

Anything a tier cannot cover is reported as **Not Tested**, never as passed.

If you have no browser tool and want one, installing Playwright MCP or the Claude in Chrome extension is your choice; the plugin will use it automatically. Your organization may restrict such tools.

## Install
```
/plugin marketplace add namradost-gif/deep-manual-qa
/plugin install deep-manual-qa@deep-manual-qa
```
Then `/reload-plugins`. To update later: `/plugin marketplace update deep-manual-qa`.

## Usage
- "Use deep-manual-qa to test https://example.com/checkout"
- "Run an accessibility pass on the signup form"
- "Run the manual-test-runner agent on https://example.com"

Reports are written in the language you use in the conversation.

## Principles
- Evidence-based: no invented results, measurements or compliance claims; Not Tested is never Passed.
- Test accounts and test data only; no destructive actions without permission.
- Skills run one after another. Never run several browser-using agents in parallel; parallel runs need separate browser profiles and are done only on request.

## Development
`python -m unittest discover -s tests` and `python tools/validate_plugin.py .` (checks manifests, frontmatter and that every referenced file exists). Raise `version` in `.claude-plugin/plugin.json` on every release so installed copies update.

`skills/accessibility-testing/scripts/png_contrast.py` estimates text contrast from a screenshot region (approximate, stdlib only).
