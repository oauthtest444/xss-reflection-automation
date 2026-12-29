# msg hunter route event listener results

generated: 2026-12-29T19:31:54Z

- route blocks: 54
- listener occurrences: 92
- unique listeners: 2
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 45
- routes with no message listeners: 8

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 1: https://1w.run/

- total unique event listeners: 2
- new unique listeners saved: 2
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 46
- unique routes: 46
- other unique routes loading this listener: 45
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(e){O(e.data)}
```

### listener 2

- unique listener: UL-002
- total occurrences: 46
- unique routes: 46
- other unique routes loading this listener: 45
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: var n=t.data,r=n.graphToken,a=n.msg_type,i=n.pixelID,s=n.sessionStartTime,c=n.source,d=n.valueCurrencyDiagnostics,y=n.deepLinkContext
- handler source:

```js
function L(t){var n=t.data,r=n.graphToken,a=n.msg_type,i=n.pixelID,s=n.sessionStartTime,c=n.source,d=n.valueCurrencyDiagnostics,y=n.deepLinkContext;if(o&&o.pixelsByID&&o.pixelsByID[i]&&o.pixelsByID[i].codeless==="false"){m({pixelID:i,type:"SITE_CODELESS_OPT_OUT"});return}var b=_.test(t.origin)||f.test(t.origin)||c===h&&t.source===e;if(!(C.getItem(g)||!b||!(t.data&&(a==="FACEBOOK_IWL_BOOTSTRAP"||a==="FACEBOOK_IWL_CONFIRM_DOMAIN")))){if(!u(o.pixelsByID,i)){t.source.postMessage("FACEBOOK_IWL_ERROR_…
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 2 | https://1w.run/.well-known/nodeinfo | UL-001, UL-002 |
| 3 | https://1w.run/.well-known/openid-configuration | UL-001, UL-002 |
| 4 | https://1w.run/blog/ | UL-001, UL-002 |
| 5 | https://1w.run/blog/categories/1winpromo/ | UL-001, UL-002 |
| 6 | https://1w.run/blog/categories/ed/ | UL-001, UL-002 |
| 7 | https://1w.run/blog/posts/1win-partners-payment-models/ | UL-001, UL-002 |
| 8 | https://1w.run/blog/posts/1win-trading-overview/ | UL-001, UL-002 |
| 9 | https://1w.run/blog/posts/creatives-in-igaming-affiliate-marketing/ | UL-001, UL-002 |
| 10 | https://1w.run/blog/posts/cricket-traffic-guideline/ | UL-001, UL-002 |
| 11 | https://1w.run/blog/posts/effective-team/ | UL-001, UL-002 |
| 12 | https://1w.run/blog/posts/everything-you-need-to-know-about-aso/ | UL-001, UL-002 |
| 13 | https://1w.run/blog/posts/football-betting-traffic-hints/ | UL-001, UL-002 |
| 14 | https://1w.run/blog/posts/how-to-set-up-postbacks-via-telegram/ | UL-001, UL-002 |
| 15 | https://1w.run/blog/posts/how-to-start-earning/ | UL-001, UL-002 |
| 16 | https://1w.run/blog/posts/how-to-withdrawal-income/ | UL-001, UL-002 |
| 17 | https://1w.run/blog/posts/how-use-AI-in-affiliate-marketing/ | UL-001, UL-002 |
| 18 | https://1w.run/blog/posts/ipl-traffic-hints/ | UL-001, UL-002 |
| 19 | https://1w.run/blog/posts/tgstat-guideline/ | UL-001, UL-002 |
| 20 | https://1w.run/blog/posts/what-makes-an-affiliate-program-truly-rewarding/ | UL-001, UL-002 |
| 21 | https://1w.run/blog/posts/winners-house-de-corazon-a-corazon/ | UL-001, UL-002 |
| 22 | https://1w.run/blog/tags/Influence/ | UL-001, UL-002 |
| 23 | https://1w.run/blog/tags/UBT/ | UL-001, UL-002 |
| 24 | https://1w.run/blog/tags/links/ | UL-001, UL-002 |
| 25 | https://1w.run/blog/tags/reminder/ | UL-001, UL-002 |
| 26 | https://1w.run/blog/tags/sports/ | UL-001, UL-002 |
| 27 | https://1w.run/contacts/ | UL-001, UL-002 |
| 28 | https://1w.run/es/ | UL-001, UL-002 |
| 29 | https://1w.run/es/blog/ | UL-001, UL-002 |
| 30 | https://1w.run/fil/ | UL-001, UL-002 |
| 31 | https://1w.run/ko/blog/posts/how-to-start-earning/ | UL-001, UL-002 |
| 32 | https://1w.run/ko/blog/posts/revshare-more-players-better-terms/ | UL-001, UL-002 |
| 33 | https://1w.run/ko/blog/posts/subpartnership-earn-from-partners/ | UL-001, UL-002 |
| 34 | https://1w.run/maxurbano | UL-001, UL-002 |
| 43 | https://1w.run/pt/blog/categories/1winpromo/ | UL-001, UL-002 |
| 44 | https://1w.run/pt/blog/categories/ed/ | UL-001, UL-002 |
| 45 | https://1w.run/pt/blog/posts/From-Testing-to-Scale-A-Traffic-Launch-System-for-iGaming/ | UL-001, UL-002 |
| 46 | https://1w.run/pt/blog/posts/Traffic-in-Chile-How-to-Build-a-Funnel-That-Converts-All-the-Way-to-FTD/ | UL-001, UL-002 |
| 47 | https://1w.run/pt/blog/posts/how-to-protect-referral-link/ | UL-001, UL-002 |
| 48 | https://1w.run/pt/blog/posts/how-to-withdrawal-income/ | UL-001, UL-002 |
| 49 | https://1w.run/pt/blog/posts/how-to-work-with-instagram-accounts/ | UL-001, UL-002 |
| 50 | https://1w.run/pt/blog/posts/sharebet-feature-guideline/ | UL-001, UL-002 |
| 51 | https://1w.run/pt/blog/posts/tiktok-basics/ | UL-001, UL-002 |
| 52 | https://1w.run/ru/%0A | UL-001, UL-002 |
| 53 | https://1w.run/ru/blog/posts/Razbor-creo-so-Stasom-1/ | UL-001, UL-002 |
| 54 | https://1w.run/ru/blog/posts/lucky-drive-retention-instrument/ | UL-001, UL-002 |

