# Scan Results

- **Workflow run:** [#14](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52621856771) (run id `52621856771`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 2 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-29T23:38:54Z
- **Scan completed:** 2026-12-29T23:39:04Z
- **Elapsed:** 10s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 149 |
| URLs successfully tested (both scanners) | 147 |
| URLs remaining untested | 2 |
| URLs permanently failed after 2 attempts | 2 |
| Confirmed findings | 0 |
| Failed / errored URLs | 2 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 149/149
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 2
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 2
- **Submitted URLs with successful MSG Hunter coverage:** 147/149
- **Confirmed findings this run:** 0
- **Errors this run:** 2
  - `http://empirical.37signals.com/field/increase/191-highrise-leads` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://beanstalk.37signals.com/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://empirical.37signals.com/field/increase/191-highrise-leads | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://beanstalk.37signals.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

2 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://empirical.37signals.com/field/increase/191-highrise-leads` — permanently failed
- `https://beanstalk.37signals.com/` — permanently failed

## Continuation

All 2 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

