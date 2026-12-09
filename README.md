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

## Install
`/plugin marketplace add <path-or-repo>` then `/plugin install deep-manual-qa`.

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
`python -m unittest discover -s tests` and `python tools/validate_plugin.py .`
