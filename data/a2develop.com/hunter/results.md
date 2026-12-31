# Scan Results

- **Workflow run:** [#19](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52894068671) (run id `52894068671`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 4 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-31T03:34:13Z
- **Scan completed:** 2026-12-31T03:34:24Z
- **Elapsed:** 11s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 4 |
| URLs successfully tested (both scanners) | 0 |
| URLs remaining untested | 4 |
| URLs permanently failed after 2 attempts | 4 |
| Confirmed findings | 0 |
| Failed / errored URLs | 4 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 4/4
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 4
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 4
- **Submitted URLs with successful MSG Hunter coverage:** 0/4
- **Confirmed findings this run:** 0
- **Errors this run:** 4
  - `http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/5uDHKPwBPQ0nMA08bBmd` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/ali.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://webmail.a2develop.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://webmail.a2develop.com:80/mod_perl/chklogin.pl` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/5uDHKPwBPQ0nMA08bBmd | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/ali.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://webmail.a2develop.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://webmail.a2develop.com:80/mod_perl/chklogin.pl | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

4 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/5uDHKPwBPQ0nMA08bBmd` — permanently failed
- `http://latency-try.clgroup.eu-west-1.external.t00-clgroup.a2develop.com/ali.html` — permanently failed
- `http://webmail.a2develop.com:80/` — permanently failed
- `http://webmail.a2develop.com:80/mod_perl/chklogin.pl` — permanently failed

## Continuation

All 4 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

