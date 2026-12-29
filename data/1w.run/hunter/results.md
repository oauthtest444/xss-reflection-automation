# Scan Results

- **Workflow run:** [#13](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52558283202) (run id `52558283202`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Completed — all submitted URLs were successfully tested
- **Scan started:** 2026-12-29T19:12:44Z
- **Scan completed:** 2026-12-29T19:31:54Z
- **Elapsed:** 19m 10s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 54 |
| URLs successfully tested (both scanners) | 54 |
| URLs remaining untested | 0 |
| URLs permanently failed after 2 attempts | 0 |
| Confirmed findings | 0 |
| Failed / errored URLs | 0 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 54
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 6, NO_FINDING 48, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 54/54
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 6
  - `https://1w.run/.well-known/nodeinfo`
  - `https://1w.run/.well-known/openid-configuration`
  - `https://1w.run/blog/categories/ed/`
  - `https://1w.run/blog/posts/1win-trading-overview/`
  - `https://1w.run/blog/tags/UBT/`
  - `https://1w.run/es/`

## MSG Hunter Results

- **URLs with a result this run:** 54
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 54, ERROR 0
- **Submitted URLs with successful MSG Hunter coverage:** 54/54
- **Confirmed findings this run:** 0

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

None.

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

None — all submitted URLs were successfully tested.

## Continuation

No continuation needed; all submitted URLs are complete.

