# Scan Results

- **Workflow run:** [#15](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52673927642) (run id `52673927642`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 2472 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-30T05:08:04Z
- **Scan completed:** 2026-12-30T09:43:21Z
- **Elapsed:** 4h 35m 17s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 2704 |
| URLs successfully tested (both scanners) | 232 |
| URLs remaining untested | 2472 |
| URLs permanently failed after 2 attempts | 0 |
| Confirmed findings | 0 |
| Failed / errored URLs | 935 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 887
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 1, NO_FINDING 886, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 887/2704
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 1
  - `http://community.8x8.com:80/htmleditor/editor/fckdialog.html`

## MSG Hunter Results

- **URLs with a result this run:** 2186
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 1251, ERROR 935
- **Submitted URLs with successful MSG Hunter coverage:** 1251/2704
- **Confirmed findings this run:** 0
- **Errors this run:** 935
  - `http://activate.8x8.com/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/about_us/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/about_us/contact_us.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/about_us/partners/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/business_services/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/learn/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/residential_services/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/sitemap.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/support/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/terms/privacy_policy.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/about_us/careers/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/about_us/contact_business_sales.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/about_us/partners/application.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/about_us/testimonials.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/business_services/benefits.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/business_services/installations.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/business_services/switchboard.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/business_services/virtual_attendant.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/crm/live_chat.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/equipment/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/learn/lnp.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/offers/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/offers/rebates.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/residential_services/features.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/residential_services/installations.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/store/Default.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/business_center/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/business_center/documentation.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/business_center/downloads.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/business_center/faqs.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/faqs.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/mobile_center/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/mobile_center/documentation.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/mobile_center/faqs.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/residential_center/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/residential_center/documentation.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/support/residential_center/faqs.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/terms/money_back_guarantee.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api-dc6.contactnow.8x8.com/campaign/login.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/agent-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/ajax-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/database-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/recordings-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/reporting-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2009/07/8x8-referral-program-makes-business-relationships-more-valuable/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2009/10/8x8-september-results/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2010/08/coolest-telecom-service-providers/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2010/09/easy-to-install-business-voice-service/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2010/09/tom-keating-virtual-office-pro-review/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/03/adds-android-mobile-app-for-virtual-office/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/05/eght-on-bloomberg/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/06/financial-times-interview/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/06/giving-business-voice-financial-times-interview/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/07/conversation-cloud-services/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/07/video-conferencing-cloud-based-new-virtual-room-service/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/08/tmcnet-interview-erik-linask-debbie-jo-severin/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/09/business-videoconferencing-showdown/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/09/participates-small-business-technology-tour/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/09/value-proposition-of-cloud-for-channel-partners-internet-telephony/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2011/12/changing-traditions-todays-call-centers/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2012/10/business-crossing-the-unified-communications-chasm/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2012/11/customer-service-i-cant-get-no-customer-satisfaction/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2013/05/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2013/09/voip-service-electrifies-real-estate-biz-mobility-features/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2013/10/ditching-old-pbxs-for-voip-business-phone-service/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2013/12/dont-let-bloated-business-phone-service-make-you-miss-the-next-great-wave/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2014/01/game-changer-why-enterprises-are-choosing-hosted-voip/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2014/02/call-center-software-and-the-zen-of-customer-relationship-maintenance/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2014/02/unified-communications-solutions-help-businesses-jump-the-pond/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2014/05/the-road-to-hipaa-compliant-business-voip-and-unified-communications/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2014/07/dont-want-to-be-the-comcast-guys-manager-this-technology-can-help/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2015/05/cio-straight-talk-beware-of-cloud-coupons/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2015/05/fast-talking-for-fast-trackers-and-entrepreneurs-a-primer/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2015/05/infonetics-blog/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/2015/08/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/author/ayork/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/author/bmartin/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/author/dseverin/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/author/esmith/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/author/lstapleton/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/8x8-news/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/business-tips/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/business-voip-phone-service/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/channel-partners/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/communications-analytics/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/contact-center/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/customer-success/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/disaster-preparedness/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/feature-tips/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/security-and-compliance/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/category/unified-communications/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/business-phone-service/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/business-voip/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/cloud-communications/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/contact-center-2/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/unified-communications-2/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/tag/voip/page/2/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://blog.8x8.com/wp-admin/admin-ajax.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - … and 835 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://activate.8x8.com/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/about_us/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/about_us/contact_us.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/about_us/partners/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/business_services/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/learn/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/residential_services/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/sitemap.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/support/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/terms/privacy_policy.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/about_us/careers/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/about_us/contact_business_sales.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/about_us/partners/application.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/about_us/testimonials.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/business_services/benefits.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/business_services/installations.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/business_services/switchboard.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/business_services/virtual_attendant.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/crm/live_chat.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/equipment/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/learn/lnp.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/offers/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/offers/rebates.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/residential_services/features.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/residential_services/installations.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/store/Default.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/business_center/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/business_center/documentation.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/business_center/downloads.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/business_center/faqs.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/faqs.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/mobile_center/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/mobile_center/documentation.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/mobile_center/faqs.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/residential_center/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/residential_center/documentation.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/support/residential_center/faqs.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/terms/money_back_guarantee.aspx | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api-dc6.contactnow.8x8.com/campaign/login.php | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/agent-api.html | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/ajax-api.html | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/database-api.html | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/recordings-api.html | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/reporting-api.html | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2009/07/8x8-referral-program-makes-business-relationships-more-valuable/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2009/10/8x8-september-results/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/08/coolest-telecom-service-providers/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/09/easy-to-install-business-voice-service/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/09/tom-keating-virtual-office-pro-review/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/03/adds-android-mobile-app-for-virtual-office/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/05/eght-on-bloomberg/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/06/financial-times-interview/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/06/giving-business-voice-financial-times-interview/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/07/conversation-cloud-services/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/07/video-conferencing-cloud-based-new-virtual-room-service/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/08/tmcnet-interview-erik-linask-debbie-jo-severin/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/business-videoconferencing-showdown/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/participates-small-business-technology-tour/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/value-proposition-of-cloud-for-channel-partners-internet-telephony/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/12/changing-traditions-todays-call-centers/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2012/10/business-crossing-the-unified-communications-chasm/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2012/11/customer-service-i-cant-get-no-customer-satisfaction/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/05/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/09/voip-service-electrifies-real-estate-biz-mobility-features/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/10/ditching-old-pbxs-for-voip-business-phone-service/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/12/dont-let-bloated-business-phone-service-make-you-miss-the-next-great-wave/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/01/game-changer-why-enterprises-are-choosing-hosted-voip/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/02/call-center-software-and-the-zen-of-customer-relationship-maintenance/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/02/unified-communications-solutions-help-businesses-jump-the-pond/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/05/the-road-to-hipaa-compliant-business-voip-and-unified-communications/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/07/dont-want-to-be-the-comcast-guys-manager-this-technology-can-help/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/cio-straight-talk-beware-of-cloud-coupons/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/fast-talking-for-fast-trackers-and-entrepreneurs-a-primer/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/infonetics-blog/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/08/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/ayork/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/bmartin/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/dseverin/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/esmith/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/lstapleton/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/8x8-news/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/business-tips/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/business-voip-phone-service/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/channel-partners/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/communications-analytics/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/contact-center/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/customer-success/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/disaster-preparedness/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/feature-tips/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/security-and-compliance/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/unified-communications/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/business-phone-service/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/business-voip/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/cloud-communications/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/contact-center-2/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/unified-communications-2/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/voip/page/2/ | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/wp-admin/admin-ajax.php | MSG Hunter | 1 | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |

… and 835 more.

## Time-Budget Interrupted URLs

2 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 1817 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 518 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

2472 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://activate.8x8.com/`
- `http://activate.8x8.com/about_us/`
- `http://activate.8x8.com/about_us/contact_us.aspx`
- `http://activate.8x8.com/about_us/partners/`
- `http://activate.8x8.com/business_services/`
- `http://activate.8x8.com/learn/`
- `http://activate.8x8.com/residential_services/`
- `http://activate.8x8.com/sitemap.aspx`
- `http://activate.8x8.com/support/`
- `http://activate.8x8.com/terms/privacy_policy.aspx`
- `http://activate.8x8.com:80/about_us/careers/`
- `http://activate.8x8.com:80/about_us/contact_business_sales.aspx`
- `http://activate.8x8.com:80/about_us/partners/application.aspx`
- `http://activate.8x8.com:80/about_us/testimonials.aspx`
- `http://activate.8x8.com:80/business_services/benefits.aspx`
- `http://activate.8x8.com:80/business_services/installations.aspx`
- `http://activate.8x8.com:80/business_services/switchboard.aspx`
- `http://activate.8x8.com:80/business_services/virtual_attendant.aspx`
- `http://activate.8x8.com:80/crm/live_chat.aspx`
- `http://activate.8x8.com:80/equipment/`
- `http://activate.8x8.com:80/learn/lnp.aspx`
- `http://activate.8x8.com:80/offers/`
- `http://activate.8x8.com:80/offers/rebates.aspx`
- `http://activate.8x8.com:80/residential_services/features.aspx`
- `http://activate.8x8.com:80/residential_services/installations.aspx`
- `http://activate.8x8.com:80/store/Default.aspx`
- `http://activate.8x8.com:80/support/business_center/`
- `http://activate.8x8.com:80/support/business_center/documentation.aspx`
- `http://activate.8x8.com:80/support/business_center/downloads.aspx`
- `http://activate.8x8.com:80/support/business_center/faqs.aspx`
- `http://activate.8x8.com:80/support/faqs.aspx`
- `http://activate.8x8.com:80/support/mobile_center/`
- `http://activate.8x8.com:80/support/mobile_center/documentation.aspx`
- `http://activate.8x8.com:80/support/mobile_center/faqs.aspx`
- `http://activate.8x8.com:80/support/residential_center/`
- `http://activate.8x8.com:80/support/residential_center/documentation.aspx`
- `http://activate.8x8.com:80/support/residential_center/faqs.aspx`
- `http://activate.8x8.com:80/terms/money_back_guarantee.aspx`
- `http://api-dc6.contactnow.8x8.com/campaign/login.php`
- `http://api.contactnow.8x8.com/docs/`
- `http://api.contactnow.8x8.com/docs/agent-api.html`
- `http://api.contactnow.8x8.com/docs/ajax-api.html`
- `http://api.contactnow.8x8.com/docs/database-api.html`
- `http://api.contactnow.8x8.com/docs/recordings-api.html`
- `http://api.contactnow.8x8.com/docs/reporting-api.html`
- `http://blog.8x8.com`
- `http://blog.8x8.com/2009/07/8x8-referral-program-makes-business-relationships-more-valuable/`
- `http://blog.8x8.com/2009/10/8x8-september-results/`
- `http://blog.8x8.com/2010/08/coolest-telecom-service-providers/`
- `http://blog.8x8.com/2010/09/easy-to-install-business-voice-service/`
- `http://blog.8x8.com/2010/09/tom-keating-virtual-office-pro-review/`
- `http://blog.8x8.com/2011/03/adds-android-mobile-app-for-virtual-office/`
- `http://blog.8x8.com/2011/05/eght-on-bloomberg/`
- `http://blog.8x8.com/2011/06/financial-times-interview/`
- `http://blog.8x8.com/2011/06/giving-business-voice-financial-times-interview/`
- `http://blog.8x8.com/2011/07/conversation-cloud-services/`
- `http://blog.8x8.com/2011/07/video-conferencing-cloud-based-new-virtual-room-service/`
- `http://blog.8x8.com/2011/08/tmcnet-interview-erik-linask-debbie-jo-severin/`
- `http://blog.8x8.com/2011/09/business-videoconferencing-showdown/`
- `http://blog.8x8.com/2011/09/participates-small-business-technology-tour/`
- `http://blog.8x8.com/2011/09/value-proposition-of-cloud-for-channel-partners-internet-telephony/`
- `http://blog.8x8.com/2011/12/changing-traditions-todays-call-centers/`
- `http://blog.8x8.com/2012/10/business-crossing-the-unified-communications-chasm/`
- `http://blog.8x8.com/2012/11/customer-service-i-cant-get-no-customer-satisfaction/`
- `http://blog.8x8.com/2013/05/page/2/`
- `http://blog.8x8.com/2013/09/voip-service-electrifies-real-estate-biz-mobility-features/`
- `http://blog.8x8.com/2013/10/ditching-old-pbxs-for-voip-business-phone-service/`
- `http://blog.8x8.com/2013/12/dont-let-bloated-business-phone-service-make-you-miss-the-next-great-wave/`
- `http://blog.8x8.com/2014/01/game-changer-why-enterprises-are-choosing-hosted-voip/`
- `http://blog.8x8.com/2014/02/call-center-software-and-the-zen-of-customer-relationship-maintenance/`
- `http://blog.8x8.com/2014/02/unified-communications-solutions-help-businesses-jump-the-pond/`
- `http://blog.8x8.com/2014/05/the-road-to-hipaa-compliant-business-voip-and-unified-communications/`
- `http://blog.8x8.com/2014/07/dont-want-to-be-the-comcast-guys-manager-this-technology-can-help/`
- `http://blog.8x8.com/2015/05/cio-straight-talk-beware-of-cloud-coupons/`
- `http://blog.8x8.com/2015/05/fast-talking-for-fast-trackers-and-entrepreneurs-a-primer/`
- `http://blog.8x8.com/2015/05/infonetics-blog/`
- `http://blog.8x8.com/2015/08/`
- `http://blog.8x8.com/author/ayork/page/2/`
- `http://blog.8x8.com/author/bmartin/page/2/`
- `http://blog.8x8.com/author/dseverin/page/2/`
- `http://blog.8x8.com/author/esmith/page/2/`
- `http://blog.8x8.com/author/lstapleton/page/2/`
- `http://blog.8x8.com/category/8x8-news/page/2/`
- `http://blog.8x8.com/category/business-tips/page/2/`
- `http://blog.8x8.com/category/business-voip-phone-service/page/2/`
- `http://blog.8x8.com/category/channel-partners/`
- `http://blog.8x8.com/category/communications-analytics/`
- `http://blog.8x8.com/category/contact-center/page/2/`
- `http://blog.8x8.com/category/customer-success/page/2/`
- `http://blog.8x8.com/category/disaster-preparedness/page/2/`
- `http://blog.8x8.com/category/feature-tips/page/2/`
- `http://blog.8x8.com/category/security-and-compliance/`
- `http://blog.8x8.com/category/unified-communications/page/2/`
- `http://blog.8x8.com/tag/business-phone-service/page/2/`
- `http://blog.8x8.com/tag/business-voip/page/2/`
- `http://blog.8x8.com/tag/cloud-communications/page/2/`
- `http://blog.8x8.com/tag/contact-center-2/page/2/`
- `http://blog.8x8.com/tag/unified-communications-2/page/2/`
- `http://blog.8x8.com/tag/voip/page/2/`
- `http://blog.8x8.com/wp-admin/admin-ajax.php`
- … and 2372 more

## Continuation

The 16508s time budget was reached with 2472 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

