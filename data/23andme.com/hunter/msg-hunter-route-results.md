# msg hunter route event listener results

generated: 2026-12-29T21:53:39Z

- route blocks: 376
- listener occurrences: 401
- unique listeners: 5
- saved routes (first loaded new/unique listeners): 5
- repeated-listener routes (not re-saved): 371
- routes with no message listeners: 0

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 1: https://www.23andme.org/blog/23andme-and-you/23andme-community-now-includes-user-to-user-messaging/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 309
- unique routes: 309
- other unique routes loading this listener: 308
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: A("Ignored message from wrong origin: ".concat(i.origin,"."))
- handler source:

```js
function(i){if(Fu(i)){var p=i.data;if(!Wu(i)){A("Ignored message from wrong origin: ".concat(i.origin,"."));return}if(!(p.widgetId===""||!y.widgetMap.has(p.widgetId))){var h=te(p.widgetId),v=y.widgetMap.get(p.widgetId);if(v!==void 0){if(!Hu(i,v,h)){A("Ignored message from unexpected source for event: ".concat(p.event,"."));return}U(p)}}}}
```

## route 6: https://www.23andme.org/media-center/press-releases/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-002
- total occurrences: 39
- unique routes: 39
- other unique routes loading this listener: 38
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function w(){if(v=!1,P){var e=t.unstable_now();S=e;var r=!0;try{e:{y=!1,b&&(b=!1,m(j),j=-1),_=!0;var o=h;try{t:{for(E(e),p=n(s);null!==p&&!(p.expirationTime>e&&M());){var a=p.callback;if("function"==typeof a){p.callback=null,h=p.priorityLevel;var i=a(p.expirationTime<=e);if(e=t.unstable_now(),"function"==typeof i){p.callback=i,E(e),r=!0;break t}p===n(s)&&u(s),E(e)}else u(s);p=n(s)}if(null!==p)r=!0;else{var c=n(f);null!==c&&x(O,c.startTime-e),r=!1}}break e}finally{p=null,h=o,_=!1}}}finally{r?l():…
```

## route 274: https://www.23andme.org/ancestry/last-names/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-003
- total occurrences: 28
- unique routes: 28
- other unique routes loading this listener: 27
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function T(){if(null!==_){var e=n.unstable_now();N=e;var t=!0;try{t=_(!0,e)}finally{t?u():(E=!1,_=null)}}else E=!1}
```

## route 278: https://www.23andme.org/education/

- total unique event listeners: 2
- new unique listeners saved: 1
- repeated listeners not re-saved: 1
- repeated listener IDs on this route: UL-003

### listener 1

- unique listener: UL-004
- total occurrences: 24
- unique routes: 24
- other unique routes loading this listener: 23
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: return n.origin===t.origin
- handler source:

```js
function y(t){var n;if(m.getFrames().find((function(n){return n.origin===t.origin}))){try{n=l.parse(t.data)}catch(n){return void g.debug("XDomain","Ignoring malformed message event:",t)}if("ERROR"===n.type)u.dispatch(r.XDOMAIN_SET_DISABLED,{disabled:!0}),a.emitInternalError(new b("Xdomain Error: "+n.response));else if("SYNC"===n.type)m.getSubscribers().forEach((function(t){t(n.response.key,n.response.value)}));else{var e=m.getMessageById(n.id);if(!e){if(g.warn("XDomain","No stored message found …
```

## route 342: https://www.23andme.org/clinicians/understand-results/

- total unique event listeners: 3
- new unique listeners saved: 1
- repeated listeners not re-saved: 2
- repeated listener IDs on this route: UL-004, UL-003

### listener 1

- unique listener: UL-005
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: e.origin===d.HEAP_WEB_APP_URI&&'object'==typeof e.data&&'init'===e.data.message&&(e.sour
- handler source:

```js
function me(e){e.origin===d.HEAP_WEB_APP_URI&&'object'==typeof e.data&&'init'===e.data.message&&(e.source.postMessage({type:d.PostMessageType.StatusUpdate,value:d.EventVisualizerStatus.ReceivedInitMessage},'*'),Te(),window.heapV.source=e.source,window.heapV.uri=d.HEAP_WEB_APP_URI,window.heapV.loadArgs=e.data.args)}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 2 | https://www.23andme.org/blog/23andme-privacy-statement/ | UL-001 |
| 3 | https://www.23andme.org/blog/articles | UL-001 |
| 4 | https://www.23andme.org/blog/news/a-look-at-23andmes-99-dna-revolution/ | UL-001 |
| 5 | https://www.23andme.org/blog/terms-of-service/ | UL-001 |
| 7 | https://refer.23andme.com/micro/microsite20 | UL-001 |
| 8 | https://api.23andme.com/ | UL-001 |
| 9 | https://auth.23andme.com/apple_link/ | UL-001 |
| 10 | https://auth.23andme.com/apple_login/ | UL-001 |
| 11 | https://auth.23andme.com/apple_relay_email_warning/ | UL-001 |
| 12 | https://auth.23andme.com/apple_signup/ | UL-001 |
| 13 | https://auth.23andme.com/authorize/ | UL-001 |
| 14 | https://auth.23andme.com/confirm_account_signin/ | UL-001 |
| 15 | https://auth.23andme.com/cookies_error/ | UL-001 |
| 16 | https://auth.23andme.com/forgot/ | UL-001 |
| 17 | https://auth.23andme.com/login/ | UL-001 |
| 18 | https://auth.23andme.com/mfa_reset_failed/ | UL-001 |
| 19 | https://auth.23andme.com/password_reset/ | UL-001 |
| 20 | https://auth.23andme.com/password_reset_done/ | UL-001 |
| 21 | https://www.23andme.org/blog/ | UL-001 |
| 22 | https://www.23andme.org/blog/23andme-research/study-finds-genetic-links-vulnerability-common-infectious-diseases/ | UL-001 |
| 23 | https://www.23andme.org/blog/23andme-customer-stories/connecting-cousins/ | UL-001 |
| 24 | https://www.23andme.org/blog/23andme-customer-stories/ending-a-legacy-of-hate/ | UL-001 |
| 25 | https://www.23andme.org/blog/23andme-customer-stories/meant-to-be/ | UL-001 |
| 26 | https://www.23andme.org/blog/23andme-customer-stories/racial-equity-in-research/ | UL-001 |
| 27 | https://www.23andme.org/blog/23andme-customer-stories/searching-with-23andme/ | UL-001 |
| 28 | https://www.23andme.org/blog/23andme-customer-stories/stories-from-23andme-neil-schwartzman/ | UL-001 |
| 29 | https://www.23andme.org/blog/23andme-customer-stories/your-dna-in-3d/ | UL-001 |
| 30 | https://www.23andme.org/blog/23andme-research/23andme-finds-evidence-that-blood-type-plays-a-role-in-covid-19/ | UL-001 |
| 31 | https://www.23andme.org/blog/23andme-research/23andme-finds-few-negative-reactions-to-genetic-tests-for-cancer-mutations/embed/ | UL-001 |
| 32 | https://www.23andme.org/blog/23andme-research/a-new-model-for-discerning-parkinsons/ | UL-001 |
| 33 | https://www.23andme.org/blog/23andme-research/a-new-model-for-discerning-parkinsons/embed/ | UL-001 |
| 34 | https://www.23andme.org/blog/23andme-research/anxiety-depression-long-covid/ | UL-001 |
| 35 | https://www.23andme.org/blog/23andme-research/blood-type-and-covid-19/ | UL-001 |
| 36 | https://www.23andme.org/blog/23andme-research/breast-size-matters-but-not-in-the-way-you-think/ | UL-001 |
| 37 | https://www.23andme.org/blog/23andme-research/breast-size-matters-but-not-in-the-way-you-think/embed/ | UL-001 |
| 38 | https://www.23andme.org/blog/23andme-research/chronic-pain-and-depression/embed/ | UL-001 |
| 39 | https://www.23andme.org/blog/23andme-research/cilantro-love-hate-genetic-trait/ | UL-001 |
| 40 | https://www.23andme.org/blog/23andme-research/citizen-scientists-look-into-nearsightedness/ | UL-001 |
| 41 | https://www.23andme.org/blog/23andme-research/citizen-scientists-look-into-nearsightedness/embed/ | UL-001 |
| 42 | https://www.23andme.org/blog/23andme-research/dna-usa-2/ | UL-001 |
| 43 | https://www.23andme.org/blog/23andme-research/endometriosis/ | UL-001 |
| 44 | https://www.23andme.org/blog/23andme-research/endometriosis/embed/ | UL-001 |
| 45 | https://www.23andme.org/blog/23andme-research/first-estimates-for-uniparental-disomy-a-rare-genetic-phenomenon/ | UL-001 |
| 46 | https://www.23andme.org/blog/23andme-research/first-estimates-for-uniparental-disomy-a-rare-genetic-phenomenon/embed/ | UL-001 |
| 47 | https://www.23andme.org/blog/23andme-research/fragile-bones-and-genetics/ | UL-001 |
| 48 | https://www.23andme.org/blog/23andme-research/fragile-bones-and-genetics/embed/ | UL-001 |
| 49 | https://www.23andme.org/blog/23andme-research/genetic-association-found-for-the-efficacy-of-a-popular-antidepressant/ | UL-001 |
| 50 | https://www.23andme.org/blog/23andme-research/genetic-association-found-for-the-efficacy-of-a-popular-antidepressant/embed/ | UL-001 |
| 51 | https://www.23andme.org/blog/23andme-research/genetic-study-of-impulsiveness-reveals-associations-with-drug-use/ | UL-001 |
| 52 | https://www.23andme.org/blog/23andme-research/genetic-study-of-impulsiveness-reveals-associations-with-drug-use/embed/ | UL-001 |
| 53 | https://www.23andme.org/blog/23andme-research/genetic-study-of-nicotine-and-alcohol-use-offers-insight-into-addiction/ | UL-001 |
| 54 | https://www.23andme.org/blog/23andme-research/genetic-study-of-nicotine-and-alcohol-use-offers-insight-into-addiction/embed/ | UL-001 |
| 55 | https://www.23andme.org/blog/23andme-research/genetic-superheroes/ | UL-001 |
| 56 | https://www.23andme.org/blog/23andme-research/genetic-superheroes/embed/ | UL-001 |
| 57 | https://www.23andme.org/blog/23andme-research/genetics-and-that-striped-dress/ | UL-001 |
| 58 | https://www.23andme.org/blog/23andme-research/genetics-and-well-being/embed/ | UL-001 |
| 59 | https://www.23andme.org/blog/23andme-research/genetics-associations-personality-traits/ | UL-001 |
| 60 | https://www.23andme.org/blog/23andme-research/genetics-associations-personality-traits/embed/ | UL-001 |
| 61 | https://www.23andme.org/blog/23andme-research/genetics-of-insomnia-more-similar-to-psychiatric-conditions-than-to-other-sleep-traits/ | UL-001 |
| 62 | https://www.23andme.org/blog/23andme-research/genetics-of-insomnia-more-similar-to-psychiatric-conditions-than-to-other-sleep-traits/embed/ | UL-001 |
| 63 | https://www.23andme.org/blog/23andme-research/genetics-of-premature-births/ | UL-001 |
| 64 | https://www.23andme.org/blog/23andme-research/in-a-heartbeat/ | UL-001 |
| 65 | https://www.23andme.org/blog/23andme-research/in-a-heartbeat/embed/ | UL-001 |
| 66 | https://www.23andme.org/blog/23andme-research/is-the-vitamin-d-hype-all-its-made-out-to-be-new-bone-fractures-study-provides-some-clues/ | UL-001 |
| 67 | https://www.23andme.org/blog/23andme-research/is-the-vitamin-d-hype-all-its-made-out-to-be-new-bone-fractures-study-provides-some-clues/embed/ | UL-001 |
| 68 | https://www.23andme.org/blog/23andme-research/largest-ever-family-study-of-migraines-provides-new-insight-into-the-disease/ | UL-001 |
| 69 | https://www.23andme.org/blog/23andme-research/largest-ever-family-study-of-migraines-provides-new-insight-into-the-disease/embed/ | UL-001 |
| 70 | https://www.23andme.org/blog/23andme-research/love-and-science/ | UL-001 |
| 71 | https://www.23andme.org/blog/23andme-research/love-and-science/embed/ | UL-001 |
| 72 | https://www.23andme.org/blog/23andme-research/massive-study-on-the-genetics-of-educational-attainment/ | UL-001 |
| 73 | https://www.23andme.org/blog/23andme-research/massive-study-on-the-genetics-of-educational-attainment/embed/ | UL-001 |
| 74 | https://www.23andme.org/blog/23andme-research/mixed-race-history/ | UL-001 |
| 75 | https://www.23andme.org/blog/23andme-research/new-asthma-study-findings/ | UL-001 |
| 76 | https://www.23andme.org/blog/23andme-research/new-asthma-study-findings/embed/ | UL-001 |
| 77 | https://www.23andme.org/blog/23andme-research/new-eczema-findings-published/embed/ | UL-001 |
| 78 | https://www.23andme.org/blog/23andme-research/new-findings-on-female-infertility/ | UL-001 |
| 79 | https://www.23andme.org/blog/23andme-research/new-findings-on-female-infertility/embed/ | UL-001 |
| 80 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-for-rosacea-found/ | UL-001 |
| 81 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-for-rosacea-found/embed/ | UL-001 |
| 82 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-found-restless-legs-syndrome/ | UL-001 |
| 83 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-found-restless-legs-syndrome/embed/ | UL-001 |
| 84 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-parkinsons-disease-identified/ | UL-001 |
| 85 | https://www.23andme.org/blog/23andme-research/new-genetic-associations-parkinsons-disease-identified/embed/ | UL-001 |
| 86 | https://www.23andme.org/blog/23andme-research/new-genetic-findings-for-rare-blood-cancers/ | UL-001 |
| 87 | https://www.23andme.org/blog/23andme-research/new-genetic-findings-for-rare-blood-cancers/embed/ | UL-001 |
| 88 | https://www.23andme.org/blog/23andme-research/new-genetic-research-on-nearsightedness/ | UL-001 |
| 89 | https://www.23andme.org/blog/23andme-research/new-genetic-research-on-nearsightedness/embed/ | UL-001 |
| 90 | https://www.23andme.org/blog/23andme-research/new-genetic-variants-found-influence-psoriasis-risk/ | UL-001 |
| 91 | https://www.23andme.org/blog/23andme-research/new-genetic-variants-found-influence-psoriasis-risk/embed/ | UL-001 |
| 92 | https://www.23andme.org/blog/23andme-research/new-parkinsons-disease-research-may-offer-promise-for-early-detection/ | UL-001 |
| 93 | https://www.23andme.org/blog/23andme-research/new-parkinsons-findings-published/ | UL-001 |
| 94 | https://www.23andme.org/blog/23andme-research/new-parkinsons-findings-published/embed/ | UL-001 |
| 95 | https://www.23andme.org/blog/23andme-research/new-research-identifies-hundred-immune-related-genes-associated-asthma-allergies/ | UL-001 |
| 96 | https://www.23andme.org/blog/23andme-research/new-research-identifies-hundred-immune-related-genes-associated-asthma-allergies/embed/ | UL-001 |
| 97 | https://www.23andme.org/blog/23andme-research/new-research-on-menstrual-cramps/embed/ | UL-001 |
| 98 | https://www.23andme.org/blog/23andme-research/new-research-on-risks-for-older-moms/ | UL-001 |
| 99 | https://www.23andme.org/blog/23andme-research/new-research-on-risks-for-older-moms/embed/ | UL-001 |
| 100 | https://www.23andme.org/blog/23andme-research/new-research-shows-shared-genetic-link-between-alcohol-dependence-and-psychiatric-disorders/ | UL-001 |
| 101 | https://www.23andme.org/blog/23andme-research/new-research-shows-shared-genetic-link-between-alcohol-dependence-and-psychiatric-disorders/embed/ | UL-001 |
| 102 | https://www.23andme.org/blog/23andme-research/new-study-finds-genetic-associations-for-neuroticism/ | UL-001 |
| 103 | https://www.23andme.org/blog/23andme-research/new-study-finds-genetic-associations-for-neuroticism/embed/ | UL-001 |
| 104 | https://www.23andme.org/blog/23andme-research/parkinsons-discoveries/ | UL-001 |
| 105 | https://www.23andme.org/blog/23andme-research/research-identifies-genetic-links-between-personality-traits-and-psychological-disorders/ | UL-001 |
| 106 | https://www.23andme.org/blog/23andme-research/research-identifies-genetic-links-between-personality-traits-and-psychological-disorders/embed/ | UL-001 |
| 107 | https://www.23andme.org/blog/23andme-research/researchers-find-genetic-associations-for-morning-sickness/ | UL-001 |
| 108 | https://www.23andme.org/blog/23andme-research/researchers-find-genetic-associations-for-morning-sickness/embed/ | UL-001 |
| 109 | https://www.23andme.org/blog/23andme-research/researchers-studying-personality-traits-improve-method-identifying-genetic-associations/ | UL-001 |
| 110 | https://www.23andme.org/blog/23andme-research/researchers-studying-personality-traits-improve-method-identifying-genetic-associations/embed/ | UL-001 |
| 111 | https://www.23andme.org/blog/23andme-research/snpwatch/back-to-school-the-genetics-of-learning-from-your-mistakes/ | UL-001 |
| 112 | https://www.23andme.org/blog/23andme-research/snpwatch/genetics-and-a-rare-bone-cancer/ | UL-001 |
| 113 | https://www.23andme.org/blog/23andme-research/snpwatch/genetics-and-a-rare-bone-cancer/embed/ | UL-001 |
| 114 | https://www.23andme.org/blog/23andme-research/study-finds-genetic-links-vulnerability-common-infectious-diseases/embed/ | UL-001 |
| 115 | https://www.23andme.org/blog/23andme-research/study-finds-new-genetic-links-melanoma/ | UL-001 |
| 116 | https://www.23andme.org/blog/23andme-research/study-finds-new-genetic-links-melanoma/embed/ | UL-001 |
| 117 | https://www.23andme.org/blog/23andme-research/the-african-genetics-project/embed/ | UL-001 |
| 118 | https://www.23andme.org/blog/23andme-research/the-genetics-of-cilantro-taste-preference/ | UL-001 |
| 119 | https://www.23andme.org/blog/23andme-research/the-genetics-of-cilantro-taste-preference/embed/ | UL-001 |
| 120 | https://www.23andme.org/blog/23andme-research/third-publication-efficient-replication-plosone/ | UL-001 |
| 121 | https://www.23andme.org/blog/23andme-research/third-publication-efficient-replication-plosone/embed/ | UL-001 |
| 122 | https://www.23andme.org/blog/23andme-research/trust-the-science-by-supporting-trans-health-care/ | UL-001 |
| 123 | https://www.23andme.org/blog/23andme-research/waiting-on-baby/ | UL-001 |
| 124 | https://www.23andme.org/blog/23andme-research/waiting-on-baby/embed/ | UL-001 |
| 125 | https://www.23andme.org/blog/ancestry-reports/haplogroups-explained/ | UL-001 |
| 126 | https://www.23andme.org/blog/ancestry-resports/haplogroups-explained/ | UL-001 |
| 127 | https://www.23andme.org/blog/ancestry/dna-usa-2/ | UL-001 |
| 128 | https://www.23andme.org/blog/ancestry/haplogroups-explained/ | UL-001 |
| 129 | https://www.23andme.org/blog/ancestry/how-many-relatives-do-you-have/ | UL-001 |
| 130 | https://www.23andme.org/blog/ancestry/how-many-relatives-do-you-have/embed/ | UL-001 |
| 131 | https://www.23andme.org/blog/ancestry/more-fun-with-neanderthals/ | UL-001 |
| 132 | https://www.23andme.org/blog/ancestry/the-end-of-a-dynasty-how-inbreeding-doomed-the-house-of-habsburg/ | UL-001 |
| 133 | https://www.23andme.org/blog/articles/2021-science-stories | UL-001 |
| 134 | https://www.23andme.org/blog/articles/2022-interns | UL-001 |
| 135 | https://www.23andme.org/blog/articles/23andme-asks-dna | UL-001 |
| 136 | https://www.23andme.org/blog/articles/23andme-at-ashg | UL-001 |
| 137 | https://www.23andme.org/blog/articles/23andmoo | UL-001 |
| 138 | https://www.23andme.org/blog/articles/a-gift-of-knowing | UL-001 |
| 139 | https://www.23andme.org/blog/articles/a-health-action-plan-for-you | UL-001 |
| 140 | https://www.23andme.org/blog/articles/a-major-leap-forward-in-understanding-the-genetics-of-ocd | UL-001 |
| 141 | https://www.23andme.org/blog/articles/a-mother-and-daughters-fight-against-cancer | UL-001 |
| 142 | https://www.23andme.org/blog/articles/a-new-model-for-discerning-parkinsons | UL-001 |
| 143 | https://www.23andme.org/blog/articles/a-new-report-on-bipolar-disorder | UL-001 |
| 144 | https://www.23andme.org/blog/articles/aatd-study | UL-001 |
| 145 | https://www.23andme.org/blog/articles/abraham-palmer-ucsd | UL-001 |
| 146 | https://www.23andme.org/blog/articles/action-for-health-brca | UL-001 |
| 147 | https://www.23andme.org/blog/articles/ali-and-parkinsons | UL-001 |
| 148 | https://www.23andme.org/blog/articles/an-unexpected-link-between-genetic-cancer-risk-scores-and-survival | UL-001 |
| 149 | https://www.23andme.org/blog/articles/are-you-related-to-otzi-the-iceman | UL-001 |
| 150 | https://www.23andme.org/blog/articles/before-you-are-pregnant | UL-001 |
| 151 | https://www.23andme.org/blog/articles/behind-the-scenes-of-the-largest-dataset-of-parkinsons-patient-reported-outcomes | UL-001 |
| 152 | https://www.23andme.org/blog/articles/blog-redesign | UL-001 |
| 153 | https://www.23andme.org/blog/articles/brca1 | UL-001 |
| 154 | https://www.23andme.org/blog/articles/brca1-brca2 | UL-001 |
| 155 | https://www.23andme.org/blog/articles/couples-shape-each-others-sleep | UL-001 |
| 156 | https://www.23andme.org/blog/articles/customer-learns-her-genetics-impacts-how-she-processes-statins | UL-001 |
| 157 | https://www.23andme.org/blog/articles/does-knowing-you-have-a-genetic-risk-for-depression-impact-your-mental-health | UL-001 |
| 158 | https://www.23andme.org/blog/articles/for-older-dads | UL-001 |
| 159 | https://www.23andme.org/blog/articles/fsa-hsa | UL-001 |
| 160 | https://www.23andme.org/blog/articles/genetic-study-of-nicotine-and-alcohol-use-offers-insight-into-addiction | UL-001 |
| 161 | https://www.23andme.org/blog/articles/genetic-variants-protective-against-alcoholism-may-impact-other-health-outcomes | UL-001 |
| 162 | https://www.23andme.org/blog/articles/genetics-of-insomnia-more-similar-to-psychiatric-conditions-than-to-other-sleep-traits | UL-001 |
| 163 | https://www.23andme.org/blog/articles/ipf | UL-001 |
| 164 | https://www.23andme.org/blog/articles/largest-ever-family-study-of-migraines-provides-new-insight-into-the-disease | UL-001 |
| 165 | https://www.23andme.org/blog/articles/massive-study-on-the-genetics-of-educational-attainment | UL-001 |
| 166 | https://www.23andme.org/blog/articles/menopause-isnt-just-for-later-what-you-should-know-now | UL-001 |
| 167 | https://www.23andme.org/blog/articles/new-historical-matches-and-genetic-groups-could-connect-you-to-the-ancient-maya-civilization | UL-001 |
| 168 | https://www.23andme.org/blog/articles/new-historical-matches-could-connect-you-to-cheddar-man-and-britains-earliest-farmers | UL-001 |
| 169 | https://www.23andme.org/blog/articles/new-historical-matches-could-connect-you-to-late-antique-period-dalmatia | UL-001 |
| 170 | https://www.23andme.org/blog/articles/new-research-shows-shared-genetic-link-between-alcohol-dependence-and-psychiatric-disorders | UL-001 |
| 171 | https://www.23andme.org/blog/articles/opportunity-to-study-pregnant-women-in-large-national-study-must-not-be-missed-experts-say | UL-001 |
| 172 | https://www.23andme.org/blog/articles/page/111/ | UL-001 |
| 173 | https://www.23andme.org/blog/articles/research-identifies-genetic-links-between-personality-traits-and-psychological-disorders | UL-001 |
| 174 | https://www.23andme.org/blog/articles/researchers-studying-personality-traits-improve-method-identifying-genetic-associations | UL-001 |
| 175 | https://www.23andme.org/blog/articles/snpwatch-genomewide-study-supports-blood-type-as-a-risk-factor-for-pancreatic-cancer | UL-001 |
| 176 | https://www.23andme.org/blog/articles/snpwatch-study-identifies-genetic-variant-associated-with-risk-for-essential-tremor | UL-001 |
| 177 | https://www.23andme.org/blog/articles/the-natural-history-of-a-genetic-variant-associated-with-parkinsons-disease | UL-001 |
| 178 | https://www.23andme.org/blog/articles/tipping-scales-participants-make-healthy-dietary-changes-response-direct-consumer-genetic-test-results | UL-001 |
| 179 | https://www.23andme.org/blog/author/23andme/ | UL-001 |
| 180 | https://www.23andme.org/blog/author/lindaa/ | UL-001 |
| 181 | https://www.23andme.org/blog/author/shwu/ | UL-001 |
| 182 | https://www.23andme.org/blog/category/23andme-research/for-scientists | UL-001 |
| 183 | https://www.23andme.org/blog/category/23andme-research/snpwatch | UL-001 |
| 184 | https://www.23andme.org/blog/category/news | UL-001 |
| 185 | https://www.23andme.org/blog/category/news/announcements | UL-001 |
| 186 | https://www.23andme.org/blog/category/news/inside-23andme | UL-001 |
| 187 | https://www.23andme.org/blog/education/a-study-on-physicians-knowledge-of-consumer-genetic-testing/ | UL-001 |
| 188 | https://www.23andme.org/blog/education/a-study-on-physicians-knowledge-of-consumer-genetic-testing/embed/ | UL-001 |
| 189 | https://www.23andme.org/blog/health-traits/chronic-kidney-disease-report/ | UL-001 |
| 190 | https://www.23andme.org/blog/health-traits/consumer-empowerment/ | UL-001 |
| 191 | https://www.23andme.org/blog/health-traits/fighting-cancer-together/ | UL-001 |
| 192 | https://www.23andme.org/blog/health-traits/fighting-cancer-together/embed/ | UL-001 |
| 193 | https://www.23andme.org/blog/health-traits/health-conditions/ | UL-001 |
| 194 | https://www.23andme.org/blog/health-traits/how-23andme-predicted-my-likelihood-of-developing-the-disease-of-kings/ | UL-001 |
| 195 | https://www.23andme.org/blog/health-traits/major-milestone-consumer-health-empowerment/ | UL-001 |
| 196 | https://www.23andme.org/blog/health-traits/no-hype-over-hypothyroidism/ | UL-001 |
| 197 | https://www.23andme.org/blog/health-traits/no-hype-over-hypothyroidism/embed/ | UL-001 |
| 198 | https://www.23andme.org/blog/health-traits/our-take-on-the-mthfr-gene/ | UL-001 |
| 199 | https://www.23andme.org/blog/health-traits/the-bad-news-on-good-news/ | UL-001 |
| 200 | https://www.23andme.org/blog/health-traits/the-bad-news-on-good-news/embed/ | UL-001 |
| 201 | https://www.23andme.org/blog/health-traits/type-2-diabetes/ | UL-001 |
| 202 | https://www.23andme.org/blog/health-traits/your-digital-health-coach-is-here/ | UL-001 |
| 203 | https://www.23andme.org/blog/health-traits/your-digital-health-coach-is-here/embed/ | UL-001 |
| 204 | https://www.23andme.org/blog/news/a-new-approach-to-research-the-23andme-parkinsons-disease-initiative/embed/ | UL-001 |
| 205 | https://www.23andme.org/blog/news/announcements/23andme-scientists-improving-diversity-in-genetic-research/ | UL-001 |
| 206 | https://www.23andme.org/blog/news/announcements/23andme-scientists-improving-diversity-in-genetic-research/embed/ | UL-001 |
| 207 | https://www.23andme.org/blog/news/announcements/how-many-relatives-do-you-have/ | UL-001 |
| 208 | https://www.23andme.org/blog/news/announcements/pdgene-enters-the-scene-for-parkinsons-research/ | UL-001 |
| 209 | https://www.23andme.org/blog/news/announcements/pdgene-enters-the-scene-for-parkinsons-research/embed/ | UL-001 |
| 210 | https://www.23andme.org/blog/news/announcements/plos-genetics-parkinsons-discoveries/ | UL-001 |
| 211 | https://www.23andme.org/blog/news/announcements/plos-genetics-parkinsons-discoveries/embed/ | UL-001 |
| 212 | https://www.23andme.org/blog/news/ceo-action-for-diversity-inclusion/ | UL-001 |
| 213 | https://www.23andme.org/blog/news/collaboration-with-gsk/ | UL-001 |
| 214 | https://www.23andme.org/blog/news/fda-update/ | UL-001 |
| 215 | https://www.23andme.org/blog/news/hope-healthcare-and-black-lives/ | UL-001 |
| 216 | https://www.23andme.org/blog/news/inside-23andme/accessibility-and-me/ | UL-001 |
| 217 | https://www.23andme.org/blog/news/inside-23andme/talking-about-sarcoma-with-george-demetri/ | UL-001 |
| 218 | https://www.23andme.org/blog/news/inside-23andme/talking-about-sarcoma-with-george-demetri/embed/ | UL-001 |
| 219 | https://www.23andme.org/blog/news/melinda-king/ | UL-001 |
| 220 | https://www.23andme.org/blog/news/new-findings-for-asthma-and-hay-fever/ | UL-001 |
| 221 | https://www.23andme.org/blog/news/new-findings-for-asthma-and-hay-fever/embed/ | UL-001 |
| 222 | https://www.23andme.org/blog/news/one-million-strong/ | UL-001 |
| 223 | https://www.23andme.org/blog/news/our-stance-on-protecting-customers-data/ | UL-001 |
| 224 | https://www.23andme.org/blog/news/our-stance-on-protecting-customers-data/embed/ | UL-001 |
| 225 | https://www.23andme.org/blog/news/researchers-unzip-their-genomes-for-the-public-good/ | UL-001 |
| 226 | https://www.23andme.org/blog/news/single-gene-responsible-for-stubby-legs-in-dogs/ | UL-001 |
| 227 | https://www.23andme.org/blog/news/statement-on-fda-letter/ | UL-001 |
| 228 | https://www.23andme.org/blog/news/update-on-the-regulatory-review-process-with-the-fda/ | UL-001 |
| 229 | https://www.23andme.org/blog/preview | UL-001 |
| 230 | https://www.23andme.org/blog/tag | UL-001 |
| 231 | https://www.23andme.org/blog/tag/23andme-education-program | UL-001 |
| 232 | https://www.23andme.org/blog/tag/23andme-internal | UL-001 |
| 233 | https://www.23andme.org/blog/tag/aatd | UL-001 |
| 234 | https://www.23andme.org/blog/tag/abraham-palmer | UL-001 |
| 235 | https://www.23andme.org/blog/tag/addiction | UL-001 |
| 236 | https://www.23andme.org/blog/tag/adoption | UL-001 |
| 237 | https://www.23andme.org/blog/tag/adverse-drug-reaction | UL-001 |
| 238 | https://www.23andme.org/blog/tag/after-the-click | UL-001 |
| 239 | https://www.23andme.org/blog/tag/age-related-macular-degeneration | UL-001 |
| 240 | https://www.23andme.org/blog/tag/alcohol | UL-001 |
| 241 | https://www.23andme.org/blog/tag/alcohol-dependence | UL-001 |
| 242 | https://www.23andme.org/blog/tag/alcoholism | UL-001 |
| 243 | https://www.23andme.org/blog/tag/ancestry-composition | UL-001 |
| 244 | https://www.23andme.org/blog/tag/ancient-dna | UL-001 |
| 245 | https://www.23andme.org/blog/tag/anne-wojcicki | UL-001 |
| 246 | https://www.23andme.org/blog/tag/api | UL-001 |
| 247 | https://www.23andme.org/blog/tag/asthma | UL-001 |
| 248 | https://www.23andme.org/blog/tag/atopic-dermatitis | UL-001 |
| 249 | https://www.23andme.org/blog/tag/birth-father | UL-001 |
| 250 | https://www.23andme.org/blog/tag/black-history-month | UL-001 |
| 251 | https://www.23andme.org/blog/tag/blood | UL-001 |
| 252 | https://www.23andme.org/blog/tag/deep-brain-stimulation | UL-001 |
| 253 | https://www.23andme.org/blog/tag/genetic-health-risk-report | UL-001 |
| 254 | https://www.23andme.org/blog/tag/genome-wide-association-study | UL-001 |
| 255 | https://www.23andme.org/blog/tag/global-genetics-project | UL-001 |
| 256 | https://www.23andme.org/blog/tag/michael-j-fox-foundation | UL-001 |
| 257 | https://www.23andme.org/blog/tag/myeloproliferative-neoplasm | UL-001 |
| 258 | https://www.23andme.org/blog/tag/privacy/page/2/ | UL-001 |
| 259 | https://www.23andme.org/blog/tag/psychiatric-genomics-consortium | UL-001 |
| 260 | https://www.23andme.org/blog/tag/qimr-berghofer-medical-research-institute | UL-001 |
| 261 | https://www.23andme.org/blog/tag/social-science-genetic-association-consortium | UL-001 |
| 262 | https://www.23andme.org/blog/wp-content/plugins/gravityforms/ | UL-001 |
| 263 | https://support.23andme.org/hc/en-ca/ | UL-001 |
| 264 | https://support.23andme.org/hc/en-ca/articles/42965917669399 | UL-001 |
| 265 | https://support.23andme.org/hc/en-ca/sections/42944170870167 | UL-001 |
| 266 | https://support.23andme.org/hc/en-us/ | UL-001 |
| 267 | https://support.23andme.org/hc/en-us/articles/42958110758039 | UL-001 |
| 268 | https://support.23andme.org/hc/en-us/articles/42965606867863 | UL-001 |
| 269 | https://support.23andme.org/hc/en-us/articles/42964760084247 | UL-001 |
| 270 | https://support.23andme.org/hc/en-us/articles/42963077311895 | UL-001 |
| 271 | https://support.23andme.org/hc/en-us/categories/42846952300695 | UL-001 |
| 272 | https://support.23andme.org/hc/requests/new | UL-001 |
| 273 | https://support.23andme.org/hc/en-us/sections/42944170870167 | UL-001 |
| 275 | https://www.23andme.org/ancestry/haplogroup/)%20no-repeat%20center/ | UL-003 |
| 276 | https://www.23andme.org/ancestry/haplogroup/l1-maternal/ | UL-003 |
| 277 | https://www.23andme.org/ancestry/haplogroup/browse/maternal-haplogroup/ | UL-003 |
| 279 | https://www.23andme.org/education/a-fresh-take-on-genetics-for-freshmen/ | UL-004, UL-003 |
| 280 | https://www.23andme.org/education/community/alison-chubb/ | UL-004, UL-003 |
| 281 | https://www.23andme.org/education/community/samantha-esselmann/ | UL-004, UL-003 |
| 282 | https://www.23andme.org/education/dna-download/ | UL-004, UL-003 |
| 283 | https://www.23andme.org/education/educators/ | UL-004, UL-003 |
| 284 | https://www.23andme.org/education/forgot-password/ | UL-004, UL-003 |
| 285 | https://www.23andme.org/education/order/ | UL-004, UL-003 |
| 286 | https://support.23andme.org/hc/en-150/articles/42958110758039 | UL-001 |
| 287 | https://support.23andme.org/hc/en-001/ | UL-001 |
| 288 | https://support.23andme.org/hc/en-001/articles/42963215411607 | UL-001 |
| 289 | https://support.23andme.org/hc/en-001/articles/42966083069975 | UL-001 |
| 290 | https://support.23andme.org/hc/en-001/sections/42944170870167 | UL-001 |
| 291 | https://investors.23andme.com/confirmation/contact-us | UL-001 |
| 292 | https://investors.23andme.com/corporate-governance/board-of-directors | UL-001 |
| 293 | https://investors.23andme.com/corporate-governance/leadership | UL-001 |
| 294 | https://investors.23andme.com/email-alerts/confirm | UL-001 |
| 295 | https://investors.23andme.com/investor-relations | UL-001 |
| 296 | https://investors.23andme.com/news-events/press-releases | UL-001 |
| 297 | https://investors.23andme.com/news-releases/news-release-details/23andme-agrees-acquire-lemonaid-health | UL-001 |
| 298 | https://investors.23andme.com/node/5806 | UL-001 |
| 299 | https://investors.23andme.com/node/8601/html | UL-001 |
| 300 | https://investors.23andme.com/search | UL-001 |
| 301 | https://investors.23andme.com/unsubscribe | UL-001 |
| 302 | https://www.23andme.org/media-center/ | UL-002 |
| 303 | https://www.23andme.org/media-center/leadership/ | UL-002 |
| 304 | https://www.23andme.org/media-center/assets/timeline/ | UL-002 |
| 305 | https://www.23andme.org/media-center/board-of-directors/ | UL-002 |
| 306 | https://www.23andme.org/media-center/check/ | UL-002 |
| 307 | https://www.23andme.org/media-center/company-2/investors/ | UL-002 |
| 308 | https://www.23andme.org/media-center/company/about-us/ | UL-002 |
| 309 | https://www.23andme.org/media-center/company/board-of-directors/ | UL-002 |
| 310 | https://www.23andme.org/media-center/company/board-of-directors/embed/ | UL-002 |
| 311 | https://www.23andme.org/media-center/company/leadership/ | UL-002 |
| 312 | https://www.23andme.org/media-center/company/leadership/embed/ | UL-002 |
| 313 | https://www.23andme.org/media-center/investors/ | UL-002 |
| 314 | https://www.23andme.org/media-center/kit-request/ | UL-002 |
| 315 | https://www.23andme.org/media-center/media-coverage/ | UL-002 |
| 316 | https://www.23andme.org/media-center/newsroom/ | UL-002 |
| 317 | https://www.23andme.org/media-center/press-releases/23andme-1million/ | UL-002 |
| 318 | https://www.23andme.org/media-center/press-releases/23andme-achieves-iso-iec-270012013-certification/ | UL-002 |
| 319 | https://www.23andme.org/media-center/press-releases/23andme-genentech-pd/ | UL-002 |
| 320 | https://www.23andme.org/media-center/press-releases/23andme-signs-a-strategic-agreement-with-almirall/embed/ | UL-002 |
| 321 | https://www.23andme.org/media-center/press-releases/allergies_2013/ | UL-002 |
| 322 | https://www.23andme.org/media-center/press-releases/angela_wonson/ | UL-002 |
| 323 | https://www.23andme.org/media-center/press-releases/asthma_with_hay_fever/ | UL-002 |
| 324 | https://www.23andme.org/media-center/press-releases/dna_day_2013/ | UL-002 |
| 325 | https://www.23andme.org/media-center/press-releases/fda-letter-2013/ | UL-002 |
| 326 | https://www.23andme.org/media-center/press-releases/kate-black-appointment/ | UL-002 |
| 327 | https://www.23andme.org/media-center/press-releases/morning-dna/ | UL-002 |
| 328 | https://www.23andme.org/media-center/press-releases/myopia/ | UL-002 |
| 329 | https://www.23andme.org/media-center/press-releases/page/2/ | UL-002 |
| 330 | https://www.23andme.org/media-center/press-releases/recombination-study/ | UL-002 |
| 331 | https://www.23andme.org/media-center/press-releases/stretch_marks_2013/ | UL-002 |
| 332 | https://www.23andme.org/media-center/press-releases/study-shows-consumers-have-few-negative-reactions-to-the-results-of-genetic-testing-for-cancer-mutations/ | UL-002 |
| 333 | https://www.23andme.org/media-center/press-releases/udacity/ | UL-002 |
| 334 | https://www.23andme.org/media-center/research/embed/ | UL-002 |
| 335 | https://www.23andme.org/media-center/speaker-request/ | UL-002 |
| 336 | https://www.23andme.org/media-center/therapeutics/ | UL-002 |
| 337 | https://www.23andme.org/media-center/therapeutics/team/ | UL-002 |
| 338 | https://www.23andme.org/media-center/therapeutics/team/embed/ | UL-002 |
| 339 | https://www.23andme.org/media-center/videos-and-images/ | UL-002 |
| 340 | https://www.23andme.org/clinicians/ | UL-004, UL-003 |
| 341 | https://www.23andme.org/clinicians/resources/ | UL-004, UL-003 |
| 343 | https://www.23andme.org/clinicians/wp-content/plugins/gravityforms/ | UL-004, UL-003 |
| 344 | https://www.23andme.org/clinicians/wp-content/plugins/gravityforms/images/ | UL-004, UL-003 |
| 345 | https://www.23andme.org/clinicians/wp-content/plugins/popup-maker/ | UL-004, UL-003 |
| 346 | https://merch.23andme.com/ | UL-001 |
| 347 | https://merch.23andme.com/67196911836/digital_wallets/dialog | UL-001 |
| 348 | https://merch.23andme.com/cart | UL-001 |
| 349 | https://merch.23andme.com/search | UL-001 |
| 350 | https://merch.23andme.com/shop.dev | UL-001 |
| 351 | https://refer.23andme.com/micro/micrositegb20 | UL-001 |
| 352 | https://refer.23andme.com/organic-uk | UL-001 |
| 353 | https://refer.23andme.com/organic | UL-001 |
| 354 | https://refer.23andme.com/pub_footer_us | UL-001 |
| 355 | https://refer.23andme.com/s/jackievore | UL-001 |
| 356 | https://refer.23andme.com/terms-and-conditions/53ce656f5e29cc6df9000002 | UL-001 |
| 357 | https://www.23andme.org/research/collaborate/ | UL-004, UL-003 |
| 358 | https://www.23andme.org/research/covid19/ | UL-004, UL-003 |
| 359 | https://www.23andme.org/research/dataset-access/ | UL-004, UL-003 |
| 360 | https://www.23andme.org/research/genotyping-services-research/ | UL-004, UL-003 |
| 361 | https://www.23andme.org/research/populations-collaborations/ | UL-004, UL-003 |
| 362 | https://www.23andme.org/research/portalaccess/thank-you/ | UL-004, UL-003 |
| 363 | https://www.23andme.org/research/publications/ | UL-004, UL-003 |
| 364 | https://www.23andme.org/research/research-innovation-collaborations/ | UL-004, UL-003 |
| 365 | https://www.23andme.org/research/research/ | UL-004, UL-003 |
| 366 | https://store.23andme.org/en-ca/cart/ | UL-001 |
| 367 | https://store.23andme.org/en-ca/order_refund_form/ | UL-001 |
| 368 | https://store.23andme.org/en-int/cart/ | UL-001 |
| 369 | https://store.23andme.org/en-int/order_refund_form/ | UL-001 |
| 370 | https://www.23andme.org/partners/ | UL-004, UL-003 |
| 371 | https://you.23andme.com/ancestry/indigenous-american-faqs/ | UL-001 |
| 372 | https://you.23andme.com/covid19-study/ | UL-001 |
| 373 | https://you.23andme.com/logout/ | UL-001 |
| 374 | https://you.23andme.com/public/predict-my-ancestry/ | UL-001 |
| 375 | https://you.23andme.com/public/unexpected-relationships | UL-001 |
| 376 | https://you.23andme.com/published/reports/0e69154de6904f98/ | UL-001 |

