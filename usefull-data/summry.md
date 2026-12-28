# Scan Summary

Last updated: 2026-12-28T11:16:37Z

## Overall

- Pending domains: 0
- Completed domains: 2
- Domains with confirmed reflections: 1
- Subdomains/hosts with confirmed reflections: 1
- Reflected URLs: 1

## Latest Run

- Started: 2026-12-28T11:13:46Z
- Finished: 2026-12-28T11:16:37Z
- Duration: 0h 2m 50s
- Stop reason: `all_domains_completed`

### Events

- 2026-12-28T11:13:46Z [alphabet-emojifier.3cordguy.workers.dev] extract: start
- 2026-12-28T11:14:38Z [alphabet-emojifier.3cordguy.workers.dev] extract: done (2 URLs)
- 2026-12-28T11:14:38Z [alphabet-emojifier.3cordguy.workers.dev] unique: start
- 2026-12-28T11:14:38Z [alphabet-emojifier.3cordguy.workers.dev] unique: done (1 routes, 3 params)
- 2026-12-28T11:14:38Z [alphabet-emojifier.3cordguy.workers.dev] hunter: start
- 2026-12-28T11:15:07Z [alphabet-emojifier.3cordguy.workers.dev] hunter: scanners finished (dom_rc=0, msg_rc=0, timed_out=False)
- 2026-12-28T11:15:07Z [alphabet-emojifier.3cordguy.workers.dev] hunter: done (remaining=0, failed=0, confirmed=0, deadline=False)
- 2026-12-28T11:15:07Z [alphabet-emojifier.3cordguy.workers.dev] xss: start
- 2026-12-28T11:15:09Z [alphabet-emojifier.3cordguy.workers.dev] xss: done (1/1 URLs, 1 reflected)
- 2026-12-28T11:15:09Z [oauthtest444.github.io] extract: start
- 2026-12-28T11:15:53Z [oauthtest444.github.io] extract: done (2 URLs)
- 2026-12-28T11:15:53Z [oauthtest444.github.io] unique: start
- 2026-12-28T11:15:53Z [oauthtest444.github.io] unique: done (2 routes, 3 params)
- 2026-12-28T11:15:53Z [oauthtest444.github.io] hunter: start
- 2026-12-28T11:16:34Z [oauthtest444.github.io] hunter: scanners finished (dom_rc=0, msg_rc=0, timed_out=False)
- 2026-12-28T11:16:34Z [oauthtest444.github.io] hunter: done (remaining=0, failed=0, confirmed=1, deadline=False)
- 2026-12-28T11:16:34Z [oauthtest444.github.io] xss: start
- 2026-12-28T11:16:37Z [oauthtest444.github.io] xss: done (2/2 URLs, 0 reflected)
- 2026-12-28T11:16:37Z all pending domains completed

## Current Domain

_No pending domains._

## Pending Domains (first 10)

_All domains completed._

## Latest XSS Progress By Domain

| Domain | Stage | URLs scanned/started | Total | Reflected |
|---|---|---:|---:|---:|
| `alphabet-emojifier.3cordguy.workers.dev` | `done` | 1 | 1 | 1 |
| `oauthtest444.github.io` | `done` | 2 | 2 | 0 |
