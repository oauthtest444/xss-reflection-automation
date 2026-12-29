# msg hunter route event listener results

generated: 2026-12-29T20:12:27Z

- route blocks: 103
- listener occurrences: 258
- unique listeners: 6
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 83
- routes with no message listeners: 19

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 1: https://1win.com/

- total unique event listeners: 6
- new unique listeners saved: 6
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 84
- unique routes: 84
- other unique routes loading this listener: 83
- event: message
- target: ServiceWorkerContainer
- form: addEventListener
- guard: none
- handler source:

```js
n=>{var i;((i=n.data)==null?void 0:i.type)===t&&e.length<32&&e.push(n.data)}
```

### listener 2

- unique listener: UL-002
- total occurrences: 84
- unique routes: 84
- other unique routes loading this listener: 83
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(e){O(e.data)}
```

### listener 3

- unique listener: UL-003
- total occurrences: 84
- unique routes: 84
- other unique routes loading this listener: 83
- event: message
- target: BroadcastChannel
- form: addEventListener
- guard: none
- handler source:

```js
e=>{p(e)}
```

### listener 4

- unique listener: UL-004
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
t=>{if(j.isNotNull(n)){let r;try{r=JSON.parse(t.data),j.isNotNull(r.id)&&j.isNotEmpty(r.bridgeId)&&r.bridgeId===e&&(this._logger.debug(`--> On message: `+t.data),n(r))}catch(e){}}}
```

### listener 5

- unique listener: UL-005
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if(!e.isFrameOfThisPage(t.source))
- handler source:

```js
t=>{let n;try{n=JSON.parse(t.data)}catch(e){return}if(!n||n.bridgeId!==`_smartico_inframe_bridge`||n.id!==18)return;if(!e.isFrameOfThisPage(t.source)){this._logger.warn(`Rejected in-frame bridge message: sender is not a frame of this page. Origin: `+t.origin);return}let r=n;r2.indexOf(r.method)===-1||typeof this._smartico[r.method]!=`function`?(this._logger.warn(`Rejected in-frame bridge message: method is not allowed on this bridge: `+r.method),e.reportRejectedMethod(r.method)):(this._logger.de…
```

### listener 6

- unique listener: UL-006
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if(!e.isTrustedGameOrigin(n.origin))e.logger.warn(`Rejected deep link: sender origin is not a Smartico game host. Origin: `+n.origin)
- handler source:

```js
n=>{let r=n.data,i;if(typeof r==`string`&&r.indexOf(a2)!==-1){if(!e.isTrustedGameOrigin(n.origin))e.logger.warn(`Rejected deep link: sender origin is not a Smartico game host. Origin: `+n.origin);else{try{var a;i=(a=JSON.parse(r))==null?void 0:a[a2]}catch(e){return}typeof i!=`string`||!i||i.length>o2||(e.logger.debug(`Executing deep link received from a game frame`,i),t(i))}}}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 2 | https://1win.com/%22https://res.1wcommon.com/2Xw-TSzh0D-8zhXW | UL-001, UL-002, UL-003 |
| 4 | https://1win.com/%22https://res.1wcommon.com/home/1win | UL-001, UL-002, UL-003 |
| 7 | https://1win.com/1 | UL-001, UL-002, UL-003 |
| 10 | https://1win.com/1win.network | UL-001, UL-002, UL-003 |
| 15 | https://1win.com/AndroidBridge | UL-001, UL-002, UL-003 |
| 18 | https://1win.com/AndroidBridge/isAndroidBridge | UL-001, UL-002, UL-003 |
| 20 | https://1win.com/ApkBridgePushApiService | UL-001, UL-002, UL-003 |
| 21 | https://1win.com/ChEI8LTBxAYQs5bB7Yb6ive7ARIkAL/qOsW8V8HtzJFHe73oI1JBm77jwgCCdIYoU/S09pSqUDlnGgI05gx3dx3d | UL-001, UL-002, UL-003 |
| 22 | https://1win.com/EdgA/ | UL-001, UL-002, UL-003 |
| 23 | https://1win.com/EdgiOS/ | UL-001, UL-002, UL-003 |
| 24 | https://1win.com/Trident/ | UL-001, UL-002, UL-003 |
| 25 | https://1win.com/WebAssembly.Module | UL-001, UL-002, UL-003 |
| 26 | https://1win.com/_/service_worker | UL-001, UL-002, UL-003 |
| 28 | https://1win.com/as/d/ccm/conversion | UL-001, UL-002, UL-003 |
| 30 | https://1win.com/ask.popover_redesign | UL-001, UL-002, UL-003 |
| 31 | https://1win.com/betting/esport | UL-001, UL-002, UL-003, UL-004, UL-005, UL-006 |
| 32 | https://1win.com/casino/list/4/most-popular-sports/ | UL-001, UL-002, UL-003 |
| 33 | https://1win.com/countryInfo/countryInfoIsLoaded | UL-001, UL-002, UL-003 |
| 34 | https://1win.com/countryInfo/fetchCountryInfo | UL-001, UL-002, UL-003 |
| 35 | https://1win.com/credentials.phoneOrEmailExists | UL-001, UL-002, UL-003 |
| 36 | https://1win.com/d/ccm/form-data | UL-001, UL-002, UL-003 |
| 37 | https://1win.com/d/pagead/form-data | UL-001, UL-002, UL-003 |
| 38 | https://1win.com/ddm/activity/ | UL-001, UL-002, UL-003 |
| 39 | https://1win.com/debug/bootstrap | UL-001, UL-002, UL-003 |
| 40 | https://1win.com/detailing/clearAllHistory | UL-001, UL-002, UL-003 |
| 41 | https://1win.com/errors.unavailableRecovery | UL-001, UL-002, UL-003 |
| 42 | https://1win.com/favourites/clearFavourites | UL-001, UL-002, UL-003 |
| 43 | https://1win.com/favourites/loadFavouritesIds | UL-001, UL-002, UL-003 |
| 44 | https://1win.com/firebase-cloud-messaging-push-scope | UL-001, UL-002, UL-003 |
| 45 | https://1win.com/fss/translations | UL-001, UL-002, UL-003 |
| 46 | https://1win.com/g/collect | UL-001, UL-002, UL-003 |
| 47 | https://1win.com/g/d/ccm/conversion | UL-001, UL-002, UL-003 |
| 48 | https://1win.com/g/d/pagead/1p-conversion | UL-001, UL-002, UL-003 |
| 49 | https://1win.com/g/measurement/conversion/ | UL-001, UL-002, UL-003 |
| 50 | https://1win.com/gs/ccm/collect | UL-001, UL-002, UL-003 |
| 51 | https://1win.com/gs/ccm/conversion | UL-001, UL-002, UL-003 |
| 52 | https://1win.com/gs/measurement/conversion/ | UL-001, UL-002, UL-003 |
| 53 | https://1win.com/gs/pagead/conversion | UL-001, UL-002, UL-003 |
| 55 | https://1win.com/gtag/destination | UL-001, UL-002, UL-003 |
| 56 | https://1win.com/gtag/js | UL-001, UL-002, UL-003 |
| 57 | https://1win.com/gtm.elementVisibility | UL-001, UL-002, UL-003 |
| 58 | https://1win.com/gtm.formSubmitButtonText | UL-001, UL-002, UL-003 |
| 59 | https://1win.com/gtm.interactedFormFieldPosition | UL-001, UL-002, UL-003 |
| 60 | https://1win.com/gtm.interactedFormName | UL-001, UL-002, UL-003 |
| 61 | https://1win.com/gtm.newHistoryState | UL-001, UL-002, UL-003 |
| 62 | https://1win.com/home/1win | UL-001, UL-002, UL-003 |
| 63 | https://1win.com/img/betting-frame | UL-001, UL-002, UL-003 |
| 65 | https://1win.com/internal.IframingStateSchema | UL-001, UL-002, UL-003 |
| 66 | https://1win.com/internal.addDataLayerEventListener | UL-001, UL-002, UL-003 |
| 67 | https://1win.com/internal.addGoogleTagRestriction | UL-001, UL-002, UL-003 |
| 68 | https://1win.com/internal.addHistoryChangeListener | UL-001, UL-002, UL-003 |
| 69 | https://1win.com/internal.appendRemoteConfigParameter | UL-001, UL-002, UL-003 |
| 70 | https://1win.com/internal.consentScheduleRetry | UL-001, UL-002, UL-003 |
| 71 | https://1win.com/internal.enableAutoEventOnElementVisibility | UL-001, UL-002, UL-003 |
| 72 | https://1win.com/internal.enableAutoEventOnFormInteraction | UL-001, UL-002, UL-003 |
| 73 | https://1win.com/internal.enableAutoEventOnHistoryChange | UL-001, UL-002, UL-003 |
| 74 | https://1win.com/internal.getCorePlatformServicesParam | UL-001, UL-002, UL-003 |
| 75 | https://1win.com/internal.subscribeToCrossContainerData | UL-001, UL-002, UL-003 |
| 76 | https://1win.com/internal.unsubscribeFromCrossContainerData | UL-001, UL-002, UL-003 |
| 77 | https://1win.com/leaderboard/clearPersonalData | UL-001, UL-002, UL-003 |
| 78 | https://1win.com/mc/collect | UL-001, UL-002, UL-003 |
| 79 | https://1win.com/modal/close | UL-001, UL-002, UL-003 |
| 80 | https://1win.com/modal/isOpen | UL-001, UL-002, UL-003 |
| 81 | https://1win.com/modal/open | UL-001, UL-002, UL-003 |
| 82 | https://1win.com/modal/openedModals | UL-001, UL-002, UL-003 |
| 83 | https://1win.com/modal/replace | UL-001, UL-002, UL-003 |
| 84 | https://1win.com/offer/get | UL-001, UL-002, UL-003 |
| 85 | https://1win.com/pagead/1p-conversion | UL-001, UL-002, UL-003 |
| 86 | https://1win.com/pagead/conversion | UL-001, UL-002, UL-003 |
| 87 | https://1win.com/permissions/isTester | UL-001, UL-002, UL-003 |
| 88 | https://1win.com/research/projects/tests | UL-001, UL-002, UL-003 |
| 89 | https://1win.com/sdk/v2/flags | UL-001, UL-002, UL-003 |
| 90 | https://1win.com/sdk/v2/vardata | UL-001, UL-002, UL-003 |
| 94 | https://1win.com/verification/email/confirmToken | UL-001, UL-002, UL-003 |
| 95 | https://1win.com/verification/email/getInfo | UL-001, UL-002, UL-003 |
| 96 | https://1win.com/verification/email/isVerified | UL-001, UL-002, UL-003 |
| 97 | https://1win.com/verification/email/isVerifiedEventStatus | UL-001, UL-002, UL-003 |
| 98 | https://1win.com/verification/email/loadInfo | UL-001, UL-002, UL-003 |
| 99 | https://1win.com/verification/email/verify | UL-001, UL-002, UL-003 |
| 100 | https://1win.com/verification/phone | UL-001, UL-002, UL-003 |
| 101 | https://1win.com/verification/phone/timeMsBeforeNextAttempt | UL-001, UL-002, UL-003 |
| 102 | https://1win.com/verification/phone/timeMsBeforeUnblock | UL-001, UL-002, UL-003 |
| 103 | https://1win.com/xbet/sports/fetch | UL-001, UL-002, UL-003 |

