# Browser access: how to test with what is available

Never assume a browser tool exists. Pick the **highest tier that is actually available**, say which tier you use, and mark everything it cannot cover as **Not Tested**.

## Choosing a tool
- Use **one** browser-driving tool per session. If several are available (a browser extension, Playwright MCP, computer use), pick one, tell the user which, and do not start a second one alongside it (shared profiles, tabs and cookies collide).
- Do not install software or MCP servers on your own. If a better tool would help, suggest it and let the user decide.

## Tier 1: browser tool (extension, Playwright MCP, computer use)
Full interactive testing: clicks, keyboard (Tab, Enter, Esc), forms, dialogs, screenshots, DOM and accessibility tree, resizing, several browsers if the tool supports them. Follow the specialist skills as written. Use your own tab and a test account; close what you opened.

## Tier 2: installed browser from the command line (no interaction)
Use when no browser tool exists but Chrome, Edge or Chromium is installed (macOS/Linux/Windows). You get rendered DOM and screenshots, **not** clicks, keyboard, audio or video.

Typical locations: Windows `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`, `C:\Program Files\Google\Chrome\Application\chrome.exe`; macOS `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`; Linux `google-chrome`, `chromium`.

Recipes (always use a **temporary** profile directory and write outputs to a temporary directory outside the user's project, and delete them afterwards; never touch the user's real profile; on Windows PowerShell 5.1 do not redirect with `>` because it writes UTF-16, use `cmd /c` or the browser's own `--screenshot`):
- Rendered DOM: `<browser> --headless=new --disable-gpu --user-data-dir=<tmp> --virtual-time-budget=10000 --dump-dom <url> > <tmp>/dom.html`
- Screenshot: `<browser> --headless=new --disable-gpu --hide-scrollbars --user-data-dir=<tmp> --virtual-time-budget=10000 --window-size=1280,800 --screenshot=<file.png> <url>`; then view the image.

Known pitfalls (verify before reporting a defect):
- **Minimum window width is about 500px** (observed with Chrome/Edge 158 headless). A `--window-size=320,...` screenshot is a cropped wider layout and is *not* a 320px test. For narrow widths, open a local HTML file that embeds the site in an `<iframe width="320">` and screenshot that (label it *emulation*). The page must allow framing.
- **Animations and loaders:** a screenshot may catch a fade-in or "loading" state. Retake with a larger `--virtual-time-budget` (e.g. 25000) before reporting; virtual time is not real time, so never report load speed from it.
- **Edge and Chrome are both Chromium:** two browsers, one engine. Firefox and Safari/WebKit are Unavailable unless installed and driven separately.
- **Single-page apps:** plain HTTP fetch returns an empty shell; use the rendered DOM (`--dump-dom`) for headings, landmarks, names and roles.
- Reading evidence: this is DOM/accessibility-structure evidence, not screen reader testing.
- Contrast from a screenshot can be sampled with `../accessibility-testing/scripts/png_contrast.py` (approximate; see `../accessibility-testing/references/measurement.md`; run it from the accessibility skill's base directory).

Cover only what this tier can do: layout at several widths, rendered structure, static content, visible text, language. Mark keyboard, focus, interaction, media, forms behavior, mobile touch, other engines as Not Tested.

## Tier 3: no browser at all - guided manual mode
Use when no browser tool exists and no browser can be launched (or the app is not reachable from your machine, e.g. behind a VPN or on the user's laptop only).

1. If the URL is reachable, fetch the static HTML with a fetch tool or `curl` and inspect it (language, titles, headings, alt text, labels, links). State that this is the served HTML, not the rendered page, and that single-page apps may look empty.
2. Turn the plan into **exact manual steps** for the user: what to open, which keys to press, what to look at. Keep it short and ordered (5-15 steps per area), with the expected result written next to each step when it is documented.
3. Ask the user to report observations, **paste screenshots** (you can read images) or paste DOM/HTML, console output, or the output of browser tools they can run themselves (DevTools Lighthouse, axe DevTools extension, contrast checker).
4. Analyze what they send, classify findings with the normal skill rules, and clearly label evidence as *user-reported*.
5. Everything the user did not report stays **Not Tested**. Never fill the gaps from assumption.

## Reporting the tier
The report's Testing limitations section must state: which tier was used, which tool/browser/version, and what that tier could not cover.
