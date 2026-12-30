# Scan Results

- **Workflow run:** [#15](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52673927642) (run id `52673927642`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 8 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-30T04:04:31Z
- **Scan completed:** 2026-12-30T04:04:44Z
- **Elapsed:** 13s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 65 |
| URLs successfully tested (both scanners) | 57 |
| URLs remaining untested | 8 |
| URLs permanently failed after 2 attempts | 8 |
| Confirmed findings | 0 |
| Failed / errored URLs | 8 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 65/65
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 8
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 8
- **Submitted URLs with successful MSG Hunter coverage:** 57/65
- **Confirmed findings this run:** 0
- **Errors this run:** 8
  - `https://cloudfront-epicgames.3lateral.com/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/about-us.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/careers.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/news.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/news/metahuman-creator-launched.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/news/senuas-saga-hellblade-2.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/news/state-of-unreal.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://cloudfront-epicgames.3lateral.com/projects/horizon-forbidden-west.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| https://cloudfront-epicgames.3lateral.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/about-us.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/careers.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/news.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/news/metahuman-creator-launched.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/news/senuas-saga-hellblade-2.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/news/state-of-unreal.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://cloudfront-epicgames.3lateral.com/projects/horizon-forbidden-west.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

8 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `https://cloudfront-epicgames.3lateral.com/` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/about-us.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/careers.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/news.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/news/metahuman-creator-launched.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/news/senuas-saga-hellblade-2.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/news/state-of-unreal.html` — permanently failed
- `https://cloudfront-epicgames.3lateral.com/projects/horizon-forbidden-west.html` — permanently failed

## Continuation

All 8 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

