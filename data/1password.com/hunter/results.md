# Scan Results

- **Workflow run:** [#13](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52558283202) (run id `52558283202`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 3 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-29T15:59:53Z
- **Scan completed:** 2026-12-29T16:00:06Z
- **Elapsed:** 13s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 2635 |
| URLs successfully tested (both scanners) | 2632 |
| URLs remaining untested | 3 |
| URLs permanently failed after 2 attempts | 3 |
| Confirmed findings | 0 |
| Failed / errored URLs | 3 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 2635/2635
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 3
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 3
- **Submitted URLs with successful MSG Hunter coverage:** 2632/2635
- **Confirmed findings this run:** 0
- **Errors this run:** 3
  - `https://actions.1password.com/interaction/continue` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE
  - `https://actions.1password.com/interaction/start` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE
  - `https://apis.mail.aol.coonesky.1password.com/` — HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| https://actions.1password.com/interaction/continue | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |
| https://actions.1password.com/interaction/start | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |
| https://apis.mail.aol.coonesky.1password.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

3 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `https://actions.1password.com/interaction/continue` — permanently failed
- `https://actions.1password.com/interaction/start` — permanently failed
- `https://apis.mail.aol.coonesky.1password.com/` — permanently failed

## Continuation

All 3 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

