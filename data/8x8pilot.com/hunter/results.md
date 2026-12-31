# Scan Results

- **Workflow run:** [#18](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52844455170) (run id `52844455170`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 9 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-31T03:24:52Z
- **Scan completed:** 2026-12-31T03:26:33Z
- **Elapsed:** 1m 41s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 16 |
| URLs successfully tested (both scanners) | 7 |
| URLs remaining untested | 9 |
| URLs permanently failed after 2 attempts | 9 |
| Confirmed findings | 0 |
| Failed / errored URLs | 9 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 16/16
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 9
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 9
- **Submitted URLs with successful MSG Hunter coverage:** 7/16
- **Confirmed findings this run:** 0
- **Errors this run:** 9
  - `http://agentcrm.8x8pilot.com:80/psc/crmupg1/CUSTOMER/CRM/c/RB_SELF_SERVICE.RX_EMAIL_PSWD.GBL` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/EMPLOYEE/CRM/s/WEBLIB_TIMEOUT.PT_TIMEOUTWARNING.FieldFormula.IScript_TIMEOUTWARNING` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psp/crmupg1/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/c/RO_ORDER_CAPTURE.P8_POST_ORDER_REP.GBL` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/h/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/s/WEBLIB_PTPP_SC.HOMEPAGE.FieldFormula.IScript_AppHP` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://agentcrm.8x8pilot.com:80/psp/crmupg1_1/EMPLOYEE/CRM/c/RB_TD_360.RB_TD_360_SRCH.GBL` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://voicesdk-sbc-apsoutheast2.8x8pilot.com/nishant57poc.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://agentcrm.8x8pilot.com:80/psc/crmupg1/CUSTOMER/CRM/c/RB_SELF_SERVICE.RX_EMAIL_PSWD.GBL | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/EMPLOYEE/CRM/s/WEBLIB_TIMEOUT.PT_TIMEOUTWARNING.FieldFormula.IScript_TIMEOUTWARNING | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psp/crmupg1/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/c/RO_ORDER_CAPTURE.P8_POST_ORDER_REP.GBL | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/h/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/s/WEBLIB_PTPP_SC.HOMEPAGE.FieldFormula.IScript_AppHP | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://agentcrm.8x8pilot.com:80/psp/crmupg1_1/EMPLOYEE/CRM/c/RB_TD_360.RB_TD_360_SRCH.GBL | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://voicesdk-sbc-apsoutheast2.8x8pilot.com/nishant57poc.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

9 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://agentcrm.8x8pilot.com:80/psc/crmupg1/CUSTOMER/CRM/c/RB_SELF_SERVICE.RX_EMAIL_PSWD.GBL` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psc/crmupg1_1/EMPLOYEE/CRM/s/WEBLIB_TIMEOUT.PT_TIMEOUTWARNING.FieldFormula.IScript_TIMEOUTWARNING` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psp/crmupg1/` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/c/RO_ORDER_CAPTURE.P8_POST_ORDER_REP.GBL` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/h/` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psp/crmupg1/EMPLOYEE/CRM/s/WEBLIB_PTPP_SC.HOMEPAGE.FieldFormula.IScript_AppHP` — permanently failed
- `http://agentcrm.8x8pilot.com:80/psp/crmupg1_1/EMPLOYEE/CRM/c/RB_TD_360.RB_TD_360_SRCH.GBL` — permanently failed
- `http://voicesdk-sbc-apsoutheast2.8x8pilot.com/nishant57poc.html` — permanently failed

## Continuation

All 9 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

