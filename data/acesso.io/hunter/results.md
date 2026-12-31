# Scan Results

- **Workflow run:** [#20](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52939024456) (run id `52939024456`)
- **Trigger mode:** Continuation (resume=true)
- **Workflow status:** Completed with URL errors — 33 URL(s) permanently failed after 2 attempts; continuing pipeline
- **Scan started:** 2026-12-31T15:04:35Z
- **Scan completed:** 2026-12-31T15:08:33Z
- **Elapsed:** 3m 58s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 111 |
| URLs successfully tested (both scanners) | 78 |
| URLs remaining untested | 33 |
| URLs permanently failed after 2 attempts | 33 |
| Confirmed findings | 0 |
| Failed / errored URLs | 33 |
| Invalid input lines | 0 |
| Continuation scheduled | No |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 0
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 0, NO_FINDING 0, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 111/111
- **Confirmed findings this run:** 0

## MSG Hunter Results

- **URLs with a result this run:** 33
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 0, ERROR 33
- **Submitted URLs with successful MSG Hunter coverage:** 78/111
- **Confirmed findings this run:** 0
- **Errors this run:** 33
  - `http://acesso.io/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/blog/index.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/como_resolvemos.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/desafio.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/inconformismo.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/index.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/sigaacesso/arquivo.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io/sigaacesso/post.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/antifraude.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/envia_mail_contato.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/galeria_comemoracoes.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/galeria_experiencia.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/imprensa.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/index.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/quais_resolvemos.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/segmentos.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/sigaacesso/atualiza_comentarios.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/sigaacesso/canais.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/sigaacesso/index.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/sigaacesso/salva_formulario.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://acesso.io:80/tecnologias.php` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://api-qa.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://api.test.rh.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://dicas.acesso.io/` — HTTP 400: net::ERR_BLOCKED_BY_CLIENT
  - `http://eu.acesso.io:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://eu.acesso.io:80/esqueci_senha.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://eu.acesso.io:80/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://ged.acesso.io/YXp1cmUgaXAgdGFrZW92ZXIK.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://labs.acesso.io:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://labs.acesso.io:80/index.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://meurh.acesso.io:80/adctec/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://ok.acesso.io/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `https://ok.acesso.io/Mobile/Result/Denied` — HTTP 400: net::ERR_NAME_NOT_RESOLVED

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://acesso.io/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/blog/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/como_resolvemos.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/desafio.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/inconformismo.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/index.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/sigaacesso/arquivo.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io/sigaacesso/post.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/antifraude.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/envia_mail_contato.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/galeria_comemoracoes.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/galeria_experiencia.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/imprensa.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/quais_resolvemos.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/segmentos.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/sigaacesso/atualiza_comentarios.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/sigaacesso/canais.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/sigaacesso/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/sigaacesso/salva_formulario.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://acesso.io:80/tecnologias.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://api-qa.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://api.test.rh.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://dicas.acesso.io/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_BLOCKED_BY_CLIENT |
| http://eu.acesso.io:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://eu.acesso.io:80/esqueci_senha.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://eu.acesso.io:80/index.php | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://ged.acesso.io/YXp1cmUgaXAgdGFrZW92ZXIK.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://labs.acesso.io:80/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://labs.acesso.io:80/index.html | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://meurh.acesso.io:80/adctec/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://ok.acesso.io/ | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| https://ok.acesso.io/Mobile/Result/Denied | MSG Hunter | 2 (terminal) | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

## Time-Budget Interrupted URLs

None.

## Remaining Untested URLs

33 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://acesso.io/` — permanently failed
- `http://acesso.io/blog/index.php` — permanently failed
- `http://acesso.io/como_resolvemos.php` — permanently failed
- `http://acesso.io/desafio.php` — permanently failed
- `http://acesso.io/inconformismo.php` — permanently failed
- `http://acesso.io/index.html` — permanently failed
- `http://acesso.io/sigaacesso/arquivo.php` — permanently failed
- `http://acesso.io/sigaacesso/post.php` — permanently failed
- `http://acesso.io:80/antifraude.php` — permanently failed
- `http://acesso.io:80/envia_mail_contato.php` — permanently failed
- `http://acesso.io:80/galeria_comemoracoes.php` — permanently failed
- `http://acesso.io:80/galeria_experiencia.php` — permanently failed
- `http://acesso.io:80/imprensa.php` — permanently failed
- `http://acesso.io:80/index.php` — permanently failed
- `http://acesso.io:80/quais_resolvemos.php` — permanently failed
- `http://acesso.io:80/segmentos.php` — permanently failed
- `http://acesso.io:80/sigaacesso/atualiza_comentarios.php` — permanently failed
- `http://acesso.io:80/sigaacesso/canais.php` — permanently failed
- `http://acesso.io:80/sigaacesso/index.php` — permanently failed
- `http://acesso.io:80/sigaacesso/salva_formulario.php` — permanently failed
- `http://acesso.io:80/tecnologias.php` — permanently failed
- `http://api-qa.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — permanently failed
- `http://api.test.rh.acesso.io/ZDB4aW5nLWdjcC10YWtlb3Zlcgo.html` — permanently failed
- `http://dicas.acesso.io/` — permanently failed
- `http://eu.acesso.io:80/` — permanently failed
- `http://eu.acesso.io:80/esqueci_senha.php` — permanently failed
- `http://eu.acesso.io:80/index.php` — permanently failed
- `http://ged.acesso.io/YXp1cmUgaXAgdGFrZW92ZXIK.html` — permanently failed
- `http://labs.acesso.io:80/` — permanently failed
- `http://labs.acesso.io:80/index.html` — permanently failed
- `http://meurh.acesso.io:80/adctec/` — permanently failed
- `https://ok.acesso.io/` — permanently failed
- `https://ok.acesso.io/Mobile/Result/Denied` — permanently failed

## Continuation

All 33 remaining URL(s) failed after 2 attempts and are treated as permanently failed. The pipeline will continue with the next stage/domain; no manual intervention is required.

