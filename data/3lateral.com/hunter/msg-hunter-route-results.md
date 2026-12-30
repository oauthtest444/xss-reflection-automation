# msg hunter route event listener results

generated: 2026-12-30T03:48:33Z

- route blocks: 12
- listener occurrences: 1
- unique listeners: 1
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 0
- routes with no message listeners: 11

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 4: https://www.3lateral.com/

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 1
- unique routes: 1
- other unique routes loading this listener: 0
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
function(w){return j(this,w,!1)}
```

