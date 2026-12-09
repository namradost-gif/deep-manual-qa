# Default matrix (override with project analytics or the user's supported list)

| Group | Targets |
|-------|---------|
| Desktop browsers | latest Chrome (Chromium), Firefox (Gecko), Safari (WebKit), Edge (Chromium) |
| Mobile browsers | iOS Safari, Android Chrome |
| Viewports (px) | 320, 375, 768, 1024, 1440 |
| OS | Windows, macOS, iOS, Android |
| Extras | previous major version of each desktop browser, if supported by the project |

Notes:
- Cover at least two **engines** (Chromium, Gecko, WebKit) before claiming cross-browser coverage; Chrome and Edge share Chromium.
- Safari/WebKit only exists on macOS/iOS; on Windows it is Unavailable (a Playwright WebKit build is similar but not identical to Safari: label it so).
- Baseline: the primary available browser, usually latest Chrome.
