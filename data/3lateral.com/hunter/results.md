# Scan Results

- **Workflow run:** [#14](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52621856771) (run id `52621856771`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 54 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-30T03:44:40Z
- **Scan completed:** 2026-12-30T03:48:33Z
- **Elapsed:** 3m 53s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 65 |
| URLs successfully tested (both scanners) | 11 |
| URLs remaining untested | 54 |
| URLs permanently failed after 2 attempts | 0 |
| Confirmed findings | 0 |
| Failed / errored URLs | 0 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 34
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 34, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 34/65
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 12
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 11, ERROR 1
- **Submitted URLs with successful MSG Hunter coverage:** 11/65
- **Confirmed findings this run:** 0

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

None.

## Time-Budget Interrupted URLs

3 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- MSG Hunter: `http://3lateral.com:80/projects/athanasius/` — run time budget reached before page settled
- DOM Hunter: 31 submitted URL(s) not reached before the time budget stop
- MSG Hunter: 53 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

54 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://3lateral.com:80/projects/athanasius/`
- `http://3lateral.com:80/projects/cartoony/`
- `http://3lateral.com:80/projects/character-concepts/`
- `http://3lateral.com:80/projects/creature-concepts/`
- `http://3lateral.com:80/projects/digital-doubles/`
- `http://3lateral.com:80/projects/dinos/`
- `http://3lateral.com:80/projects/full-body-and-clothes-3d-scanning/`
- `http://3lateral.com:80/projects/gtav/`
- `http://3lateral.com:80/projects/knight/`
- `http://3lateral.com:80/projects/ryse-son-of-rome/`
- `http://3lateral.com:80/projects/shark-night-3d/`
- `http://3lateral.com:80/projects/the-other-guys-cg-peacock/`
- `http://3lateral.com:80/projects/unreal-engine-demo-the-kid/`
- `http://3lateral.com:80/ryse-son-of-rome/`
- `http://3lateral.com:80/services/`
- `http://3lateral.com:80/skill/3d-scanning/`
- `http://3lateral.com:80/skill/character/`
- `http://3lateral.com:80/skill/concept/`
- `http://3lateral.com:80/skill/games/`
- `http://3lateral.com:80/skill/motion/`
- `https://3lateral.com/careers/producer.html`
- `https://3lateral.com/community.html`
- `https://3lateral.com/index.html`
- `https://3lateral.com/news/3lateral-is-a-part-of-epic-games-unreal-engine-team.html`
- `https://3lateral.com/news/bigmath-project.html`
- `https://3lateral.com/news/campus-update.html`
- `https://3lateral.com/news/cga-belgrade.html`
- `https://3lateral.com/news/eurobot-robotics-competition.html`
- `https://3lateral.com/news/fdu-study-program.html`
- `https://3lateral.com/news/fmx2018.html`
- `https://3lateral.com/news/hci-international-2018.html`
- `https://3lateral.com/news/metahuman-creator-launched.html`
- `https://3lateral.com/news/petlja-org.html`
- `https://3lateral.com/news/playing-narratives.html`
- `https://3lateral.com/news/ydrive.html`
- `https://3lateral.com/projects-archive.html`
- `https://3lateral.com/projects.html`
- `https://3lateral.com/projects/ashes-to-ashes.html`
- `https://3lateral.com/projects/batman-arkham-vr-rocksteady-studios.html`
- `https://3lateral.com/projects/blood-and-truth.html`
- `https://3lateral.com/projects/grand-theft-auto-v.html`
- `https://3lateral.com/projects/horizon-zero-dawn-guerrilla-games.html`
- `https://3lateral.com/projects/ryse-son-of-rome.html`
- `https://3lateral.com/projects/senuas-saga-hellblade-2.html`
- `https://3lateral.com/projects/unreal-engine-demo-the-kid.html`
- `https://3lateral.com/projects/until-dawn-supermassive-games.html`
- `https://cloudfront-epicgames.3lateral.com/`
- `https://cloudfront-epicgames.3lateral.com/about-us.html`
- `https://cloudfront-epicgames.3lateral.com/careers.html`
- `https://cloudfront-epicgames.3lateral.com/news.html`
- `https://cloudfront-epicgames.3lateral.com/news/metahuman-creator-launched.html`
- `https://cloudfront-epicgames.3lateral.com/news/senuas-saga-hellblade-2.html`
- `https://cloudfront-epicgames.3lateral.com/news/state-of-unreal.html`
- `https://cloudfront-epicgames.3lateral.com/projects/horizon-forbidden-west.html`

## Continuation

The 229s time budget was reached with 54 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

