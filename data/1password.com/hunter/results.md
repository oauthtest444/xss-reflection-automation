# Scan Results

- **Workflow run:** [#8](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52284551572) (run id `52284551572`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 6591 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-28T11:29:32Z
- **Scan completed:** 2026-12-28T17:17:39Z
- **Elapsed:** 5h 48m 7s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 7873 |
| URLs successfully tested (both scanners) | 1282 |
| URLs remaining untested | 6591 |
| Confirmed findings | 0 |
| Failed / errored URLs | 4 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 1284
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 37, NO_FINDING 1247, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 1284/7873
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 37
  - `http://1password.com/`
  - `http://1password.com/affiliate/`
  - `http://1password.com/blog`
  - `http://1password.com/business-security`
  - `http://1password.com/contact-sales`
  - `http://1password.com/extended-access-management`
  - `http://1password.com/haveibeenpwned`
  - `http://1password.com/jp/compare/keeper-vs-1password`
  - `http://1password.com/jp/contact-sales/xam`
  - `http://1password.com/resources/extending-identity-security-beyond`
  - `http://1password.com/resources/how-to-choose-a-saas-management-platform`
  - `http://1password.com:80/demo/auto_fill_using_identities`
  - `http://1password.com:80/documentation/onepasswd_vs_firefox`
  - `http://acme.1password.com/`
  - `http://my.1password.com:80/about/privacy_and_terms`
  - `https://--your-own-1password-account--.1password.com/`
  - `https://--your-own-1password-account--.1password.com/Kx/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/workers/`
  - `https://10percent.1password.com/`
  - `https://11.1password.com/`
  - `https://123.1password.com/`
  - `https://123123programming.1password.com/`
  - `https://1daysooner.1password.com/admin/people/members/NFLBZXKQ3NFUPMOKNNFKSDZ52M`
  - `https://1daysooner.1password.com/sign-up/password`
  - `https://1password.com/`
  - `https://1password.com/404`
  - `https://1password.com/blog`
  - `https://1password.com/blog/categories/ai/page/2`
  - `https://1password.com/blog/page/10`
  - `https://1password.com/browsers/beta/opera/`
  - `https://1password.com/business-pricing`
  - `https://1password.com/business-pricing/ca`
  - `https://1password.com/business-security`
  - `https://1password.com/changelogpod`
  - `https://1password.com/contact-sales/saas-manager`
  - `https://1password.com/de/blog/1password-scim-bridge-explained`
  - `https://1password.com/de/developers/students/complete`
  - `https://1password.com/de/pricing/ca`

## MSG Hunter Results

- **URLs with a result this run:** 2049
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 2045, ERROR 4
- **Submitted URLs with successful MSG Hunter coverage:** 2045/7873
- **Confirmed findings this run:** 0
- **Errors this run:** 4
  - `https://*.1password.com/` — HTTP 400: net::ERR_INVALID_URL
  - `https://*.1password.com/*` — HTTP 400: net::ERR_INVALID_URL
  - `https://actions.1password.com/interaction/continue` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE
  - `https://actions.1password.com/interaction/start` — HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Error |
|---|---|---|
| https://*.1password.com/ | MSG Hunter | HTTP 400: net::ERR_INVALID_URL |
| https://*.1password.com/* | MSG Hunter | HTTP 400: net::ERR_INVALID_URL |
| https://actions.1password.com/interaction/continue | MSG Hunter | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |
| https://actions.1password.com/interaction/start | MSG Hunter | HTTP 400: net::ERR_HTTP_RESPONSE_CODE_FAILURE |

## Time-Budget Interrupted URLs

2 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 6589 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 5824 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

6591 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `https://*.1password.com/`
- `https://*.1password.com/*`
- `https://1password.com/landing/how-to-reset-forgotten-passwords/`
- `https://1password.com/landing/how-to-reset-forgotten-passwords/index.html`
- `https://1password.com/landing/individuals-sign-up/index.html`
- `https://1password.com/landing/password-account-manager/`
- `https://1password.com/landing/password-account-manager/index.html`
- `https://1password.com/landing/password-generator/index.html`
- `https://1password.com/landing/password-management-1/index.html`
- `https://1password.com/landing/password-management-software-1/`
- `https://1password.com/landing/password-management-software-1/index.html`
- `https://1password.com/landing/password-manager-software/`
- `https://1password.com/landing/password-manager-software/index.html`
- `https://1password.com/landing/password-manager-sv-bn/index.html`
- `https://1password.com/landing/password-wallet-1/`
- `https://1password.com/landing/password-wallet-1/index.html`
- `https://1password.com/landing/save-button/`
- `https://1password.com/landing/save-button/index.html`
- `https://1password.com/landing/search/index.html`
- `https://1password.com/landing/sign-up/`
- `https://1password.com/landing/sign-up/index.html`
- `https://1password.com/landing/teams-pricing/`
- `https://1password.com/landing/teams-software/`
- `https://1password.com/landing/teams-software/index.html`
- `https://1password.com/landing/teams/`
- `https://1password.com/landing/teams/index.html`
- `https://1password.com/legal/accessibility/`
- `https://1password.com/legal/accessibility/index.html`
- `https://1password.com/legal/api-sdk-terms-of-service`
- `https://1password.com/legal/beta-terms-of-service`
- `https://1password.com/legal/cookies/`
- `https://1password.com/legal/cookies/index.html`
- `https://1password.com/legal/gdpr/`
- `https://1password.com/legal/gdpr/index.html`
- `https://1password.com/legal/law-enforcement/`
- `https://1password.com/legal/law-enforcement/index.html`
- `https://1password.com/legal/partnership-agreement/index.html`
- `https://1password.com/legal/privacy-20170202/`
- `https://1password.com/legal/privacy-20170202/index.html`
- `https://1password.com/legal/privacy/_index.ru/`
- `https://1password.com/legal/privacy/privacy-20170202/`
- `https://1password.com/legal/privacy/privacy-20170202/index.html`
- `https://1password.com/legal/privacy/privacy-archive/`
- `https://1password.com/legal/privacy/privacy-archive/index.html`
- `https://1password.com/legal/privileged-access/apono-ai-terms`
- `https://1password.com/legal/privileged-access/apono-authorized-sub-processors`
- `https://1password.com/legal/privileged-access/apono-privacy-policy`
- `https://1password.com/legal/privileged-access/apono-terms-of-use`
- `https://1password.com/legal/professional-services-addendum`
- `https://1password.com/legal/professional-services-catalog`
- `https://1password.com/legal/professional-services-catalog-archive/20261208`
- `https://1password.com/legal/saas-manager/acceptable-use`
- `https://1password.com/legal/saas-manager/backup-policy`
- `https://1password.com/legal/saas-manager/data-processing-agreement`
- `https://1password.com/legal/saas-manager/master-subscription-agreement`
- `https://1password.com/legal/saas-manager/master-subscription-agreement-1`
- `https://1password.com/legal/saas-manager/minimum-requirements`
- `https://1password.com/legal/saas-manager/security-practices`
- `https://1password.com/legal/saas-manager/service-level-agreement`
- `https://1password.com/legal/saas-manager/third-party-sub-processors-1`
- `https://1password.com/legal/saas-manager/user-terms-of-service`
- `https://1password.com/legal/scim-license/index.html`
- `https://1password.com/legal/terms-of-service-archive/index.html`
- `https://1password.com/legal/terms-of-service-archive/terms-of-service-20161231/`
- `https://1password.com/legal/terms-of-service-archive/terms-of-service-20161231/index.html`
- `https://1password.com/legal/terms-of-service/_index.ru/`
- `https://1password.com/lp/demos/enterprise-password-manager`
- `https://1password.com/lp/resources/browser-comparison-migration-guide`
- `https://1password.com/mac-app-store-subscribe/index.html`
- `https://1password.com/mac-app-store-subscribe/thank-you/`
- `https://1password.com/mac-app-store-subscribe/thank-you/index.html`
- `https://1password.com/maintenance/index.html`
- `https://1password.com/managed-service-provider-security`
- `https://1password.com/newsletter/thank-you/index.html`
- `https://1password.com/opm7-appstore-download/index.html`
- `https://1password.com/opm7-appstore-upgrade/`
- `https://1password.com/opm7-appstore-upgrade/index.html`
- `https://1password.com/opm7-website-upgrade/index.html`
- `https://1password.com/partners/aws`
- `https://1password.com/partners/meta-muse`
- `https://1password.com/partners/spacexsi-grokbot`
- `https://1password.com/partnerships/channel-partners`
- `https://1password.com/password-generator/_index.ru/`
- `https://1password.com/password-generator/index.html`
- `https://1password.com/password-management/_index.ru/`
- `https://1password.com/password-management/form-filler/`
- `https://1password.com/password-management/form-filler/index.html`
- `https://1password.com/password-management/password-policies/`
- `https://1password.com/password-management/password-policies/index.html`
- `https://1password.com/password-management/password-sync/`
- `https://1password.com/password-management/password-sync/index.html`
- `https://1password.com/password-manager/1password-and-sso-why-you-should-have-both/`
- `https://1password.com/password-manager/1password-autofill/`
- `https://1password.com/password-manager/1password-for-firefox/`
- `https://1password.com/password-manager/1password-for-google-chrome/`
- `https://1password.com/password-manager/1password-for-safari/`
- `https://1password.com/password-manager/1password-two-factor-authentication/`
- `https://1password.com/password-manager/dark-web-monitoring/`
- `https://1password.com/password-manager/form-filler/`
- `https://1password.com/password-manager/form-filler/index.html`
- … and 6491 more

## Continuation

The 20881s time budget was reached with 6591 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

