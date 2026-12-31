# msg hunter route event listener results

generated: 2026-12-31T09:23:10Z

- route blocks: 1469
- listener occurrences: 131
- unique listeners: 5
- saved routes (first loaded new/unique listeners): 4
- repeated-listener routes (not re-saved): 66
- routes with no message listeners: 1399

Each unique listener handler source is saved in full only at the first route that loaded it. Repeated occurrences are recorded by listener ID instead of saving the same handler source again.

## saved routes (first loaded new/unique listeners)

## route 17: https://aide.abritel.fr/500

- total unique event listeners: 2
- new unique listeners saved: 2
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-001
- total occurrences: 61
- unique routes: 61
- other unique routes loading this listener: 60
- event: message
- target: window
- form: addEventListener
- guard: none
- handler source:

```js
(n,...s)=>{(n=n||window.event).pageX||n.pageY||!n.clientX&&!n.clientY||(n.pageX=n.clientX+mt(),n.pageY=n.clientY+pt()),n.preventDefault||(n.preventDefault=function(){n.returnValue=!1}),n.stopPropagation||(n.stopPropagation=function(){n.cancelBubble=!0}),null==n.which&&(n.which=null!=n.charCode?n.charCode:n.keyCode),null==n.which&&null!=n.button&&(1&n.button?n.which=1:2&n.button?n.which=3:4&n.button?n.which=2:n.which=0),n.target||n.srcElement&&(n.target=n.srcElement),n.target&&3===n.target.nodeTy…
```

### listener 2

- unique listener: UL-002
- total occurrences: 56
- unique routes: 56
- other unique routes loading this listener: 55
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function() {
            if (null !== b) {
                var e = t.unstable_now();
                x = e + _;
                try {
                    b(!0, e) ? C.postMessage(null) : (y = !1, b = null);
                } catch (e) {
                    throw C.postMessage(null), e;
                }
            } else y = !1;
        }
```

## route 26: https://aide.abritel.fr/404

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-003
- total occurrences: 2
- unique routes: 2
- other unique routes loading this listener: 1
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(PfE){Sd.push(crQ);JK[WG()[X2(rEQ)].apply(null,[QC,JN,H8Q])](vEE);v7E[Bx(typeof S0()[QI(k2)],jG([],[][[]]))?S0()[QI(N2)](px,bUQ,Zl,WtQ):S0()[QI(U2)].call(null,SZQ,Cq,Id,rd)][Bx(typeof Wl()[Cx(f8Q)],jG([],[][[]]))?Wl()[Cx(A8Q)].call(null,WI,mz,rG,ER):Wl()[Cx(px)].call(null,EcQ,QC,WI,hcQ)]();fJQ(tG(tE,[cp(typeof Wl()[Cx(QC)],jG([],[][[]]))?Wl()[Cx(px)](Bl,zI,JW,nhQ):Wl()[Cx(q1)].apply(null,[hfQ,TI,Dl,XP]),zI,tq()[fx(Bl)](Kq,CL,lN),PfE[cp(typeof tq()[fx(VW)],'undefined')?tq()[fx(JG)].apply(…
```

## route 43: https://aide.abritel.fr/category/HomeAway_Payments

- total unique event listeners: 2
- new unique listeners saved: 1
- repeated listeners not re-saved: 1
- repeated listener IDs on this route: UL-001

### listener 1

- unique listener: UL-004
- total occurrences: 5
- unique routes: 5
- other unique routes loading this listener: 4
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(b){if(!b||!b.data||"object"!=typeof b.data||!Jg(b.data))return a.call(this,b)}
```

## route 1449: https://aide.abritel.fr/edap/elo/v1/event/homeaway/helpcenter

- total unique event listeners: 1
- new unique listeners saved: 1
- repeated listeners not re-saved: 0

### listener 1

- unique listener: UL-005
- total occurrences: 7
- unique routes: 7
- other unique routes loading this listener: 6
- event: message
- target: port.onmessage
- form: onmessage property
- guard: none
- handler source:

```js
function(KW8){jx.push(Mx8);Mt[qU()[fH(C4)](H88,Ms)](DD8);VG8[Pk()[MI(gb)](Tn8,qF,xD,d9)][S1()[xr(rA8)](Nb8,OE,lF,Js)]();CK8(sD(Zq,[IY(typeof S1()[xr(ZR)],Dp('',[][[]]))?S1()[xr(OT)](AQ8,Dx(Dx([])),gG,HH):S1()[xr(X88)](ML8,D9,gC,qG),cT,GU()[fT(Af)](mh,OR,qF,Fh),KW8[GU()[fT(Af)](MG,OR,qF,Fh)],qU()[fH(Gz)].apply(null,[Qg,Br]),KG8]));jx.pop();}
```

## repeated listener occurrences (not re-saved)

| Route | URL | Repeated listener IDs / note |
|---:|---|---|
| 18 | https://aide.abritel.fr/articles/Can-I-hide-a-negative-review | UL-001, UL-002 |
| 19 | https://aide.abritel.fr/articles/Carnet-d-accueil-mobile-En-tant-que-vacancier-comment-puis-je-acceder-a-ce-service | UL-001, UL-002 |
| 20 | https://aide.abritel.fr/articles/Comment-bloquer-des-dates-sur-mon-calendrier-pour-des-periodes-que-je-ne-loue-pas | UL-001, UL-002 |
| 21 | https://aide.abritel.fr/articles/Comment-creer-une-demande-de-paiement | UL-001, UL-002 |
| 22 | https://aide.abritel.fr/articles/Comment-la-TVA-est-elle-calculee-sur-le-site | UL-001, UL-002 |
| 23 | https://aide.abritel.fr/articles/Comment-modifier-une-reservation | UL-001, UL-002 |
| 24 | https://aide.abritel.fr/articles/Comment-puis-je-synchroniser-mon-calendrier-HomeAway-avec-un-autre-calendrier | UL-001, UL-002 |
| 25 | https://aide.abritel.fr/contact | UL-001, UL-002 |
| 27 | https://aide.abritel.fr/ | UL-001, UL-002 |
| 29 | https://aide.abritel.fr/category/Additional_Products_and_Upgrades | UL-001, UL-002 |
| 30 | https://aide.abritel.fr/category/Advertise_a_Property | UL-001, UL-002 |
| 31 | https://aide.abritel.fr/category/Alternative_Payment_Methods | UL-001, UL-002 |
| 37 | https://aide.abritel.fr/category/Communicating_with_an_Owner_PM | UL-001, UL-002 |
| 40 | https://aide.abritel.fr/category/Finding_and_Booking_a_Rental | UL-001, UL-002 |
| 42 | https://aide.abritel.fr/category/General_Content_Management | UL-001, UL-002 |
| 45 | https://aide.abritel.fr/category/Inbox | UL-001, UL-002 |
| 48 | https://aide.abritel.fr/category/Mobile | UL-001, UL-002 |
| 52 | https://aide.abritel.fr/category/Refunds | UL-001, UL-002 |
| 53 | https://aide.abritel.fr/category/World_Wide_Internet_Security_Threats | UL-001, UL-002 |
| 54 | https://aide.abritel.fr/category/Your_Favorites_Inquiries_and_Bookings | UL-001, UL-002 |
| 1408 | https://aide.abritel.fr/500.html | UL-001, UL-002 |
| 1409 | https://aide.abritel.fr/articles/404 | UL-003 |
| 1410 | https://aide.abritel.fr/articles/About-Extenuating-Circumstances-Policy | UL-001, UL-002 |
| 1411 | https://aide.abritel.fr/articles/Add-access-instructions-to-a-reservation | UL-001, UL-002 |
| 1412 | https://aide.abritel.fr/articles/Add-or-edit-a-value-added-tax-VAT-ID | UL-001, UL-002 |
| 1413 | https://aide.abritel.fr/articles/Add-or-update-your-property-registration-number | UL-001, UL-002 |
| 1414 | https://aide.abritel.fr/articles/Ajouter-un-guide-d-accueil-%C3%A0-votre-h%C3%A9bergement | UL-001, UL-002 |
| 1415 | https://aide.abritel.fr/articles/Comment-activer-ou-desactiver-l-alerte-SMS-AB | UL-001, UL-002 |
| 1416 | https://aide.abritel.fr/articles/Comment-ajouter-ou-modifier-la-protection-contre-les-dommages-sur-mon-annonce | UL-001, UL-002 |
| 1417 | https://aide.abritel.fr/articles/Comment-ajouter-ou-modifier-le-jour-d-arrivee-ou-de-depart | UL-001, UL-002 |
| 1418 | https://aide.abritel.fr/articles/Comment-annuler-une-reservation | UL-001, UL-002 |
| 1419 | https://aide.abritel.fr/articles/Comment-contacter-le-proprietaire-ou-le-gestionnaire-d-une-location | UL-001, UL-002 |
| 1420 | https://aide.abritel.fr/articles/Comment-deposer-une-appreciation-ab | UL-001, UL-004 |
| 1421 | https://aide.abritel.fr/articles/Comment-deposer-une-reclamation-relative-a-un-depot-de-garantie | UL-001, UL-002 |
| 1422 | https://aide.abritel.fr/articles/Comment-devenir-Membre-Premium | UL-001, UL-004 |
| 1423 | https://aide.abritel.fr/articles/Comment-faire-pour-accepter-une-demande-de-reservation | UL-001, UL-002 |
| 1424 | https://aide.abritel.fr/articles/Comment-gerer-mes-annonces-en-favoris-en-tant-que-vacancier | UL-001, UL-002 |
| 1425 | https://aide.abritel.fr/articles/Comment-modifier-mes-coordonnees | UL-001, UL-002 |
| 1426 | https://aide.abritel.fr/articles/Comment-payer-mon-abonnement-sur-Abritel-HomeAway | UL-001, UL-002 |
| 1427 | https://aide.abritel.fr/articles/Comment-puis-je-demander-une-copie-de-mes-donnees-personnelles | UL-001, UL-002 |
| 1428 | https://aide.abritel.fr/articles/Comment-puis-je-me-conformer-au-reglement-general-sur-la-protection-des-donnees-RGPD | UL-001, UL-002 |
| 1429 | https://aide.abritel.fr/articles/Comment-rembourser-un-paiement-sur-le-Gestionnaire-de-reservations | UL-001, UL-002 |
| 1430 | https://aide.abritel.fr/articles/Comment-sont-calcules-les-frais-de-reservation | UL-001, UL-002 |
| 1431 | https://aide.abritel.fr/articles/Delete-a-calendar-block | UL-001, UL-002 |
| 1432 | https://aide.abritel.fr/articles/Delete-your-account | UL-001, UL-002 |
| 1433 | https://aide.abritel.fr/articles/Edit-a-calendar-block | UL-001, UL-002 |
| 1434 | https://aide.abritel.fr/articles/Edit-a-property-welcome-guide | UL-001, UL-002 |
| 1435 | https://aide.abritel.fr/articles/En-France-quelles-sont-les-villes-ou-Abritel-HomeAway-se-charge-de-la-perception-et-du-versement-des-taxes | UL-001, UL-002 |
| 1436 | https://aide.abritel.fr/articles/Est-ce-que-les-paiements-en-ligne-sont-rembourses-automatiquement-aux-vacanciers | UL-001, UL-002 |
| 1437 | https://aide.abritel.fr/articles/Integrated-Property-Managers-Add-a-Cancellation-Policy-and-House-Rules | UL-001, UL-002 |
| 1438 | https://aide.abritel.fr/articles/Manage-promotions | UL-001, UL-002 |
| 1439 | https://aide.abritel.fr/articles/Qu-est-ce-que-Scratchpad | UL-001, UL-002 |
| 1440 | https://aide.abritel.fr/articles/Que-faire-si-je-ne-parviens-pas-a-contacter-le-proprietaire-une-fois-ma-reservation-effectuee | UL-001, UL-004 |
| 1441 | https://aide.abritel.fr/articles/Que-se-passe-t-il-si-je-dois-annuler-une-reservation-pour-une-raison-independante-de-ma-volonte | UL-001, UL-002 |
| 1442 | https://aide.abritel.fr/articles/Quelle-est-la-politique-en-vigueur-concernant-la-communication-des-adresses-des-proprietes | UL-001, UL-004 |
| 1443 | https://aide.abritel.fr/category/Privacy | UL-001, UL-002 |
| 1444 | https://aide.abritel.fr/category/Taxes | UL-001, UL-002 |
| 1445 | https://aide.abritel.fr/category/undefined/articles/Create-your-own-virtual-tour | UL-001, UL-002 |
| 1446 | https://aide.abritel.fr/category/undefined/articles/Partner-Cancellation-Fee-Policy | UL-001, UL-002 |
| 1447 | https://aide.abritel.fr/content/performances-et-outils-de-positionnement | UL-001, UL-002 |
| 1450 | https://aide.abritel.fr/edap/elo/v1/event/homeaway/is-help-center/help-center | UL-005 |
| 1451 | https://aide.abritel.fr/edap/elo/v1/event/homeaway/search.title | UL-005 |
| 1453 | https://aide.abritel.fr/edap/elo/v1/event/is-help-center/help-center | UL-005 |
| 1454 | https://aide.abritel.fr/edap/elo/v1/event/is-help-center/homeaway/helpcenter | UL-005 |
| 1455 | https://aide.abritel.fr/edap/elo/v1/event/is-help-center/search.title | UL-005 |
| 1456 | https://aide.abritel.fr/edap/elo/v1/event/search.title | UL-005 |

