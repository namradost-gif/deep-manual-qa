# Metrics

A single AI-driven run is not a statistical sample, and timings mostly reflect model and tool latency, not interface difficulty. So:

- **Report observations, not rates:** "3 of 4 attempted tasks completed", "task B took 11 steps; expected flow is 6".
- Define success criteria for each task **before** running it; define what counts as an interaction error.
- **Task efficiency:** steps taken vs. a documented baseline or expected flow, when one exists.
- Do not report completion times or percentages (success rate, error rate) unless the user supplies multiple real observations.
- **Never** present SUS, SEQ, NPS, CSAT or CES from your own opinion; they require real user responses.
- A heuristic assessment is not equivalent to a real-user usability study; say so in the limitations.
