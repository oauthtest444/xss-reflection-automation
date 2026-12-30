# Scan Results

- **Workflow run:** [#16](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52723708655) (run id `52723708655`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Partial — time budget reached; 1355 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-30T09:44:46Z
- **Scan completed:** 2026-12-30T15:38:48Z
- **Elapsed:** 5h 54m 2s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 2704 |
| URLs successfully tested (both scanners) | 1349 |
| URLs remaining untested | 1355 |
| URLs permanently failed after 2 attempts | 655 |
| Confirmed findings | 0 |
| Failed / errored URLs | 1227 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 1535
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 20, NO_FINDING 1515, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 2422/2704
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 20
  - `https://analytics-au.8x8.com/shared-dashboard/e207cda9-851f-43ba-823a-61c0a74ee065/`
  - `https://analytics-eu.8x8.com/shared-dashboard/0c9df539-f2e2-492f-b200-7ece21c447c0/light`
  - `https://brand.8x8.com/`
  - `https://brand.8x8.com/auth`
  - `https://brand.8x8.com/document/22`
  - `https://brand.8x8.com/graphql-internal-explorer`
  - `https://brand.8x8.com/publishing`
  - `https://brand.8x8.com/publishing/canvas/`
  - `https://brand.8x8.com/user-email-verification`
  - `https://bugsnag.8x8.com/user/sign_in`
  - `https://cb.8x8.com/license%7B63ea9df6f06ff2004d130011%7D/popup`
  - `https://community.8x8.com/HigherLogic/Security/Error404.aspx`
  - `https://community.8x8.com/browse/communitylibraries`
  - `https://community.8x8.com/communities/8x8-day`
  - `https://community.8x8.com/communities/community-home/digestviewer/viewthread`
  - `https://community.8x8.com/communities/community-home/librarydocuments`
  - `https://community.8x8.com/discussion/8x8-copilotassistance`
  - `https://connect.8x8.com/.well-known/nodeinfo`
  - `https://docs-alt.8x8.com/8x8WebHelp/8x8-ai-studio/Default.htm`
  - `https://docs-alt.8x8.com/8x8WebHelp/VCC/auto-dialer/campaign-auto-transaction-code.htm`

## MSG Hunter Results

- **URLs with a result this run:** 1453
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 226, ERROR 1227
- **Submitted URLs with successful MSG Hunter coverage:** 1477/2704
- **Confirmed findings this run:** 0
- **Errors this run:** 1227
  - `http://activate.8x8.com/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com/about_us/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/about_us/contact_us.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/about_us/partners/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/business_services/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/learn/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/residential_services/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/sitemap.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/support/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com/terms/privacy_policy.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/about_us/careers/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/about_us/contact_business_sales.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/about_us/partners/application.aspx` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://activate.8x8.com:80/about_us/testimonials.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/business_services/benefits.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/business_services/installations.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/business_services/switchboard.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/business_services/virtual_attendant.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/crm/live_chat.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/equipment/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/learn/lnp.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/offers/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/offers/rebates.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/residential_services/features.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/residential_services/installations.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/store/Default.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/business_center/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/business_center/documentation.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/business_center/downloads.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/business_center/faqs.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/faqs.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/mobile_center/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/mobile_center/documentation.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/mobile_center/faqs.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/residential_center/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/residential_center/documentation.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/support/residential_center/faqs.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://activate.8x8.com:80/terms/money_back_guarantee.aspx` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api-dc6.contactnow.8x8.com/campaign/login.php` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api.contactnow.8x8.com/docs/` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api.contactnow.8x8.com/docs/agent-api.html` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api.contactnow.8x8.com/docs/ajax-api.html` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api.contactnow.8x8.com/docs/database-api.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api.contactnow.8x8.com/docs/recordings-api.html` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
  - `http://api.contactnow.8x8.com/docs/reporting-api.html` — HTTP 400: net::ERR_ADDRESS_UNREACHABLE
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
  - … and 1127 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://activate.8x8.com/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com/about_us/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/about_us/contact_us.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/about_us/partners/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/business_services/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/learn/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/residential_services/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/sitemap.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/support/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com/terms/privacy_policy.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/about_us/careers/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/about_us/contact_business_sales.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/about_us/partners/application.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://activate.8x8.com:80/about_us/testimonials.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/business_services/benefits.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/business_services/installations.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/business_services/switchboard.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/business_services/virtual_attendant.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/crm/live_chat.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/equipment/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/learn/lnp.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/offers/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/offers/rebates.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/residential_services/features.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/residential_services/installations.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/store/Default.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/business_center/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/business_center/documentation.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/business_center/downloads.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/business_center/faqs.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/faqs.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/mobile_center/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/mobile_center/documentation.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/mobile_center/faqs.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/residential_center/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/residential_center/documentation.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/support/residential_center/faqs.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://activate.8x8.com:80/terms/money_back_guarantee.aspx | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api-dc6.contactnow.8x8.com/campaign/login.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api.contactnow.8x8.com/docs/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api.contactnow.8x8.com/docs/agent-api.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api.contactnow.8x8.com/docs/ajax-api.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api.contactnow.8x8.com/docs/database-api.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api.contactnow.8x8.com/docs/recordings-api.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://api.contactnow.8x8.com/docs/reporting-api.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_ADDRESS_UNREACHABLE |
| http://blog.8x8.com | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2009/07/8x8-referral-program-makes-business-relationships-more-valuable/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2009/10/8x8-september-results/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/08/coolest-telecom-service-providers/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/09/easy-to-install-business-voice-service/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2010/09/tom-keating-virtual-office-pro-review/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/03/adds-android-mobile-app-for-virtual-office/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/05/eght-on-bloomberg/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/06/financial-times-interview/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/06/giving-business-voice-financial-times-interview/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/07/conversation-cloud-services/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/07/video-conferencing-cloud-based-new-virtual-room-service/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/08/tmcnet-interview-erik-linask-debbie-jo-severin/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/business-videoconferencing-showdown/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/participates-small-business-technology-tour/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/09/value-proposition-of-cloud-for-channel-partners-internet-telephony/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2011/12/changing-traditions-todays-call-centers/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2012/10/business-crossing-the-unified-communications-chasm/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2012/11/customer-service-i-cant-get-no-customer-satisfaction/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/05/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/09/voip-service-electrifies-real-estate-biz-mobility-features/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/10/ditching-old-pbxs-for-voip-business-phone-service/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2013/12/dont-let-bloated-business-phone-service-make-you-miss-the-next-great-wave/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/01/game-changer-why-enterprises-are-choosing-hosted-voip/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/02/call-center-software-and-the-zen-of-customer-relationship-maintenance/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/02/unified-communications-solutions-help-businesses-jump-the-pond/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/05/the-road-to-hipaa-compliant-business-voip-and-unified-communications/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2014/07/dont-want-to-be-the-comcast-guys-manager-this-technology-can-help/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/cio-straight-talk-beware-of-cloud-coupons/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/fast-talking-for-fast-trackers-and-entrepreneurs-a-primer/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/05/infonetics-blog/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/2015/08/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/ayork/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/bmartin/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/dseverin/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/esmith/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/author/lstapleton/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/8x8-news/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/business-tips/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/business-voip-phone-service/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/channel-partners/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/communications-analytics/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/contact-center/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/customer-success/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/disaster-preparedness/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/feature-tips/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/security-and-compliance/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/category/unified-communications/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/business-phone-service/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/business-voip/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/cloud-communications/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/contact-center-2/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/unified-communications-2/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/tag/voip/page/2/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://blog.8x8.com/wp-admin/admin-ajax.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |

… and 1127 more.

## Time-Budget Interrupted URLs

1 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 282 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

1355 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://activate.8x8.com/` — permanently failed
- `http://activate.8x8.com/about_us/` — permanently failed
- `http://activate.8x8.com/about_us/contact_us.aspx` — permanently failed
- `http://activate.8x8.com/about_us/partners/` — permanently failed
- `http://activate.8x8.com/business_services/` — permanently failed
- `http://activate.8x8.com/learn/` — permanently failed
- `http://activate.8x8.com/residential_services/` — permanently failed
- `http://activate.8x8.com/sitemap.aspx` — permanently failed
- `http://activate.8x8.com/support/` — permanently failed
- `http://activate.8x8.com/terms/privacy_policy.aspx` — permanently failed
- `http://activate.8x8.com:80/about_us/careers/` — permanently failed
- `http://activate.8x8.com:80/about_us/contact_business_sales.aspx` — permanently failed
- `http://activate.8x8.com:80/about_us/partners/application.aspx` — permanently failed
- `http://activate.8x8.com:80/about_us/testimonials.aspx` — permanently failed
- `http://activate.8x8.com:80/business_services/benefits.aspx` — permanently failed
- `http://activate.8x8.com:80/business_services/installations.aspx` — permanently failed
- `http://activate.8x8.com:80/business_services/switchboard.aspx` — permanently failed
- `http://activate.8x8.com:80/business_services/virtual_attendant.aspx` — permanently failed
- `http://activate.8x8.com:80/crm/live_chat.aspx` — permanently failed
- `http://activate.8x8.com:80/equipment/` — permanently failed
- `http://activate.8x8.com:80/learn/lnp.aspx` — permanently failed
- `http://activate.8x8.com:80/offers/` — permanently failed
- `http://activate.8x8.com:80/offers/rebates.aspx` — permanently failed
- `http://activate.8x8.com:80/residential_services/features.aspx` — permanently failed
- `http://activate.8x8.com:80/residential_services/installations.aspx` — permanently failed
- `http://activate.8x8.com:80/store/Default.aspx` — permanently failed
- `http://activate.8x8.com:80/support/business_center/` — permanently failed
- `http://activate.8x8.com:80/support/business_center/documentation.aspx` — permanently failed
- `http://activate.8x8.com:80/support/business_center/downloads.aspx` — permanently failed
- `http://activate.8x8.com:80/support/business_center/faqs.aspx` — permanently failed
- `http://activate.8x8.com:80/support/faqs.aspx` — permanently failed
- `http://activate.8x8.com:80/support/mobile_center/` — permanently failed
- `http://activate.8x8.com:80/support/mobile_center/documentation.aspx` — permanently failed
- `http://activate.8x8.com:80/support/mobile_center/faqs.aspx` — permanently failed
- `http://activate.8x8.com:80/support/residential_center/` — permanently failed
- `http://activate.8x8.com:80/support/residential_center/documentation.aspx` — permanently failed
- `http://activate.8x8.com:80/support/residential_center/faqs.aspx` — permanently failed
- `http://activate.8x8.com:80/terms/money_back_guarantee.aspx` — permanently failed
- `http://api-dc6.contactnow.8x8.com/campaign/login.php` — permanently failed
- `http://api.contactnow.8x8.com/docs/` — permanently failed
- `http://api.contactnow.8x8.com/docs/agent-api.html` — permanently failed
- `http://api.contactnow.8x8.com/docs/ajax-api.html` — permanently failed
- `http://api.contactnow.8x8.com/docs/database-api.html` — permanently failed
- `http://api.contactnow.8x8.com/docs/recordings-api.html` — permanently failed
- `http://api.contactnow.8x8.com/docs/reporting-api.html` — permanently failed
- `http://blog.8x8.com` — permanently failed
- `http://blog.8x8.com/2009/07/8x8-referral-program-makes-business-relationships-more-valuable/` — permanently failed
- `http://blog.8x8.com/2009/10/8x8-september-results/` — permanently failed
- `http://blog.8x8.com/2010/08/coolest-telecom-service-providers/` — permanently failed
- `http://blog.8x8.com/2010/09/easy-to-install-business-voice-service/` — permanently failed
- `http://blog.8x8.com/2010/09/tom-keating-virtual-office-pro-review/` — permanently failed
- `http://blog.8x8.com/2011/03/adds-android-mobile-app-for-virtual-office/` — permanently failed
- `http://blog.8x8.com/2011/05/eght-on-bloomberg/` — permanently failed
- `http://blog.8x8.com/2011/06/financial-times-interview/` — permanently failed
- `http://blog.8x8.com/2011/06/giving-business-voice-financial-times-interview/` — permanently failed
- `http://blog.8x8.com/2011/07/conversation-cloud-services/` — permanently failed
- `http://blog.8x8.com/2011/07/video-conferencing-cloud-based-new-virtual-room-service/` — permanently failed
- `http://blog.8x8.com/2011/08/tmcnet-interview-erik-linask-debbie-jo-severin/` — permanently failed
- `http://blog.8x8.com/2011/09/business-videoconferencing-showdown/` — permanently failed
- `http://blog.8x8.com/2011/09/participates-small-business-technology-tour/` — permanently failed
- `http://blog.8x8.com/2011/09/value-proposition-of-cloud-for-channel-partners-internet-telephony/` — permanently failed
- `http://blog.8x8.com/2011/12/changing-traditions-todays-call-centers/` — permanently failed
- `http://blog.8x8.com/2012/10/business-crossing-the-unified-communications-chasm/` — permanently failed
- `http://blog.8x8.com/2012/11/customer-service-i-cant-get-no-customer-satisfaction/` — permanently failed
- `http://blog.8x8.com/2013/05/page/2/` — permanently failed
- `http://blog.8x8.com/2013/09/voip-service-electrifies-real-estate-biz-mobility-features/` — permanently failed
- `http://blog.8x8.com/2013/10/ditching-old-pbxs-for-voip-business-phone-service/` — permanently failed
- `http://blog.8x8.com/2013/12/dont-let-bloated-business-phone-service-make-you-miss-the-next-great-wave/` — permanently failed
- `http://blog.8x8.com/2014/01/game-changer-why-enterprises-are-choosing-hosted-voip/` — permanently failed
- `http://blog.8x8.com/2014/02/call-center-software-and-the-zen-of-customer-relationship-maintenance/` — permanently failed
- `http://blog.8x8.com/2014/02/unified-communications-solutions-help-businesses-jump-the-pond/` — permanently failed
- `http://blog.8x8.com/2014/05/the-road-to-hipaa-compliant-business-voip-and-unified-communications/` — permanently failed
- `http://blog.8x8.com/2014/07/dont-want-to-be-the-comcast-guys-manager-this-technology-can-help/` — permanently failed
- `http://blog.8x8.com/2015/05/cio-straight-talk-beware-of-cloud-coupons/` — permanently failed
- `http://blog.8x8.com/2015/05/fast-talking-for-fast-trackers-and-entrepreneurs-a-primer/` — permanently failed
- `http://blog.8x8.com/2015/05/infonetics-blog/` — permanently failed
- `http://blog.8x8.com/2015/08/` — permanently failed
- `http://blog.8x8.com/author/ayork/page/2/` — permanently failed
- `http://blog.8x8.com/author/bmartin/page/2/` — permanently failed
- `http://blog.8x8.com/author/dseverin/page/2/` — permanently failed
- `http://blog.8x8.com/author/esmith/page/2/` — permanently failed
- `http://blog.8x8.com/author/lstapleton/page/2/` — permanently failed
- `http://blog.8x8.com/category/8x8-news/page/2/` — permanently failed
- `http://blog.8x8.com/category/business-tips/page/2/` — permanently failed
- `http://blog.8x8.com/category/business-voip-phone-service/page/2/` — permanently failed
- `http://blog.8x8.com/category/channel-partners/` — permanently failed
- `http://blog.8x8.com/category/communications-analytics/` — permanently failed
- `http://blog.8x8.com/category/contact-center/page/2/` — permanently failed
- `http://blog.8x8.com/category/customer-success/page/2/` — permanently failed
- `http://blog.8x8.com/category/disaster-preparedness/page/2/` — permanently failed
- `http://blog.8x8.com/category/feature-tips/page/2/` — permanently failed
- `http://blog.8x8.com/category/security-and-compliance/` — permanently failed
- `http://blog.8x8.com/category/unified-communications/page/2/` — permanently failed
- `http://blog.8x8.com/tag/business-phone-service/page/2/` — permanently failed
- `http://blog.8x8.com/tag/business-voip/page/2/` — permanently failed
- `http://blog.8x8.com/tag/cloud-communications/page/2/` — permanently failed
- `http://blog.8x8.com/tag/contact-center-2/page/2/` — permanently failed
- `http://blog.8x8.com/tag/unified-communications-2/page/2/` — permanently failed
- `http://blog.8x8.com/tag/voip/page/2/` — permanently failed
- `http://blog.8x8.com/wp-admin/admin-ajax.php` — permanently failed
- … and 1255 more

## Continuation

The 21240s time budget was reached with 1355 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

