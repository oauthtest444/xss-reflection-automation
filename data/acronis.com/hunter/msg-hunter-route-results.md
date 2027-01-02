# msg hunter route event listener results

generated: 2027-01-02T02:46:14Z

- route blocks: 2639
- listener occurrences: 4
- unique listeners: 2
- saved routes (first loaded new/unique listeners): 1
- repeated-listener routes (not re-saved): 1
- routes with no message listeners: 2637

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 2638: https://us5-cloud.acronis.com/

- total unique event listeners: 2
- new unique listeners saved: 2
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(){t=!1}
```

### listener 2

- unique listener: UL-002
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: window
- form: addEventListener
- guard: weak
- guard evidence: t.source===e&&"string"==typeof t.data&&0===t.data.indexOf(i)&&f(+t.data.slice(i.length))
- handler source:

```js
function(t){t.source===e&&"string"==typeof t.data&&0===t.data.indexOf(i)&&f(+t.data.slice(i.length))}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 2639 | https://us5-cloud.acronis.com/ui/%23/backup-console/settings/settings-agents | UL-001, UL-002 |

