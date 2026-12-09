# Deep Manual QA — design

## Intent
A Claude Code plugin for manual testing of **web applications**. Used at home on personal projects first, then at work. Must be portable between machines and easy to extend with own checklists.

## Goals
- 1 plugin, 5 skills, 1 optional subagent.
- Skills: `deep-manual-qa` (coordinator), `usability-testing`, `accessibility-testing`, `compatibility-testing`, `localization-testing`.
- Each specialist skill: process in `SKILL.md`, depth in `references/` (checklists), bug-report/session templates in `templates/`.
- Coordinator takes a URL or feature description, picks which test types apply, runs the specialist skills, and merges findings into one report.
- Optional subagent `manual-test-runner`: runs a test session in its own context and returns only the consolidated report.
- Skill/plugin files are in English, including trigger descriptions.
- Reports and bug reports are written in the user's language (the language they use in the conversation); templates are English but skills instruct Claude to translate headings and content to the user's language.

## Browser concurrency rule
Subagents that drive a browser (if the user has a browser tool available) can collide: shared profile, tabs, cookies, ports, or one MCP browser session.
- Only one `manual-test-runner` exists, and it is never run in parallel with another browser-using agent.
- The coordinator runs the four specialist skills **sequentially** in one context/session, not as parallel subagents.
- Parallelism is allowed only for non-browser work (e.g. reading code/specs to prepare checklists).
- The runner starts with a clean state (own tab, logged-out/test account), and closes what it opened when done.
- If the user wants parallel runs, each must use a separate browser profile/session; the skill asks first.

## Non-goals
- No browser automation / Playwright MCP (may be added later as optional steps).
- No mobile-native or desktop app testing.
- No automated test code generation.

## Anti-goals
- Skills that bloat context: checklists load only when needed.
- Project-specific content: checklists stay generic.

## Approaches considered
1. Thin skills (single file each) — simple, too shallow for work use.
2. **Skills + references/templates + optional subagent — chosen.** Depth without context bloat, extensible.
3. Plugin + browser automation — drifts from "manual", MCP may be blocked at work.

## Structure (my call)
```
DeepManualQA/
  .claude-plugin/plugin.json
  .claude-plugin/marketplace.json   # install via /plugin on any machine
  skills/
    deep-manual-qa/SKILL.md (+ templates/report.md, bug-report.md)
    usability-testing/SKILL.md (+ references/)
    accessibility-testing/SKILL.md (+ references/)
    compatibility-testing/SKILL.md (+ references/)
    localization-testing/SKILL.md (+ references/)
  agents/manual-test-runner.md
  README.md
  docs/design.md
```
Content bases (my call): Nielsen heuristics + task scenarios; WCAG 2.2 AA + keyboard/screen reader; browser/device/viewport matrix; string expansion, date/number formats, RTL, encoding.

## Left to builder
Exact checklist wording, report format details, subagent tool list. Moving to git/marketplace is the user's step; I will not push anything.
