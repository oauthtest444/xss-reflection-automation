# msg hunter route event listener results

generated: 2026-12-30T15:38:48Z

- route blocks: 1382
- listener occurrences: 36
- unique listeners: 18
- saved routes (first loaded new/unique listeners): 10
- repeated-listener routes (not re-saved): 10
- routes with no message listeners: 1362

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 945: https://www.8x8.com/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
async function P(t){var n=e;if(t.data[n(274)+`en`]===m)switch(w=!0,t[n(312)+`a`].type){case n(290)+n(220)+`res`+n(310)+`se`:t.data[`suc`+n(293)+`s`]?A():t[n(312)+`a`][n(205)+n(306)+`d`]?M(t[n(312)+`a`][`met`+n(322)+`ta`]):(t.data[n(324)+n(322)+`ta`]||!k(1))&&j(t[n(312)+`a`].metadata);break;case n(279)+`l-r`+n(299)+n(258):await N(t[n(312)+`a`])}}
```

## route 1267: https://status.cpaas.8x8.com/

- total unique event listeners: 3
- new unique listeners saved: 2
- repeated listeners not re-saved: 1
- repeated listener IDs on this route: UL-003

### listener 1

- unique listener: UL-002
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(t){m.call(t.data)}
```

### listener 2

- unique listener: UL-003
- total occurrences: 2
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: MessagePort
- form: addEventListener
- guard: none
- handler source:

```js
function(z){return S.call(b.src,b.listener,z)}
```

## route 1272: https://studio.8x8.com/structure/intent/edit/template=page;type=page;path=pageBuilder;id=page-blt4f94ff9dd3a09def

- total unique event listeners: 3
- new unique listeners saved: 3
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-004
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
function() {
			var t = [...arguments];
			return e.next(1 < t.length ? t : t[0]);
		}
```

### listener 2

- unique listener: UL-005
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function ne(){if(g=!1,S){var t=e.unstable_now();te=t;var i=!0;try{a:{m=!1,h&&(h=!1,v(C),C=-1),p=!0;var a=f;try{b:{for(b(t),d=n(c);d!==null&&!(d.expirationTime>t&&w());){var o=d.callback;if(typeof o==`function`){d.callback=null,f=d.priorityLevel;var s=o(d.expirationTime<=t);if(t=e.unstable_now(),typeof s==`function`){d.callback=s,b(t),i=!0;break b}d===n(c)&&r(c),b(t)}else r(c);d=n(c)}if(d!==null)i=!0;else{var u=n(l);u!==null&&oe(x,u.startTime-t),i=!1}}break a}finally{d=null,f=a,p=!1}i=void 0}}fin…
```

### listener 3

- unique listener: UL-006
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: channel.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
e=>{let t=JSON.parse(e.data);t===null?a.next(void 0):r.accept&&!r.accept(t)?o(void 0):a.next(t)}
```

## route 1275: https://help.8x8.com/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-007
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if (event.origin !== ASI_ORIGIN)
- handler source:

```js
function (event) {
    if (event.origin !== ASI_ORIGIN) { return; }
    // Origin alone is not enough. Two widget profiles on one console page are
    // same-origin, so without this the OTHER widget's iframe could drive this
    // loader: its 'reauth' would tear down and re-handshake a healthy profile,
    // its 'close' would close ours, and its 'sid' would be written into our
    // sessionStorage under our key, after which we would present a session id
    // belonging to a different widget…
```

## route 1289: https://trust.8x8.com/.well-known/nodeinfo

- total unique event listeners: 2
- new unique listeners saved: 2
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-008
- total occurrences: 6
- unique routes: 6
- other unique routes loading this listener: 5
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function O(){if(C!==null){var t=e.unstable_now();E=t;var n=!0;try{n=C(!0,t)}finally{n?k():(S=!1,C=null)}}else S=!1}
```

### listener 2

- unique listener: UL-009
- total occurrences: 6
- unique routes: 6
- other unique routes loading this listener: 5
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: A("Ignored message from wrong origin: ".concat(i.origin,"."))
- handler source:

```js
function(i){if(Fu(i)){var p=i.data;if(!Wu(i)){A("Ignored message from wrong origin: ".concat(i.origin,"."));return}if(!(p.widgetId===""||!y.widgetMap.has(p.widgetId))){var h=te(p.widgetId),v=y.widgetMap.get(p.widgetId);if(v!==void 0){if(!Hu(i,v,h)){A("Ignored message from unexpected source for event: ".concat(p.event,"."));return}U(p)}}}}
```

## route 1301: https://vcc-ap1.8x8.com/AGUI/login.php

- total unique event listeners: 3
- new unique listeners saved: 3
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-010
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: source:e,data:t
- handler source:

```js
({source:e,data:t})=>{e===L&&t===M&&w.length&&w.shift()()}
```

### listener 2

- unique listener: UL-011
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: channel.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
e=>this.handleEvent(e)
```

### listener 3

- unique listener: UL-012
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: data:t,origin:n
- handler source:

```js
e=>{var t;(e=>{const{data:t,origin:n}=e;return!(n!==window.location.origin||!c(t)||!c(t.eventData)||"CRM_AMPLITUDE_EVENT"!==t.type||!t.eventName||"string"!=typeof t.eventName)})(e)&&(null==(t=s)||t.track(e.data.eventName,e.data.eventData))}
```

## route 1303: https://vcc-au1.8x8.com/CHAT/common/html/config-broker.html

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-013
- total occurrences: 4
- unique routes: 4
- other unique routes loading this listener: 3
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if (event.source === window.parent)
- handler source:

```js
function(event) {
                let message;

                try {
                    message = JSON.parse(event.data);
                } catch (e) {
                    console.error("ERROR", "8x8Chat Failed to parse event data: " + e.message);
                    return;
                }

                if (!isValidMessage(message)) return;

                if (message.type === 'setTrustedDomain') {
                    // Only the embedding window may establish trust. Prevents an injecte…
```

## route 1306: https://vcc-eu10-cf.8x8.com/CHAT/common/html/embedded-chat.html

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-014
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
function () { [native code] }
```

## route 1340: https://vcc-na10-vip.8x8.com/security

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-015
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(e){S(e.data)}
```

## route 1376: https://video.8x8.com/watch/1himJeS5fZpcSRF8oGVVFq

- total unique event listeners: 3
- new unique listeners saved: 3
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-016
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if (!event.source)
- handler source:

```js
function(event) {
  if (!event.source) {
    return;
  }

  var data;
  try {
    data = (typeof event.data === 'string') ? JSON.parse(event.data) : null;
  } catch (e) {
    return;
  }

  if (data && data.event === 'requestParentOrigin' && data.uuid === '1himJeS5fZpcSRF8oGVVFq') {
    event.source.postMessage(JSON.stringify({
      event: 'captureParentOrigin',
      uuid: '1himJeS5fZpcSRF8oGVVFq'
    }), event.origin);
  }
}
```

### listener 2

- unique listener: UL-017
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
function onFirstPlay(e) {
    var data;
    try {
      data = JSON.parse(e.data);
    } catch (err) {
      return;
    }
    if (data && data.event === 'play' && data.uuid === '1himJeS5fZpcSRF8oGVVFq') {
      window.removeEventListener('message', onFirstPlay);
      async_load();
    }
  }
```

### listener 3

- unique listener: UL-018
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: if(new URL(r).origin===o.origin)
- handler source:

```js
function(o){var r=n.startsWith("//")?"".concat(window.location.protocol).concat(n):n;if(new URL(r).origin===o.origin){var i;try{i=JSON.parse(o.data)}catch(n){return}if(i.uuid===e&&"theaterModeChange"===i.event)t.handleTheaterModeChange(i.params)}}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 1290 | https://trust.8x8.com/controls | UL-008, UL-009 |
| 1291 | https://trust.8x8.com/faq | UL-008, UL-009 |
| 1292 | https://trust.8x8.com/resources | UL-008, UL-009 |
| 1293 | https://trust.8x8.com/subprocessors | UL-008, UL-009 |
| 1294 | https://trust.8x8.com/updates | UL-008, UL-009 |
| 1305 | https://vcc-au1b.8x8.com//CHAT/common/html/config-broker.html | UL-013 |
| 1308 | https://vcc-eu10.8x8.com/AGUI/login.php | UL-010, UL-011, UL-012 |
| 1311 | https://vcc-eu10b.8x8.com//CHAT/common/html/embedded-chat.html | UL-014 |
| 1318 | https://vcc-eu5-cf.8x8.com/CHAT/common/html/config-broker.html | UL-013 |
| 1341 | https://vcc-na10b-vip.8x8.com/CHAT/common/html/config-broker.html | UL-013 |

