> **Historical document.** Initial implementation plan; the plugin was later renamed to Deep Manual QA and changed (see `docs/design.md` and the README for the current state).

# Deep Manual QA Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Claude Code plugin with 5 manual web-testing skills and 1 optional subagent.

**Architecture:** Plugin root is the repository root. Each skill = `SKILL.md` (process) + `references/` (checklists) + optional `templates/`. Coordinator runs specialists sequentially; one optional runner subagent. A Python validator script checks structure (the "test").

**Tech Stack:** Markdown + YAML frontmatter, JSON manifests, Python 3 (stdlib only) for the validator.

**Spec:** `docs/design.md`

## Global Constraints

- Plugin name: `deep-manual-qa`. Skill dirs: `deep-manual-qa`, `usability-testing`, `accessibility-testing`, `compatibility-testing`, `localization-testing`. Agent: `manual-test-runner`.
- All plugin files in English, including `description` triggers.
- Reports/bug reports are written in the user's conversation language (skills must say so explicitly).
- Web applications only; no browser automation required, no mobile-native/desktop.
- Browser rule: coordinator runs specialists sequentially; runner never parallel with another browser-using agent; clean state (own tab, test account), closes what it opened; parallel runs only if user asks and uses separate profiles.
- Checklists generic, not project-specific. Bases: Nielsen heuristics + task scenarios; WCAG 2.2 AA + keyboard/screen reader; browser/device/viewport matrix; string expansion, date/number formats, RTL, encoding.
- **Skill `description` text is supplied by the user.** Before writing each skill's `description`, ask the user for it; do not invent it. Until supplied, use `description: TODO-from-user` and the validator reports it as a warning.
- Never push to git or contact remotes.

## Review Focus

- Skill invoked on a non-web target (mobile app, CLI): skill says it is out of scope and stops.
- User writes in Russian (or any non-English language): report headings and content follow that language.
- No URL/feature given to coordinator: it asks for one instead of guessing.
- Browser tool unavailable: skills fall back to manual step instructions for the user.
- Two test types requested at once: run sequentially, never spawn parallel browser agents.

---

### Task 1: Scaffold and validator

**Files:**
- Create: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md`, `tools/validate_plugin.py`, `tests/test_validate_plugin.py`

**Interfaces:**
- Produces: `validate(root: pathlib.Path) -> tuple[list[str], list[str]]` returning `(errors, warnings)`.

- [ ] **Step 1: Write failing tests** in `tests/test_validate_plugin.py`: `test_missing_manifest_is_error` (empty tmp dir → error mentions `plugin.json`), `test_valid_skill_passes` (tmp plugin with one skill whose frontmatter has `name` equal to its dir and a real `description` → no errors), `test_todo_description_is_warning`, `test_name_dir_mismatch_is_error`, `test_agent_missing_frontmatter_is_error`.
- [ ] **Step 2: Run** `python -m unittest discover -s tests -v` — Expected: FAIL (module missing).
- [ ] **Step 3: Implement `validate`** in `tools/validate_plugin.py`: checks `plugin.json` has `name`; each `skills/*/SKILL.md` and `agents/*.md` has frontmatter with `name`+`description`; skill `name` equals dir name; `TODO-from-user` description → warning. Parse frontmatter by hand (stdlib only). Add `__main__` printing results, exit 1 on errors.
- [ ] **Step 4: Run tests** — Expected: PASS.
- [ ] **Step 5: Create manifests and README.** `plugin.json`: name `deep-manual-qa`, version `0.1.0`, description, author left empty. `marketplace.json`: one plugin entry with `source: "./"`. README: install via `/plugin marketplace add <path-or-repo>`.

### Task 2: Coordinator skill `deep-manual-qa`

**Files:**
- Create: `skills/deep-manual-qa/SKILL.md`, `skills/deep-manual-qa/templates/report.md`, `skills/deep-manual-qa/templates/bug-report.md`

**Interfaces:**
- Consumes: specialist skill names from Global Constraints.
- Produces: templates the specialists reference by relative path `../deep-manual-qa/templates/bug-report.md`.

- [ ] **Step 1: Ask the user for this skill's `description`.** Write it verbatim into frontmatter.
- [ ] **Step 2: Write `SKILL.md`:** flow = ask for URL/feature if missing → scope check (web only) → choose test types with a short rationale → run chosen specialists sequentially → merge into `templates/report.md` → offer `manual-test-runner`. Include the browser concurrency rule and the "write in user's language" rule.
- [ ] **Step 3: Write templates:** report (summary, scope, environment, findings by severity, coverage, not-tested); bug report (title, severity, steps, expected, actual, environment, evidence).
- [ ] **Step 4: Run** `python tools/validate_plugin.py .` — Expected: no errors.

### Task 3: Usability skill

**Files:** Create `skills/usability-testing/SKILL.md`, `skills/usability-testing/references/heuristics.md`, `references/task-scenarios.md`

- [ ] **Step 1: Ask user for `description`**; write verbatim.
- [ ] **Step 2: Write `SKILL.md`:** process (define user goals → run task scenarios → score against heuristics → log bugs via shared template), language rule, scope check.
- [ ] **Step 3: Write references:** 10 Nielsen heuristics each with 3–5 concrete checks; scenario template (goal, start, success, time/steps, friction notes).
- [ ] **Step 4: Run validator** — Expected: no errors.

### Task 4: Accessibility skill

**Files:** Create `skills/accessibility-testing/SKILL.md`, `references/wcag-2-2-aa.md`, `references/keyboard-and-screen-reader.md`

- [ ] **Step 1: Ask user for `description`**; write verbatim.
- [ ] **Step 2: Write `SKILL.md`** (same shape as Task 3; findings cite WCAG success-criterion numbers).
- [ ] **Step 3: Write references:** WCAG 2.2 AA checks grouped by POUR; keyboard checklist (tab order, focus visible, traps, skip link); screen-reader checklist (landmarks, names, live regions, forms), zoom/contrast/reflow.
- [ ] **Step 4: Run validator** — Expected: no errors.

### Task 5: Compatibility skill

**Files:** Create `skills/compatibility-testing/SKILL.md`, `references/browser-device-matrix.md`, `references/checks.md`

- [ ] **Step 1: Ask user for `description`**; write verbatim.
- [ ] **Step 2: Write `SKILL.md`:** choose matrix by project analytics or defaults, run core flows per combo, record deviations.
- [ ] **Step 3: Write references:** default matrix (latest Chrome, Firefox, Safari, Edge; iOS Safari, Android Chrome; viewports 320/768/1024/1440); checks (layout, forms, media, storage/cookies, print, offline, input methods).
- [ ] **Step 4: Run validator** — Expected: no errors.

### Task 6: Localization skill

**Files:** Create `skills/localization-testing/SKILL.md`, `references/checks.md`, `references/pseudo-locales.md`

- [ ] **Step 1: Ask user for `description`**; write verbatim.
- [ ] **Step 2: Write `SKILL.md`** (same shape).
- [ ] **Step 3: Write references:** string expansion/truncation, dates/times/time zones, numbers/currency, plurals, sorting, RTL mirroring, encoding/fonts, untranslated/hardcoded strings, locale switching persistence; pseudo-locale technique.
- [ ] **Step 4: Run validator** — Expected: no errors.

### Task 7: Optional subagent and final check

**Files:** Create `agents/manual-test-runner.md`; Modify `README.md`

- [ ] **Step 1: Write agent** with frontmatter `name: manual-test-runner`, a description (ask the user to confirm wording), `tools: Read, Glob, Grep` plus browser tools only if the user lists them. Body: run one session in own context, sequential, clean browser state, return only the consolidated report in the user's language.
- [ ] **Step 2: Update README** with skills list, usage examples, concurrency rule.
- [ ] **Step 3: Run** `python -m unittest discover -s tests -v` and `python tools/validate_plugin.py .` — Expected: tests pass, no errors, no `TODO-from-user` warnings.
- [ ] **Step 4: Dry-run** `claude plugin validate .` if the CLI supports it; report result as-is.
