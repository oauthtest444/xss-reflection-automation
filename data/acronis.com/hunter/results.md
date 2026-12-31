# Scan Results

- **Workflow run:** [#21](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52989165073) (run id `52989165073`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 8786 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-31T15:30:07Z
- **Scan completed:** 2026-12-31T21:12:45Z
- **Elapsed:** 5h 42m 38s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 9120 |
| URLs successfully tested (both scanners) | 334 |
| URLs remaining untested | 8786 |
| URLs permanently failed after 2 attempts | 0 |
| Confirmed findings | 0 |
| Failed / errored URLs | 2564 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 960
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 960, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 960/9120
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 3781
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 1217, ERROR 2564
- **Submitted URLs with successful MSG Hunter coverage:** 1217/9120
- **Confirmed findings this run:** 0
- **Errors this run:** 2564
  - `http://abgw-eu3-ags1.acronis.com/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/faq.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ADDSrv/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ARSQL/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ATISLin/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/DPB/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/acropack/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/diskdirector/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/migrateeasy/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeploy/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeployserver/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/trueimage/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/products/ADDSrv/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/products/ARSQL/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/products/ATISLin/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeploy/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeployserver/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/homecomputing/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/homecomputing/products/diskdirector/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/homecomputing/products/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/homecomputing/products/migrateeasy/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/homecomputing/products/trueimage/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/affiliates/offers/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/company/inpress/2006/03-en-pcpro-diskdirector.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/oem/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/partners/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/partners/partnership/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/partners/resellers/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/partners/smbconnect/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/pr/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/pr/2005/pr02-01.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/pr/2007/06/pr06-21-tech-ed-award.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://affiliates.acronis.com:80/pr/2008/07/pr07-17.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://afik.adr.acronis.com/YXp1cmUgaXAgdGFrZW92ZXIK.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://asign-preview.acronis.com/ad488fd10765054e4fa99799b756cc66.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/backup-recovery/enterprise.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/backup-recovery/online/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/backup-recovery/smallbusiness.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/business/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/business/enterprise/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/business/smallbusiness/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/company/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/company/contacts/request/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/company/privacy.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/company/worldwide.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/enterprise/products/activecho/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/enterprise/products/diskdirector-server/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/enterprise/products/diskdirector-workstation/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/enterprise/products/snapdeploy/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/products/diskdirector/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/products/drive-monitor/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/products/migrateeasy/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/products/trueimage-lite/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/products/trueimage/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/support/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/support/licensing/gpl/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/support/updates/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/transfer-pc-files/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/trueimage-family/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/homecomputing/trueimage/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/legal.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/oem/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/partners/global-program.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/partners/resellers/locator.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/pr/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/promo/halloween/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/resources/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/cloud.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/enterprise/disaster-recovery.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/enterprise/virtualization.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/home/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/smallbusiness/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/smallbusiness/backup-and-recovery.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/solutions/smallbusiness/virtualization.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/support/contact-us.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/support/documentation/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/support/licensing/gpl/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/support/licensing/lgpl/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://au-test.acronis.com:80/support/updates/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://de.new-pp.acronis.com/profile/login.html` — HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID
  - `http://au.new-pp.acronis.com:80/registration/step1.html` — HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID
  - `http://au.new-pp.acronis.com:80/why-register/` — HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID
  - `http://axcb.acronis.com:80/ForgotPassword.jsp` — HTTP 400: Page.navigate timeout
  - `http://stat.acronis.com/first.php` — HTTP 400: Page.navigate timeout
  - `http://axcb.acronis.com:80/index.html` — HTTP 400: Page.navigate timeout
  - `http://azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://bc-azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br-test.acronis.com:80/enterprise/products/snapdeployserver/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br-test.acronis.com:80/partners/distributors/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br-test.acronis.com:80/partners/partnership/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br-test.acronis.com:80/solutions/enterprise/unified-platform.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br-test.acronis.com:80/solutions/smallbusiness/cloud.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br.acronis.com/backup-recovery/deduplication-roi-calculator.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br.acronis.com/backup-recovery/wizard/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://br.acronis.com/business/enterprise/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - … and 2464 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://abgw-eu3-ags1.acronis.com/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/faq.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ADDSrv/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ARSQL/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ATISLin/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/DPB/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/acropack/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/diskdirector/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/migrateeasy/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeploy/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeployserver/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/trueimage/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ADDSrv/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ARSQL/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ATISLin/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeploy/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeployserver/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/diskdirector/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/migrateeasy/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/trueimage/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/offers/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/company/inpress/2006/03-en-pcpro-diskdirector.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/oem/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/partnership/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/resellers/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/smbconnect/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2005/pr02-01.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2007/06/pr06-21-tech-ed-award.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2008/07/pr07-17.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://afik.adr.acronis.com/YXp1cmUgaXAgdGFrZW92ZXIK.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://asign-preview.acronis.com/ad488fd10765054e4fa99799b756cc66.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/enterprise.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/online/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/smallbusiness.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/enterprise/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/smallbusiness/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/contacts/request/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/privacy.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/worldwide.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/activecho/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/diskdirector-server/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/diskdirector-workstation/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/snapdeploy/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/diskdirector/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/drive-monitor/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/migrateeasy/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/trueimage-lite/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/trueimage/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/licensing/gpl/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/updates/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/transfer-pc-files/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/trueimage-family/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/trueimage/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/legal.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/oem/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/partners/global-program.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/partners/resellers/locator.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/pr/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/promo/halloween/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/resources/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/cloud.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/enterprise/disaster-recovery.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/enterprise/virtualization.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/home/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/backup-and-recovery.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/virtualization.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/contact-us.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/documentation/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/licensing/gpl/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/licensing/lgpl/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/updates/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://de.new-pp.acronis.com/profile/login.html | MSG Hunter | 1 | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://au.new-pp.acronis.com:80/registration/step1.html | MSG Hunter | 1 | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://au.new-pp.acronis.com:80/why-register/ | MSG Hunter | 1 | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://axcb.acronis.com:80/ForgotPassword.jsp | MSG Hunter | 1 | HTTP 400: Page.navigate timeout |
| http://stat.acronis.com/first.php | MSG Hunter | 1 | HTTP 400: Page.navigate timeout |
| http://axcb.acronis.com:80/index.html | MSG Hunter | 1 | HTTP 400: Page.navigate timeout |
| http://azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://bc-azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/enterprise/products/snapdeployserver/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/partners/distributors/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/partners/partnership/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/solutions/enterprise/unified-platform.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/solutions/smallbusiness/cloud.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/backup-recovery/deduplication-roi-calculator.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/backup-recovery/wizard/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/business/enterprise/index.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

… and 2464 more.

## Time-Budget Interrupted URLs

2 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 8160 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 5339 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

8786 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://abgw-eu3-ags1.acronis.com/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html`
- `http://affiliates.acronis.com:80/affiliates/`
- `http://affiliates.acronis.com:80/affiliates/affiliate/faq.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ADDSrv/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ARSQL/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ATISLin/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/DPB/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/acropack/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/diskdirector/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/migrateeasy/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeploy/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeployserver/index.html`
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/trueimage/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ADDSrv/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ARSQL/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ATISLin/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeploy/index.html`
- `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeployserver/index.html`
- `http://affiliates.acronis.com:80/affiliates/homecomputing/index.html`
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/diskdirector/index.html`
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/index.html`
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/migrateeasy/index.html`
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/trueimage/index.html`
- `http://affiliates.acronis.com:80/affiliates/index.html`
- `http://affiliates.acronis.com:80/affiliates/offers/index.html`
- `http://affiliates.acronis.com:80/company/inpress/2006/03-en-pcpro-diskdirector.html`
- `http://affiliates.acronis.com:80/oem/index.html`
- `http://affiliates.acronis.com:80/partners/`
- `http://affiliates.acronis.com:80/partners/partnership/index.html`
- `http://affiliates.acronis.com:80/partners/resellers/index.html`
- `http://affiliates.acronis.com:80/partners/smbconnect/index.html`
- `http://affiliates.acronis.com:80/pr/`
- `http://affiliates.acronis.com:80/pr/2005/pr02-01.html`
- `http://affiliates.acronis.com:80/pr/2007/06/pr06-21-tech-ed-award.html`
- `http://affiliates.acronis.com:80/pr/2008/07/pr07-17.html`
- `http://afik.adr.acronis.com/YXp1cmUgaXAgdGFrZW92ZXIK.html`
- `http://asign-preview.acronis.com/ad488fd10765054e4fa99799b756cc66.html`
- `http://au-test.acronis.com:80/backup-recovery/enterprise.html`
- `http://au-test.acronis.com:80/backup-recovery/online/`
- `http://au-test.acronis.com:80/backup-recovery/smallbusiness.html`
- `http://au-test.acronis.com:80/business/`
- `http://au-test.acronis.com:80/business/enterprise/`
- `http://au-test.acronis.com:80/business/smallbusiness/`
- `http://au-test.acronis.com:80/company/`
- `http://au-test.acronis.com:80/company/contacts/request/`
- `http://au-test.acronis.com:80/company/privacy.html`
- `http://au-test.acronis.com:80/company/worldwide.html`
- `http://au-test.acronis.com:80/enterprise/products/activecho/`
- `http://au-test.acronis.com:80/enterprise/products/diskdirector-server/`
- `http://au-test.acronis.com:80/enterprise/products/diskdirector-workstation/`
- `http://au-test.acronis.com:80/enterprise/products/snapdeploy/`
- `http://au-test.acronis.com:80/homecomputing/`
- `http://au-test.acronis.com:80/homecomputing/products/diskdirector/`
- `http://au-test.acronis.com:80/homecomputing/products/drive-monitor/`
- `http://au-test.acronis.com:80/homecomputing/products/migrateeasy/`
- `http://au-test.acronis.com:80/homecomputing/products/trueimage-lite/`
- `http://au-test.acronis.com:80/homecomputing/products/trueimage/`
- `http://au-test.acronis.com:80/homecomputing/support/`
- `http://au-test.acronis.com:80/homecomputing/support/licensing/gpl/`
- `http://au-test.acronis.com:80/homecomputing/support/updates/`
- `http://au-test.acronis.com:80/homecomputing/transfer-pc-files/`
- `http://au-test.acronis.com:80/homecomputing/trueimage-family/`
- `http://au-test.acronis.com:80/homecomputing/trueimage/`
- `http://au-test.acronis.com:80/legal.html`
- `http://au-test.acronis.com:80/oem/`
- `http://au-test.acronis.com:80/partners/global-program.html`
- `http://au-test.acronis.com:80/partners/resellers/locator.html`
- `http://au-test.acronis.com:80/pr/`
- `http://au-test.acronis.com:80/promo/halloween/`
- `http://au-test.acronis.com:80/resources/`
- `http://au-test.acronis.com:80/solutions/cloud.html`
- `http://au-test.acronis.com:80/solutions/enterprise/disaster-recovery.html`
- `http://au-test.acronis.com:80/solutions/enterprise/virtualization.html`
- `http://au-test.acronis.com:80/solutions/home/`
- `http://au-test.acronis.com:80/solutions/smallbusiness/`
- `http://au-test.acronis.com:80/solutions/smallbusiness/backup-and-recovery.html`
- `http://au-test.acronis.com:80/solutions/smallbusiness/virtualization.html`
- `http://au-test.acronis.com:80/support/contact-us.html`
- `http://au-test.acronis.com:80/support/documentation/`
- `http://au-test.acronis.com:80/support/licensing/gpl/`
- `http://au-test.acronis.com:80/support/licensing/lgpl/`
- `http://au-test.acronis.com:80/support/updates/`
- `http://de.new-pp.acronis.com/profile/login.html`
- `http://au.new-pp.acronis.com:80/registration/step1.html`
- `http://au.new-pp.acronis.com:80/why-register/`
- `http://axcb.acronis.com:80/ForgotPassword.jsp`
- `http://stat.acronis.com/first.php`
- `http://axcb.acronis.com:80/index.html`
- `http://azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf`
- `http://bc-azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf`
- `http://br-test.acronis.com:80/enterprise/products/snapdeployserver/`
- `http://br-test.acronis.com:80/partners/distributors/`
- `http://br-test.acronis.com:80/partners/partnership/`
- `http://br-test.acronis.com:80/solutions/enterprise/unified-platform.html`
- `http://br-test.acronis.com:80/solutions/smallbusiness/cloud.html`
- `http://br.acronis.com/backup-recovery/deduplication-roi-calculator.html`
- `http://br.acronis.com/backup-recovery/wizard/index.html`
- `http://br.acronis.com/business/enterprise/index.html`
- … and 8686 more

## Continuation

The 20545s time budget was reached with 8786 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

