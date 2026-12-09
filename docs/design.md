# Deep Manual QA - design

## Intent
A Claude Code plugin for manual testing of **web applications**. Used at home on personal projects first, then at work. Portable between machines, easy to extend with own checklists, and safe to install next to browser tools a user already has.

## Goals
- 1 plugin, 5 skills, 1 optional subagent.
- Skills: `deep-manual-qa` (coordinator), `usability-testing`, `accessibility-testing`, `compatibility-testing`, `localization-testing`.
- Each specialist skill: process in `SKILL.md`, depth in `references/`, report format in `templates/`.
- Coordinator: takes a URL or feature, plans scope, confirms it once, runs the specialists sequentially, validates and de-duplicates findings, produces one consolidated report.
- Optional subagent `manual-test-runner`: runs a whole session in an isolated context. It cannot ask the user questions; it records assumptions and open questions in its report.
- Skill and plugin files are in English; reports are written in the user's conversation language (UI strings and evidence quoted exactly).
- Evidence-based: no invented results, measurements or compliance claims; Not Tested is never Passed; counts instead of percentages.

## Browser access (tiers)
The plugin does not drive a browser and bundles no MCP server, so it never conflicts with a tool the user already has. Skills pick the highest available tier and report which was used (`skills/deep-manual-qa/references/browser-access.md`):
1. A browser tool (extension, Playwright MCP, computer use): full interactive testing.
2. An installed Chrome/Edge from the command line: rendered DOM and screenshots, no interaction.
3. Guided manual mode: exact steps for the user, who reports observations or pastes screenshots.

## Browser concurrency rule
Browser-using agents can collide (shared profile, tabs, cookies, ports).
- One browser tool per session; never a second one alongside it.
- The coordinator runs the specialist skills sequentially; `manual-test-runner` is used only on explicit request and never in parallel with another browser-using agent.
- Parallel work only for non-browser tasks (reading code or specs). Parallel browser runs only if the user asks, each with a separate profile.
- Start from a clean state (own tab or temporary profile, test account) and clean up afterwards.

## Non-goals
- Bundling or installing browser automation (the user chooses their tool).
- Mobile-native or desktop app testing.
- Generating automated test code.

## Anti-goals
- Skills that bloat context: checklists load only when needed.
- Project-specific content: checklists stay generic.
- Overclaiming: no conformance statements or "defect-free / release-ready" conclusions.

## Structure
```
.claude-plugin/plugin.json, marketplace.json
skills/<skill>/SKILL.md, references/, templates/   (accessibility also has scripts/png_contrast.py)
skills/deep-manual-qa/references/{consolidation,browser-access}.md
skills/deep-manual-qa/templates/{report,bug-report}.md
agents/manual-test-runner.md
tools/validate_plugin.py, tests/
```

## Release
Raise `version` in `plugin.json` on every release so installed copies update. Publishing to git is the owner's step.
