# Scan Results

- **Workflow run:** [#11](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52438673242) (run id `52438673242`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 1415 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-29T03:38:32Z
- **Scan completed:** 2026-12-29T09:32:42Z
- **Elapsed:** 5h 54m 10s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 2635 |
| URLs successfully tested (both scanners) | 1220 |
| URLs remaining untested | 1415 |
| Confirmed findings | 0 |
| Failed / errored URLs | 3 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 1220
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 37, NO_FINDING 1183, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 1220/2635
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 37
  - `https://1password.com/`
  - `https://1password.com/affiliate`
  - `https://1password.com/blog`
  - `https://1password.com/business-security`
  - `http://1password.com/contact-sales`
  - `https://1password.com/extended-access-management`
  - `http://1password.com/haveibeenpwned`
  - `http://1password.com/jp/compare/keeper-vs-1password`
  - `http://1password.com/jp/contact-sales/xam`
  - `http://1password.com/resources/extending-identity-security-beyond`
  - `http://1password.com:80/demo/auto_fill_using_identities`
  - `http://1password.com:80/documentation/onepasswd_vs_firefox`
  - `http://acme.1password.com/`
  - `http://my.1password.com:80/about/privacy_and_terms`
  - `https://--your-own-1password-account--.1password.com/`
  - `https://10percent.1password.com/`
  - `https://11.1password.com/`
  - `https://123.1password.com/`
  - `https://123123programming.1password.com/`
  - `https://1daysooner.1password.com/admin/people/members/NFLBZXKQ3NFUPMOKNNFKSDZ52M`
  - `https://1daysooner.1password.com/sign-up/password`
  - `https://1password.com/404`
  - `https://1password.com/blog/categories/ai/page/2`
  - `https://1password.com/blog/page/10`
  - `https://1password.com/browsers/beta/opera/`
  - `https://1password.com/business-pricing`
  - `https://1password.com/business-pricing/ca`
  - `https://1password.com/changelogpod`
  - `https://1password.com/customer-stories/notre-dame`
  - `https://1password.com/de/blog/1password-scim-bridge-explained`
  - `https://1password.com/de/contact-sales`
  - `https://1password.com/de/developers/students/complete`
  - `https://1password.com/de/pricing/ca`
  - `https://1password.com/de/resources/love-and-logins/`
  - `https://1password.com/mac-app-store-subscribe/thank-you/`
  - `https://1password.com/promo/rbc-employee-rewards/`
  - `https://1password.com/resources/access-management-ebook/`

## MSG Hunter Results

- **URLs with a result this run:** 2123
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 2120, ERROR 3
- **Submitted URLs with successful MSG Hunter coverage:** 2120/2635
- **Confirmed findings this run:** 0
- **Errors this run:** 3
  - `https://actions.1password.com/interaction/continue` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE
  - `https://actions.1password.com/interaction/start` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE
  - `https://apis.mail.aol.coonesky.1password.com/` — HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Error |
|---|---|---|
| https://actions.1password.com/interaction/continue | MSG Hunter | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |
| https://actions.1password.com/interaction/start | MSG Hunter | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |
| https://apis.mail.aol.coonesky.1password.com/ | MSG Hunter | HTTP 400: net::ERR_CERT_COMMON_NAME_INVALID |

## Time-Budget Interrupted URLs

2 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 1415 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 512 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

1415 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `https://1password.com/zh-cn/legal/cookies/index.html`
- `https://1password.com/zh-cn/legal/gdpr/`
- `https://1password.com/zh-cn/legal/gdpr/index.html`
- `https://1password.com/zh-cn/legal/law-enforcement/`
- `https://1password.com/zh-cn/legal/law-enforcement/index.html`
- `https://1password.com/zh-cn/legal/partnership-agreement/index.html`
- `https://1password.com/zh-cn/legal/privacy/privacy-20170202/`
- `https://1password.com/zh-cn/legal/privacy/privacy-20170202/index.html`
- `https://1password.com/zh-cn/legal/privacy/privacy-archive/`
- `https://1password.com/zh-cn/legal/privacy/privacy-archive/index.html`
- `https://1password.com/zh-cn/legal/scim-license/`
- `https://1password.com/zh-cn/legal/scim-license/index.html`
- `https://1password.com/zh-cn/legal/terms-of-service-archive/`
- `https://1password.com/zh-cn/legal/terms-of-service-archive/index.html`
- `https://1password.com/zh-cn/legal/terms-of-service-archive/terms-of-service-20161231/`
- `https://1password.com/zh-cn/legal/terms-of-service-archive/terms-of-service-20161231/index.html`
- `https://1password.com/zh-cn/lp/customers/canva`
- `https://1password.com/zh-cn/lp/pricing/personal-claude`
- `https://1password.com/zh-cn/lp/product/teams-small-business-password-manager`
- `https://1password.com/zh-cn/lp/product/teams-small-business-password-manager-claude`
- `https://1password.com/zh-cn/lp/resources/browser-comparison-migration-guide`
- `https://1password.com/zh-cn/lp/solutions/credential-management`
- `https://1password.com/zh-cn/managed-service-provider-security`
- `https://1password.com/zh-cn/newsletter/thank-you/`
- `https://1password.com/zh-cn/newsletter/thank-you/index.html`
- `https://1password.com/zh-cn/partners/crowdstrike`
- `https://1password.com/zh-cn/partnerships/channel-partners`
- `https://1password.com/zh-cn/press/2025/march/new-cpo-announcement`
- `https://1password.com/zh-cn/press/2026/july/1password-for-claude`
- `https://1password.com/zh-cn/pricing/xam`
- `https://1password.com/zh-cn/product/access-governance`
- `https://1password.com/zh-cn/product/device-trust`
- `https://1password.com/zh-cn/product/enterprise-password-manager-msp-edition`
- `https://1password.com/zh-cn/product/ios/index.html`
- `https://1password.com/zh-cn/product/secrets/integrations/`
- `https://1password.com/zh-cn/product/secrets/integrations/index.html`
- `https://1password.com/zh-cn/product/small-business-password-manager/index.html`
- `https://1password.com/zh-cn/product/teams-small-business-password-manager`
- `https://1password.com/zh-cn/product/unified-access`
- `https://1password.com/zh-cn/products/features/`
- `https://1password.com/zh-cn/products/secrets/integrations/`
- `https://1password.com/zh-cn/promo/acn`
- `https://1password.com/zh-cn/promo/rbc-business/thank-you`
- `https://1password.com/zh-cn/resources/love-and-logins/`
- `https://1password.com/zh-cn/resources/secure-guide-to-handling-data/`
- `https://1password.com/zh-cn/resources/secure-guide-to-handling-data/thank-you/`
- `https://1password.com/zh-cn/resources/the-family-password-paradigm/`
- `https://1password.com/zh-cn/securing-the-win/episode-one`
- `https://1password.com/zh-cn/solutions/credential-management`
- `https://1password.com/zh-cn/solutions/cybersecurity-compliance`
- `https://1password.com/zh-cn/solutions/saas-onboarding-offboarding`
- `https://1password.com/zh-cn/state-of-enterprise-security-report`
- `https://1password.com/zh-cn/state-of-enterprise-security-report/thank-you`
- `https://1password.com/zh-cn/teams/admin-tools/`
- `https://1password.com/zh-cn/teams/pricing/ca/`
- `https://1password.com/zh-cn/teams/protect-your-team/`
- `https://1password.com/zh-cn/webinars/thank-you/`
- `https://1password.com/zh-cn/working-from-home/index.html`
- `https://1password.com/zh-cn/xam/extended-access-management`
- `https://1password.com/zh-tw/compare/keeper-vs-1password`
- `https://1passwordrecuritylabs.1password.com/`
- `https://1streamline.1password.com/`
- `https://20blog.1password.com/`
- `https://20blog.1password.com/%20finding-pwned-%20passwords-with-1password/`
- `https://20blog.1password.com/.well-known/nodeinfo`
- `https://20blog.1password.com/.well-known/openid-configuration`
- `https://20opsworld-bh-acctmgmt-2017.1password.com/`
- `https://22bsqbjnpozb7pojeyvhokfchvswhfu3.1password.com/`
- `https://2boosted.1password.com/`
- `https://2fmy.1password.com/`
- `https://2fwww.1password.com/`
- `https://2fwww.1password.com/.well-known/nodeinfo`
- `https://2fwww.1password.com/.well-known/openid-configuration`
- `https://3password.1password.com/signin`
- `https://3shape-digital-marketing.1password.com/`
- `https://4franklins.1password.com/`
- `https://NAME.1password.com/signin/`
- `https://a---z.1password.com/people/GYTTWMNSBZC23HKARJJDG6XUNE`
- `https://a---z.1password.com/signin`
- `https://accounts.ent.1password.com/`
- `https://acmday1.1password.com/app`
- `https://acmday1.1password.com/home`
- `https://acmday1.1password.com/signin`
- `https://acmday1.1password.com/support`
- `https://actions.1password.com/`
- `https://actions.1password.com/attachment`
- `https://actions.1password.com/interaction/continue`
- `https://actions.1password.com/interaction/start`
- `https://adamhansenfamily.1password.com/`
- `https://affinitybridge.1password.com/`
- `https://affordableimage.1password.com/`
- `https://agamanalytics.1password.com/app`
- `https://agamanalytics.1password.com/signin`
- `https://agamanalytics.1password.com/vaults/mntt3mwubzw6uqsivmsald33yu/allitems/ec2nlcdsvwneyweg5j3i327ub4/`
- `https://agilebits.1password.com/vaults/6e561cc5khcv7162b4shq224we`
- `https://aicadium.1password.com/app`
- `https://aicadium.1password.com/apps`
- `https://aicadium.1password.com/developer-tools`
- `https://aicadium.1password.com/developer-tools/directory`
- `https://aicadium.1password.com/import`
- … and 1315 more

## Continuation

The 21240s time budget was reached with 1415 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

