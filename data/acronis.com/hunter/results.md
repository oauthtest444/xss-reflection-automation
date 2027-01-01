# Scan Results

- **Workflow run:** [#24](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/53116626985) (run id `53116626985`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Partial — time budget reached; 7522 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2027-01-01T09:02:49Z
- **Scan completed:** 2027-01-01T14:56:54Z
- **Elapsed:** 5h 54m 5s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 9120 |
| URLs successfully tested (both scanners) | 1598 |
| URLs remaining untested | 7522 |
| URLs permanently failed after 2 attempts | 2118 |
| Confirmed findings | 0 |
| Failed / errored URLs | 2627 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 1014
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 15, NO_FINDING 999, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 4173/9120
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 15
  - `https://Forum.Acronis.com/user/401364`
  - `https://account.acronis.com/`
  - `https://account.acronis.com/auth/login`
  - `https://br01-cloud.acronis.com/mc/app;group_id=7afb37f1-4885-40a9-acfc-8e9d1037b3d4/overview-usage`
  - `https://care.acronis.com/s/`
  - `https://care.acronis.com/s/acronis-cyber-infrastructure-known-solutions`
  - `https://care.acronis.com/s/acronis-cyber-protect-cloud-known-solutions`
  - `https://care.acronis.com/s/article/%E3%81%8A%E5%95%8F%E3%81%84%E5%90%88%E3%82%8F%E3%81%9B%E3%81%AE%E5%A4%9A%E3%81%84%E8%B3%AA%E5%95%8F`
  - `https://care.acronis.com/s/article/%E3%83%8A%E3%83%AC%E3%83%83%E3%82%B8%E3%83%99%E3%83%BC%E3%82%B9%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%95%E3%82%8C%E3%81%A6%E3%81%84%E3%82%8B%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%81%AE%E8%A8%98%E4%BA%8B%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6-%E3%81%9D%E3%81%AE2`
  - `https://care.acronis.com/s/article/%E3%83%90%E3%83%83%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97%E3%82%BD%E3%83%95%E3%83%88%E3%82%A6%E3%82%A7%E3%82%A2%E3%81%AE%E5%90%8C%E6%99%82%E5%88%A9%E7%94%A8%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6`
  - `https://care.acronis.com/s/article/%E3%83%A1%E3%83%87%E3%82%A3%E3%82%A2%E9%80%81%E4%BB%98%E3%81%AE%E3%82%B5%E3%83%BC%E3%83%93%E3%82%B9%E3%81%AF%E8%A1%8C%E3%81%A3%E3%81%A6%E3%81%8A%E3%82%8A%E3%81%BE%E3%81%9B%E3%82%93`
  - `https://care.acronis.com/s/article/Acronis`
  - `https://care.acronis.com/s/article/Acronis-Backup-Advanced-Remote-Installation-Fails-If-Deny-log-on-as-a-service-Is-Enabled`
  - `https://care.acronis.com/s/article/MassTransit`
  - `https://care.acronis.com/s/login/`

## MSG Hunter Results

- **URLs with a result this run:** 4073
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 1446, ERROR 2627
- **Submitted URLs with successful MSG Hunter coverage:** 5147/9120
- **Confirmed findings this run:** 0
- **Errors this run:** 2627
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
  - … and 2527 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://abgw-eu3-ags1.acronis.com/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/faq.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ADDSrv/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ARSQL/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ATISLin/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/DPB/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/acropack/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/diskdirector/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/migrateeasy/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeploy/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeployserver/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/trueimage/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ADDSrv/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ARSQL/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/ATISLin/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeploy/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeployserver/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/diskdirector/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/migrateeasy/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/homecomputing/products/trueimage/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/affiliates/offers/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/company/inpress/2006/03-en-pcpro-diskdirector.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/oem/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/partnership/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/resellers/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/partners/smbconnect/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2005/pr02-01.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2007/06/pr06-21-tech-ed-award.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://affiliates.acronis.com:80/pr/2008/07/pr07-17.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://afik.adr.acronis.com/YXp1cmUgaXAgdGFrZW92ZXIK.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://asign-preview.acronis.com/ad488fd10765054e4fa99799b756cc66.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/enterprise.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/online/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/backup-recovery/smallbusiness.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/enterprise/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/business/smallbusiness/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/contacts/request/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/privacy.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/company/worldwide.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/activecho/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/diskdirector-server/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/diskdirector-workstation/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/enterprise/products/snapdeploy/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/diskdirector/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/drive-monitor/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/migrateeasy/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/trueimage-lite/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/products/trueimage/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/licensing/gpl/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/support/updates/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/transfer-pc-files/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/trueimage-family/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/homecomputing/trueimage/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/legal.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/oem/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/partners/global-program.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/partners/resellers/locator.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/pr/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/promo/halloween/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/resources/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/cloud.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/enterprise/disaster-recovery.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/enterprise/virtualization.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/home/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/backup-and-recovery.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/solutions/smallbusiness/virtualization.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/contact-us.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/documentation/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/licensing/gpl/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/licensing/lgpl/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://au-test.acronis.com:80/support/updates/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://de.new-pp.acronis.com/profile/login.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://au.new-pp.acronis.com:80/registration/step1.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://au.new-pp.acronis.com:80/why-register/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |
| http://axcb.acronis.com:80/ForgotPassword.jsp | MSG Hunter | 4 (terminal) | HTTP 400: Page.navigate timeout |
| http://stat.acronis.com/first.php | MSG Hunter | 4 (terminal) | HTTP 400: Page.navigate timeout |
| http://axcb.acronis.com:80/index.html | MSG Hunter | 4 (terminal) | HTTP 400: Page.navigate timeout |
| http://azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://bc-azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/enterprise/products/snapdeployserver/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/partners/distributors/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/partners/partnership/ | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/solutions/enterprise/unified-platform.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br-test.acronis.com:80/solutions/smallbusiness/cloud.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/backup-recovery/deduplication-roi-calculator.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/backup-recovery/wizard/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://br.acronis.com/business/enterprise/index.html | MSG Hunter | 4 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

… and 2527 more.

## Time-Budget Interrupted URLs

2 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 4947 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 1346 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

7522 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://abgw-eu3-ags1.acronis.com/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/faq.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ADDSrv/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ARSQL/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/ATISLin/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/DPB/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/acropack/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/diskdirector/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/migrateeasy/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeploy/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/snapdeployserver/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/affiliate/marketing-center/trueimage/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ADDSrv/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ARSQL/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/products/ATISLin/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeploy/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/corporate/products/snapdeployserver/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/homecomputing/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/diskdirector/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/migrateeasy/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/homecomputing/products/trueimage/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/index.html` — permanently failed
- `http://affiliates.acronis.com:80/affiliates/offers/index.html` — permanently failed
- `http://affiliates.acronis.com:80/company/inpress/2006/03-en-pcpro-diskdirector.html` — permanently failed
- `http://affiliates.acronis.com:80/oem/index.html` — permanently failed
- `http://affiliates.acronis.com:80/partners/` — permanently failed
- `http://affiliates.acronis.com:80/partners/partnership/index.html` — permanently failed
- `http://affiliates.acronis.com:80/partners/resellers/index.html` — permanently failed
- `http://affiliates.acronis.com:80/partners/smbconnect/index.html` — permanently failed
- `http://affiliates.acronis.com:80/pr/` — permanently failed
- `http://affiliates.acronis.com:80/pr/2005/pr02-01.html` — permanently failed
- `http://affiliates.acronis.com:80/pr/2007/06/pr06-21-tech-ed-award.html` — permanently failed
- `http://affiliates.acronis.com:80/pr/2008/07/pr07-17.html` — permanently failed
- `http://afik.adr.acronis.com/YXp1cmUgaXAgdGFrZW92ZXIK.html` — permanently failed
- `http://asign-preview.acronis.com/ad488fd10765054e4fa99799b756cc66.html` — permanently failed
- `http://au-test.acronis.com:80/backup-recovery/enterprise.html` — permanently failed
- `http://au-test.acronis.com:80/backup-recovery/online/` — permanently failed
- `http://au-test.acronis.com:80/backup-recovery/smallbusiness.html` — permanently failed
- `http://au-test.acronis.com:80/business/` — permanently failed
- `http://au-test.acronis.com:80/business/enterprise/` — permanently failed
- `http://au-test.acronis.com:80/business/smallbusiness/` — permanently failed
- `http://au-test.acronis.com:80/company/` — permanently failed
- `http://au-test.acronis.com:80/company/contacts/request/` — permanently failed
- `http://au-test.acronis.com:80/company/privacy.html` — permanently failed
- `http://au-test.acronis.com:80/company/worldwide.html` — permanently failed
- `http://au-test.acronis.com:80/enterprise/products/activecho/` — permanently failed
- `http://au-test.acronis.com:80/enterprise/products/diskdirector-server/` — permanently failed
- `http://au-test.acronis.com:80/enterprise/products/diskdirector-workstation/` — permanently failed
- `http://au-test.acronis.com:80/enterprise/products/snapdeploy/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/products/diskdirector/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/products/drive-monitor/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/products/migrateeasy/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/products/trueimage-lite/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/products/trueimage/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/support/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/support/licensing/gpl/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/support/updates/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/transfer-pc-files/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/trueimage-family/` — permanently failed
- `http://au-test.acronis.com:80/homecomputing/trueimage/` — permanently failed
- `http://au-test.acronis.com:80/legal.html` — permanently failed
- `http://au-test.acronis.com:80/oem/` — permanently failed
- `http://au-test.acronis.com:80/partners/global-program.html` — permanently failed
- `http://au-test.acronis.com:80/partners/resellers/locator.html` — permanently failed
- `http://au-test.acronis.com:80/pr/` — permanently failed
- `http://au-test.acronis.com:80/promo/halloween/` — permanently failed
- `http://au-test.acronis.com:80/resources/` — permanently failed
- `http://au-test.acronis.com:80/solutions/cloud.html` — permanently failed
- `http://au-test.acronis.com:80/solutions/enterprise/disaster-recovery.html` — permanently failed
- `http://au-test.acronis.com:80/solutions/enterprise/virtualization.html` — permanently failed
- `http://au-test.acronis.com:80/solutions/home/` — permanently failed
- `http://au-test.acronis.com:80/solutions/smallbusiness/` — permanently failed
- `http://au-test.acronis.com:80/solutions/smallbusiness/backup-and-recovery.html` — permanently failed
- `http://au-test.acronis.com:80/solutions/smallbusiness/virtualization.html` — permanently failed
- `http://au-test.acronis.com:80/support/contact-us.html` — permanently failed
- `http://au-test.acronis.com:80/support/documentation/` — permanently failed
- `http://au-test.acronis.com:80/support/licensing/gpl/` — permanently failed
- `http://au-test.acronis.com:80/support/licensing/lgpl/` — permanently failed
- `http://au-test.acronis.com:80/support/updates/` — permanently failed
- `http://de.new-pp.acronis.com/profile/login.html` — permanently failed
- `http://au.new-pp.acronis.com:80/registration/step1.html` — permanently failed
- `http://au.new-pp.acronis.com:80/why-register/` — permanently failed
- `http://axcb.acronis.com:80/ForgotPassword.jsp` — permanently failed
- `http://stat.acronis.com/first.php` — permanently failed
- `http://axcb.acronis.com:80/index.html` — permanently failed
- `http://azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf` — permanently failed
- `http://bc-azure-msp-test.acronis.com/home/random23ewdweasd23werhasdf` — permanently failed
- `http://br-test.acronis.com:80/enterprise/products/snapdeployserver/` — permanently failed
- `http://br-test.acronis.com:80/partners/distributors/` — permanently failed
- `http://br-test.acronis.com:80/partners/partnership/` — permanently failed
- `http://br-test.acronis.com:80/solutions/enterprise/unified-platform.html` — permanently failed
- `http://br-test.acronis.com:80/solutions/smallbusiness/cloud.html` — permanently failed
- `http://br.acronis.com/backup-recovery/deduplication-roi-calculator.html` — permanently failed
- `http://br.acronis.com/backup-recovery/wizard/index.html` — permanently failed
- `http://br.acronis.com/business/enterprise/index.html` — permanently failed
- … and 7422 more

## Continuation

The 21240s time budget was reached with 7522 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

