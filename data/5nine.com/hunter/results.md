# Scan Results

- **Workflow run:** [#15](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52673927642) (run id `52673927642`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 99 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-30T04:57:23Z
- **Scan completed:** 2026-12-30T04:59:20Z
- **Elapsed:** 1m 57s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 131 |
| URLs successfully tested (both scanners) | 32 |
| URLs remaining untested | 99 |
| URLs permanently failed after 2 attempts | 99 |
| Confirmed findings | 0 |
| Failed / errored URLs | 99 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 131/131
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 99
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 99
- **Submitted URLs with successful MSG Hunter coverage:** 32/131
- **Confirmed findings this run:** 0
- **Errors this run:** 99
  - `http://blog.5nine.com/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.5nine.com/amp/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/10-hybrid-cloud-benefits-you-dont-want-to-miss` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.5nine.com:80/category/education/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.5nine.com:80/eight-reasons-why-hybrid-cloud-may-be-right/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.5nine.com:80/hyper-v-reigned-supreme-windows-itpro-vts/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.5nine.com:80/ransom-where-your-virtual-machines-avoid-ransomware-pitfalls/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/archive/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/archive/index.php/f-11.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/archive/index.php/f-5.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/attachment.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/calendar.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/clientscript/yui/history/assets/blank.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/faq.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/forum.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/forumdisplay.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/member.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/misc.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/printthread.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com/private.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com:80/archive/index.php/t-3428.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://forum.5nine.com:80/newthread.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com/datacenter` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/5nine-cloud-security-virtual-lab` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com:80/contact-sales-at-5nine` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com:80/datacenter/thank-you` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com:80/russia-webinar-1c` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com:80/simplify-management-of-nano-server-and-windows-server-2016-hyper-v/thank-you` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://info.5nine.com:80/webinar-top-tips-for-hyper-v-security` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com/managing-windows-server-virtualization-u/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/5nine-cloud-security-trial-download-website/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/how-to-build-an-enterprise-grade-hyper-v-infrastructure-on-an-smb-budget/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/hyper-v-manager-download/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/microsoft-antivirus/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://try.5nine.com:80/thank-you/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://webdemo.5nine.com:44300/` — HTTP 400: Page.navigate timeout
  - `http://webdemo.5nine.com:80/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://wired.5nine.com:80/eng/contacts.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/eng/index.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/eng/investors.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/eng/news.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/eng/technology.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/fr/contacts.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/fr/index.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/fr/investors.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/fr/news.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://wired.5nine.com:80/fr/technology.shtml` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://ww.5nine.com` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/a-simple-explanation-of-azure-container-instances` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/agentless-antivirus-vs-agent-based-antivirus-choose-right-protection` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/are-you-more-or-less-secure-in-a-virtual-environment` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/author/bill-kleyman` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/author/robert-corradini` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/author/ryan-oistacher` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/author/yuri-brazhnikov` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/azure-security-center` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/azure-security-whitepaper` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/case-study-gobit-b.v` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/choosing-cloud-migration-services-partner` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/how-to-calculate-your-azure-backup-pricing` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/hybrid-cloud-strategy-and-how-to-quantify-roi` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/hyper-v-vs-vmware-vsphere-which-solution-is-right-for-you` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/improving-open-source-security-in-the-datacenter` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/kubernetes` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/linux-on-hyper-v` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/page/1` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/protect-hyper-v-infrastructure-wannacry` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/save-time-cloning-vms-hyper-v` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/sdn-vs-sd-wan` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/5nine-cloud-security-for-azure-pack` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/azure-stack` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/cloud-backup` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/hyper-v-support` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/scvmm` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/security-and-compliance` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/virtual-machine-management` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/virtual-switch` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/vmm` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/vmware` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/tag/windows-server-2019` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/the-microsoft-cloud-a-complete-picture` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/unified-hybrid-cloud-infrastructure-management-made-simple` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/what-is-azure-file-sync` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://blog.5nine.com/windows-failover-cluster` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/add-vm-servers` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/azure-subscriptions` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/cloud-manager-solution-brief` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/demo-friday-01-25` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/demo-friday-01-25/thank-you` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/demo-friday-12-7/thank-you` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/demo-series` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/monitor-tenants` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/recorded-product-demos` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/sprawl-prevention-rbac-access-control` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/videos` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/webinar-multitenant-management-and-security-best-practices-for-msps` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://info.5nine.com/webinar-simplifying-hyper-v-management-for-vmware-administrators` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://blog.5nine.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.5nine.com/amp/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/10-hybrid-cloud-benefits-you-dont-want-to-miss | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.5nine.com:80/category/education/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.5nine.com:80/eight-reasons-why-hybrid-cloud-may-be-right/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.5nine.com:80/hyper-v-reigned-supreme-windows-itpro-vts/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.5nine.com:80/ransom-where-your-virtual-machines-avoid-ransomware-pitfalls/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/archive/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/archive/index.php/f-11.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/archive/index.php/f-5.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/attachment.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/calendar.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/clientscript/yui/history/assets/blank.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/faq.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/forum.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/forumdisplay.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/member.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/misc.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/printthread.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com/private.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com:80/archive/index.php/t-3428.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://forum.5nine.com:80/newthread.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com/datacenter | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/5nine-cloud-security-virtual-lab | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com:80/contact-sales-at-5nine | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com:80/datacenter/thank-you | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com:80/russia-webinar-1c | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com:80/simplify-management-of-nano-server-and-windows-server-2016-hyper-v/thank-you | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://info.5nine.com:80/webinar-top-tips-for-hyper-v-security | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com/managing-windows-server-virtualization-u/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/5nine-cloud-security-trial-download-website/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/how-to-build-an-enterprise-grade-hyper-v-infrastructure-on-an-smb-budget/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/hyper-v-manager-download/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/microsoft-antivirus/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://try.5nine.com:80/thank-you/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://webdemo.5nine.com:44300/ | MSG Hunter | 2 (terminal) | HTTP 400: Page.navigate timeout |
| http://webdemo.5nine.com:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://wired.5nine.com:80/eng/contacts.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/eng/index.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/eng/investors.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/eng/news.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/eng/technology.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/fr/contacts.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/fr/index.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/fr/investors.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/fr/news.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://wired.5nine.com:80/fr/technology.shtml | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://ww.5nine.com | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/a-simple-explanation-of-azure-container-instances | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/agentless-antivirus-vs-agent-based-antivirus-choose-right-protection | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/are-you-more-or-less-secure-in-a-virtual-environment | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/author/bill-kleyman | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/author/robert-corradini | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/author/ryan-oistacher | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/author/yuri-brazhnikov | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/azure-security-center | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/azure-security-whitepaper | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/case-study-gobit-b.v | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/choosing-cloud-migration-services-partner | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/how-to-calculate-your-azure-backup-pricing | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/hybrid-cloud-strategy-and-how-to-quantify-roi | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/hyper-v-vs-vmware-vsphere-which-solution-is-right-for-you | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/improving-open-source-security-in-the-datacenter | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/kubernetes | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/linux-on-hyper-v | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/page/1 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/protect-hyper-v-infrastructure-wannacry | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/save-time-cloning-vms-hyper-v | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/sdn-vs-sd-wan | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/5nine-cloud-security-for-azure-pack | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/azure-stack | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/cloud-backup | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/hyper-v-support | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/scvmm | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/security-and-compliance | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/virtual-machine-management | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/virtual-switch | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/vmm | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/vmware | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/tag/windows-server-2019 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/the-microsoft-cloud-a-complete-picture | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/unified-hybrid-cloud-infrastructure-management-made-simple | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/what-is-azure-file-sync | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://blog.5nine.com/windows-failover-cluster | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/add-vm-servers | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/azure-subscriptions | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/cloud-manager-solution-brief | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/demo-friday-01-25 | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/demo-friday-01-25/thank-you | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/demo-friday-12-7/thank-you | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/demo-series | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/monitor-tenants | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/recorded-product-demos | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/sprawl-prevention-rbac-access-control | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/videos | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/webinar-multitenant-management-and-security-best-practices-for-msps | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://info.5nine.com/webinar-simplifying-hyper-v-management-for-vmware-administrators | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

99 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://blog.5nine.com/` — permanently failed
- `http://blog.5nine.com/amp/` — permanently failed
- `https://blog.5nine.com/10-hybrid-cloud-benefits-you-dont-want-to-miss` — permanently failed
- `http://blog.5nine.com:80/category/education/` — permanently failed
- `http://blog.5nine.com:80/eight-reasons-why-hybrid-cloud-may-be-right/` — permanently failed
- `http://blog.5nine.com:80/hyper-v-reigned-supreme-windows-itpro-vts/` — permanently failed
- `http://blog.5nine.com:80/ransom-where-your-virtual-machines-avoid-ransomware-pitfalls/` — permanently failed
- `http://forum.5nine.com/archive/index.php` — permanently failed
- `http://forum.5nine.com/archive/index.php/f-11.html` — permanently failed
- `http://forum.5nine.com/archive/index.php/f-5.html` — permanently failed
- `http://forum.5nine.com/attachment.php` — permanently failed
- `http://forum.5nine.com/calendar.php` — permanently failed
- `http://forum.5nine.com/clientscript/yui/history/assets/blank.html` — permanently failed
- `http://forum.5nine.com/faq.php` — permanently failed
- `http://forum.5nine.com/forum.php` — permanently failed
- `http://forum.5nine.com/forumdisplay.php` — permanently failed
- `http://forum.5nine.com/member.php` — permanently failed
- `http://forum.5nine.com/misc.php` — permanently failed
- `http://forum.5nine.com/printthread.php` — permanently failed
- `http://forum.5nine.com/private.php` — permanently failed
- `http://forum.5nine.com:80/` — permanently failed
- `http://forum.5nine.com:80/archive/index.php/t-3428.html` — permanently failed
- `http://forum.5nine.com:80/newthread.php` — permanently failed
- `http://info.5nine.com/datacenter` — permanently failed
- `https://info.5nine.com/5nine-cloud-security-virtual-lab` — permanently failed
- `http://info.5nine.com:80/contact-sales-at-5nine` — permanently failed
- `http://info.5nine.com:80/datacenter/thank-you` — permanently failed
- `http://info.5nine.com:80/russia-webinar-1c` — permanently failed
- `http://info.5nine.com:80/simplify-management-of-nano-server-and-windows-server-2016-hyper-v/thank-you` — permanently failed
- `http://info.5nine.com:80/webinar-top-tips-for-hyper-v-security` — permanently failed
- `http://try.5nine.com/managing-windows-server-virtualization-u/` — permanently failed
- `http://try.5nine.com:80/` — permanently failed
- `http://try.5nine.com:80/5nine-cloud-security-trial-download-website/` — permanently failed
- `http://try.5nine.com:80/how-to-build-an-enterprise-grade-hyper-v-infrastructure-on-an-smb-budget/` — permanently failed
- `http://try.5nine.com:80/hyper-v-manager-download/` — permanently failed
- `http://try.5nine.com:80/microsoft-antivirus/` — permanently failed
- `http://try.5nine.com:80/thank-you/` — permanently failed
- `http://webdemo.5nine.com:44300/` — permanently failed
- `http://webdemo.5nine.com:80/` — permanently failed
- `http://wired.5nine.com:80/eng/contacts.shtml` — permanently failed
- `http://wired.5nine.com:80/eng/index.shtml` — permanently failed
- `http://wired.5nine.com:80/eng/investors.shtml` — permanently failed
- `http://wired.5nine.com:80/eng/news.shtml` — permanently failed
- `http://wired.5nine.com:80/eng/technology.shtml` — permanently failed
- `http://wired.5nine.com:80/fr/contacts.shtml` — permanently failed
- `http://wired.5nine.com:80/fr/index.shtml` — permanently failed
- `http://wired.5nine.com:80/fr/investors.shtml` — permanently failed
- `http://wired.5nine.com:80/fr/news.shtml` — permanently failed
- `http://wired.5nine.com:80/fr/technology.shtml` — permanently failed
- `http://ww.5nine.com` — permanently failed
- `https://blog.5nine.com/a-simple-explanation-of-azure-container-instances` — permanently failed
- `https://blog.5nine.com/agentless-antivirus-vs-agent-based-antivirus-choose-right-protection` — permanently failed
- `https://blog.5nine.com/are-you-more-or-less-secure-in-a-virtual-environment` — permanently failed
- `https://blog.5nine.com/author/bill-kleyman` — permanently failed
- `https://blog.5nine.com/author/robert-corradini` — permanently failed
- `https://blog.5nine.com/author/ryan-oistacher` — permanently failed
- `https://blog.5nine.com/author/yuri-brazhnikov` — permanently failed
- `https://blog.5nine.com/azure-security-center` — permanently failed
- `https://blog.5nine.com/azure-security-whitepaper` — permanently failed
- `https://blog.5nine.com/case-study-gobit-b.v` — permanently failed
- `https://blog.5nine.com/choosing-cloud-migration-services-partner` — permanently failed
- `https://blog.5nine.com/how-to-calculate-your-azure-backup-pricing` — permanently failed
- `https://blog.5nine.com/hybrid-cloud-strategy-and-how-to-quantify-roi` — permanently failed
- `https://blog.5nine.com/hyper-v-vs-vmware-vsphere-which-solution-is-right-for-you` — permanently failed
- `https://blog.5nine.com/improving-open-source-security-in-the-datacenter` — permanently failed
- `https://blog.5nine.com/kubernetes` — permanently failed
- `https://blog.5nine.com/linux-on-hyper-v` — permanently failed
- `https://blog.5nine.com/page/1` — permanently failed
- `https://blog.5nine.com/protect-hyper-v-infrastructure-wannacry` — permanently failed
- `https://blog.5nine.com/save-time-cloning-vms-hyper-v` — permanently failed
- `https://blog.5nine.com/sdn-vs-sd-wan` — permanently failed
- `https://blog.5nine.com/tag/5nine-cloud-security-for-azure-pack` — permanently failed
- `https://blog.5nine.com/tag/azure-stack` — permanently failed
- `https://blog.5nine.com/tag/cloud-backup` — permanently failed
- `https://blog.5nine.com/tag/hyper-v-support` — permanently failed
- `https://blog.5nine.com/tag/scvmm` — permanently failed
- `https://blog.5nine.com/tag/security-and-compliance` — permanently failed
- `https://blog.5nine.com/tag/virtual-machine-management` — permanently failed
- `https://blog.5nine.com/tag/virtual-switch` — permanently failed
- `https://blog.5nine.com/tag/vmm` — permanently failed
- `https://blog.5nine.com/tag/vmware` — permanently failed
- `https://blog.5nine.com/tag/windows-server-2019` — permanently failed
- `https://blog.5nine.com/the-microsoft-cloud-a-complete-picture` — permanently failed
- `https://blog.5nine.com/unified-hybrid-cloud-infrastructure-management-made-simple` — permanently failed
- `https://blog.5nine.com/what-is-azure-file-sync` — permanently failed
- `https://blog.5nine.com/windows-failover-cluster` — permanently failed
- `https://info.5nine.com/add-vm-servers` — permanently failed
- `https://info.5nine.com/azure-subscriptions` — permanently failed
- `https://info.5nine.com/cloud-manager-solution-brief` — permanently failed
- `https://info.5nine.com/demo-friday-01-25` — permanently failed
- `https://info.5nine.com/demo-friday-01-25/thank-you` — permanently failed
- `https://info.5nine.com/demo-friday-12-7/thank-you` — permanently failed
- `https://info.5nine.com/demo-series` — permanently failed
- `https://info.5nine.com/monitor-tenants` — permanently failed
- `https://info.5nine.com/recorded-product-demos` — permanently failed
- `https://info.5nine.com/sprawl-prevention-rbac-access-control` — permanently failed
- `https://info.5nine.com/videos` — permanently failed
- `https://info.5nine.com/webinar-multitenant-management-and-security-best-practices-for-msps` — permanently failed
- `https://info.5nine.com/webinar-simplifying-hyper-v-management-for-vmware-administrators` — permanently failed

## Continuation

All 99 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

