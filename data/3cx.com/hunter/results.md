# Scan Results

- **Workflow run:** [#14](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52621856771) (run id `52621856771`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 321 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-30T01:55:59Z
- **Scan completed:** 2026-12-30T01:56:35Z
- **Elapsed:** 36s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 442 |
| URLs successfully tested (both scanners) | 121 |
| URLs remaining untested | 321 |
| URLs permanently failed after 2 attempts | 321 |
| Confirmed findings | 0 |
| Failed / errored URLs | 321 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 442/442
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 321
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 321
- **Submitted URLs with successful MSG Hunter coverage:** 121/442
- **Confirmed findings this run:** 0
- **Errors this run:** 321
  - `http://wiki.3cx.com/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/erpx/downloads/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/erpx/downloads/thankyou.htm` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/erpx/panel/login.aspx` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/erpx/partnerform/thankform.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/pagenotfound.aspx` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/phone-system/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://erp.3cx.com:80/proxy.aspx` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/faq.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/groupcp.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/memberlist.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/search.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forums.3cx.com:80/viewforum.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://googleffffffffd0e17ef4.3cx.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://googleffffffffd0e17ef4.3cx.com:80/intl/en/about.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://googleffffffffd0e17ef4.3cx.com:80/intl/en/ads/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://googleffffffffd0e17ef4.3cx.com:80/language_tools` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://mail.3cx.com:80/exchange/forms/ipm/note/frmroot.asp` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://mail.3cx.com:80/exchange/root.asp` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://mail.3cx.com:80/samples/disclaim.htm` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://newsupport.3cx.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://newsupport.3cx.com:80/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://newsupport.3cx.com:80/rss/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://support1.3cx.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/Home` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/Home/phones` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/ask-the-trainer` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/3cx-tunnel-protocol` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/configuring-an-external-extension` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/configuring-extensions` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/configuring-the-3cx-assistant` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/dialcodes-function-summary` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/extensions/phone-provisioning` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/general` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/general/ask-the-trainer` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/installation` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/installation/introduction-recommended-equipment-and-installation` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/installation/upgrading-or-reinstalling-3cx-phonesystem` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/other-features` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/other-features/3cx-phonesystem-and-microsoft-exchange-2007-integration` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/other-features/configuring-outbound-rules` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/phones` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/phones/configuring-3cx-voip-phone` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/ring-groups-autoattendants-queues` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-autoattendants-or-digital-receptionists` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-ring-groups-and-queues` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/sales-training-1` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/sales-training-1/3cx-hotel-module` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/sales-training-1/advantages-of-a-windows-pbx` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/sales-training-1/how-an-ip-pbx-works-and-its-benefits` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/sales-training-1/sales-training` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages/recentChanges` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages/reportAbuse` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages/sitemap` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages/sitemap/hierarchy` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/system/app/pages/sitemap/list` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/3cx-support-and-where-to-get-help` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/general-sip-rtp-overview` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/internet-connectivity-and-firewall-concepts` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/server-activity-log` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/troubleshooting-and-logging` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/troubleshooting/troubleshooting-logging-support-procedures` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/trunks/configuring-a-bridge` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://training.3cx.com:80/trunks/configuring-pstn-gateways` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://updates.3cx.com:80/ajl6.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://w.3cx.com` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/3rdparty` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/3cx-voip-client` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/3cx-voip-client/build-history--changelog` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/3cx-voip-client/templates-tunnel-external-extension-and-voip-providers` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/3cx-voip-client/v6-voip-client-ini` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/3cx-voip-client/v7-voip-client---interface-translations` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/api` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/api/3cx-crm-plug-api` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/api/callcontrolapi` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/api/crm-api` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/api/http-api` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/build-histories/3cx-assistant-build-history` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/build-histories/build-history-changelog` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/build-histories/callreporterhistory` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/build-histories/hotel-module-build-history` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/downloads` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/3cx-call-reporter` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/3cx-tunnel` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/call-history-update` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/convert-cisco` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/exchange-server-2007` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/ie-esc` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/import-extension-list` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/internal-external-call` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/media-server` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/media-server-reports-binding-failed` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/microsoft-fax-2008` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wiki.3cx.com:80/Home/faq/microsoft-vista-faxclient` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - … and 221 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://wiki.3cx.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/erpx/downloads/index.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/erpx/downloads/thankyou.htm | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/erpx/panel/login.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/erpx/partnerform/thankform.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/pagenotfound.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/phone-system/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://erp.3cx.com:80/proxy.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/faq.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/groupcp.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/memberlist.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/search.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forums.3cx.com:80/viewforum.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://googleffffffffd0e17ef4.3cx.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://googleffffffffd0e17ef4.3cx.com:80/intl/en/about.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://googleffffffffd0e17ef4.3cx.com:80/intl/en/ads/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://googleffffffffd0e17ef4.3cx.com:80/language_tools | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://mail.3cx.com:80/exchange/forms/ipm/note/frmroot.asp | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://mail.3cx.com:80/exchange/root.asp | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://mail.3cx.com:80/samples/disclaim.htm | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://newsupport.3cx.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://newsupport.3cx.com:80/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://newsupport.3cx.com:80/rss/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://support1.3cx.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/Home | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/Home/phones | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/ask-the-trainer | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/3cx-tunnel-protocol | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/configuring-an-external-extension | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/configuring-extensions | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/configuring-the-3cx-assistant | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/dialcodes-function-summary | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/extensions/phone-provisioning | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/general | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/general/ask-the-trainer | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/installation | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/installation/introduction-recommended-equipment-and-installation | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/installation/upgrading-or-reinstalling-3cx-phonesystem | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/other-features | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/other-features/3cx-phonesystem-and-microsoft-exchange-2007-integration | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/other-features/configuring-outbound-rules | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/phones | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/phones/configuring-3cx-voip-phone | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/ring-groups-autoattendants-queues | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-autoattendants-or-digital-receptionists | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-ring-groups-and-queues | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/sales-training-1 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/sales-training-1/3cx-hotel-module | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/sales-training-1/advantages-of-a-windows-pbx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/sales-training-1/how-an-ip-pbx-works-and-its-benefits | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/sales-training-1/sales-training | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages/recentChanges | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages/reportAbuse | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages/sitemap | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages/sitemap/hierarchy | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/system/app/pages/sitemap/list | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/3cx-support-and-where-to-get-help | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/general-sip-rtp-overview | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/internet-connectivity-and-firewall-concepts | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/server-activity-log | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/troubleshooting-and-logging | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/troubleshooting/troubleshooting-logging-support-procedures | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/trunks/configuring-a-bridge | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://training.3cx.com:80/trunks/configuring-pstn-gateways | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://updates.3cx.com:80/ajl6.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://w.3cx.com | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/3rdparty | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/3cx-voip-client | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/3cx-voip-client/build-history--changelog | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/3cx-voip-client/templates-tunnel-external-extension-and-voip-providers | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/3cx-voip-client/v6-voip-client-ini | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/3cx-voip-client/v7-voip-client---interface-translations | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/api | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/api/3cx-crm-plug-api | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/api/callcontrolapi | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/api/crm-api | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/api/http-api | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/build-histories/3cx-assistant-build-history | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/build-histories/build-history-changelog | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/build-histories/callreporterhistory | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/build-histories/hotel-module-build-history | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/downloads | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/3cx-call-reporter | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/3cx-tunnel | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/call-history-update | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/convert-cisco | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/exchange-server-2007 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/ie-esc | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/import-extension-list | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/internal-external-call | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/media-server | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/media-server-reports-binding-failed | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/microsoft-fax-2008 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wiki.3cx.com:80/Home/faq/microsoft-vista-faxclient | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

… and 221 more.

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

321 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://wiki.3cx.com/` — permanently failed
- `http://erp.3cx.com:80/erpx/downloads/index.html` — permanently failed
- `http://erp.3cx.com:80/erpx/downloads/thankyou.htm` — permanently failed
- `http://erp.3cx.com:80/erpx/panel/login.aspx` — permanently failed
- `http://erp.3cx.com:80/erpx/partnerform/thankform.html` — permanently failed
- `http://erp.3cx.com:80/pagenotfound.aspx` — permanently failed
- `http://erp.3cx.com:80/phone-system/` — permanently failed
- `http://erp.3cx.com:80/proxy.aspx` — permanently failed
- `http://forums.3cx.com:80/` — permanently failed
- `http://forums.3cx.com:80/faq.php` — permanently failed
- `http://forums.3cx.com:80/groupcp.php` — permanently failed
- `http://forums.3cx.com:80/index.php` — permanently failed
- `http://forums.3cx.com:80/memberlist.php` — permanently failed
- `http://forums.3cx.com:80/search.php` — permanently failed
- `http://forums.3cx.com:80/viewforum.php` — permanently failed
- `http://googleffffffffd0e17ef4.3cx.com:80/` — permanently failed
- `http://googleffffffffd0e17ef4.3cx.com:80/intl/en/about.html` — permanently failed
- `http://googleffffffffd0e17ef4.3cx.com:80/intl/en/ads/` — permanently failed
- `http://googleffffffffd0e17ef4.3cx.com:80/language_tools` — permanently failed
- `http://mail.3cx.com:80/exchange/forms/ipm/note/frmroot.asp` — permanently failed
- `http://mail.3cx.com:80/exchange/root.asp` — permanently failed
- `http://mail.3cx.com:80/samples/disclaim.htm` — permanently failed
- `http://newsupport.3cx.com:80/` — permanently failed
- `http://newsupport.3cx.com:80/index.php` — permanently failed
- `http://newsupport.3cx.com:80/rss/index.php` — permanently failed
- `http://support1.3cx.com:80/` — permanently failed
- `http://training.3cx.com:80/Home` — permanently failed
- `http://training.3cx.com:80/Home/phones` — permanently failed
- `http://training.3cx.com:80/ask-the-trainer` — permanently failed
- `http://training.3cx.com:80/extensions` — permanently failed
- `http://training.3cx.com:80/extensions/3cx-tunnel-protocol` — permanently failed
- `http://training.3cx.com:80/extensions/configuring-an-external-extension` — permanently failed
- `http://training.3cx.com:80/extensions/configuring-extensions` — permanently failed
- `http://training.3cx.com:80/extensions/configuring-the-3cx-assistant` — permanently failed
- `http://training.3cx.com:80/extensions/dialcodes-function-summary` — permanently failed
- `http://training.3cx.com:80/extensions/phone-provisioning` — permanently failed
- `http://training.3cx.com:80/general` — permanently failed
- `http://training.3cx.com:80/general/ask-the-trainer` — permanently failed
- `http://training.3cx.com:80/installation` — permanently failed
- `http://training.3cx.com:80/installation/introduction-recommended-equipment-and-installation` — permanently failed
- `http://training.3cx.com:80/installation/upgrading-or-reinstalling-3cx-phonesystem` — permanently failed
- `http://training.3cx.com:80/other-features` — permanently failed
- `http://training.3cx.com:80/other-features/3cx-phonesystem-and-microsoft-exchange-2007-integration` — permanently failed
- `http://training.3cx.com:80/other-features/configuring-outbound-rules` — permanently failed
- `http://training.3cx.com:80/phones` — permanently failed
- `http://training.3cx.com:80/phones/configuring-3cx-voip-phone` — permanently failed
- `http://training.3cx.com:80/ring-groups-autoattendants-queues` — permanently failed
- `http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-autoattendants-or-digital-receptionists` — permanently failed
- `http://training.3cx.com:80/ring-groups-autoattendants-queues/configuring-ring-groups-and-queues` — permanently failed
- `http://training.3cx.com:80/sales-training-1` — permanently failed
- `http://training.3cx.com:80/sales-training-1/3cx-hotel-module` — permanently failed
- `http://training.3cx.com:80/sales-training-1/advantages-of-a-windows-pbx` — permanently failed
- `http://training.3cx.com:80/sales-training-1/how-an-ip-pbx-works-and-its-benefits` — permanently failed
- `http://training.3cx.com:80/sales-training-1/sales-training` — permanently failed
- `http://training.3cx.com:80/system/app` — permanently failed
- `http://training.3cx.com:80/system/app/pages` — permanently failed
- `http://training.3cx.com:80/system/app/pages/recentChanges` — permanently failed
- `http://training.3cx.com:80/system/app/pages/reportAbuse` — permanently failed
- `http://training.3cx.com:80/system/app/pages/sitemap` — permanently failed
- `http://training.3cx.com:80/system/app/pages/sitemap/hierarchy` — permanently failed
- `http://training.3cx.com:80/system/app/pages/sitemap/list` — permanently failed
- `http://training.3cx.com:80/troubleshooting/3cx-support-and-where-to-get-help` — permanently failed
- `http://training.3cx.com:80/troubleshooting/general-sip-rtp-overview` — permanently failed
- `http://training.3cx.com:80/troubleshooting/internet-connectivity-and-firewall-concepts` — permanently failed
- `http://training.3cx.com:80/troubleshooting/server-activity-log` — permanently failed
- `http://training.3cx.com:80/troubleshooting/troubleshooting-and-logging` — permanently failed
- `http://training.3cx.com:80/troubleshooting/troubleshooting-logging-support-procedures` — permanently failed
- `http://training.3cx.com:80/trunks/configuring-a-bridge` — permanently failed
- `http://training.3cx.com:80/trunks/configuring-pstn-gateways` — permanently failed
- `http://updates.3cx.com:80/ajl6.html` — permanently failed
- `http://w.3cx.com` — permanently failed
- `http://wiki.3cx.com:80/3rdparty` — permanently failed
- `http://wiki.3cx.com:80/Home` — permanently failed
- `http://wiki.3cx.com:80/Home/3cx-voip-client` — permanently failed
- `http://wiki.3cx.com:80/Home/3cx-voip-client/build-history--changelog` — permanently failed
- `http://wiki.3cx.com:80/Home/3cx-voip-client/templates-tunnel-external-extension-and-voip-providers` — permanently failed
- `http://wiki.3cx.com:80/Home/3cx-voip-client/v6-voip-client-ini` — permanently failed
- `http://wiki.3cx.com:80/Home/3cx-voip-client/v7-voip-client---interface-translations` — permanently failed
- `http://wiki.3cx.com:80/Home/api` — permanently failed
- `http://wiki.3cx.com:80/Home/api/3cx-crm-plug-api` — permanently failed
- `http://wiki.3cx.com:80/Home/api/callcontrolapi` — permanently failed
- `http://wiki.3cx.com:80/Home/api/crm-api` — permanently failed
- `http://wiki.3cx.com:80/Home/api/http-api` — permanently failed
- `http://wiki.3cx.com:80/Home/build-histories/3cx-assistant-build-history` — permanently failed
- `http://wiki.3cx.com:80/Home/build-histories/build-history-changelog` — permanently failed
- `http://wiki.3cx.com:80/Home/build-histories/callreporterhistory` — permanently failed
- `http://wiki.3cx.com:80/Home/build-histories/hotel-module-build-history` — permanently failed
- `http://wiki.3cx.com:80/Home/downloads` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/3cx-call-reporter` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/3cx-tunnel` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/call-history-update` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/convert-cisco` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/exchange-server-2007` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/ie-esc` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/import-extension-list` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/internal-external-call` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/media-server` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/media-server-reports-binding-failed` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/microsoft-fax-2008` — permanently failed
- `http://wiki.3cx.com:80/Home/faq/microsoft-vista-faxclient` — permanently failed
- … and 221 more

## Continuation

All 321 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

