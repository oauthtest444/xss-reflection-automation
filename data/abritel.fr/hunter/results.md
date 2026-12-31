# Scan Results

- **Workflow run:** [#19](https://github.com/oauthtest444/xss-reflection-automation/actions/runs/52894068671) (run id `52894068671`)
- **Trigger mode:** Fresh scan
- **Workflow status:** Partial — time budget reached; 1490 URL(s) remaining and queued for automatic continuation
- **Scan started:** 2026-12-31T03:57:17Z
- **Scan completed:** 2026-12-31T09:23:10Z
- **Elapsed:** 5h 25m 53s

## Summary

| Metric | Count |
|---|---:|
| Total URLs submitted for scanning | 1618 |
| URLs successfully tested (both scanners) | 128 |
| URLs remaining untested | 1490 |
| URLs permanently failed after 2 attempts | 0 |
| Confirmed findings | 0 |
| Failed / errored URLs | 1389 |
| Invalid input lines | 0 |
| Continuation scheduled | Yes |

A URL counts as successfully tested only when both DOM Hunter and MSG Hunter completed it without an `ERROR` result (across this run chain). Unconfirmed flows/signals are never counted as confirmed findings.

## DOM Hunter Results

- **URLs with a result this run:** 944
- **Status breakdown this run:** CONFIRMED 0, FLOW_ONLY 9, NO_FINDING 935, ERROR 0
- **Submitted URLs with successful DOM Hunter coverage:** 944/1618
- **Confirmed findings this run:** 0
- **Unconfirmed flow-only URLs (not confirmed vulnerabilities):** 9
  - `http://aide.abritel.fr/articles/fr/Article/A-partir-de-combien-de-demandes-l-indice-de-reponse-est-calcule`
  - `http://aide.abritel.fr/articles/fr/Article/A-quelle-frequence-dois-je-mettre-mon-calendrier-a-jour`
  - `http://aide.abritel.fr/articles/fr/Article/Ai-je-toujours-la-possibilite-de-souscrire-a-toutes-les-options-disponibles-pour-mes-annonces-en-Formule-a-la-Commission`
  - `http://aide.abritel.fr/articles/fr/Article/Can-I-hide-a-negative-review`
  - `http://aide.abritel.fr/articles/fr/Article/Carnet-d-Accueil-Mobile-Comment-selectionner-les-activites`
  - `http://aide.abritel.fr/articles/fr/Article/Carnet-d-accueil-mobile-En-tant-que-vacancier-comment-puis-je-acceder-a-ce-service`
  - `http://aide.abritel.fr/search`
  - `http://aide.abritel.fr:80/KnowledgeSiteContactUsform`
  - `http://aide.abritel.fr:80/category/Alternative_Payment_Methods`

## MSG Hunter Results

- **URLs with a result this run:** 1618
- **Status breakdown this run:** CONFIRMED 0, SIGNAL_ONLY 0, NO_FINDING 229, ERROR 1389
- **Submitted URLs with successful MSG Hunter coverage:** 229/1618
- **Confirmed findings this run:** 0
- **Errors this run:** 1389
  - `http://10ans.abritel.fr/accueil_2000.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr/interview.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/anniversaire-abritel.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/dates_abritel.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/depot-temoignages.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/jeu-abritel.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/newsletters/news-rappel-fin.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/newsletters/news-rappel.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://10ans.abritel.fr:80/temoignages-abritel.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://1andevacances.abritel.fr:80/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://1andevacances.abritel.fr:80/fans_fb/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://1andevacances.abritel.fr:80/fans_fb/fans_fb.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://1andevacances.abritel.fr:80/fans_fb/form.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://1andevacances.abritel.fr:80/index.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/logement/logement_alsace.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/villa.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/logement/logement_lorraine.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/category/infos-pratiques/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/logement/logement_corse.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/gite.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/wohnung.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/chalet.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/logement/logement_aquitaine.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/category/conseils-recommandations/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/bauernhof.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/wohnung-berg.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/category/evenements-manifestations/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://www2.abritel.fr/angebote/bungalow.php` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/category/vacances-theme/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/acces-facile-plage-commerces.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ados-vacances-famille.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/agencement-appartement-equipement.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/agreable-sejour-appartement-gout.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ambiance-cosy-cheminee-pieces.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ambiance-montagne-feu-cheminee.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ambiance-vacances-arrivee.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/amenagement-espace-jardin-terrasse.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/amoureux-de-la-nature-sport-piscine.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/aperitif-de-bienvenue-proprete-appartement-rez-de-jardin.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-charme-confortable-plages.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-confortable-vue-magnifique-baie.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-confortable-vue.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-equipe-plage.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-equipe-propre-residence-bord-de-mer.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-fonctionnel-marches.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-jardin-vue-mer-panoramique.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-moderne-coeur-ville-commerces.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-prestations-de-qualite-paris.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-residence-direct-plage-espagne.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-vis-parc.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-vue-enfants-proprietaire.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/appartement-vue-mer-monaco.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/avantages-campagne-centre-ville-grandes-villes.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ballades-maison-equipee.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/bel-appartement-mer-paradis-ile-propre-restaurant-village.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/bois-piscine-plages.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/chalet-gout-equipement.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/charmante-maison-maison-de-village-vue-calvi.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/colmar-alsace-location-superbe-appartement-vacances-centre-ville.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/conseiller-location-region-mer-montagne.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/couple-sejour-decouverte-liberte-ville-marrakech.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/felicitations-proprietaire-gite-amenagement-grange.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ferme-visite-commentaires-commerces-de-proximite-conseiller.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/gite-animal-de-compagnie-sejour-region-charme.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/gite-coeur-region.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/grande-piece-salon-salle-a-manger-cuisine-americaine.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/lieu-mer-plages.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/lieu-sejour-couple.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/location-bord-de-la-mer-vue-magnifique-terrasse-soleil.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/location-maison-maison-en-pierre-saint-malo-dinan.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/location-personnes-agees-lits-chambre-mezzanine-escalier-dangereux.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/mer-village-appartement-vue-jardin-proprietaire-ville.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/propre-mer-voiture-tranquillite-proprietaire-sejour-location.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/proprietaires-communication-nature-promenades-animaux-domestiques.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/villa-vue-mer.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://avis-vacances.abritel.fr:80/ville-decoration-confort-fonctionnel-cuisine-gentillesse-proprietaire.html` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/10/bilan-de-la-saison-dete-2008/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/10/proprietaires-comment-rentabiliser-au-mieux-sa-residence-secondaire/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/10/sejourner-en-chambre-dhotes/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/10/vacanciers-faut-il-etablir-un-contrat-de-location/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/11/comment-louer-sa-residence-secondaire-en-hors-saison/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2008/11/vacances-dhiver-au-soleil/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2009/04/optez-pour-des-vacances-detente/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2011/12/gite-tarn/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2011/12/joj-innsbruck/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2011/12/offres-fetes/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2011/12/villa-inde-panaji/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2012/01/station-courchevel/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2012/07/vacances-train/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/01/serre-chevalier/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/01/ville-sete/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/04/top10-sejour-espagne/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/06/stations-metros-originales/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/10/gagner-voyage-los-angeles-abritel/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/10/les-touristes-chinois-doivent-apprendre-les-bonnes-manieres/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2013/10/top-locations-marseille/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2014/06/thalys-vive-la-kids-connection/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - `http://blog.abritel.fr/2014/07/les-plus-belles-locations-lisbonne/` — HTTP 400: net::ERR_NAME_NOT_RESOLVED
  - … and 1289 more

## Confirmed Findings

No confirmed findings in this run. See `confirmed-findings.md`.

## Failed / Errored URLs

| URL | Scanner | Attempts | Error |
|---|---|---:|---|
| http://10ans.abritel.fr/accueil_2000.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr/interview.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/anniversaire-abritel.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/dates_abritel.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/depot-temoignages.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/index.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/jeu-abritel.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/newsletters/news-rappel-fin.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/newsletters/news-rappel.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://10ans.abritel.fr:80/temoignages-abritel.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://1andevacances.abritel.fr:80/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://1andevacances.abritel.fr:80/fans_fb/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://1andevacances.abritel.fr:80/fans_fb/fans_fb.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://1andevacances.abritel.fr:80/fans_fb/form.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://1andevacances.abritel.fr:80/index.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/logement/logement_alsace.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/villa.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/logement/logement_lorraine.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/category/infos-pratiques/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/logement/logement_corse.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/gite.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/wohnung.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/chalet.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/logement/logement_aquitaine.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/category/conseils-recommandations/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/bauernhof.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/wohnung-berg.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/category/evenements-manifestations/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://www2.abritel.fr/angebote/bungalow.php | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/category/vacances-theme/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/acces-facile-plage-commerces.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ados-vacances-famille.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/agencement-appartement-equipement.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/agreable-sejour-appartement-gout.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ambiance-cosy-cheminee-pieces.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ambiance-montagne-feu-cheminee.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ambiance-vacances-arrivee.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/amenagement-espace-jardin-terrasse.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/amoureux-de-la-nature-sport-piscine.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/aperitif-de-bienvenue-proprete-appartement-rez-de-jardin.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-charme-confortable-plages.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-confortable-vue-magnifique-baie.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-confortable-vue.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-equipe-plage.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-equipe-propre-residence-bord-de-mer.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-fonctionnel-marches.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-jardin-vue-mer-panoramique.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-moderne-coeur-ville-commerces.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-prestations-de-qualite-paris.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-residence-direct-plage-espagne.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-vis-parc.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-vue-enfants-proprietaire.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/appartement-vue-mer-monaco.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/avantages-campagne-centre-ville-grandes-villes.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ballades-maison-equipee.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/bel-appartement-mer-paradis-ile-propre-restaurant-village.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/bois-piscine-plages.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/chalet-gout-equipement.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/charmante-maison-maison-de-village-vue-calvi.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/colmar-alsace-location-superbe-appartement-vacances-centre-ville.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/conseiller-location-region-mer-montagne.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/couple-sejour-decouverte-liberte-ville-marrakech.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/felicitations-proprietaire-gite-amenagement-grange.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ferme-visite-commentaires-commerces-de-proximite-conseiller.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/gite-animal-de-compagnie-sejour-region-charme.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/gite-coeur-region.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/grande-piece-salon-salle-a-manger-cuisine-americaine.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/lieu-mer-plages.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/lieu-sejour-couple.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/location-bord-de-la-mer-vue-magnifique-terrasse-soleil.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/location-maison-maison-en-pierre-saint-malo-dinan.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/location-personnes-agees-lits-chambre-mezzanine-escalier-dangereux.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/mer-village-appartement-vue-jardin-proprietaire-ville.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/propre-mer-voiture-tranquillite-proprietaire-sejour-location.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/proprietaires-communication-nature-promenades-animaux-domestiques.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/villa-vue-mer.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://avis-vacances.abritel.fr:80/ville-decoration-confort-fonctionnel-cuisine-gentillesse-proprietaire.html | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/10/bilan-de-la-saison-dete-2008/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/10/proprietaires-comment-rentabiliser-au-mieux-sa-residence-secondaire/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/10/sejourner-en-chambre-dhotes/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/10/vacanciers-faut-il-etablir-un-contrat-de-location/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/11/comment-louer-sa-residence-secondaire-en-hors-saison/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2008/11/vacances-dhiver-au-soleil/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2009/04/optez-pour-des-vacances-detente/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2011/12/gite-tarn/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2011/12/joj-innsbruck/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2011/12/offres-fetes/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2011/12/villa-inde-panaji/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2012/01/station-courchevel/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2012/07/vacances-train/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/01/serre-chevalier/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/01/ville-sete/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/04/top10-sejour-espagne/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/06/stations-metros-originales/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/10/gagner-voyage-los-angeles-abritel/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/10/les-touristes-chinois-doivent-apprendre-les-bonnes-manieres/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2013/10/top-locations-marseille/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2014/06/thalys-vive-la-kids-connection/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |
| http://blog.abritel.fr/2014/07/les-plus-belles-locations-lisbonne/ | MSG Hunter | 1 | HTTP 400: net::ERR_NAME_NOT_RESOLVED |

… and 1289 more.

## Time-Budget Interrupted URLs

1 scanner/URL attempt(s) stopped by the time budget; those URLs remain untested:

- DOM Hunter: 674 submitted URL(s) not reached before the time budget stop

## Remaining Untested URLs

1490 URL(s) remain untested (see `hunter/state/remaining-urls.txt`):

- `http://10ans.abritel.fr/accueil_2000.php`
- `http://10ans.abritel.fr/interview.html`
- `http://10ans.abritel.fr:80/`
- `http://10ans.abritel.fr:80/anniversaire-abritel.php`
- `http://10ans.abritel.fr:80/dates_abritel.html`
- `http://10ans.abritel.fr:80/depot-temoignages.php`
- `http://10ans.abritel.fr:80/index.php`
- `http://10ans.abritel.fr:80/jeu-abritel.php`
- `http://10ans.abritel.fr:80/newsletters/news-rappel-fin.php`
- `http://10ans.abritel.fr:80/newsletters/news-rappel.php`
- `http://10ans.abritel.fr:80/temoignages-abritel.php`
- `http://1andevacances.abritel.fr:80/`
- `http://1andevacances.abritel.fr:80/fans_fb/`
- `http://1andevacances.abritel.fr:80/fans_fb/fans_fb.php`
- `http://1andevacances.abritel.fr:80/fans_fb/form.php`
- `http://1andevacances.abritel.fr:80/index.php`
- `http://www2.abritel.fr/logement/logement_alsace.php`
- `http://www2.abritel.fr/angebote/villa.php`
- `http://www2.abritel.fr/logement/logement_lorraine.php`
- `http://blog.abritel.fr/category/infos-pratiques/`
- `http://www2.abritel.fr/logement/logement_corse.php`
- `http://www2.abritel.fr/angebote/gite.php`
- `http://www2.abritel.fr/angebote/wohnung.php`
- `http://www2.abritel.fr/angebote/chalet.php`
- `http://www2.abritel.fr/logement/logement_aquitaine.php`
- `http://blog.abritel.fr/category/conseils-recommandations/`
- `http://www2.abritel.fr/angebote/bauernhof.php`
- `http://www2.abritel.fr/angebote/wohnung-berg.php`
- `http://blog.abritel.fr/category/evenements-manifestations/`
- `http://www2.abritel.fr/angebote/bungalow.php`
- `http://blog.abritel.fr/category/vacances-theme/`
- `http://avis-vacances.abritel.fr:80/acces-facile-plage-commerces.html`
- `http://avis-vacances.abritel.fr:80/ados-vacances-famille.html`
- `http://avis-vacances.abritel.fr:80/agencement-appartement-equipement.html`
- `http://avis-vacances.abritel.fr:80/agreable-sejour-appartement-gout.html`
- `http://avis-vacances.abritel.fr:80/ambiance-cosy-cheminee-pieces.html`
- `http://avis-vacances.abritel.fr:80/ambiance-montagne-feu-cheminee.html`
- `http://avis-vacances.abritel.fr:80/ambiance-vacances-arrivee.html`
- `http://avis-vacances.abritel.fr:80/amenagement-espace-jardin-terrasse.html`
- `http://avis-vacances.abritel.fr:80/amoureux-de-la-nature-sport-piscine.html`
- `http://avis-vacances.abritel.fr:80/aperitif-de-bienvenue-proprete-appartement-rez-de-jardin.html`
- `http://avis-vacances.abritel.fr:80/appartement-charme-confortable-plages.html`
- `http://avis-vacances.abritel.fr:80/appartement-confortable-vue-magnifique-baie.html`
- `http://avis-vacances.abritel.fr:80/appartement-confortable-vue.html`
- `http://avis-vacances.abritel.fr:80/appartement-equipe-plage.html`
- `http://avis-vacances.abritel.fr:80/appartement-equipe-propre-residence-bord-de-mer.html`
- `http://avis-vacances.abritel.fr:80/appartement-fonctionnel-marches.html`
- `http://avis-vacances.abritel.fr:80/appartement-jardin-vue-mer-panoramique.html`
- `http://avis-vacances.abritel.fr:80/appartement-moderne-coeur-ville-commerces.html`
- `http://avis-vacances.abritel.fr:80/appartement-prestations-de-qualite-paris.html`
- `http://avis-vacances.abritel.fr:80/appartement-residence-direct-plage-espagne.html`
- `http://avis-vacances.abritel.fr:80/appartement-vis-parc.html`
- `http://avis-vacances.abritel.fr:80/appartement-vue-enfants-proprietaire.html`
- `http://avis-vacances.abritel.fr:80/appartement-vue-mer-monaco.html`
- `http://avis-vacances.abritel.fr:80/avantages-campagne-centre-ville-grandes-villes.html`
- `http://avis-vacances.abritel.fr:80/ballades-maison-equipee.html`
- `http://avis-vacances.abritel.fr:80/bel-appartement-mer-paradis-ile-propre-restaurant-village.html`
- `http://avis-vacances.abritel.fr:80/bois-piscine-plages.html`
- `http://avis-vacances.abritel.fr:80/chalet-gout-equipement.html`
- `http://avis-vacances.abritel.fr:80/charmante-maison-maison-de-village-vue-calvi.html`
- `http://avis-vacances.abritel.fr:80/colmar-alsace-location-superbe-appartement-vacances-centre-ville.html`
- `http://avis-vacances.abritel.fr:80/conseiller-location-region-mer-montagne.html`
- `http://avis-vacances.abritel.fr:80/couple-sejour-decouverte-liberte-ville-marrakech.html`
- `http://avis-vacances.abritel.fr:80/felicitations-proprietaire-gite-amenagement-grange.html`
- `http://avis-vacances.abritel.fr:80/ferme-visite-commentaires-commerces-de-proximite-conseiller.html`
- `http://avis-vacances.abritel.fr:80/gite-animal-de-compagnie-sejour-region-charme.html`
- `http://avis-vacances.abritel.fr:80/gite-coeur-region.html`
- `http://avis-vacances.abritel.fr:80/grande-piece-salon-salle-a-manger-cuisine-americaine.html`
- `http://avis-vacances.abritel.fr:80/lieu-mer-plages.html`
- `http://avis-vacances.abritel.fr:80/lieu-sejour-couple.html`
- `http://avis-vacances.abritel.fr:80/location-bord-de-la-mer-vue-magnifique-terrasse-soleil.html`
- `http://avis-vacances.abritel.fr:80/location-maison-maison-en-pierre-saint-malo-dinan.html`
- `http://avis-vacances.abritel.fr:80/location-personnes-agees-lits-chambre-mezzanine-escalier-dangereux.html`
- `http://avis-vacances.abritel.fr:80/mer-village-appartement-vue-jardin-proprietaire-ville.html`
- `http://avis-vacances.abritel.fr:80/propre-mer-voiture-tranquillite-proprietaire-sejour-location.html`
- `http://avis-vacances.abritel.fr:80/proprietaires-communication-nature-promenades-animaux-domestiques.html`
- `http://avis-vacances.abritel.fr:80/villa-vue-mer.html`
- `http://avis-vacances.abritel.fr:80/ville-decoration-confort-fonctionnel-cuisine-gentillesse-proprietaire.html`
- `http://blog.abritel.fr/2008/10/bilan-de-la-saison-dete-2008/`
- `http://blog.abritel.fr/2008/10/proprietaires-comment-rentabiliser-au-mieux-sa-residence-secondaire/`
- `http://blog.abritel.fr/2008/10/sejourner-en-chambre-dhotes/`
- `http://blog.abritel.fr/2008/10/vacanciers-faut-il-etablir-un-contrat-de-location/`
- `http://blog.abritel.fr/2008/11/comment-louer-sa-residence-secondaire-en-hors-saison/`
- `http://blog.abritel.fr/2008/11/vacances-dhiver-au-soleil/`
- `http://blog.abritel.fr/2009/04/optez-pour-des-vacances-detente/`
- `http://blog.abritel.fr/2011/12/gite-tarn/`
- `http://blog.abritel.fr/2011/12/joj-innsbruck/`
- `http://blog.abritel.fr/2011/12/offres-fetes/`
- `http://blog.abritel.fr/2011/12/villa-inde-panaji/`
- `http://blog.abritel.fr/2012/01/station-courchevel/`
- `http://blog.abritel.fr/2012/07/vacances-train/`
- `http://blog.abritel.fr/2013/01/serre-chevalier/`
- `http://blog.abritel.fr/2013/01/ville-sete/`
- `http://blog.abritel.fr/2013/04/top10-sejour-espagne/`
- `http://blog.abritel.fr/2013/06/stations-metros-originales/`
- `http://blog.abritel.fr/2013/10/gagner-voyage-los-angeles-abritel/`
- `http://blog.abritel.fr/2013/10/les-touristes-chinois-doivent-apprendre-les-bonnes-manieres/`
- `http://blog.abritel.fr/2013/10/top-locations-marseille/`
- `http://blog.abritel.fr/2014/06/thalys-vive-la-kids-connection/`
- `http://blog.abritel.fr/2014/07/les-plus-belles-locations-lisbonne/`
- … and 1390 more

## Continuation

The 19547s time budget was reached with 1490 untested URL(s) remaining. The next scan window will resume from the remaining untested URLs.

