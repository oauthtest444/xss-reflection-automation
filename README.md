# XSS Reflection Automation

Continuous, resumable reflected-XSS reflection scanner.

## Pipeline (per domain)

1. Extract URLs from archive sources and search engines:
   ```bash
   python3 extract_all_urls.py -d {domain} -o all-urls.txt
   ```
2. Extract unique routes and query parameter names:
   ```bash
   python3 unique_routes.py -l all-urls.txt -o unique_routes.txt -p all-uniq-params.txt
   ```
3. Scan routes with the candidate parameters using `tools/xss_reflect_checker.py`:
   ```bash
   python3 tools/xss_reflect_checker.py \
     -l unique_routes.txt \
     -p all-uniq-params.txt \
     -o xss-vulnerable.txt
   ```

`tools/run_scan.py` runs the whole pipeline for the next pending domain and
keeps all inputs/progress under `data/<domain>/`.

## Resume and automation behavior

- The GitHub Actions workflow runs for approximately 5h55m (`--duration-minutes 355`).
- Editing/pushing `usefull-data/all-domains.txt` does **not** auto-start a run.
  You must start the first run manually via **Actions → Continuous XSS
  Reflection Scanner → Run workflow**.
- After that manual start, when the time window ends the workflow automatically
  queues the next run, so scanning continues 24/7 while pending domains remain.
  When all domains are completed it stops and waits for the next manual start.
- `tools/xss_reflect_checker.py` checkpoints progress after every URL start in
  `xss-progress.json` (input fingerprint + `next_index` + findings).
- If a run stops during `[2961/52554]`, the next run starts at `[2962/52554]`.
- Findings and progress are saved incrementally, and the workflow commits state
  before exiting.
- A domain is removed from `usefull-data/all-domains.txt` only after all of its
  URLs have been scanned.
- 3xx redirect responses are treated as false positives even when the payload
  is reflected with an executable Content-Type.

## Results

- `usefull-data/all-domains.txt` — pending domains (completed domains removed).
- `usefull-data/vuln-subs.md` — subdomains/hosts with confirmed reflections.
- `usefull-data/summry.md` — latest scan summary, progress, and results.
- `data/<domain>/xss-vulnerable.txt` — confirmed reflected URLs for a domain.

## Notes

`xss_reflect_checker.py` detects reflected payload candidates in executable
response types (GET query parameters). It does not confirm JavaScript
execution, and does not cover Stored XSS, DOM XSS, or Blind XSS.
