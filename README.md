# XSS Reflection Automation (DOM Hunter + MSG Hunter + XSS Checker)

Continuous, resumable per-domain scanner with one 5h55m workflow window.

## Pipeline (per domain)

1. Extract URLs from archive sources and search engines:
   ```bash
   python3 extract_all_urls.py -d {domain} -o all-urls.txt
   ```
2. Extract unique routes and query parameter names:
   ```bash
   python3 unique_routes.py -l all-urls.txt -o all-uniq-routs.txt -p all-uniq-params.txt
   ```
   Routes are deduplicated by segment-length fingerprints and dynamic-segment
   patterns (`{id}`, `{uuid}`, `{num}`, `{hex}`, `{token}`, `{date}`), preferring
   HTTPS. `all-uniq-routs.txt` is the shared immutable input for both Hunter and
   XSS stages.
3. Run **DOM Hunter + MSG Hunter in parallel** (unauthenticated) against
   `data/{domain}/all-uniq-routs.txt`:
   ```bash
   python3 tools/prepare_run.py --domain-dir data/{domain}
   bash test-dom-hunter.sh -f data/{domain}/all-uniq-routs.txt &
   bash test-msg-hunter.sh -f data/{domain}/all-uniq-routs.txt &
   wait
   python3 tools/finalize.py --domain-dir data/{domain}
   ```
4. Run the XSS reflection checker using the same route list and parameters:
   ```bash
   python3 tools/xss_reflect_checker.py \
     -l data/{domain}/all-uniq-routs.txt \
     -p data/{domain}/all-uniq-params.txt \
     -o data/{domain}/xss-vulnerable.txt \
     --progress-file data/{domain}/xss-progress.json
   ```
5. Remove the domain from `usefull-data/all-domains.txt` only after Hunter and
   XSS stages are complete.

`tools/run_scan.py` runs this entire pipeline for the next pending domain.

## Per-domain Hunter files

```text
data/{domain}/hunter/
├── state/
│   ├── dom-tested.txt
│   ├── msg-tested.txt
│   ├── progress.json
│   ├── failed-attempts.json
│   └── remaining-urls.txt
├── results.md
├── confirmed-findings.md
├── dom-hunter-route-results.md
└── msg-hunter-route-results.md
```

Transient `hunter/run/`, `hunter/logs/`, and `hunter/dom-reports/` directories
are git-ignored.

## Unauthenticated mode

Hunter scanners run **unauthenticated only**. `headers.txt` is not stored in
this public repository and is not required. The wrappers/run orchestrator force
the auth-header path to `/dev/null`. Scans target public/unauthenticated
endpoints only.

## Resume and automation behavior

- The GitHub Actions workflow runs for approximately 5h55m (`--duration-minutes 355`).
- Editing/pushing `usefull-data/all-domains.txt` does **not** auto-start a run.
  Start the first run manually via **Actions → Continuous XSS Reflection
  Scanner → Run workflow**.
- After that manual start, when the time window ends the workflow automatically
  queues the next run, so scanning continues 24/7 while pending domains remain.
  When all domains are complete it stops and waits for the next manual start.
- Cancelling a run does not queue another run.
- Persistent per-URL errors (for example HTTP 400 responses or TLS
  certificate failures) are retried in the current/next scan window. After
  `HUNTER_MAX_ERROR_ATTEMPTS` attempts (default 2) they are recorded as
  terminal in `hunter/state/failed-attempts.json` and no longer block the
  domain from advancing to the XSS stage or the scanner from starting later
  domains.
- Hunter stages resume from `hunter/state/dom-tested.txt` and
  `hunter/state/msg-tested.txt`; XSS resumes from `xss-progress.json`.
- Findings and progress are saved incrementally, and the workflow commits state
  before exiting.
- A domain is removed from `usefull-data/all-domains.txt` only after Hunter and
  XSS complete for that domain.
- 3xx redirect responses are treated as XSS false positives even when the
  payload is reflected with an executable Content-Type.

## Results

- `usefull-data/all-domains.txt` — pending domains (completed domains removed).
- `usefull-data/vuln-subs.md` — subdomains/hosts with confirmed XSS reflections.
- `usefull-data/summry.md` — latest scan summary and progress.
- `data/{domain}/xss-vulnerable.txt` — reflected XSS candidates for a domain.
- `data/{domain}/hunter/confirmed-findings.md` — confirmed DOM/MSG Hunter findings.
- `data/{domain}/hunter/results.md` — full per-domain Hunter scan report.

## GitHub Actions environment

- Node.js 22 and headless Google Chrome are installed in the workflow.
- Node dependencies: `dom-hunter/app` (`npm ci`) and `msg-hunter` (`npm install`).
- Optional Discord webhook secrets:
  - `DISCORD_WEBHOOK_URL`
  - `DOM_HUNTER_WEBHOOK`
  - `MSG_HUNTER_WEBHOOK`

## Notes

`xss_reflect_checker.py` detects reflected payload candidates in executable
response types. DOM Hunter and MSG Hunter add runtime DOM/postMessage source to
sink tracing and report only confirmed findings in `confirmed-findings.md`.
