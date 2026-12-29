# msg hunter route event listener results

generated: 2026-12-29T19:12:04Z

- route blocks: 3
- listener occurrences: 5
- unique listeners: 5
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 0
- routes with no message listeners: 2

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 1: https://1wclak.com/

- total unique event listeners: 5
- new unique listeners saved: 5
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
function(e){ee(e.data)}
```

### listener 2

- unique listener: UL-002
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: BroadcastChannel
- form: addEventListener
- guard: none
- handler source:

```js
e=>{p(e)}
```

### listener 3

- unique listener: UL-003
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: MediaKeySession
- form: addEventListener
- guard: none
- handler source:

```js
U=>{if(!A)if(e(q(eR,h(eR,U,3065852031),740233146),2))q(eR,r,2552575352)(K).catch(E=>{a(t),x(g,E);});else {L(t);const K=new Uint8Array(q(eR,U,3065852031));i(E,K);}}
```

### listener 4

- unique listener: UL-004
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(){var _ᖂᕹᕴᖁ=_ᖚᖗᕺᖄ.$_CQ,_ᖆᖙᕾᕸ=["$_DDAEI"].concat(_ᖂᕹᕴᖁ),_ᖚᕵᕶᖗ=_ᖆᖙᕾᕸ[1];_ᖆᖙᕾᕸ.shift();var _ᕺᕸᖂᖚ=_ᖆᖙᕾᕸ[0];t=!1}
```

### listener 5

- unique listener: UL-005
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
function t(_ᖆᖙᕾᕸ){var _ᕺᕸᖂᖚ=_ᖚᖗᕺᖄ.$_DL()[12][16];for(;_ᕺᕸᖂᖚ!==_ᖚᖗᕺᖄ.$_DL()[4][15];){switch(_ᕺᕸᖂᖚ){case _ᖚᖗᕺᖄ.$_DL()[12][16]:_ᖆᖙᕾᕸ[_ᖚᕵᕶᖗ(1038)]===_ᖂᕹᕴᖁ&&_ᖚᕵᕶᖗ(95)==typeof _ᖆᖙᕾᕸ[_ᕿᖘᖄᕸ(811)]&&0===_ᖆᖙᕾᕸ[_ᕿᖘᖄᕸ(811)][_ᕿᖘᖄᕸ(39)](e)&&_(+_ᖆᖙᕾᕸ[_ᖚᕵᕶᖗ(811)][_ᖚᕵᕶᖗ(142)](e[_ᕿᖘᖄᕸ(186)]));_ᕺᕸᖂᖚ=_ᖚᖗᕺᖄ.$_DL()[8][15];break}}}
```

