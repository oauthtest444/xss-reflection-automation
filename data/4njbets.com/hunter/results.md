# Scan Results

- **Workflow run:** [#15](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52673927642) (run id `52673927642`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 1 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-30T04:08:47Z
- **Scan completed:** 2026-12-30T04:08:57Z
- **Elapsed:** 10s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 10 |
| URLs successfully tested (both scanners) | 9 |
| URLs remaining untested | 1 |
| URLs permanently failed after 2 attempts | 1 |
| Confirmed findings | 0 |
| Failed / errored URLs | 1 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 10/10
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 1
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 1
- **Submitted URLs with successful MSG Hunter coverage:** 9/10
- **Confirmed findings this run:** 0
- **Errors this run:** 1
  - `http://admin.4njbets.com/Z2NwIGlwIHRrbwo.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://admin.4njbets.com/Z2NwIGlwIHRrbwo.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

1 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://admin.4njbets.com/Z2NwIGlwIHRrbwo.html` — permanently failed

## Continuation

All 1 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

