# msg hunter route event listener results

generated: 2026-12-31T03:36:51Z

- route blocks: 3
- listener occurrences: 3
- unique listeners: 1
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 2
- routes with no message listeners: 0

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 1: https://www.abercrombie.com/aftv/art/archive/past11.jpg&ts=Yes&tp=Yes

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 3
- unique routes: 3
- other unique routes loading this listener: 2
- event: message
- target: worker.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(p){Hn(p.data)?u(p.data,"ok"):u(null,p.data==="u"?"unsupported":"error")}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 2 | https://www.abercrombie.com/aftv/homepage.html&ts=Yes&tp=Yes | UL-001 |
| 3 | https://www.abercrombie.com/shop/us | UL-001 |

