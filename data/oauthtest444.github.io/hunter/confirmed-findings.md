# Confirmed Findings

- **Workflow run:** [#7](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52283027492)
- **Scan started:** 2026-12-28T11:15:53Z
- **Scan completed:** 2026-12-28T11:16:34Z
- **Confirmed findings in this run:** 1 (DOM Hunter: 1, MSG Hunter: 0)

> Only findings confirmed by the scanners' runtime verification checks are listed here. Unconfirmed flows, signal-only observations, and scanner errors are excluded and kept in `results.md`.

## DOM Hunter

### 1. [DOM XSS (location navigation)] https://oauthtest444.github.io/html/

- **Affected URL:** https://oauthtest444.github.io/html/
- **Vulnerability type:** DOM XSS (location navigation)
- **Scanner:** DOM Hunter
- **Confirmation status:** Confirmed (DOM XSS execution probe status: confirmed; verdict: JavaScript execution CONFIRMED (sentinel observed at runtime))
- **Source:** `q, pathSegment`
- **Sink:** `location.href`
- **Relevant evidence:** method: nav / query; payload: `javascript:top.__dhx=509272`; confirmed attempt: kind=javascript-url, sourceRead=True, reachedSink=True, rawPayloadInSink=True; observed value: `https://oauthtest444.github.io/html/dhedb8cc9388`; confidence: high

## MSG Hunter

No confirmed MSG Hunter findings in this run.

