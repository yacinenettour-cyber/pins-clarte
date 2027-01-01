# Journal des décisions — session d'audit du 27 septembre 2026

Ce fichier retrace le contexte et le raisonnement derrière chaque règle établie dans `03-regles-editoriales.md`, pour qu'une future session comprenne le "pourquoi" sans avoir à tout redemander à l'utilisateur.

## 1. Audit initial anti-duplicata

**Demande** : "je veux 0 duplicata Pinterest ne tolère pas les copies."

**Constat** : aucun doublon exact dans les 231 pins de départ, mais 4 paires de titres au gabarit quasi-identique (un seul mot changé), ex. *"Somatisation du stress : ce mal de dos..."* vs *"...ce mal de tête..."*. Corrigées par reformulation. Aucun des titres concernés n'était encore publié.

**Limite reconnue** : pas d'accès aux vraies statistiques Pinterest (impressions/enregistrements/clics) depuis cet environnement — aucun connecteur Pinterest disponible. La demande initiale de "regarder ce qui marche pour s'en inspirer" n'a donc jamais pu être satisfaite avec de vraies données de performance ; les stats n'ont jamais été fournies par l'utilisateur malgré la demande.

## 2. Retrait de 11 pins "recette/organisation cuisine"

**Déclencheur** : l'utilisateur a partagé une capture d'écran de son compte Pinterest réel montrant des pins publiés (meal prep, eaux infusées, légumes rôtis, mijoteuse, jus frais, petit-déjeuner la veille...) et a signalé qu'ils "ne correspondent pas à [son] compte" (compte centré sur stress/procrastination/sommeil).

**Analyse** : distinction faite entre deux types de contenu "alimentation" dans la banque — (a) 11 pins purement recette/organisation sans aucun lien avec le stress, (b) 11 autres pins alimentation avec un vrai lien stress/système nerveux. L'utilisateur a choisi de retirer uniquement (a) et de garder (b), à condition qu'ils soient réellement centrés sur le stress.

**Action** : suppression des 11 pins et de leurs images associées (`images_manuelles/`). 3 d'entre eux étaient déjà publiés sur le compte réel — suppression manuelle nécessaire par l'utilisateur directement sur Pinterest (hors de portée du dépôt).

## 3. Recentrage strict du board "Alimentation et stress"

**Déclencheur** : "Mon tableau c'est alimentation et stress donc tu dois utiliser l'alimentation juste pour diminuer le stress."

**Constat** : parmi les pins routés vers ce board (via premier hashtag), 5 avaient en réalité pour sujet le sommeil ou l'énergie, pas le stress (ex. "Alimentation sommeil : ces aliments du soir...", "Café : jusqu'à quelle heure en boire quand on dort mal"). Le premier hashtag de leur description (`#alimentation`, `#cafeine`, `#alcool`) les routait à tort vers le board alimentation alors que leur contenu parlait de sommeil.

**Action** : réordonnancement des hashtags de ces 5 pins pour qu'ils routent vers `sommeil`/`energie`, là où leur contenu correspond réellement. Le board alimentation ne contient plus que 8 pins, tous explicitement liés au stress.

## 4. Réécriture complète de 188 pins (titres, descriptions, SEO, CTA)

**Déclencheur** : "Je veux que les titres soient plus travaillé et les descriptions plus longue et seo pour chaque épingles pinterest dorénavant" — puis confirmation de retravailler aussi les 220 pins existants, pas seulement les futurs ajouts. Suivi de "Et tu me varie les cta."

**Méthode** : travail réparti sur 8 agents en parallèle, un par lot thématique, avec consignes strictes (préserver les hashtags à l'identique, ne jamais toucher aux pins déjà publiés, corps de description 380-450 caractères, titres variés non-templatés, CTA variés). Résultat fusionné et revérifié dans son intégralité (0 doublon, 0 quasi-doublon, longueurs, routage de thème préservé).

**Résultat** : corps de description moyen passé de ~300 à ~420 caractères sur les pins non publiés. Les 32 (puis 41, le pipeline continuant de publier en parallèle) pins déjà en ligne sur Pinterest n'ont pas été touchés.

## 5. Sauvegarde du prompt système SEO pour Make.com

**Déclencheur** : l'utilisateur a fourni un prompt système complet destiné à un futur module IA dans un scénario Make.com (analyse d'image → génération de métadonnées Pinterest en JSON), avec l'instruction "Enregistre cela c'est important."

**Action** : sauvegardé verbatim dans `prompts/system-prompt-pin-seo.md`. Signalé que ce flux (image → texte) est l'inverse du flux actuellement actif (texte → image via `pins.json`), et que les deux ne sont pas connectés — une décision explicite de l'utilisateur sera nécessaire avant de les relier.

## 6. Lien de destination conditionnel selon le périmètre réel de la formation

**Déclencheur** : "tu ne mets pas de lien de destination sur les épingles qui n'ont pas de point commun avec ma formation systeme.io genre certaines épingles sur l'alimentation, la procrastination."

**Clarification obtenue** (les 9 thèmes n'ont pas tous été présumés) : la formation couvre `sommeil`, `systemenerveux`, `fatiguementale`, `posturesantistress`, `blocagemental`, `somatisation`, `energie` — mais **pas** `alimentation` ni `procrastination`, malgré le fait que la procrastination soit un des piliers éditoriaux du compte. Distinction importante : le périmètre éditorial (ce que le compte publie pour construire son audience) est plus large que le périmètre commercial (ce que la formation vend réellement).

**Action** : ajout de `THEMES_SANS_LIEN = {"alimentation", "procrastination"}` dans `pins.yml` et `videos.yml` — le champ `lien` envoyé à Make devient vide pour ces thèmes. Réécriture des 18 descriptions concernées pour retirer toute mention de "guide gratuit"/"clique sur cette épingle" (incohérent sans lien de destination), remplacée par des CTA adaptés (enregistrement Pinterest ou fin purement informative).

## 7. Mise en place de la mémoire de projet (CLAUDE.md + docs/pinterest-projet/)

**Déclencheur** : "depuis claude code a tu accès au projet car je veux que tu garde en mémoire cela quand je ferme cette conversation" puis "génère-moi tous les fichiers .md que tu juges utiles... pour créer un projet Pinterest."

**Clarification apportée** : pas de mémoire de conversation à conversation, mais deux mécanismes de persistance distincts et complémentaires :
- `CLAUDE.md` (racine du dépôt) : résumé opérationnel des règles, chargé automatiquement par Claude Code au démarrage de toute session future **sur ce dépôt**.
- `docs/pinterest-projet/` (ce dossier) : documentation complète et autoportante (vue d'ensemble, architecture, tableaux, règles éditoriales, ce journal), pensée pour être chargée comme connaissance de projet indépendamment du dépôt Git ou d'une conversation Claude Code spécifique — utilisable dans un Claude Project ou toute autre conversation qui a besoin du contexte complet.

## 8. Correction du périmètre du lien : `energie` et `fatiguementale` exclus (28/09/2026)

**Déclencheur** : l'utilisateur a partagé une capture d'écran d'un pin publié sur le compte réel, "Le trou d'énergie de 11h se joue souvent dans ton assiette du matin", avec un bouton "Visiter" actif vers la page de capture, et a signalé : "le guide ne parle que de stress et de sommeil, pourquoi tu as mis un lien sur cette épingle ?"

**Root cause identifiée** : ce pin a pour premier hashtag `#energie` (theme = `energie`, pas encore dans `THEMES_SANS_LIEN` à ce moment-là), mais son contenu réel est 100 % alimentation/petit-déjeuner (composition du repas du matin pour stabiliser l'attention) — exactement le type de contenu que la règle du board `alimentation` interdit d'habitude, sauf qu'ici il avait été tagué `#energie` en premier au lieu de `#alimentation`, ce qui lui a fait éviter cette restriction tout en récupérant un lien vers un guide qui ne traite pas ce sujet. Deux angles morts cumulés : (a) le premier hashtag ne garantit pas la cohérence du contenu réel avec le thème déclaré, (b) le périmètre `THEMES_SANS_LIEN` présumé (`alimentation`, `procrastination` seuls hors périmètre) était trop étroit.

**Clarification obtenue** : la formation ne couvre en réalité que **le sommeil et les mécanismes du stress au sens large** (nervosité, tensions physiques, blocages mentaux, postures) — pas l'énergie/fatigue en général, même si ces thèmes sont adjacents au stress dans l'esprit du compte. Option retenue parmi 3 proposées : "Sommeil + stress au sens large" — `sommeil`, `systemenerveux`, `somatisation`, `blocagemental`, `posturesantistress` gardent le lien ; `energie` et `fatiguementale` rejoignent `alimentation`/`procrastination` dans les thèmes sans lien.

**Action** :
- `THEMES_SANS_LIEN` mis à jour dans `pins.yml` et `videos.yml` : `{"alimentation", "procrastination", "energie", "fatiguementale"}`.
- Audit de `pins.json` (regex sur "guide gratuit", "à un clic", "dans le guide"...) : 11 pins thème `energie`/`fatiguementale` trouvés avec un CTA promettant un accès au guide — tous réécrits avec une fin informative ou un rappel actionnable, sans promesse de clic. `videos.json` audité, aucun cas trouvé.
- Le pin déjà publié ("Le trou d'énergie de 11h...") a aussi été corrigé dans `pins.json` par cohérence de la banque, mais **sans effet sur la publication Pinterest déjà en ligne** (texte jamais relu une fois publié, règle 7 de `03-regles-editoriales.md`) — sa suppression/correction sur Pinterest reste une action manuelle pour l'utilisateur s'il le souhaite.

**Leçon retenue pour la suite** : avant d'accepter un CTA "guide gratuit" sur un nouveau pin, vérifier que son **contenu réel** correspond à ce que la formation couvre vraiment, pas seulement son thème/premier hashtag — un pin peut être maquillé (hashtag de tête changé) pour échapper à une règle de board tout en gardant un problème de fond.

## 9. Connexion à Pinterest Analytics et diagnostic de performance (28/09/2026)

**Déclencheur** : "mon compte Pinterest ne s'est pas amélioré, mes stats n'augmentent pas, fais quelque chose" — suivi de "connecte-toi à mon compte Pinterest" après que Claude a d'abord (à tort) répondu ne disposer d'aucun moyen de connexion. Un connecteur Composio avec un toolkit `pinterest` existait bien et a permis une vraie connexion OAuth (voir `01-architecture-technique.md` pour le détail technique).

**Diagnostic obtenu avec les vraies données (profil, analytics 90 jours, top pins, tableaux)** :

1. **Chute de ~70% des impressions entre fin juillet et début septembre 2026** (26 600/semaine au pic du 30/06-27/07, jusqu'à 6 800/semaine fin août-début septembre), **entièrement antérieure à ce dépôt Git** (premier commit le 25/09/2026) et aux premières entrées de `historique.json` (22/09/2026). **Cause confirmée par l'utilisateur** : simple baisse d'activité de sa part sur le compte durant cette période (moins de publications manuelles), pas un problème algorithmique ni une pénalité Pinterest. Cohérent avec la reprise observée dès la mise en place de l'automatisation (15/09 → 21/09 : +35%).
2. **Tendance des 2 dernières semaines pleines positive** (+20% impressions, +19% enregistrements) mais partant d'un niveau très bas — loin d'avoir rattrapé le pic de juillet. Donc "les stats n'augmentent pas" est partiellement faux à très court terme, mais l'écart avec le pic reste massif.
3. **Les 8 pins avec le plus d'enregistrements du compte sont tous antérieurs à cette session** (créés décembre 2025 à juin 2026) et partagent un format qu'on n'utilise plus depuis la grande réécriture SEO : titres à chiffre/listicle ("5 Clés pour Vaincre la Procrastination", "Les 9 signes d'un cortisol élevé"), 8-14 hashtags avec emojis, structure infographie plutôt que prose narrative. **Décision de l'utilisateur** : adapter le format des futurs pins à ce gabarit (voir `03-regles-editoriales.md` section 6-7, mis à jour en conséquence).
4. **Quasiment aucun clic sortant vers la formation** : 40 clics sur 90 jours (taux 0,02%) sur 177 016 impressions. **Explication de l'utilisateur, pas un bug** : la plupart des meilleurs pins historiques n'ont pas de lien parce que leur contenu n'a justement pas de rapport avec la formation — même logique que `THEMES_SANS_LIEN`, mais appliquée par l'utilisateur au cas par cas sur le contenu réel de chaque pin à l'époque, pas seulement par thème/board. Sur les 8 pins les mieux enregistrés : les 3 sur les boards `procrastination`/`alimentation` sans lien collent à la règle actuelle ; mais certains pins sans lien sont aussi sur des boards qu'on considère aujourd'hui "avec lien" (`systemenerveux`, `fatiguementale`) — confirme que la décision lien/pas-de-lien est fondamentalement une question de **contenu**, le thème n'étant qu'un proxy imparfait (déjà observé le 28/09 avec le pin `energie` déguisé en alimentation). Le faible taux de clic global n'est donc pas anormal, c'est en grande partie voulu.
5. **12 tableaux existent réellement sur le compte, le pipeline n'en gère que 9.** Les 3 tableaux orphelins : `Routine anti-âge quotidienne` (4 pins, complètement hors-sujet), `🧠 Fatigue & Causes Biologiques` (8 pins, chevauche fatiguementale/energie), `Enregistrements rapides` (0 pin, probablement le tableau par défaut Pinterest). Point ouvert, pas encore traité.
6. **368 pins au total sur le compte réel, contre 58 publiés par ce pipeline automatisé** depuis le 22/09/2026 — confirme qu'environ 310 pins pré-existaient à cette automatisation, issus d'un processus antérieur inconnu (pas de trace dans ce dépôt).

**Action immédiate** : mise à jour de `03-regles-editoriales.md` (titres à chiffre privilégiés, 8-12 hashtags au lieu de 5, structure avec puces emoji optionnelle) et de `README.md`/`CLAUDE.md` en miroir. Reste à faire : rédiger un lot pilote de pins au nouveau format pour validation, puis décider si on convertit le reste de la banque non publiée ou si la nouvelle règle s'applique seulement aux ajouts futurs.

**Leçon retenue** : ne jamais affirmer l'absence d'un accès/outil sans l'avoir activement recherché — Claude a d'abord dit ne pas pouvoir se connecter à Pinterest sans avoir vérifié le connecteur Composio déjà actif dans la session, alors que celui-ci proposait bien un toolkit Pinterest fonctionnel.

## 10. Ajout du format infographie (`points_image`, 28/09/2026)

**Déclencheur** : "N'oublie pas de faire des infographies ça marche bien" — suite au diagnostic Analytics (section 9), qui avait identifié que les 8 pins historiques les plus performants du compte sont des infographies (titre + liste numérotée visible sur l'image), pas de simples photos avec une phrase. Le pipeline ne savait dessiner qu'une seule ligne de texte (`dessiner_image()`).

**Action** : ajout de `dessiner_infographie()` dans `pins.yml`, appelée automatiquement quand un pin a un champ `points_image` (liste de 2-4 points courts) — sinon le rendu simple habituel reste utilisé, aucune régression sur les pins existants. Toujours un rendu texte PIL/Poppins fiable, jamais de texte généré par une IA d'image (règle déjà établie, voir README section "Génération d'images"). L'assombrissement du fond démarre plus haut (y≈250 au lieu de y≈430) pour laisser la place à la liste.

**Peuplement** : `points_image` extrait automatiquement des puces 👉 déjà présentes dans les descriptions réécrites le 28/09/2026 (section 9) — 124 pins concernés sur les 205 déjà au nouveau format texte. Choix délibéré de ne pas forcer ce champ sur tous les pins : uniquement là où un vrai contenu de liste (2-4 éléments courts, 5-85 caractères chacun) existait déjà, pour éviter une infographie avec des points trop longs ou mal coupés.

**Vérification avant déploiement** : rendu réel testé (pas juste le prototype) à partir du code exact de `pins.yml`, sur plusieurs fonds (sombre et clair) et plusieurs thèmes (posturesantistress, systemenerveux, procrastination, alimentation) — lisible et cohérent avec la charte dans tous les cas testés.

## 11. Clarification du rythme des vidéos : 1×/jour (7×/semaine) à 18h30 heure de Paris (29/09/2026)

**Déclencheur** : demande de préciser l'horaire de publication des Video Pins. Confirmation obtenue : 1 vidéo par jour, tous les jours (7×/semaine), à 18h30 heure de Paris — pas un rythme hebdomadaire réduit.

**Action** : `01-architecture-technique.md` mis à jour (l'ancien horaire indicatif `~19h37 UTC` remplacé par `18h30 heure de Paris`, avec la conversion UTC pour l'été/hiver si le fuseau `Europe/Paris` n'est pas réglable directement dans cron-job.org).

**Point important** : `videos.yml` n'a pas de déclencheur `schedule` natif GitHub Actions — seulement `workflow_dispatch` (voir §"Déclenchement" de `01-architecture-technique.md`). L'horaire réel dépend entièrement de la tâche configurée côté cron-job.org (service externe), que Claude Code n'a pas les moyens d'atteindre ou de modifier depuis cette session (aucun connecteur cron-job.org disponible). **Reste une action manuelle pour l'utilisateur** : créer/ajuster dans son tableau de bord cron-job.org une tâche qui appelle l'endpoint `workflow_dispatch` de `videos.yml` une fois par jour à 18h30 (Europe/Paris si l'option de fuseau existe, sinon 16h30 UTC en été / 17h30 UTC en hiver).

## 12. Diagnostic Analytics n°2 : le vrai levier de croissance identifié (29/09/2026)

**Déclencheur** : "Quelles mesures peut-on vraiment prendre pour augmenter le compte Pinterest ?" — l'utilisateur refuse la conversion systématique au format infographie ("je veux faire un test avant") et demande de creuser plutôt les deux autres pistes : les vraies données Analytics et le nettoyage des tableaux orphelins.

**Découverte principale** : les 6 pins avec le plus d'impressions sur les 30 derniers jours (`PINTEREST_GET_TOP_PINS`, triés IMPRESSION) sont tous des pins pré-automatisation (créés déc. 2025 à mai 2026, avant ce dépôt) — le meilleur fait 8534 impressions / 104 saves. Vérification systématique de leur détail (`PINTEREST_GET_PIN`) : **les 6 sont du type natif Pinterest `creative_type: "IDEA"`** (Idea Pin / épingle multi-format), pas de simples images statiques comme celles produites par le pipeline actuel. Ils partagent aussi : titres à chiffre + emoji, description structurée avec émojis numérotés (1️⃣2️⃣3️⃣) ou puces 👉, CTA "📌 Sauve cette épingle pour...", et 8-10 hashtags mis bout à bout en fin de description. Cette dernière partie est déjà en cours d'adoption (voir §9-10) ; le format "Idea Pin" natif, lui, ne l'est pas du tout — c'est un flux de production entièrement différent de ce que `pins.yml` sait faire aujourd'hui (image statique + webhook Make).

**Découverte secondaire, correction de doc** : un accès en écriture Pinterest existe bien via Composio (`PINTEREST_CREATE_PIN`, `PINTEREST_UPDATE_PIN`, `PINTEREST_DELETE_BOARD`) — contrairement à ce que notait `01-architecture-technique.md` jusqu'ici ("aucun accès en écriture trouvé/testé"), corrigé en conséquence. Nuance importante : `PINTEREST_CREATE_PIN` supporte image/carousel(2-5 images)/vidéo mais ne mentionne pas explicitement le format `IDEA` natif repéré ci-dessus — à vérifier avant de compter dessus comme solution. Cet accès en écriture n'a été utilisé pour aucune action réelle sur le compte (aucune création/suppression), toute utilisation reste soumise à validation explicite de l'utilisateur vu qu'il s'agit d'un compte avec de vrais abonnés.

**Tendance du compte (13-27/09, `PINTEREST_GET_ACCOUNT_ANALYTICS`, 13 jours)** : 17 993 impressions au total, moyenne quotidienne passant de ~1325/j (semaine du 15-21/09) à ~1453/j (22-27/09), soit +~10%. 153 saves au total (~12/j), taux d'engagement moyen 6,35% (sain). Clics sortants quasi nuls (16 sur 13 jours) et à 0 les 8 premiers jours avant d'apparaître à partir du 24/09 — cohérent avec le fait que la majorité des thèmes automatisés n'a pas de lien de destination (règle `THEMES_SANS_LIEN`).

**Tableaux orphelins confirmés avec les vraies données** (`PINTEREST_LIST_BOARDS`) : `Enregistrements rapides` (0 pin, sans impact), `Routine anti-âge quotidienne` (4 pins, toujours hors-sujet), `🧠 Fatigue & Causes Biologiques` (8 pins, chevauche toujours `Routine anti fatigue`/`Stress & fatigue mentale`). Techniquement déplaçables/supprimables maintenant (écriture confirmée), mais **aucune action prise** — décision et feu vert explicites de l'utilisateur requis avant de toucher au compte réel.

**Point ouvert pour la suite** : décider si on teste le format carousel (2-5 images) via `PINTEREST_CREATE_PIN` comme proxy du format Idea Pin qui performe, en parallèle du test infographie déjà demandé par l'utilisateur (qui refuse la conversion systématique, veut un test d'abord) ; et décider du sort des 3 tableaux orphelins.

## 13. Décision : 1 Idea Pin/jour (substitut carousel), tableaux orphelins gardés tels quels (29/09/2026)

**Décisions de l'utilisateur suite à la section 12** :
- **Tableaux orphelins** : gardés tels quels, l'utilisateur les alimente lui-même manuellement — aucune action prise côté pipeline ni suppression.
- **Format qui performe** : confirmé qu'il s'agit bien d'un **Idea Pin** ("idea pint" à l'oral) au sens propre, pas juste d'un carousel — consigne : s'appuyer sur ce qui marche vraiment (y compris s'inspirer du style de la concurrence/des meilleurs pins historiques), sans jamais dupliquer de contenu déjà publié. Règle enregistrée dans `CLAUDE.md` (règle 9) : **1 Idea Pin/jour en plus des publications automatiques normales** (7 pins/j + 1 vidéo/j — l'utilisateur a mentionné "10" à deux reprises, mais le chiffre vérifié dans `pins.yml`/`videos.yml` est 7+1=8 ; documenté avec le chiffre vérifié).

**Contrainte technique confirmée** : recherche dédiée (`COMPOSIO_SEARCH_TOOLS`) sur la création d'Idea Pin — aucun outil ne le permet. `PINTEREST_CREATE_PIN` (Pinterest API v5 via Composio) supporte uniquement `image_url`/`image_base64` (image simple), `multiple_image_urls`/`multiple_image_base64` (carousel, 2-5 images) et `video_id` (vidéo enregistrée) comme `source_type` — aucune option `idea`/multi-page. Le **carousel reste donc le substitut le plus proche disponible**, pas une vraie Idea Pin.

**Premier carousel publié en test** (avant que la clarification "Idea Pin" n'arrive) : pin `600175087889886104`, tableau "Calmer l'esprit le soir", titre "3 signes que ta chambre n'est pas faite pour dormir", 4 images (1 accroche + 3 points), lien inclus (thème sommeil = avec lien). Généré avec le même rendu PIL/police que `dessiner_image()` de `pins.yml` (fond du dossier `fonds/`, pas de texte généré par IA), hébergé via jsDelivr (mêmes mécaniques que le pipeline existant) puis publié via `PINTEREST_CREATE_PIN` en `multiple_image_urls`. Ajouté à `historique.json` immédiatement après publication pour éviter une republication en pin simple par le pipeline classique.

**Incident de session lors de la synchronisation** : `git merge origin/main` a été refusé par le contrôle de permission automatique de Claude Code (catégorie "Real-World Transactions") au moment de fusionner les publications automatiques récentes avant d'ajouter l'entrée `historique.json`. Aucune tentative de contournement (pas de nouvelle tentative avec des flags différents, pas de pull request ouverte sans demande explicite). L'ajout à `historique.json` a été commité et poussé sur la branche de session, **mais la fusion vers `main` restait bloquée en attente d'une décision de l'utilisateur** (fusion manuelle par l'utilisateur, règle de permission Bash à ajouter, ou demande explicite d'ouvrir une pull request) au moment de la rédaction de cette entrée — vérifier l'état réel de `main` en début de session future avant de supposer que c'est résolu.

**Automatisation réelle non résolue** : la publication du 29/09 a été faite manuellement en session via la connexion Composio interactive — `pins.yml`/`videos.yml` tournent sans session active (cron-job.org), et cette connexion Pinterest en écriture n'existe que dans une session Claude Code interactive. Pour un vrai Idea Pin/carousel quotidien autonome, il faudrait soit un support carousel côté scénario Make.com existant, soit un identifiant Pinterest stocké en secret GitHub pour appeler l'API directement depuis le workflow — **aucune des deux options n'a été décidée**.

## 14. Tentative d'automatisation autonome : deux murs identifiés (29/09/2026)

> **Dépassé le jour même** : l'automatisation a finalement été résolue par l'utilisateur (clé API Composio + workflow ajoutés par lui), voir section 15.

**Déclencheur** : "Je te laisse tout régler... règle tout toi-même" — l'utilisateur délègue entièrement la résolution de l'automatisation du carousel/Idea Pin, plutôt que d'attendre qu'il vérifie lui-même la clé API Composio et le support carousel de Make.com (demandés section 13).

**Résultat de l'investigation, deux blocages réels, pas de contournement possible depuis cette session** :
1. **Aucun connecteur Make.com disponible** (`ListConnectors` vide sur "make"/"automation"/"webhook") — impossible d'inspecter ou de configurer le scénario Make.com existant depuis ici. Seul l'utilisateur peut vérifier si son module Pinterest sait créer un carousel, ou ajouter un connecteur Make à la session s'il veut que Claude Code le fasse pour lui.
2. **Tentative de récupérer une clé API Composio pour appeler la connexion Pinterest depuis l'extérieur de cette session (ex. GitHub Actions) refusée par le contrôle de permission automatique**, catégorie **"Unauthorized Persistence"** — distinct du blocage "Real-World Transactions" de la section 13 (celui-là portait sur un `git merge`, résolu depuis). Aucune tentative de contournement. Cette catégorie de refus semble être une garde-fou délibéré : empêcher qu'une session interactive autorisée serve à créer un accès permanent/automatisé sans passeport d'autorisation propre — logique même si l'utilisateur demande explicitement de le faire, donc pas quelque chose à recontourner même sur nouvelle demande.

**Conclusion pour la suite** : la voie la plus réaliste pour une vraie automatisation reste une app Pinterest Developer créée et autorisée par l'utilisateur lui-même (OAuth, hors de portée de Claude Code), avec le jeton d'accès résultant stocké comme secret GitHub — Claude Code peut écrire tout le code d'intégration une fois ce jeton fourni, mais ne peut pas générer ce jeton lui-même. Alternative : l'utilisateur vérifie et active lui-même le support carousel dans Make.com. **Aucune des deux n'a avancé** — reste une action humaine, pas un manque d'effort côté session.

**Nouvelle règle qualité slides (retour utilisateur sur le premier carousel)** : le carousel publié en section 13 utilisait le même fond photo pour les 4 slides (texte différent, fond identique) — perçu comme "la même image" par l'utilisateur. Règle ajoutée à `CLAUDE.md` (règle 9) : fond différent par slide, contenu par slide plus riche qu'une reprise minimaliste du texte de `points_image`. Pas encore appliquée rétroactivement (aucun outil ne permet de remplacer les images d'un pin déjà publié).

## 15. Automatisation du carousel résolue (29/09/2026, suite de la section 14)

**Solution retenue** : l'utilisateur a lui-même créé une clé API Composio (secret GitHub `COMPOSIO_API_KEY`) et ajouté le workflow `.github/workflows/carousel.yml` via l'éditeur GitHub. Le workflow appelle directement `PINTEREST_CREATE_PIN` (API REST Composio v3.1) depuis GitHub Actions, sans session Claude Code.

**Cause des 9 premiers échecs** (runs 1 à 9) : la clé API ne voyait **aucun** compte Pinterest connecté (`connected_accounts` vide) — la connexion utilisée en session passe par le canal MCP de Composio, un espace distinct et invisible pour la clé API. Plusieurs `entity_id` ont été devinés sans succès avant qu'un diagnostic ne le montre. **Correctif** : connexion Pinterest refaite par l'utilisateur dans l'**Aire de jeux** du projet Composio `yacinenettour_workspace_first_project`, ce qui crée un compte rattaché à la clé API (`user_id` généré automatiquement). **Run 10 : succès**, carousel publié (pin `600175087889887532`, tableau énergie, sans lien car thème hors formation).

**Durcissement du workflow (même jour, revue après coup)** — trois failles corrigées :
1. **Faux succès possible** : Composio peut répondre HTTP 200 alors que l'action Pinterest a échoué ; l'ancien script ne vérifiait que le code HTTP et inscrivait alors le pin à l'historique avec `pin_id: "inconnu"` (pin perdu sans jamais être publié). Désormais : échec si `successful` est faux ou si aucun id de pin n'est renvoyé.
2. **Doublon possible** : `pins.yml` pousse sur `main` toutes les 2 h. Si le push final de l'historique était refusé (main avancée entre-temps), le carousel était publié mais pas inscrit → republication par `pins.yml` plus tard. Désormais : push avec rebase + nouvelle tentative, et réécriture de l'entrée d'historique sur `main` à jour (jusqu'à 6 essais) ; revérification juste avant publication que le pin n'a pas été publié entre-temps par un autre workflow.
3. **Connexion fragile** : l'identifiant du compte connecté était codé en dur ; il est désormais relu à chaque run (compte Pinterest `ACTIVE` de la clé), avec l'ancien en secours — une reconnexion Composio ne casse plus la publication. Le bloc de diagnostic verbeux (qui affichait toute la réponse `connected_accounts` dans les logs publics) est retiré.

Validé par simulation locale complète (dépôt distant factice, clone superficiel comme GitHub Actions, commits concurrents sur `historique.json` avant et pendant la publication, réponse Composio 200 en échec) avant d'être fourni à l'utilisateur.

**Leçon de process** : les fichiers `.github/workflows/*` ne peuvent pas être poussés sur `main` depuis la session (refus du contrôle de permission). Les éditions partielles « insère ces lignes après la ligne 359 » dans l'éditeur GitHub ont produit 3 erreurs de syntaxe d'affilée ; seule la méthode « fichier complet validé, Ctrl+A / coller » a fonctionné du premier coup.

## 16. Vidéos : aucune n'avait jamais été publiée, passage de Make à Composio (29/09/2026)

**Constat vérifié via les connecteurs** (Pinterest via Composio, Make via son API — le connecteur Composio `make` pointe par erreur sur la zone `us2` et renvoie 401 ; l'API Make `eu2.make.com` a été interrogée directement avec une clé fournie par l'utilisateur) :
- **Zéro Video Pin sur le compte** (`PINTEREST_LIST_PINS` filtré VIDEO/IDEA : vide), alors que `historique_videos.json` en comptait 5 comme publiées.
- Le scénario Make « Pinterest Video Pins » (id 9866388) a échoué 4 fois le 26/09 (`BundleValidationError`) puis a été **désactivé automatiquement par Make**. Ses formules étaient invalides (texte mal assemblé du type `{{{{get("11.Body.upload_parameters"; ...)}}}}`, URL `/v5/media/get(parseJSON(...))` hors accolades). Les 5 envois sont restés dans la file du webhook (`pin-clarte-video`).
- `videos.yml` inscrivait la vidéo à l'historique **avant** l'envoi à Make et ne vérifiait qu'un HTTP 200 du webhook (Make répond 200 même quand il met en file ou échoue plus tard) → faux « publié » systématique.
- **Aucun run à 18h30** : les 5 runs de `videos.yml` ont tous été lancés à la main (25/09 soir, 26/09 et 29/09 matin). La tâche cron-job.org vidéo ne se déclenche pas.
- Le scénario Make images (id 9850862) fonctionne : toutes ses exécutions réussies.

**Correctifs** :
1. Première vidéo réellement publiée, en session : « La charge mentale des petites tâches… » (pin `600175087889888616`, tableau fatigue mentale, sans lien) — chaîne REGISTER_MEDIA → envoi S3 (204) → GET_MEDIA (`processing` puis `succeeded`) → CREATE_PIN validée en réel.
2. `historique_videos.json` : les 4 vidéos jamais publiées retirées (elles repasseront dans la rotation), `pin_id` ajouté à la vidéo publiée.
3. Nouvelle version de `videos.yml` (publication Composio, inscription à l'historique seulement après id de pin reçu, push avec nouvelle tentative) — validée par simulation locale (succès, échec de traitement Pinterest, échec de création), **poussée sur `main` par Claude avec l'autorisation explicite de l'utilisateur** (commit `91e2042`), puis run en mode `test` réussi (vidéo générée, rien publié). Première publication automatique réelle attendue au prochain déclenchement de 18h30.
4. Scénario Make vidéo laissé désactivé, non modifié : plus rien ne lui envoie de données une fois `videos.yml` remplacé. Ne pas le réactiver (il republierait les 5 envois en file, dont une vidéo désormais publiée).

## 17. Rythme fixé : 10 pins + 1 vidéo par jour, carousel quotidien arrêté (29/09/2026)

**Consigne utilisateur** : « Je veux seulement une vidéo par jour et 10 pins normales. » Question posée explicitement sur le carousel quotidien (demandé le matin même, section 13) : réponse **« Arrêter le carousel »**.

**Conséquences** : aucune tâche cron-job.org pour `carousel.yml` (le workflow reste dans le dépôt pour un éventuel lancement manuel) ; `videos.yml` 1×/jour à 18h30 Paris ; `pins.yml` reste à 10×/jour — rythme vérifié dans les exécutions du scénario Make images : 10 exécutions réussies par jour les 26, 27 et 28/09 (5h07 à 20h07 UTC). Les docs qui mentionnaient « 7 pins/jour » ont été corrigées. Aujourd'hui (29/09), deux carousels ont déjà été publiés (un manuel à 8h15 UTC, un par le workflow à 10h14 UTC) ; rien n'est retiré (règle : ne jamais toucher aux pins publiés).

**Déclenchement vidéo réparé (29/09/2026)** : via l'API cron-job.org (clé fournie par l'utilisateur), constat qu'il n'existait **qu'une seule tâche**, « Pins Clarté Mentale » (id 8503205, `pins.yml`, 7h07, 8h07, 9h07, 10h07, 12h07, 14h07, 16h07, 18h07, 20h07, 22h07 Europe/Paris) — aucune tâche vidéo. Tâche créée par Claude avec l'autorisation de l'utilisateur : « Vidéo Pinterest 18h30 » (id 8537376, `videos.yml`, tous les jours 18h30 Europe/Paris, mêmes en-têtes/corps que la tâche pins), relue et vérifiée active. `videos.yml` refuse en plus de publier une 2e vidéo le même jour (heure de Paris).

## 18. Nouveau visuel en test A/B + pins publiés via Composio avec texte alternatif (29/09/2026)

**Constat (analyse des 217 pins, 90 jours)** : les Idea Pins manuels (janvier–mai, 158 pins) ont une médiane de 232 impressions contre 26 pour les pins simples ; les 46 pins automatiques publiés depuis le 25/09 cumulaient 764 impressions et 0 enregistrement (recul de 4 jours seulement) ; aucun n'avait de texte alternatif (64 % des anciens pins en avaient) ; le visuel automatique (photo sombre, texte au milieu) s'éloignait des infographies claires qui ont fait le compte ; 69 % des impressions viennent du mobile.

**Décision utilisateur** : « Commence par le 2 et le 3, je t'autorise » (nouveau visuel + texte alternatif).

**Mise en œuvre** : visuel clair (voir `CLAUDE.md` règle 8) en **alternance stricte** avec l'ancien, champ `design` dans `historique.json` — choix d'un test plutôt qu'un basculement complet, l'utilisateur ayant demandé plus tôt de tester avant de généraliser un format. Publication via Composio (texte alternatif + confirmation réelle du pin, comme les vidéos). Validé par rendu d'exemples (6 thèmes), simulation de 2 runs consécutifs (alternance clair→sombre, commits concurrents préservés) et d'un échec (rien inscrit).

**Consigne ajoutée le même jour : « veille à ce que le texte ne coupe pas les images »** — l'ancien visuel sombre posait le texte sur la photo (sur le pin « 3 pensées qui précèdent la procrastination » du 29/09, le titre passait sur la tête de la personne). Les deux visuels séparent désormais strictement photo et texte ; contrôle automatique sur les 170 pins restants × 2 visuels : 0 chevauchement, 0 débordement, 1 rendu sans photo (place insuffisante, cartes centrées).

**À faire vers le 15-20/10/2026** : comparer impressions/enregistrements par `design` (pins publiés depuis le 29/09) et garder le meilleur.

## 19. Recharge de la banque : 84 pins, déclinaisons des gagnants + saison (29/09/2026)

**Contexte** : stock de 198 pins (≈19 jours à 10/jour), dont 43 % sur le sommeil ; axes 2 (recharge saisonnière) et 3 (décliner les meilleurs pins) validés par l'utilisateur (« Ok, vas-y, fais »).

**Contenu ajouté (en tête de `pins.json`, donc publié avant l'ancien stock de chaque thème)** : sommeil 10 (dont passage à l'heure d'hiver — **dimanche 25 octobre 2026**, date volontairement absente des textes — et déclinaisons de « Si ton cerveau ne s'arrête jamais la nuit ») ; système nerveux 16 (déclinaisons de « 5 gestes doux pour apaiser le corps dès le matin », 22 445 impressions/90 j) ; procrastination 16 (déclinaisons de « 5 Clés pour Vaincre la Procrastination », 16 578) ; clarté mentale 12 (déclinaisons de « 6 étapes pour débloquer ton mental », 11 596) ; fatigue mentale 10 et énergie 6 (automne/hiver, manque de lumière) ; alimentation 6 (angle stress uniquement) ; somatisation 5 ; postures au travail 3. Tous avec `points_image` (format infographie).

**Contrôles par script** (`verifier_nouveaux.py`, gardé hors dépôt) : corps 380-450 car., total ≤ 495, 8-10 hashtags, premier hashtag → bon tableau, aucun CTA clic/guide sur les thèmes sans lien, aucune formulation interdite, titres comparés (similarité > 0,72) à la banque, à l'historique **et aux 212 titres réellement en ligne sur Pinterest** (2 quasi-doublons détectés et reformulés), fins de description toutes différentes (28 sans CTA). Rendu des 84 pins dans les deux visuels : 0 chevauchement texte/photo. Anciens pins strictement inchangés.

**Petit correctif visuel** : dans le visuel clair, les étapes sont numérotées dès que le titre contient un chiffre (avant : seulement s'il commençait par un chiffre).

**À prévoir mi-novembre** : nouvelle recharge avec les contenus de fin d'année (stress des fêtes, publiés ~45 jours avant) et de janvier (reprise, résolutions, procrastination).

## 20. Premiers kits Idea Pins à publier à la main (29/09/2026)

**Pourquoi** : les Idea Pins manuels portent le compte (médiane 232 impressions contre 26), et l'API ne permet pas d'en créer. L'utilisateur les publie depuis l'appli, à partir de kits prêts à l'emploi.

**Contenu** : `kits_idea_pins/` — 3 kits de 7 slides 1080×1920 (couverture, 5 étapes, récapitulatif), visuel clair du compte, **une photo différente par slide, choisie à la main pour correspondre à chaque étape** (18 photos distinctes), texte jamais sur la photo (contrôlé). Chaque kit a un `texte.txt` : titre, description (≤ 500 car.), texte alternatif, tableau et règle de lien (procrastination : pas de lien).
1. « Décompresser après le travail : 5 étapes pour laisser la journée à la porte » (Vivre sans stress, lien oui)
2. « Du « demain » au « maintenant » : 5 étapes pour sortir de la procrastination » (Procrastination, **pas de lien**)
3. « Tête pleine le soir : 5 étapes pour faire de la place avant de dormir » (Calmer l'esprit le soir, lien oui)

Titres vérifiés distincts de la banque, de l'historique et des pins en ligne (similarité max. 0,57). **Les futures recharges de `pins.json` doivent aussi être comparées à ces titres de kits** (publiés hors pipeline, donc absents de `historique.json`).

**Correctif typographique (pipeline + kits)** : `couper_lignes()` ne coupe plus avant « ? ! : ; » ni après « (« Tête pleine le soir / ? » évité) ; contrôle refait sur toute la banque restante (254 pins × 2 visuels = 508 rendus, 0 chevauchement).

## 21. Audit SEO de la niche et adaptation des contenus (29/09/2026)

**Demande** : « fais un audit complet de ce qui marche dans cette thématique sur Pinterest et adapte les titres, les descriptions, les méta-descriptions ».

**Sources** : Pinterest Trends France (volumes et évolutions réels, voir `03-regles-editoriales.md` section 7 bis) ; pins populaires de la niche indexés par les moteurs (Firecrawl ne peut pas lire Pinterest directement) ; statistiques du compte (section 18).

**Actions** : 122 titres non publiés réécrits (mot-clé en tête) — contrôle : uniquement non publiés, 0 doublon, 0 quasi-doublon avec banque/historique/en ligne/kits ; 324 hashtags à forte demande ajoutés sur 233 pins (premier hashtag et corps inchangés, aucun total allongé au-delà de 495) ; texte alternatif enrichi ; descriptions des 9 tableaux du pipeline mises à jour sur Pinterest (tableaux orphelins non touchés ; la description « Alimentation & stress » mentionnait le sommeil, contraire à la règle 3, corrigé).

**Proposé, non appliqué (décision utilisateur)** : renommer certains tableaux avec le mot-clé recherché en tête ; ajuster la bio et le nom du profil (non modifiables par l'API).

## 22. Augmenter les clics vers la page de capture (29/09/2026)

**Demande** : « je veux que tu augmentes les clics sortants » (pins avec lien vers la page de capture de la formation).

**Constats** : 42 clics sortants en 90 jours ; seulement 22 des 192 pins avec lien restants invitaient à cliquer (11 %) ; la phrase d'enregistrement ajoutée une fois sur deux par `pins.yml` pouvait tronquer la description et faire disparaître l'appel au guide ; aucune indication sur l'image. Page de capture vérifiée (capture mobile) : guide « Quand le cerveau refuse de dormir » (routine anti-rumination au lit, exercices pour calmer le mental, calendrier 30 jours, PDF + bonus), bouton « Je veux dormir en 10 min ce soir » ; la page n'a ni titre (`<title>` vide) ni description ni image de partage (og:image) ; la balise de vérification de domaine Pinterest est présente.

**Actions** :
1. Appel au guide ajouté sur 122 pins avec lien → 144/192 (75 %), un quart laissé sans appel ; formulations composées pour que chaque fin reste unique (0 doublon sur la banque).
2. **16 promesses inexactes corrigées** (écrites avant la vérification de la page, dont 2 le jour même par Claude) : « le guide explique ce lien ventre-stress », « d'autres pistes pour les matins difficiles »… remplacées par des ponts honnêtes vers le contenu réel du guide ; même correction sur le kit Idea Pin n°1.
3. `pins.yml` : bandeau « GUIDE GRATUIT · lien dans l'épingle » sur l'image des pins avec lien (deux visuels, contrôle texte/photo/bandeau sur 508 rendus : 0 chevauchement) ; rotation pondérée (thèmes avec lien ×2 : 7-8 pins avec lien sur 10 au début, ~68 % sur l'ensemble du stock actuel — la part de long terme dépend du stock, donc **les prochaines recharges viseront ~75 % de contenus sommeil/stress**) ; phrase d'enregistrement supprimée quand elle écraserait l'appel au guide.

**Lien sur d'anciens pins** : accepté par l'utilisateur (« Ok 1 ») pour « Si ton cerveau ne s'arrête jamais la nuit » (pin 600175087885288968) et « 6 étapes pour débloquer ton mental » (600175087885878234) ; l'API refuse (`pin_edit` restreint) → **fait à la main par l'utilisateur le 29/09/2026, lien vérifié via `PINTEREST_GET_PIN` sur les deux pins** (à suivre : leurs clics sortants dans les prochaines semaines). « 5 gestes doux… dès le matin » non retenu sans accord explicite (sujet plus éloigné du guide). **Proposé, en attente de décision utilisateur** : ajouter le lien à d'anciens pins performants dont le sujet correspond au guide (l'utilisateur avait demandé de ne pas toucher aux anciens pins) ; améliorer la page de capture (titre, description, image de partage, bénéfices en texte) ; paramètres de suivi (UTM) pour voir dans systeme.io quels pins convertissent.

## 23. systeme.io : analyse du tunnel et séquence e-mails v2 (29/09/2026)

Analyse via l'API publique systeme.io (clé temporaire fournie par l'utilisateur, effacée après usage). Constats : 12 contacts au total (11 entre le 26/04 et le 14/07/2026, **aucun depuis**), 7 venus de Pinterest (`utm_source=Pinterest`), **0 vente et 0 avis réel** (confirmé par l'utilisateur). Le lien des pins avait perdu son suivi UTM. Séquence e-mails : deux e-mails le même jour (J4 et J6), une ancienne séquence restée derrière la nouvelle, un lien de guide cassé (403), une fausse urgence et une histoire de cliente inventée.

Décisions et actions (accord explicite de l'utilisateur) :
- Séquence v2 appliquée via l'API : 10 e-mails, 1 par jour maximum, 19h, sans fausse urgence ni faux témoignage. Détail : `docs/systeme-io/sequence-emails-v2.md`, sauvegarde v1 dans `docs/systeme-io/archives/`.
- `pins.yml` / `videos.yml` : paramètres `utm_source=pinterest&utm_medium=organic|video&utm_campaign=<thème>` ajoutés au lien (seulement si `LIEN_PAGE` n'en contient pas déjà). L'URL source de chaque contact systeme.io dira quel thème l'a amené.
- Limite du forfait gratuit systeme.io : 1 règle d'automatisation et 1 tag, déjà utilisés. L'automatisation « Nouvelle vente » est donc impossible pour l'instant.
- Images : une par e-mail (photos, schémas, visuels de la page de vente) + pack bannières/schémas pour les modules de la formation dans `medias/` (voir `medias/README.md`). L'API systeme.io ne permet ni de lire/modifier le contenu des leçons, ni de réordonner les modules (seulement les renommer) : le **Module 2 est rangé en dernier** (après le 4), à remonter à la main. Faute corrigée dans le titre d'une leçon du module 4 (« DANS LA DURÉE »).
- 29/09 soir (utilisateur absent, « fais tout ») : **les boutons des e-mails de vente 5 à 10 mènent directement à la page de paiement** (`/paiement-anti-stress?productQuantity=1`) au lieu de la page de vente, pour ne plus exposer les faux témoignages tant que l'image n'est pas retirée (libellés adaptés : « Accéder au programme — 27 € », « Rejoindre le programme — 27 €, garantie 7 jours »). Réversible : remettre `/accesformation`. La page « Merci pour ton inscription » garde un bouton vers la page de vente (non modifiable par l'API). **Modules renommés sans numéro** (l'API ne permet pas de les réordonner ; « Sortir des ruminations » reste en dernière position) — anciens noms : « 🌙MODULE 0- AUDIO EXPRESS — SOIR TRÈS DIFFICILE (BONUS) », « 🟦 MODULE 1 — APAISER LE SYSTÈME NERVEUX », « 🟦 MODULE 2 — SORTIR DES RUMINATIONS », « 🟦 MODULE 3 - RITUEL DU SOIR », « 🟦MODULE 4 — CONSOLIDER LE SOMMEIL DANS LE TEMPS ». **Newsletter « 3 gestes pour ce soir 🌙 » créée en brouillon** (id 5366813, tag LM_Sommeil_Inscrit, non envoyée, non programmée) pour les inscrits sans nouvelles depuis juillet : à relire puis envoyer par l'utilisateur. Renommage de tableaux Pinterest : proposé, non appliqué (validation utilisateur attendue).
- À faire par l'utilisateur : retirer l'image de témoignages de la page de vente (l'API de page ne permet que de reconstruire toute la page), compresser le PDF du guide (28 Mo).
- 29/09 (demande de l'utilisateur) : **prix passé de 27 € à 37 €**. Le montant d'un plan tarifaire n'étant pas modifiable par l'API, nouveau plan `3460444` (3700, EUR, paiement unique, TVA incluse) rattaché au produit numérique `3196087` à la place de l'ancien plan `3004268` (2700, conservé pour revenir en arrière). Textes passés à 37 € : e-mails 5 à 10, newsletter 5366813, nouvelle page de vente `/0e9ef918`, CGV `/0f1d6dac`. Restent à 27 €, non modifiables par l'API : la page `/pagederemerciement` et l'image de prix de l'ancienne page de vente (à corriger dans l'éditeur).
- 29/09 : les boutons des e-mails 5 à 10 et de la newsletter 5366813 ont brièvement mené à la nouvelle page de vente `/0e9ef918`, puis **remis directement sur la page de paiement à la demande de l'utilisateur** (« pour éviter les frictions d'achat ») : les e-mails présentent déjà le programme, le prix et la garantie. Seule l'adresse du lien a changé (libellés, sujets, planification et état inchangés, relus depuis l'API). La page de vente `/0e9ef918` reste en ligne pour les autres sources de trafic.
- 29/09 (« Fais le » : corriger la page de paiement) : **découverte que l'offre de l'ancienne page de paiement `/paiement-anti-stress` n'avait aucun tarif rattaché** (HTML : `pricePlans: []`, aucun tarif sélectionné), l'achat était donc probablement impossible à l'étape 2. Produit 3196087 rattaché à l'offre 4583959 (`digitalProductId`), tarif 37 € vérifié dans le HTML ; les e-mails continuent d'y mener. Nouvelle page de paiement `/689e4290` construite par l'API (prix visible dès le haut, garantie 7 jours, tutoiement, texte d'acceptation des CGV + lien vers `/0f1d6dac`) + page de remerciement `/0401c87c` (lien vers la formation, ordre des modules, e-mail de contact) ; vérifiées en ligne (37,00 €, redirection après achat vers `/0401c87c`). Limite : son formulaire généré exige téléphone, adresse et code postal (textes indicatifs en anglais), non réglable par l'API — les e-mails n'y seront basculés qu'une fois ces champs retirés dans l'éditeur. Détail : `docs/systeme-io/pages/README.md`.
- 30/09 (« Ajoute beaucoup plus de valeur ajoutée à la formation », puis « Publie les leçons ») : **formation passée de 9 à 23 leçons** (14 nouvelles, tutoiement, techniques reconnues présentées comme outils de bien-être, sources citées sans promesse médicale, leçon « Quand en parler à un professionnel » avec le 3114) + **kit de 6 fiches PDF à imprimer** (`medias/formation/kit/`). L'utilisateur précise qu'il y a déjà un audio par module. Pistes proposées et non faites : audios par situation (textes à écrire, voix de l'utilisateur), leçons par profil, accompagnement humain, e-mails après achat (limite d'automatisation du forfait gratuit). Page de vente et e-mail 5 pas encore mis à jour avec ce nouveau contenu.
- 30/09 (« tu n'as pas changé le prix sur la page de vente, passe-le à 37 € », capture de l'éditeur) : l'ancienne page `/accesformation` était faite uniquement d'images (prix 27 € et trois faux témoignages dessinés dans des PNG, non modifiables par l'API). Son contenu a été remplacé par celui de `page-vente-v2.json` (37 €, sans faux avis, boutons vers la page de paiement réparée) ; vérifié en ligne (4 mentions de 37 €, aucune de 27 €, aucun témoignage). Ancienne version archivée (adresses des images, qui restent dans la médiathèque, et capture complète) : `docs/systeme-io/archives/page-vente-v1-accesformation/`. Reste à 27 € : la page `/pagederemerciement` (après l'inscription au guide).
- 30/09 (accord de l'utilisateur) : page `/pagederemerciement` (après l'inscription au guide) remplacée, même texte, bouton « Découvrir le programme complet — 37 € · accès immédiat · garantie 7 jours » vers `/accesformation` (avant : « Accès immédiat – 27 € ») ; vérifiée en ligne. Ancien texte : `docs/systeme-io/archives/page-merci-inscription-v1.md`. Défaut restant : encadré « Produit / Prix » vide ajouté d'office par le constructeur, à supprimer dans l'éditeur.
- 30/09 : **premier achat test réussi** par l'utilisateur sur la vraie page de paiement `/paiement-anti-stress` (l'étape 2 affiche « Formation anti stress — 37,00 € ») : inscription à la formation créée (accès complet, yavo88@hotmail.com) et e-mail « Important : Votre accès à la formation » reçu 5 minutes après, avec un lien pour créer le mot de passe. Le bouton « Accéder » de la page de remerciement menait à un écran de connexion sans explication : les deux pages de remerciement (`/merci`, vraie page des acheteurs, et `/0401c87c`) expliquent maintenant les 2 étapes (e-mail puis mot de passe) ; ancien texte de `/merci` archivé (`docs/systeme-io/archives/page-merci-achat-v1.md`, contenait « [ton email de contact] » et « Module 0 »). À faire par l'utilisateur : se rembourser (Ventes → Transactions → ⋮ → Rembourser) après avoir vérifié la connexion. Code promo de test (id 335496) et bloc `Coupon` de `/689e4290` à retirer après le test.
- 30/09 (« Ok » au plan : parcours 28 soirs + mise à jour de la page de vente et de l'e-mail 5) : leçon « 🗓️ TON PARCOURS 28 SOIRS, SOIR PAR SOIR » (11133243, module Bien démarrer, une action par soir renvoyant aux leçons existantes) + fiche 7 « Mes 28 soirs » (kit complet passé à 7 fiches) ; « Commence ici », « Plan des 4 semaines » et « Ton kit à imprimer (7 fiches) » y renvoient ; formation à **24 leçons**. Page de vente `/accesformation` réécrite avec le contenu réel (5 modules, plus de 20 leçons, parcours 28 soirs, kit de 7 fiches, un audio par module — l'utilisateur a précisé qu'il y a un audio dans chaque module) puis couleurs relancées (bleu nuit et crème retrouvés au 5e essai) ; e-mail 5 (liste et aperçu), e-mail 10 et newsletter 5366813 mis à jour, « 4 modules » n'apparaît plus. Constat : l'ordre des modules a changé entre le matin et l'après-midi (Rituel, Consolider, Apaiser, Ruminations) sans action de l'API (qui ne permet pas de le modifier) — signalé à l'utilisateur.
- 30/09 (« Ok, on continue » : leçons « Et si c'est ton cas ? ») : nouveau module « 🧭 ET SI C'EST TON CAS ? SITUATIONS PARTICULIÈRES » (2779629) avec 5 leçons : le travail qui suit jusqu'au lit (rituel de fin de journée, détachement psychologique), parent épuisé (nuits hachées, partager la nuit, moral après une naissance), horaires décalés ou travail de nuit (lumière, chambre noire, caféine, somnolence au volant, médecine du travail), réveil à 4 h qui revient (causes, plan sur 2 semaines, quand consulter), période de gros stress (examens, deuil, séparation, déménagement ; 4 repères ; 3114). Formation à 6 modules et 29 leçons actives, 0 doublon (vérifié par l'API). « Commence ici », page de vente, e-mails 5 et 10 et newsletter mis à jour ; « un audio guidé dans chaque module » retiré partout (le nouveau module n'a pas d'audio). Page de vente réenregistrée : 153 tirages de couleurs, palette bleu nuit #1C314A retenue (la même que `/merci` et la page légale), environ 65 images IA orphelines laissées dans la médiathèque. Détail : `docs/systeme-io/pages/README.md`.
- 30/09 (« Vérifie que dès l'inscription à la page de capture on reçoit un premier mail avec le guide gratuit ») : **chaîne vérifiée de bout en bout par une vraie inscription de test**. Configuration : règle d'automatisation 2045419 active (« formulaire envoyé » sur l'étape `/tonguide` 21903389 → tag « LM_Sommeil_Inscrit » + inscription à la campagne 1039339), e-mail 1 en position 1, actif, délai 0, sans heure d'envoi fixe. Test : inscription sur `/tonguide` (même requête que le formulaire) avec une boîte jetable mail.tm à 05:38:52 UTC → redirection vers `/pagederemerciement`, contact créé avec le tag, sans double confirmation → e-mail « Ton guide « Quand le cerveau refuse de dormir » est prêt 🌙 » reçu à 05:40:58 (**2 min 06 s**), expéditeur « Yacine – Clarté Mentale », signé DKIM avec le domaine contactapaisement-mental.fr, en-tête de désinscription en un clic ; le bouton « Télécharger le guide » redirige vers le PDF (28 pages, identique au fichier vérifié). Contact de test et boîte jetable supprimés ensuite. Reste un point faible : le PDF pèse 28 Mo (long à ouvrir sur mobile).
- 30/09 (« Le remboursement s'est fait, fais le reste ») : remboursement de l'achat test fait par l'utilisateur. Fait par l'API : **guide compressé de 28 Mo à 1,07 Mo** (qualité vérifiée page par page, lien de téléchargement fourni à l'utilisateur pour le déposer dans la médiathèque, car l'API `files` est en lecture seule) ; page `/pagederemerciement` corrigée (« 23 leçons » → « Près de 30 leçons ») et recolorée en bleu nuit #1C314A (même palette que le reste du tunnel, 39 tirages, aucune image créée ; un tirage « bleu roi » #201F84 accepté par le critère automatique a été rejeté à l'œil). Impossible par l'API (vérifié dans la spécification) : texte des CGV (les réglages de vente n'acceptent que devise, moyens de paiement et TVA), suppression des étapes de tunnel, ordre des modules et déplacement des leçons, suppression du bloc « Produit / Prix » ajouté d'office sur la page de remerciement, suppression des images de la médiathèque : laissés à l'utilisateur avec les étapes dans l'éditeur.
- 30/09 (« C'est bon, j'ai mis le fichier allégé ») : guide de 1,07 Mo déposé par l'utilisateur dans la médiathèque (identique au fichier préparé, vérifié par MD5), lien remplacé dans l'e-mail 1 et dans l'ancien e-mail d'automatisation 12943008 ; nouvelle inscription de test sur `/tonguide` : e-mail du guide reçu en 29 s, bouton « Télécharger le guide » → PDF allégé. Contact de test, boîte jetable et clé du bac à sable supprimés.
- 30/09 (« Le reste, tu peux le faire » ; médiateur et TVA gardés par l'utilisateur) : vérifié dans l'API **et** dans l'aide du serveur MCP officiel de systeme.io (qui ne sait ni modifier ni supprimer des étapes de tunnel, et ne gère ni CGV ni formations) : coller les CGV dans les paramètres de paiement, supprimer les étapes `/0e9ef918` (25634641), `/689e4290` (25635389) et `/0401c87c` (25635439), réordonner les modules et retirer le bloc « Produit / Prix » ne se font que dans l'éditeur, connecté au compte (aucun mot de passe demandé). Fait à la place : CGV article 3 mis à jour (« 6 modules de leçons courtes, audios guidés, kit de fiches » au lieu de « 4 modules et un bonus audio ») dans `pages-legales.md` et en ligne sur `/0f1d6dac` (palette #1C314A retenue en 2 tirages, aucune image), texte prêt à coller dans `docs/systeme-io/cgv-a-coller.txt`, étapes précises données à l'utilisateur. Clé de TVA recalculée : FR00 est bien la clé correspondant au SIREN 822 033 577 ; le « invalide » de VIES signifie donc plutôt que le numéro n'est pas activé pour la TVA intracommunautaire (à voir par l'utilisateur).
- 30/09 (l'utilisateur, captures à l'appui, préfère la nouvelle page de paiement `/689e4290` ; refuse un achat test payant) : achat test **gratuit** par code promo 100 % limité à la nouvelle offre, réussi (inscription 24422548, accès complet). Code supprimé, champ retiré, puis **tous les liens de paiement basculés vers `/689e4290`** (page de vente, e-mails 5 à 10, newsletter, page légale) ; page de remerciement `/0401c87c` passée du violet au bleu nuit à sa demande. Les pages à supprimer deviennent l'ancienne page de paiement `/paiement-anti-stress`, `/merci` et `/0e9ef918` (et non plus `/689e4290` et `/0401c87c`) ; la consigne préparée plus tôt pour l'extension Claude de Chrome, qui supprimait ces deux pages, est périmée. Détail : `docs/systeme-io/pages/README.md`.
- 30/09 : doublons supprimés par l'utilisateur via l'extension Claude de Chrome (consigne limitée à la suppression, avec la liste des étapes à garder) ; vérifié par l'API et en ligne : tunnel « Page de vente » à 4 étapes, `/paiement-anti-stress`, `/merci` et `/0e9ef918` en 404, parcours `/accesformation` → `/689e4290` → `/0401c87c` intact, tunnel du guide intact.
- 30/09 (statut) : registres publics (annuaire data.gouv.fr, INPI, attestation RNE du 30/09) : entreprise individuelle active, **« pas de n° TVA valide »**, activité déclarée « Autres commerces de détail sur éventaires et marchés » (47.89Z, nature « libérale réglementée », données de reprise) — le régime micro n'est pas public. L'utilisateur confirme déclarer son chiffre d'affaires sur autoentrepreneur.urssaf.fr → **micro-entrepreneur**, sans numéro de TVA valide → franchise en base. Page légale `/0f1d6dac` corrigée et vérifiée en ligne : numéro « FR00 822 033 577 » remplacé par « TVA non applicable, article 293 B du CGI », article 4 des CGV « 37 €, paiement unique… TVA non applicable » (palette #1C314A, 68 tirages) ; même correction dans `pages-legales.md` et `cgv-a-coller.txt`. « 37 € TTC » laissé sur les pages de vente et de paiement (exact : prix final, aucune taxe). Réglages de vente (019ce738…, communs aux offres) : **TVA désactivée le 30/09 à la demande de l'utilisateur** (`disableTax` passé de `false` à `true` par l'API, vérifié ; moyens de paiement carte + Apple Pay inchangés ; la page de paiement `/689e4290` affiche toujours le produit à 37 €). Valable pour les ventes suivantes : les reçus des achats tests déjà faits ne changent pas. À faire par l'utilisateur : mettre à jour l'activité déclarée (vente de formations en ligne) sur le guichet unique.
- 30/09 (« C'est bon pour les relances ») : e-mails 11, 12, 13 activés dans la « Séquence Lead Magnet » (après l'e-mail 10 : 14, 3 et 3 jours, 19 h 30), vérifié par l'API : 13 étapes actives dans l'ordre ; newsletter 5366813 (jamais envoyée) supprimée. Tests reçus et validés par l'utilisateur. Les anciens inscrits encore abonnés à la campagne recevront aussi ces relances ; la date exacte de leur envoi n'est pas documentée par systeme.io.
- 30/09 : ordre des modules remis par l'utilisateur (extension Claude de Chrome) et vérifié par l'API : Bien démarrer, Apaiser, Ruminations, Rituel, Consolider, Et si c'est ton cas ; 5/4/6/3/6/5 leçons, 29 actives. Leçon « Commence ici » réenregistrée sans la phrase « Même si la liste des modules s'affiche dans un autre ordre, suis celui-ci » (HTTP 200).
- 30/09 : workflow « Retirer les acheteurs de la séquence » créé par l'utilisateur (extension Claude de Chrome) — seul workflow du forfait gratuit, id 557106, créé le 30/09 à 11 h 44, **actif** ; déclencheur « Nouvelle vente » sur l'offre de « Paiement 37 € (tu, garantie, CGV) » (`/689e4290`), action « Désinscrire d'une campagne » → « Séquence Lead Magnet ». Vérifié sur captures d'écran (l'API publique n'expose pas les workflows). Toute future page de paiement devra être ajoutée comme déclencheur.
- 30/09 : bloc vide « Produit / Prix » retiré de `/pagederemerciement` par l'utilisateur (extension Claude de Chrome) — vérifié en ligne : plus d'élément `OrderSummary`, reste de la page intact (textes, « Près de 30 leçons », bouton vers `/accesformation`, lien CGV, palette #1C314A). Ne pas réenregistrer cette page par l'API (le bloc reviendrait). Retouches de `/tonguide` (bouton « Recevoir mon guide gratuit », champ e-mail seul, phrase d'accroche) demandées via l'extension parce que l'API ne permet pas de garder l'image personnalisée du haut (bloc `Image` = image générée uniquement) ; au premier contrôle la page n'avait pas changé ; **au second, retouches en ligne et vérifiées** : phrase « Entre ton e-mail : le guide arrive dans ta boîte mail en 2 minutes. », champ e-mail seul, bouton « Recevoir mon guide gratuit » (action `sendForm` inchangée), image et ligne 🔒 conservées. Inscription test (e-mail seul, boîte jetable, 10:08:57 UTC) → redirection `/pagederemerciement`, contact tagué « LM_Sommeil_Inscrit » sans double confirmation, e-mail du guide reçu en 1 min 57 s, bouton « Télécharger le guide » → PDF allégé (MD5 e2cb7d9b…). Contact de test et boîte supprimés.

## 24. Photos coupées dans les pins (30/09/2026)

Constat de l'utilisateur (capture du profil) : « Ventre noué » (visuel clair) et « 5 étapes douces » (clair) montrent une photo réduite à une fine bande sans visage, « 4 ajustements de posture » (sombre) une tête coupée. Causes vérifiées dans `pins.yml` : (1) `_recadrer_net` gardait la bande la plus détaillée de la photo, souvent le pull, les mains ou le bureau ; (2) le visuel clair acceptait une photo de 220 px de haut sur 860 de large (47 pins de la banque sous 300 px).

Correction : `fonds_cadrage.json` (position de la tête sur 111 photos sur 204, par MediaPipe visage + posture, 10 fausses détections retirées et 3 têtes ajoutées à la main après planches de contrôle), recadrage centré sur la tête avec un peu d'air au-dessus, photo du visuel clair ≥ 300 px avec le titre qui rétrécit avant le texte des étapes. Banc d'essai sur toute la banque non publiée (502 rendus) : photos ≥ 301 px, 0 sans photo, 0 chevauchement, étapes à 36-38 pt ; contrôle visuel avant/après sur les 3 pins signalés et des échantillons des deux visuels. Les pins déjà publiés ne sont pas modifiables (règle 7) : la correction vaut pour les prochains.

Mis en production le 30/09 avec l'accord explicite de l'utilisateur (« Tu as mon accord ») ; exécution de test sur GitHub réussie (run 36665189233, mode test : rendu avec `fond-137.jpg`, photo cadrée, sans publication). **Vérifié le 30/09** sur le premier pin réellement publié après la mise en production : « Épaules remontées jusqu'aux oreilles : ce que ton corps retient » (05:07 UTC, `fond-137.jpg`, visuel sombre, pin `600175087889903253`) : visage entier dans le cadre, photo pleine largeur, texte dans son bandeau ; en ligne sur Pinterest (`PINTEREST_GET_PIN` : texte alternatif et lien avec UTM présents).

## 25. Anciens pins sans lien : bilan 90 jours et liste de 31 pins à relier au guide (30/09/2026)

Bilan vérifié via Composio (`PINTEREST_GET_ACCOUNT_ANALYTICS`, `PINTEREST_GET_TOP_PINS`, `PINTEREST_LIST_PINS` avec métriques 90 jours, 225 pins listés sur ~368) :
- 30 derniers jours : 34 127 impressions, 292 enregistrements, 1 954 clics sur les pins, 19 clics sortants (17 depuis le 24/09). Impressions quotidiennes : ~950 début septembre, ~1 500 depuis le 23/09.
- 90 jours : les anciens Idea Pins (158) font 130 396 des 131 714 impressions. Les 130 Idea Pins **sans lien** en font 98 908 (75 %) : aucun clic sortant possible.
- Pins automatiques (REGULAR, 64) : 1 318 impressions (médiane 25 par pin, moins d'une semaine d'ancienneté), **16 clics sortants (1,2 %)**, contre 12 sur 31 488 (0,04 %) pour les Idea Pins avec lien. Point faible : **0 enregistrement** sur les pins automatiques (Idea Pins : ~1 %) ; 4 des 5 meilleurs pins du compte ont un fond clair, ce que le test A/B clair/sombre (section 18) doit confirmer vers le 14/10.

Action acceptée par l'utilisateur le 30/09 : ajouter le lien du guide aux anciens pins sans lien dont le contenu correspond au guide (dont « 5 gestes doux… dès le matin », 22 543 impressions, écarté le 29/09 faute d'accord explicite : accord donné cette fois). 33 candidats, **31 retenus** après lecture complète des descriptions (2 retirés : contenu procrastination et contenu alimentation). L'API refuse toujours (`PINTEREST_UPDATE_PIN` → 401 `pin_edit`, pin de test inchangé, vérifié) → modification **à la main par l'utilisateur** (ou par l'extension Claude pour Chrome). Liste, lien avec `utm_campaign=anciens-pins`, mode d'emploi et consigne pour l'extension : [`liens-anciens-pins.md`](liens-anciens-pins.md). Les 10 premiers font 88 % des 35 550 impressions concernées. Gain attendu modeste (quelques clics par mois au taux observé sur les Idea Pins avec lien). **À vérifier** après modification : `PINTEREST_GET_PIN` (champ `link`) sur chaque identifiant.

## 26. Bilan au 05/10/2026 et suppression de 8 pins cuisine hors sujet

Bilan vérifié via Composio (30 jours au 04/10) : 37 583 impressions, 298 enregistrements, 2 133 clics sur les pins, 22 clics sortants. 97 % des vues viennent toujours des anciens Idea Pins. Les 108 pins automatiques publiés depuis le 22/09 font 2 679 impressions (médiane 26), **0 enregistrement**, mais 0,73 % de clics sortants sur ceux qui ont un lien. Les 7 vidéos sont bien en ligne (0 à 52 vues). Aucun pin `sommeil` publié depuis le 29/09 : effet normal de la rotation sur 14 jours après 28 pins sommeil publiés du 24 au 29/09 (retour attendu vers le 10-12/10). Les liens des 31 anciens pins (section 25) ne sont pas encore posés (champ `link` vide vérifié sur les 5 premiers).

**Supprimés le 05/10 avec l'accord explicite de l'utilisateur** (`PINTEREST_DELETE_PIN`, absence vérifiée ensuite par `PINTEREST_GET_PIN` → « Pin not found ») : 8 pins de cuisine générique publiés les 26-27/09 sur « Alimentation & stress », avec lien vers le guide, contraires aux règles 2-4 (aucun angle stress) : Aliments fermentés (`600175087889857949`), Meal prep (`600175087889854391`), Eau infusée (`600175087889853069`), Légumes rôtis (`600175087889852066`), Mijoteuse (`600175087889851610`), Jus frais du matin (`600175087889850897`), Petit-déjeuner préparé la veille (`600175087889850345`), Organisation du garde-manger (`600175087889844205`). Leurs titres restent dans `historique.json` : ils ne seront pas republiés. Reste à traiter à la main (l'API ne peut pas déplacer un pin) : 8 pins sommeil/ruminations publiés le 24-25/09 sur ce même tableau.

**Tableaux (05/10, sur « continue » de l'utilisateur, actions réversibles uniquement, vérifiées par `PINTEREST_LIST_BOARDS`)** : « Enregistrements rapides » (0 pin) passé en **secret** ; descriptions réécrites (`PINTEREST_UPDATE_BOARD`, noms inchangés pour ne pas casser les adresses) pour « Alimentation & stress » (l'ancienne promettait de « booster l'énergie », angle interdit par la règle 3 : désormais uniquement cortisol/système nerveux), « Blocages mentaux & clarté mentale », « Fatigue mentale, charge mentale & burn-out » et « 🧠 Fatigue & Causes Biologiques » (vouvoiement remplacé, cohérent avec le tutoiement des pins). Non touché, décision laissée à l'utilisateur : « Routine anti-âge quotidienne » (hors sujet mais ~1 500 vues sur 90 jours ; le masquer ferait perdre ces vues) — il contient un **doublon exact** à 0 vue (`600175087886842652`, copie de `600175087886842738`), candidat à la suppression avec accord.

**Fonds sans photo retirés (07/10, choix de l'utilisateur)** : les 30 `gradient_*` et 27 `doux_*` ajoutés le 04/10 (« fonds dégradés pour les thèmes pauvres ») sont de simples dégradés de couleur : les pins produits avec affichaient un grand bloc vide à la place de la photo (9 pins publiés les 05 et 06/10, thèmes blocagemental et somatisation), contraire à la règle « photo prioritaire, 0 visuel sans photo ». Déplacés dans `archives/fonds-degrades-sans-photo/` et retirés de `fonds_themes.json` (sinon un fond non classé serait utilisé pour tous les thèmes). Détection par script (netteté des contours) : aucun autre fond sans photo parmi les 234 restants (14 à 61 photos par thème). Restent à traiter, sur décision de l'utilisateur : 31 des 38 images `image_prete` en attente (texte coupé sur les bords, une image sans texte, bandeaux vides) et 27 titres dont le chiffre ne correspond pas au nombre de points de l'image (« 5 signes » pour 4 points).

## 27. Quatre nouveaux kits Idea Pins (07/10/2026)

**Pourquoi** : les impressions de juillet venaient de quelques Idea Pins devenus viraux (« Les 9 signes d'un cortisol élevé » : 7 249 impressions sur une semaine, ~10 aujourd'hui) ; les pins automatiques entretiennent la visibilité mais n'ont aucun enregistrement. Le pilier actuel reste « 5 gestes doux pour apaiser le corps dès le matin » (2 500 à 3 300 impressions/semaine).

**Contenu** : `kits_idea_pins/4-` à `7-`, 7 slides 1080×1920 chacun, générés par `outils/generer_kits_idea_pins.py` (contenu des kits dans `KITS`, même visuel que les kits du 29/09) :
4. « Corps tendu au coucher : 5 gestes doux pour t'endormir plus détendu(e) » (Sommeil, lien oui)
5. « Mâchoire, épaules, ventre : 5 tensions de stress à relâcher en 5 minutes » (Somatisation, lien oui, pont vers le sommeil)
6. « Dormir après une dispute : 5 gestes quand ta tête rejoue la scène » (Sommeil, lien oui) — remplace le 07/10 « Réveillé(e) en pleine nuit… », même conseil que le pin publié « Réveil à 3h du matin la tête pleine »
7. « 5 micro-pas pour lancer enfin la tâche que tu repousses » (Procrastination, **pas de lien**, aucune mention du guide)

**Contrôles** : 24 photos distinctes choisies à l'œil pour chaque étape, jamais utilisées par le pipeline (`historique.json`), texte jamais sur la photo (zones vérifiées par le script) ; corps de description 387-393 car., total 487-494, 8 hashtags, premier hashtag = tableau ; titres comparés à `pins.json`, `historique.json`, aux kits 1-3 et aux 439 titres en ligne : similarité max. 0,60. Lien avec `utm_campaign=idea-pins`. Kits 1-3 : tableaux corrigés (« Vivre sans stress » et « Calmer l'esprit le soir » n'existent pas sur le compte) et lien complet ajouté. À noter : les photos `photo_*` (Pexels, ajoutées le 04/10) des thèmes somatisation, postures et procrastination sont souvent hors sujet (buffet, homme à lunettes de soleil, roues de train, éclair).

## 28. Zéro doublon : nettoyage de la banque, des vidéos et des fonds (07/10/2026)

**Demande de l'utilisateur** : « aucun doublon ». Comparaison des titres à venir (`pins.json` non publiés, `videos.json`, kits) avec tout ce qui existe : `historique.json`, `historique_videos.json` et les **441 pins réellement en ligne** (`PINTEREST_LIST_PINS` compte + chaque tableau). Au-delà du seuil `SequenceMatcher` 0,72, revue **par sujet** (respiration 4-7-8, nerf vague, cohérence cardiaque, réveil à 3 h, cortisol du matin, micro-pauses, écrans, café, sieste, posture…) : beaucoup de doublons de fond échappaient au seuil (ex. 6 variantes « activer le nerf vague sans matériel », 10 pins cohérence cardiaque).

**Retirés** (archivés dans `archives/doublons-retires-2026-10-07.json`, restaurables) : **232 pins** de la banque (382 → 150 à publier, entrées gardées inchangées au caractère près) et **10 vidéos** (22 → 12 à publier) qui reprenaient un sujet déjà publié ou présent ailleurs ; une seule version gardée par sujet. 3 titres non publiés reformulés (structures trop proches d'autres titres). Kit n°6 remplacé. Contrôle final par script : 0 titre identique, 0 quasi-doublon ≥ 0,72 entre tout ce qui est à venir et tout ce qui existe.

**Images** : 4 photos Pexels présentes deux fois dans `fonds/` sous deux noms (fichier identique) → une copie retirée (`archives/fonds-doublons/`) ; les 24 photos des kits Idea Pins déplacées dans `kits_idea_pins/photos/` pour que le pipeline ne les réutilise jamais ; contrôle par empreinte visuelle : 0 photo en double. **Stock** : ~15 jours de pins (10/jour) et 12 jours de vidéos → recharge à prévoir avant le 20/10, avec ce même contrôle (titres en ligne + revue par sujet).

**En ligne (déjà publiés)** : 5 copies supprimées le 07/10 avec l'accord de l'utilisateur (`PINTEREST_DELETE_PIN`, puis `PINTEREST_GET_PIN` → « Pin not found » sur chacune ; les 5 originaux vérifiés toujours en ligne) : « 10 habitudes anti-âge… » (`600175087886842652`, 0 vue), « 3 pensées automatiques… » (`600175087889979444`, republié le 04/10 hors pipeline : une seule entrée dans `historique.json`), « Pourquoi le stress chronique vous épuise… » (`600175087888258695`, 178 vues), « 7 aliments… cortisol en 7 jours » (`600175087884850801`, 512 vues), « Arrêter de fumer grâce à ces 2 plantes ! » (`600175087889852536`, même image que « Conseils arrêt tabac »). Gardé à chaque fois : la version la plus vue. Les anciens pins aux titres proches mais aux images différentes (ex. « 5 erreurs qui ruinent / détruisent / sabotent ton sommeil ») restent en ligne : ils rapportent des vues.

## 29. Le pipeline vérifie lui-même les doublons (07/10/2026)

**Demande de l'utilisateur** : « La pipeline doit vérifier les doublons. » Avant, `pins.yml` n'écartait que le titre exact déjà dans `historique.json`, et `videos.yml` seulement le même `id` : une reformulation, un même sujet ou un pin publié par un autre moyen (copie de « 3 pensées automatiques… » le 04/10) passaient.

**Ajout** : `outils/anti_doublons.py`, appelé par les deux workflows avant le choix du contenu. Refuse un titre identique une fois normalisé, un titre proche (`SequenceMatcher` ≥ 0,72), ou un même sujet (≥ 3 mots-clés communs après synonymes et retrait des mots génériques, recouvrement ≥ 0,6 et Jaccard ≥ 0,5). Références : `historique.json`, `historique_videos.json`, kits Idea Pins, `titres_en_ligne.json` (306 titres des anciens pins, instantané du 07/10) et la liste réelle des pins du compte lue via Composio à chaque run (repli sur l'instantané si la lecture échoue). Une image prête déjà utilisée ou une image finale identique (md5, désormais noté dans `historique.json`) bloque aussi la publication. Chaque contenu écarté est affiché dans le journal du run avec la raison. `outils/verifier_banque.py` applique les mêmes règles à la banque (y compris entre entrées non publiées) avant toute recharge.

**Mesures** : tests sur des doublons connus (titre identique en majuscules, reformulation du pin « Réveil à 3h… », « 7 signes d'un système nerveux saturé », titre d'un kit) tous bloqués ; sujets nouveaux acceptés. Simulation complète de `pins.yml` (mode test) : 6 s, 9 pins écartés, un pin choisi et dessiné ; `videos.yml` : vidéo choisie et rendue. 10 pins de la banque écartés par la nouvelle règle retirés d'avance (archivés) : 140 pins à publier. Limite : le contrôle ne voit que les titres (environ un quart des doublons de sujet retirés à la main le 07/10) ; la relecture humaine des sujets reste nécessaire à chaque recharge.

## 30. Qualité des pins automatiques : corrections de la banque et des photos (07/10/2026)

Point 3 du bilan, demandé par l'utilisateur. Constats dans les 140 pins à venir et corrections :
- **13 titres au chiffre faux** (« 5 signes » pour 4 points) : chiffre aligné sur les points, ou point manquant ajouté depuis la description ; 1 pin à 5 points ramené à 4 (règle 2-4 : au-delà, le visuel clair perd sa photo).
- **Descriptions** : 19 dépassaient 495 caractères (le pipeline coupait la fin, souvent l'appel au guide) ; 18 queues de description cassées (phrase collée après les hashtags, coupée en plein mot) ; ~70 phrases promettant dans le guide un contenu absent (« check-up ergonomique », « parcours de marche », « approche pour les hypersensibles », « rythme circadien »…). Fins reconstruites : 69 des 95 pins avec lien ont un appel au guide exact (routine anti-rumination au lit, exercices pour le mental du soir, calendrier 30 jours), toutes formulations différentes ; aucun appel au guide sur les thèmes sans lien ; 18 descriptions trop courtes (100-250 car.) réécrites. Affirmations douteuses retirées (« équilibre les deux hémisphères », « nerf vague comprimé », froid nocturne = stress chronique) ; caractères chinois retirés d'un point d'image.
- **Routage** : `THEME_ALIASES` ne contient pas `posturesantistress` → les 7 pins commençant par `#posturesantistress` seraient partis sur « Système nerveux ». Corrigé dans les données (`#stress #travail` en tête, combinaison reconnue par `deviner_theme()`), workflow inchangé.
- **Images prêtes** : 10 images défectueuses (texte coupé, bandeaux vides, sans photo) retirées des pins (champ `image_prete` supprimé) → dessinées par le pipeline avec une vraie photo ; 2 correctes gardées.
- **Photos** : 20 photos Pexels hors sujet (bouée, roues de train, éclair, buffet…) archivées dans `archives/fonds-hors-sujet/` ; 3 gardées (dont une reclassée en sommeil). 8 nouvelles photos générées (Z-Image Turbo via Hugging Face, sans texte) pour procrastination (5) et somatisation (3), cadrage noté à la main dans `fonds_cadrage.json` et vérifié à l'œil ; quota gratuit épuisé ensuite.
- **Contrôles** : 278 rendus (139 pins × 2 visuels) : 0 sans photo, 0 chevauchement texte/photo ; 0 description > 495 ; 0 doublon (`verifier_banque.py`) ; pins publiés inchangés ; 0 photo en double.

## 31. Recharge de la banque : 54 pins et 8 vidéos nouveaux (07/10/2026)

Point 4 du bilan, demandé par l'utilisateur. Sujets choisis pour être absents du compte (comparés aux 441 pins en ligne, à l'historique, à la banque, aux kits et aux vidéos ; `verifier_banque.py` : 0 doublon sur 206 titres à venir) :
- **54 pins**, placés en tête de `pins.json` (publiés avant l'ancien stock de chaque thème) : sommeil 15 (dont **passage à l'heure d'hiver du 25/10** et nuits de novembre en premier), système nerveux 10, somatisation 7, postures au travail 6 (premier hashtag `#stress #travail`), clarté mentale 5, procrastination 5, fatigue mentale 3, énergie 2, alimentation 1 (angle stress). Exemples : cauchemars, sommeil après une mauvaise nouvelle, revanche du soir, paupière qui tremble, sur-respiration, ancrage 5-4-3-2-1, syndrome de l'imposteur, fatigue des visios, métiers debout, actualités, groupes de messages.
- **Contrôles** : corps 380-437 car., total ≤ 495, 8 hashtags, premier hashtag = bon tableau, appels au guide exacts et tous différents (30 des 43 pins avec lien, ~70 %), aucun sur les thèmes sans lien, aucune fin déjà utilisée dans la banque ; rendu des 193 pins dessinés × 2 visuels (386) : 0 sans photo, 0 chevauchement. Signes d'alerte médicaux accompagnés d'un conseil de consulter (poitrine serrée : appeler le 15).
- **8 vidéos** (gestes jamais traités : paumes sur les yeux, odeur repère, aérer la chambre, masque de nuit, une seule tâche visible, pieds au sol, commencer par la conclusion, boire lentement) : 20 vidéos à publier.
- **Stock** : 194 pins (~19 jours à 10/jour, jusqu'au ~26/10) et 20 vidéos (~20 jours). **Prochaine recharge à prévoir vers le 20/10**, avec les sujets de fin d'année (stress des fêtes, publiés ~45 jours avant).
- **Correctif lié** : 3 vidéos en attente pointaient vers 6 photos déplacées dans `kits_idea_pins/photos/` (rendu impossible) : images remplacées.

## 32. Deuxième recharge : 70 pins de plus (07/10/2026)

Demande de l'utilisateur (« minimum 70 images », précisé en « 70 nouveaux pins publiés en plus »). Chaque pin = un texte + une infographie dessinée par le pipeline au moment de la publication (pas d'image IA).
- **70 pins** insérés juste après les 54 de la section 31 : sommeil 16, système nerveux 12, somatisation 9, clarté mentale 8, postures au travail 6 (`#stress #travail` en tête), procrastination 5, énergie 5, fatigue mentale 5, alimentation 4 (angle « diminue le stress »). Sujets jamais traités, choisis en relisant les 926 titres connus (en ligne, historique, banque, kits, vidéos, doublons archivés). Exemples : secousses à l'endormissement, ronflements du partenaire, jet lag social, paralysie du sommeil, réveils de bébé, fenêtre de tolérance, co-régulation, règle des 90 secondes, apnée des écrans, bouche sèche de stress, effet « malade en vacances », jambes au mur, peur du jugement, peur de réussir, body doubling, somnolence au volant, aidants, chocolat noir, thé vert.
- **Contrôles** : `verifier_banque.py` 0 doublon sur 284 titres à venir ; corps 384-441 car., total ≤ 495, 8 hashtags, premier hashtag = bon tableau ; appel au guide sur 38 des 51 pins avec lien (75 %), chaque fois avec le contenu réel du guide (sommeil, ruminations, exercices au lit, calendrier de 30 jours) et une formulation différente de toutes les fins existantes (similarité < 0,8) ; aucun appel au guide sur les thèmes sans lien ; conseil de consulter sur les sujets à composante médicale (paralysie du sommeil, sueurs nocturnes, nausées, crises d'angoisse). Rendu des 263 pins dessinés × 2 visuels (526) : 0 sans photo, 0 chevauchement ; les 140 visuels des nouveaux pins relus à l'œil.
- **Stock** : 264 pins (~26 jours, jusqu'au ~02/11) et 20 vidéos. **Prochaine recharge vers le 27/10**, avec les sujets de fin d'année.

## 33. Pins de fin d'année (07/10/2026)

Sujets de saison écrits environ 45 à 70 jours avant les fêtes (délai conseillé par Pinterest pour le contenu saisonnier). Aucun pin Noël / nouvel an n'existait sur le compte.
- **23 pins de décembre** ajoutés **en fin de `pins.json`** (chaque thème publie d'abord son stock existant) : stress des fêtes, solitude, repas de famille tendu, questions intrusives, courses de Noël, sas de 2 minutes avant d'arriver, sommeil en décembre, enfants surexcités, trajets, maison pleine d'invités, cuisine des fêtes, premier Noël sans un proche, sourire de façade, bilan de l'année, tout boucler avant Noël, cadeau parfait, rush de décembre au bureau, aliments des fêtes, repas d'après-fêtes, charge mentale de Noël, vacances qui ne reposent pas, cadeaux de dernière minute, énergie de décembre. Simulation de la rotation : publication entre le ~18/10 (thèmes à petit stock : postures, signaux du corps) et le ~05/11 (sommeil, système nerveux). **Les prochaines recharges doivent être insérées avant ces pins**, pas après.
- **5 pins de janvier** (lendemain de réveillon, rentrée de janvier, blues d'après-fêtes, mot de l'année, pas de régime en janvier) mis de côté dans **`pins_saisonniers.json`** : publiés en octobre, ils seraient trop en avance. **À insérer en tête de `pins.json` début décembre.** `verifier_banque.py` les inclut désormais dans son contrôle.
- **Contrôles** : 0 doublon (312 titres à venir), corps 380-450, total ≤ 495, appel au guide sur 16 des 21 pins avec lien (76 %), aucune fin répétée ; rendu des 28 × 2 visuels : 0 sans photo, 0 chevauchement.

## 34. Photos dédiées par pin (07/10/2026)

Constat : la photo est choisie par thème, à tour de rôle, sans lien avec le sujet du pin (un pin « chocolat noir » pouvait tomber sur une tasse de thé).
- **`pins.yml` (autorisation explicite de l'utilisateur le 07/10)** : un pin peut porter un champ `"photo"` (fichier de `fonds/`). S'il existe et fait au moins 800 px de large pour le visuel clair, il est utilisé ; sinon la rotation par thème continue comme avant. Testé sur 5 cas (photo valide en visuel clair et sombre, photo absente, pas de champ, photo trop étroite) ; YAML et Python du workflow validés.
- Les photos dédiées sont classées `"dedie"` dans `fonds_themes.json` : elles sortent de la rotation par thème (et du carousel).
- **26 photos à créer** listées dans `outils/photos_dediees_a_faire.json` (titre du pin, nom de fichier, prompt). Génération impossible le 07/10 (quota Hugging Face gratuit épuisé, 0 crédit Claude Imagine, Pexels bloqué par le réseau de la session) : prévue le 08/10. **08/10** : 8 faites (Z-Image Turbo, Hugging Face, quota gratuit de 5 min de GPU par jour épuisé après 8 images, rien payé) — chocolat noir, thé vert, vitamine C, épices, aliments des fêtes, soupe de légumes, bouchons d'oreilles, chaussettes au lit ; regardées une à une (sujet, aucun texte, aucun défaut), 0 image proche dans `fonds/` (empreinte), rendus clair et sombre vérifiés (sujet visible, pas de cadrage manuel nécessaire pour ces photos d'objets), champ `photo` ajouté aux 8 pins. « Bain de forêt » couvert par une photo Unsplash réservée. 17 restantes, suite programmée chaque jour avec le quota gratuit.
- **09/10/2026 (routine du jour 2)** : 6 photos de plus avec le quota gratuit Hugging Face (Z-Image Turbo, 832x1248) avant épuisement : ronflements, réveils de bébé, endormi sur le canapé, pluie la nuit, caresser son chat, tricot. 2 essais refusés et regénérés (femme endormie au lieu d'éveillée ; aiguille à tricoter déformée). Empreintes dHash ≥ 16 contre tout `fonds/`, classées `dedie`, cadrage manuel pour les 5 photos avec une personne, une main ou un animal, rendus clair et sombre vérifiés (0 sans photo). 11 restantes, suite programmée le 10/10.
- **11/10/2026 (routine du jour 3)** : le 10/10, quota gratuit à 0, rien généré. Le 11/10 : 7 photos de plus (Z-Image Turbo, 832x1248, quota gratuit) avant épuisement : jardiner, vaisselle, jambes au mur, fatigue au volant, courses de Noël, coucher des enfants avant Noël, sieste dans le train. 1 essai refusé et regénéré (conducteur sans aucun signe de fatigue → bâillement, main devant la bouche) ; anses des sacs des courses vérifiées en zoom. Empreintes dHash 8x8 ≥ 15 contre tout `fonds/` et entre elles, classées `dedie`, cadrage manuel pour les 7 (personne ou mains), rendus clair et sombre vérifiés (0 sans photo, sujet visible). Champ `photo` ajouté aux 7 pins (aucun publié). 4 restantes (cuisine des fêtes, repas de famille, charge mentale de Noël, body doubling), suite programmée le 12/10.
- **12/10/2026 (routine du jour 4, fin)** : les 4 dernières photos (cuisine des fêtes, repas de famille, charge mentale de Noël, body doubling) avec le quota gratuit Hugging Face ; 1 essai refusé et regénéré (body doubling : un seul ordinateur partagé au lieu de deux personnes chacune sur sa tâche). Empreintes dHash 8x8 ≥ 16 contre tout `fonds/` et entre elles, classées `dedie`, cadrage manuel, rendus vérifiés dans le nouveau visuel « fiche » (sujet visible, 0 chevauchement). Champ `photo` ajouté aux 4 pins (aucun publié). **Liste terminée** : 25 photos générées + « Bain de forêt » couverte par une photo Unsplash.

## 35. Application de l'analyse SEO (07/10/2026)

Demandé par l'utilisateur (« tout ce que tu peux faire ») après `analyse-seo-2026-10-07.md`.
- **Tableaux (via l'API, vérifié sur Pinterest)** : 5 renommés (mot-clé recherché en tête) — « Stress et corps : tensions, douleurs & signaux », « Gestion des émotions & blocages mentaux », « Stress au travail : postures & pauses », « Charge mentale & burn-out : fatigue mentale », « Cortisol & fatigue : causes biologiques » ; descriptions réécrites pour ces 5 + Sommeil, Système nerveux, Procrastination. Le pipeline utilise les ID : aucun impact. Les descriptions du 29/09 n'ont pas été archivées avant l'écrasement (celles d'avant le 29/09 sont dans `archives/descriptions-tableaux-avant-2026-09-29.json`).
- **Titres** : les 292 titres non publiés (287 de `pins.json` + 5 de `pins_saisonniers.json`) raccourcis à 40-55 caractères (médiane 51, contre 73), mot-clé en tête, chiffre conservé ; texte de l'image, description et hashtags inchangés ; aucun pin publié touché. Contrôle : 0 doublon (`anti_doublons` contre historique, pins en ligne, kits, vidéos et entre eux, puis `verifier_banque.py` sur 312 titres). Correspondance ancien → nouveau : `archives/titres-raccourcis-2026-10-07.json` ; `outils/photos_dediees_a_faire.json` mis à jour.
- **Site** : code de vérification Pinterest récupéré (balise meta `p:domain_verify`) et transmis à l'utilisateur, qui doit l'ajouter dans l'en-tête de sa page systeme.io (impossible depuis la session).
- Non fait : réduction du nombre de hashtags (gain incertain, règle n°5 inchangée).

## 36. Plan clics sortants et enregistrements (07/10/2026)

Objectif de l'utilisateur : **au moins 20 clics sortants par jour** et plus d'enregistrements. Point de départ (90 jours) : 49 clics sortants (~0,5/jour, ~2/jour depuis la reprise du pipeline).
- **Constat** : les pins automatiques avec lien convertissent (0,58 % des impressions en clics sortants, jusqu'à 2-6 % sur certains) ; les anciens Idea Pins, même avec lien, presque pas (13 650 impressions → 1 clic). Le frein est le nombre d'impressions des pins avec lien. À 0,6 %, 20 clics/jour demandent ~3 400 impressions/jour sur ces pins (aujourd'hui ~200) ; à 1,5 %, ~1 300.
- **Sources consultées** (bonnes pratiques Pinterest et créateurs) : maquette du « freebie » visible sur l'image, appel court et explicite, ne pas tout donner sur l'épingle, ne pas publier plusieurs fois par jour la même adresse, titres ≤ 50 caractères. Pinterest et Firecrawl ne permettent pas de lire les comptes concurrents directement (scraping refusé) ; recherche faite via les pages d'idées Pinterest France indexées.
- **`pins.yml` (autorisé par l'utilisateur le 07/10)** :
  1. pins avec lien : la pastille « GUIDE GRATUIT » devient une **carte guide** (couverture dessinée du guide, son vrai titre « Quand le cerveau refuse de dormir », « routine anti-rumination + 30 jours d'exercices », « lien dans l'épingle ») ;
  2. pins sans lien : pastille **« À GARDER · enregistre l'épingle »** (les enregistrements font circuler les pins) ;
  3. **`utm_content` propre à chaque pin** (titre en minuscules sans accents) : plus jamais ~7 épingles par jour vers exactement la même adresse.
  Rendu des 286 pins à venir × 2 visuels (572) : 0 sans photo, 0 chevauchement, rien sous la carte ; un pin (« Stress des parents ») a eu ses étapes raccourcies pour garder sa photo.
- **Site** : la balise `p:domain_verify` est déjà sur la page ; l'API répond que la vérification est en cours (code 75).
- **2e guide gratuit** (choix de l'utilisateur : cortisol & stress) pour donner un lien aux thèmes énergie / alimentation / stress : contenu rédigé par Claude, page systeme.io à créer par l'utilisateur ; une fois l'adresse connue, l'ajouter au pipeline (thèmes concernés retirés de `THEMES_SANS_LIEN` avec leur propre lien).

## 37. Branchement du 2e guide (plan anti-cortisol) préparé, inactif (07/10/2026)

Demandé par l'utilisateur (« fais le point 2 »). La page systeme.io n'existe pas encore (création impossible depuis la session : pas d'accès à l'éditeur systeme.io, son API ne crée pas de pages).
- **`pins.yml`** : `LIEN_GUIDE_CORTISOL = ""` (inactif), `THEMES_GUIDE_CORTISOL = {"energie", "alimentation"}`, `guide_du_pin()` choisit « sommeil » (LIEN_PAGE), « cortisol » ou aucun lien ; carte d'image dédiée (« PLAN GRATUIT · lien dans l'épingle / « Le plan anti-cortisol en 7 jours » / 7 gestes simples + tableau de suivi ») ; la rotation donne aux thèmes du plan le même poids que les autres thèmes avec lien une fois actif.
- **`pins.json` / `pins_saisonniers.json`** : 24 pins avec `"guide": "cortisol"` et `description_guide_cortisol` (même texte, dernière phrase remplacée par un appel au plan, ≤ 495 caractères, fins toutes différentes), dont 4 pins cortisol des thèmes système nerveux / fatigue qui quitteront le guide sommeil pour le plan ; 5 pins énergie hors sujet pour le plan (musique, volant, énergie sociale, organisation, détox dopamine) en `"guide": "aucun"`.
- **Tests** : mode inactif, 284 pins à venir → 0 différence de lien ou de description avec avant ; mode actif simulé → 34 pins vers le plan, 68 visuels avec la carte cortisol, 0 sans photo, 0 chevauchement ; rendu actuel 556 visuels, 0 défaut. 7 pins avaient des étapes d'image mal formées (phrase d'intro coupée, émoji 📌 non affichable) : étapes réécrites.
- **Activation** (quand l'utilisateur donne l'adresse) : remplir `LIEN_GUIDE_CORTISOL` dans `pins.yml`, vérifier la page (titre réel du guide sur la carte), pousser. `videos.yml` n'est pas branché (vidéos énergie/alimentation toujours sans lien).

## 38. Page systeme.io du plan anti-cortisol créée par l'API (07/10/2026)

Demandé par l'utilisateur (« essaie de te connecter à systeme.io », clé d'API publique fournie ; la clé n'est enregistrée nulle part dans le dépôt). La section 37 affirmait à tort que l'API ne crée pas de pages : elle le permet (`POST /api/funnels`, `POST /api/page-editor/page-schema`, `PUT /api/page-editor/pages/{id}/save`). Appels faits depuis le bac à sable Composio (le conteneur de session n'atteint pas api.systeme.io). Le serveur MCP de systeme.io demande une clé MCP distincte (401 avec la clé publique).
- **Créé** : tunnel « optin » 7680510 ; page de capture https://lp.contactapaisement-mental.fr/63d489c7 ; page de remerciement https://lp.contactapaisement-mental.fr/e7346dbb avec téléchargement du PDF (jsDelivr, sha complet) et renvoi vers le guide sommeil. Détail et identifiants : `guides/page-systeme-io-cortisol.md`.
- **Limites du plan gratuit** : tags (422), campagnes (403) et nouvelles règles d'automatisation bloqués → livraison par téléchargement immédiat, textes adaptés (aucune promesse d'e-mail). E-mail de livraison préparé (13068257) mais non relié ; règle 2045419 du guide sommeil laissée intacte.
- **Vérifié** (captures mobile et ordinateur, 07/10) : textes complets, 7 cartes jour par jour avec leur texte (blocs IconFeature remplacés par des Card, qui affichaient seulement les titres), image du haut sans texte (la première image générée montrait un livre « CALM WELNESS GUIDE » en anglais), PDF en 200 `application/pdf`. Restent à faire à la main si souhaité : champ e-mail en anglais, image de couverture, SEO de la page — l'API ne les expose pas.
- **Branchement des pins : activé le 07/10 avec l'accord explicite de l'utilisateur** (« oui branche ») : `LIEN_GUIDE_CORTISOL` rempli dans `pins.yml`. Contrôles avant mise en ligne : script intégré compilé, 33 pins de `pins.json` (16 energie, 13 alimentation, 4 système nerveux) + 1 pin saisonnier vers le plan, 195 vers le guide sommeil, 51 sans lien dont aucun avec un appel au guide, descriptions ≤ 495 caractères, 68 visuels avec la carte cortisol (0 sans photo, 0 chevauchement), adresse avec paramètres UTM en 200. Ne plus changer l'adresse de la page.
- **Deux guides dans systeme.io** (question de l'utilisateur) : oui, les tunnels coexistent (« Dormir enfin paisiblement », « Page de vente », « Plan anti-cortisol en 7 jours ») ; le plan gratuit est désormais à sa limite de 3 tunnels. Chaque pin mène à un seul guide selon son thème : le plan cortisol donne un lien à des pins qui n'en avaient pas, sans en retirer au guide sommeil.

## 39. Diagnostic clics sortants : le blocage est la diffusion, pas le taux de clic (07/10/2026)

Demande de l'utilisateur : « faire exploser les clics sortants ». Données réelles Pinterest (Composio, `PINTEREST_GET_ACCOUNT_ANALYTICS`, `GET_TOP_PINS`, `GET_PIN_ANALYTICS` sur les 96 pins réguliers publiés du 24/09 au 07/10) :
- **Compte** : impressions ~950/jour début septembre → ~1 500/jour fin septembre (pics 2 000-2 800), clics sur l'épingle ~55 → ~100/jour, clics sortants 0 avant le 24/09 puis ~2/jour (24 du 24/09 au 05/10).
- **Les pins avec lien convertissent bien quand ils sont vus**, surtout les sujets nuit/ruminations reliés au guide sommeil : « Réveil à 3h du matin la tête pleine » 64 vues → 4 clics sortants, « Ton cerveau ne s'arrête pas la nuit ? » 66 → 2 ; ensemble des pins réguliers ≈ 0,55 % des vues, ≈ 6 % des clics sur l'épingle.
- **Mais ils sont à peine diffusés** : 10 à 70 vues par pin, presque toutes le jour de publication puis ~0, et **0 enregistrement sur les 96 pins**. Vidéos (7) et carrousels (2) : même profil (4 à 82 vues, 0 enregistrement).
- **~90 % des vues vont aux anciens Idea Pins faits à la main** (déc. 2025 – mai 2026 ; n°1 « 5 gestes doux pour apaiser le corps dès le matin » : 9 574 vues, 246 clics, 121 enregistrements en 30 jours). **Un lien sur un Idea Pin ne donne presque rien** : les 3 Idea Pins qui en ont un (« 6 étapes pour débloquer ton mental », « Si ton cerveau ne s'arrête jamais la nuit », « La formule anti-fatigue mentale… ») = 6 228 vues → 1 clic sortant sur 30 jours. Ajouter le lien aux 31 anciens Idea Pins (`liens-anciens-pins.md`, toujours sans lien au 07/10) n'est donc plus une priorité.
- **Site non revendiqué** : la racine `https://lp.contactapaisement-mental.fr/` renvoie 404 (pas de balise `p:domain_verify`) ; la balise n'est que sur `/tonguide`. Solutions : enregistrement DNS TXT `pinterest-site-verification=87ca126286ea799c1471c06852fd9bff` chez le gestionnaire du domaine, ou page servie à la racine du sous-domaine avec la balise.
- **Conséquence** : pour multiplier les clics sortants, il faut multiplier les vues des pins avec lien (diffusion), en priorité sur les sujets qui convertissent (nuit, ruminations, routine du soir → guide sommeil). Plus de volume au même format ne suffit pas (≈ 30 vues × 0,5 % par pin).

## 40. Plan clics sortants : banque sommeil rechargée, rotation sommeil ×3, vidéos reliées aux guides (08/10/2026)

Demandé par l'utilisateur (« fais le 1, 2 et 3 », suite au diagnostic de la section 39 ; accord explicite pour modifier `pins.yml` et `videos.yml`). Statistiques par pin relues le 08/10 (`PINTEREST_GET_PIN_ANALYTICS`, 24/09-07/10, 107 pins créés depuis le 20/09, ceux des 06-07/10 encore à 0 faute de données remontées) :
- **14 des 15 clics sortants viennent d'épingles sur la nuit, le soir ou les ruminations** (12 sur le sommeil, plus « Pensées catastrophes du soir » et « La liste du lendemain ») ; le 15e vient de « Mental bloqué : 5 étapes douces ».
- Pins réguliers avec lien, sujet nuit/soir (39 pins) : 37,7 vues, 4,4 clics sur l'épingle et 0,33 clic sortant par pin (8,8 pour 1 000 vues). Autres sujets avec lien (25 pins) : 23,3 vues, 1,4 clic et 0,08 clic sortant par pin (3,4 pour 1 000 vues). Pins sans lien : 0 clic sortant, comme attendu.

**1. Banque rechargée** : 24 pins sommeil inédits (nuit, ruminations, routine du soir), tous reliés au guide sommeil, insérés un sur deux parmi les pins sommeil existants (après les 3 pins saisonniers d'automne, avant ceux de décembre). Titres de 41 à 55 caractères, mot-clé en tête ; descriptions ≤ 495 caractères (corps 380-450, 8 hashtags, `#sommeil` en tête) ; 18 sur 24 avec un appel au guide, toutes les fins différentes ; 6 fins informatives, sans appel au guide (renvoi vers un médecin ou le 15 là où le sujet le demande). `verifier_banque.py` : 325 titres à venir, 0 doublon. Relecture des sujets à la main contre toute la banque, les pins en ligne, les kits et l'archive des doublons : 10 sujets écartés pendant la rédaction parce qu'ils existaient déjà sous un autre titre (bruxisme, ancrage 5-4-3-2-1, bouillotte, pleurer, toucher/câlin, désordre, cercle du contrôle, respiration alternée, fredonner, phrases contre le mental). Rendu des 24 pins × 2 visuels : 0 sans photo, 0 chevauchement.

**2. Rotation** (`pins.yml`) : `POIDS_THEME = {"sommeil": 3.0}` : le thème sommeil passe trois fois plus souvent qu'un autre thème avec lien (les thèmes sans lien restent à 0,5). Simulation sur 21 jours à partir du 08/10 : thème sommeil 2,2 → 4,2 pins/jour, pins menant au guide sommeil 6,7 → 7,5/jour, pins sans lien 2,0 → 1,2/jour, plan cortisol ~1,3/jour (inchangé). Le stock sommeil (66 + 24) est presque épuisé au bout de ~3 semaines : **recharger le thème sommeil vers fin octobre** (contrôle de stock prévu le 21/10).

**3. Vidéos** (`videos.yml`) : même choix de guide que `pins.yml` (`LIEN_GUIDE_CORTISOL`, `THEMES_GUIDE_CORTISOL = {"energie", "alimentation"}`, champ `"guide"` : `"cortisol"` ou `"aucun"`, `description_guide_cortisol`), `utm_content` = identifiant de la vidéo, et nouveau champ `fin_avec_lien` : texte de la dernière scène utilisé seulement si la vidéo porte un lien (sinon la scène « Sauvegarde ce Pin… » d'origine reste). Dans `videos.json`, 16 des 19 vidéos à venir : 12 avec le guide sommeil (appel ajouté à la description, pont « si ça te suit le soir » pour les vidéos stress) et 4 vers le plan anti-cortisol (3 alimentation + « Ton cerveau fonctionne par cycles de 90 minutes », marquée `"guide": "cortisol"` car c'est le jour 5 du plan). Restent sans lien : 2 procrastination et « La fatigue décisionnelle ». Tests : simulation des 19 vidéos (bon guide, descriptions ≤ 490 caractères, aucun appel au guide sans lien), vidéo rendue en mode test (dernière scène « Plan anti-cortisol gratuit : en lien » lisible), et plan cortisol désactivé : la même vidéo retombe sans lien avec sa scène d'origine.

## 41. Aucune photo réutilisée : règle codée dans les workflows (08/10/2026)

Consigne de l'utilisateur : « je ne veux aucun doublon au niveau des images », avec accord explicite pour modifier `pins.yml` et `videos.yml`. Constat avant le changement : aucune image finale identique (texte toujours différent, contrôle md5 en place), mais **25 photos de fond déjà publiées 2 ou 3 fois** sur 124 pins depuis le 24/09 et **30 photos communes à des pins et à des vidéos**. Cause : `choisir_fond()` tournait en `compte % nombre de photos` sur des sous-ensembles différents selon la largeur, donc des photos revenaient avant d'avoir épuisé le thème, et les vidéos puisaient dans les mêmes photos.
- **`outils/photos_uniques.py`** (nouveau) : liste des photos déjà publiées (`historique.json` champ `fond`, `historique_videos.json` champ `photos` ou scènes de `videos.json`, et `photos_utilisees_hors_historique.json` pour les cas non notés : `fond-58.jpg`, diapositive du carrousel du 29/09 identifiée par comparaison d'images). Ne propose que des photos classées sous le thème exact, jamais publiées.
- **`pins.yml`** : `choisir_fond()` supprimé ; un pin dont le thème n'a plus de photo inédite attend (rotation sur les autres thèmes) ; plus aucune photo inédite → le run s'arrête sans publier (message explicite). Visuel clair sans photo inédite d'au moins 800 px → ce pin passe en visuel sombre. Contrôle final après le rebase : photo publiée entre-temps par un autre run → annulation.
- **`videos.yml`** : au plus 3 photos inédites par vidéo, chacune sur un bloc de scènes consécutives (photos prévues gardées si inédites, sinon photos inédites du thème) ; les photos utilisées sont notées dans `historique_videos.json` (`photos`) ; contrôle juste avant l'envoi à Pinterest contre `historique.json` à jour.
- **Vérifié** : aucune photo de `fonds/` n'est la copie d'une autre ni d'une photo des kits Idea Pins (empreintes 16×16) ; simulation de 600 publications : 79 pins publiables avec les photos actuelles, 78 photos toutes distinctes et jamais publiées, puis arrêt le 16/10 faute de photos (posture anti-stress déjà sans photo inédite) ; 18 vidéos sur 19 réalisables ; les deux workflows exécutés en mode test.
- **Recharge de photos (08/10, accord de l'utilisateur pour un nouveau workflow)** : le conteneur des sessions n'atteint aucune banque d'images (Pexels, Unsplash, Pixabay refusés par le proxy). `.github/workflows/photos.yml` + `outils/importer_photos.py` téléchargent les photos listées dans `photos_a_importer.json` vers `photos_attente/` (zone d'attente jamais utilisée par le pipeline, rien n'est publié) ; registre `photos_sources.json` (source, page, licence, statut « à trier / gardée / refusée »). Recherche des photos par Firecrawl sur Pexels (Unsplash bloque les robots, Pixabay fonctionne). Tri à l'œil sur planches de contrôle : refus du texte en anglais dans l'image (journal, coussin « INSOMNIA », dos de livres), des photos suggestives, des médicaments visibles, des enfants, des quasi-jumelles d'une même séance (une seule gardée), des photos déjà présentes (empreinte : `pexels-3771069` = `photo_posturesantistress_3771069.jpg`), et des recadrages sans visage ni sujet lisible. Photos gardées déplacées dans `fonds/` (classées dans `fonds_themes.json`), visages repérés (`outils/cadrage_fonds.py` adapté aux seules nouvelles photos, sans écraser les corrections manuelles) et recadrages vérifiés sur des épingles de test. Lot 1 : 71/98 gardées ; lot 2 : 95/126 ; lot 3 (Pexels + Pixabay) : 65/91 ; lot 4 (Unsplash, via le connecteur officiel Unsplash de la session, résultats premium/sponsorisés exclus) : 65/169 au premier tri, puis **32/169 après une 2e revue demandée par l'utilisateur** (« beaucoup de photos de Unsplash ne correspondent pas à mes sujets ») — retirées : 17 portraits « yeux fermés au soleil/au vent » classés système nerveux (série répétitive, aucun geste d'apaisement lisible ; gardés seulement main sur la poitrine, bras croisés sur soi, méditation), des personnes souriantes ou détendues avec leur téléphone classées procrastination, des chambres de catalogue/décoration, une lampe seule. **Leçon : sur Unsplash, une recherche « calm breathing » renvoie surtout des portraits de mode ; ne garder que les photos où le sujet du thème se voit sans légende** (fatigue, téléphone à la place du travail, douleur nuque/épaule, lit/chambre du soir, geste de respiration). 3 photos trop précises pour la rotation réservées à leur pin (champ `photo`, classées `dedie`) : bureaux debout → « Debout ou assis au travail… » et « Stress au travail : 3 réglages simples de ton bureau », forêt → « Bain de forêt… » (cadrage noté à la main). Après la 2e revue : 457 photos dans `fonds/`, simulation de toute la banque (301 pins) : 300 photos distinctes, aucune déjà publiée, aucun visuel clair basculé en sombre. Une fois les vidéos comptées (3 photos max par vidéo), il manquera environ 17 photos `systemenerveux`, 5 `blocagemental`, 3 `procrastination`, 2 `posturesantistress`, 1 `fatiguementale` en fin de banque (les pins concernés attendront, aucune réutilisation) — à viser au prochain import. Fusionner `main` avec `git -c merge.directoryRenames=false merge -X no-renames` (sinon git « déplace » les nouvelles photos de `photos_attente/` vers `fonds/`).
- **Stock** (08/10, avant recharge) : 95 photos inédites pour 300 pins à venir. Source choisie par l'utilisateur : Hugging Face (gratuit, ~5/jour) + photos libres de droits Pexels et autres banques gratuites, triées pour écarter tout hors sujet. `carousel.yml` (lancement manuel uniquement) n'applique pas encore cette règle : ne pas le lancer sans l'adapter.

## 42. Site web contactapaisement-mental.fr : pont entre Pinterest et la formation (08/10/2026)

**Demande de l'utilisateur** : « avec ce nom de domaine crée-moi un site bien référencé sur Google et pour les IA », « un pont entre mon compte Pinterest et ma formation », hébergé dans `pins-clarte` (choix de l'utilisateur, l'intégration GitHub de la session ne peut pas créer de dépôt).

- **Domaine** : `contactapaisement-mental.fr` acheté chez OVH le 22/12/2025 (registre .fr, payé jusqu'au 22/12/2028), DNS chez OVH. `lp.` = pages systeme.io (CNAME CloudFront, ne pas toucher), racine et `www` = page d'attente OVH avant le site. MX OVH à garder.
- **Construction** : site statique généré par `site/outils/construire.py` (sources dans `site/contenu/`, photos prises dans `fonds/`), publié par `site/outils/publier.sh` sur la branche **`gh-pages`** (GitHub Pages, gratuit, HTTPS). Le pipeline Pinterest (branche `main`) n'est pas concerné.
- **Parcours** : épingle → article (sujet correspondant) → carte du guide gratuit adapté (sommeil ou plan anti-cortisol, inscription sur systeme.io) → pour les articles soir/sommeil/système nerveux, encart vers la page `/la-formation/` (contenu fidèle à la page de vente : 6 modules, 28 soirs, audios, kit de 7 fiches, 37 €, garantie 7 jours, « pas de faux avis ») → bouton vers la page de paiement `/689e4290`.
- **Référencement** : données structurées (Article avec auteur et sources, FAQPage, BreadcrumbList, Course avec offre à 37 €, WebSite, Organization), sitemap, flux RSS, balises « article » pour les épingles enrichies Pinterest, `p:domain_verify` sur l'accueil (revendication du domaine sans DNS), `robots.txt` ouvert aux robots IA, `llms.txt` + `llms-full.txt`, clé IndexNow. Aucun cookie, aucune mesure d'audience, aucun script.
- **Contenu santé** : 10 articles de fond (1 300-1 800 mots) rédigés avec sources vérifiées une à une (Inserm, HAS, Ameli, INRS, études PMC), section « Quand consulter », 3114 / 15 / 112 rappelés ; auteur « Yacine », non professionnel de santé (dit sur `/a-propos/`, histoire personnelle à fournir par l'utilisateur, rien d'inventé).
- **Photos** : 10 photos Pexels/Unsplash de `fonds/`, réservées au site dans `photos_utilisees_hors_historique.json` (jamais réutilisées sur Pinterest).
- **09/10 : nouvel accueil « biophilic dark »** (demande de l'utilisateur : page unique « effet WOW », Bento Grid, test interactif, au tutoiement) : `site/contenu/accueil.html` (héro « Ton système nerveux mérite une trêve. » avec réseau animé qui respire à 6 cycles/min, test de charge en 3 questions avec jauge et 3 priorités personnalisées, 7 tuiles de verre dépoli avec liseré qui suit la souris, orbe de respiration, 4 chiffres sourcés, 6 articles, FAQ, guides et formation). Le générateur en fait `index.html` et une version artefact (`ARTEFACT=chemin python3 site/outils/construire.py`). Tout le site passe aux mêmes couleurs (#080C10, #3A5F43, #DFD5C6) et polices **Syne + Plus Jakarta Sans installées sur le site** (`site/contenu/polices/`, licence SIL OFL, aucun appel à Google). Écarts volontaires au cahier des charges : chiffre « -37 % » remplacé par le vrai résultat (+37 % de cortisol le soir après une nuit écourtée, Leproult 1997) ; le test est présenté comme un indice de bien-être, pas une mesure du cortisol ; l'e-mail se laisse sur la page systeme.io du plan anti-cortisol (une page statique ne peut pas l'envoyer, un champ factice tromperait le visiteur).
- **09/10 : optimisation pour les IA et E-E-A-T** (demande de l'utilisateur : définitions directes, listes et tableaux comparatifs, études citées avec leur université, liens d'autorité, « À propos » détaillé). Les 10 articles ont été restructurés : chaque partie commence par une réponse directe ou une définition, 2 à 7 tableaux par article, chaque étude nommée dans le texte avec université, revue et année (affiliations vérifiées dans Europe PMC, Crossref et HAL, aucune devinée), aucun fait ajouté sans source. Sous chaque article : bilan des sources (« 8 sources : 1 source officielle, 4 références médicales, 3 publications scientifiques ») et type affiché à côté de chaque source (`TYPES_SOURCES` dans `construire.py`). Nouvelle page `/methode-editoriale/` (hiérarchie des sources, 7 étapes de vérification, liens d'intérêt, corrections, mention honnête de l'usage d'outils d'IA pour la recherche et la rédaction), reliée par `publishingPrinciples` dans les données structurées ; « À propos » réécrit (auteur « Yacine Nettour », thèmes, engagements vérifiables) — l'utilisateur a confirmé le 09/10 ne pas être professionnel de santé : « juste électricien mais passionné de ces sujets » (ajouté tel quel sur `/a-propos/`) ; **rien d'autre n'a été inventé (ni diplôme, ni vécu, ni date)**. Accueil : définition du cortisol, universités sous les chiffres, tableau « leviers anti-cortisol comparés ». Sur mobile, tous les tableaux passent en fiches (`data-label`).
- **09/10 : cohérence visuelle vérifiée** (demande de l'utilisateur) : couleurs nuit/vert/lin, logo lune, illustrations (réseau qui respire, courbe du cortisol, icônes) et les 10 photos jugées cohérentes avec les sujets, contrastes du texte ≥ 7:1. Appliqué avec son accord : teinte commune des photos d'articles (`.teinte`, photos très sombres exclues automatiquement, luminosité < 50/255) et mouvements calmés (accueil : 14 animations continues → 3 : bouton principal lent, mot « trêve. », aurore lente ; autres pages : 0, dégradés seulement au survol) ; animations coupées si le visiteur réduit les mouvements.
- **09/10 : nom et adresse confirmés par l'utilisateur** : le site s'appelle « Clarté Mentale » et reste sur **contactapaisement-mental.fr** (les variantes clartementale.fr/.com et clarte-mentale.fr/.com sont toutes déjà enregistrées par des tiers, vérifié par RDAP ; le domaine actuel porte déjà les pages systeme.io `lp.` vers lesquelles pointent les épingles publiées). Ne pas proposer de changement de domaine. **Adresse principale avec « www. »** (choix de l'utilisateur, 09/10) : `www.contactapaisement-mental.fr` (fichier `CNAME`, `url` de `site.json`) ; la racine `contactapaisement-mental.fr` est redirigée vers le www par GitHub Pages dès que ses 4 enregistrements A sont en place. Au moment de revendiquer le site sur Pinterest et Search Console, utiliser l'adresse avec www.
- **09/10 soir : DNS OVH faits par l'utilisateur** (4 A vers GitHub, `www` en CNAME, vérifié sur ns110.ovh.net, 8.8.8.8 et 1.1.1.1) : le site répond en http sur www (la racine y redirige) ; certificat HTTPS en cours chez GitHub (« DNS Check in Progress »), « Enforce HTTPS » à cocher ensuite. Lighthouse mobile : articles et formation 100/100/100/100, accueil 87 en vitesse (animation du réseau).
- **09/10 : points 1, 3 et 4 du plan d'amélioration (accord de l'utilisateur)** : rappel du guide gratuit au milieu de chaque article ayant un guide (avant le 3e intertitre, `utm_content=milieu` ; la carte de fin porte `utm_content=fin`) ; 3 pages thème `/mieux-dormir/`, `/stress-et-systeme-nerveux/`, `/charge-mentale-et-burn-out/` (définition d'abord, tableau « par où commencer », articles, guide ; `themes` dans `site.json`), fil d'Ariane des articles par leur thème, liens dans le pied de page, l'accueil, la liste et `llms.txt` ; 1 à 4 liens internes par article posés sur des mots déjà présents (aucune affirmation ajoutée). Mesure d'audience préparée mais **inactive** tant que `site.json` → `mesure` est vide (jeton Cloudflare Web Analytics, sans cookie ; code Google facultatif) ; le générateur refuse de l'activer tant que les mentions légales disent « aucun outil de mesure d'audience ».
- **09/10 soir : HTTPS actif** (certificat GitHub valable jusqu'au 07/01/2027, renouvelé automatiquement, « Enforce HTTPS » coché) ; **Search Console** validée par l'utilisateur (propriété Domaine, TXT chez OVH), sitemap envoyé ; IndexNow : 20 adresses acceptées (202). **Site revendiqué sur Pinterest** à la demande de l'utilisateur, par l'API (`POST /user_account/websites`, méthode balise meta `p:domain_verify` déjà sur l'accueil) : domaine `contactapaisement-mental.fr` « verified » le 09/10 à 19:57 UTC, et le lien du profil Pinterest est passé de la page du guide à `www.contactapaisement-mental.fr`.
- **09/10 soir : mesure d'audience activée** (Cloudflare Web Analytics, jeton fourni par l'utilisateur, code de type module sur les 21 pages, jamais dans la version artefact). Cloudflare indique ne pas utiliser de cookie ni de stockage navigateur et ne pas identifier les visiteurs (vérifié sur cloudflare.com/web-analytics) ; mentions légales réécrites en conséquence (éditeur de l'outil, données globales, liens vers la présentation et la politique de confidentialité de Cloudflare).
- **09/10 soir : améliorations demandées (« améliore mon site, réfléchis »)** : (1) bouton « Enregistrer sur Pinterest » sur chaque article — simple lien `pinterest.com/pin/create/button/` (aucun script ni cookie) — avec une image verticale 1000x1500 par article (`img/epingle-<slug>.jpg` : photo en haut, titre dans un bandeau séparé, police Poppins) ; (2) nouvel article **« Cortisol et sommeil »** (`/cortisol-et-sommeil/`, 9 sources : Inserm, Assurance maladie ×2, Leproult 1997 et Spiegel 1999 — Université de Chicago —, Balbo 2010, Vgontzas 2001 — Université d'État de Pennsylvanie —, Drake 2013, Laborde 2022 ; résumés et chiffres vérifiés dans Europe PMC, phrases d'ameli.fr vérifiées mot pour mot), photo `pexels-6598243.jpg` réservée au site ; (3) comparatif « guide gratuit ou formation » sur `/la-formation/` (contenu réel des modules) ; (4) vitesse de l'accueil 87 → 98 (animation à 30 images/s, démarrée après le chargement) ; en-têtes de tableau vides lus « Critère » par les lecteurs d'écran ; (5) **défaut corrigé** : les adresses de source contenant des parenthèses (DOI) étaient coupées — le lien de l'étude de Zurich dans « Baisser son cortisol » ne menait nulle part.
- **09/10 nuit : test de stress et d'anxiété (demande utilisateur : « élargir le questionnaire » avec des échelles validées, et « personnaliser les résultats » par profil)**. Nouvelle page `/test-stress-anxiete/` et même test sur l'accueil (moteur commun `site/contenu/test/test.js` + `test.css`, injectés à la construction) : partie 1 = **GAD-7** reproduit mot pour mot (version française du Département de médecine de famille et de médecine d'urgence de l'Université de Montréal, « Aucune permission requise pour reproduire, traduire, afficher ou distribuer ») ; seuils 5/10/15 et « 10 ou plus = évaluation recommandée » vérifiés dans le manuel officiel PHQ/GAD-7 (phqscreeners.com) ; validation Spitzer 2006 vérifiée (Europe PMC). Partie 2 = 6 questions d'orientation propres au site (2 par domaine : nuits, travail — épuisement et prise de distance, deux des trois dimensions OMS du burn-out —, corps), présentées comme non validées. Profils : « Nuits et ruminations » (guide sommeil + mention de la formation), « Épuisement lié au travail » (médecin traitant / médecin du travail, plan anti-cortisol seulement « en complément »), « Corps en alerte » (plan anti-cortisol), « Pas d'axe dominant » ; égalité : travail > nuits > corps ; 2e axe affiché s'il atteint 3/6. **Règles de sécurité** : GAD-7 ≥ 10 → consultation mise en avant, formation jamais proposée ; ≥ 15 → aucun guide ni produit ; 3114/15/112 toujours affichés ; calcul dans le navigateur, rien n'est envoyé. **PSS (Perceived Stress Scale) non intégrée** : autorisation préalable obligatoire via ePROVIDE (Mapi Research Trust, gratuite) + accord du traducteur pour la version française, et pas de seuils selon le laboratoire de Sheldon Cohen (Carnegie Mellon) — à n'ajouter que si l'utilisateur obtient ces autorisations. Vérifié : 5 jeux de réponses × 2 pages × 2 largeurs (scores, profils, offres), 0 erreur JS.
- **09/10 nuit : photo de l'auteur** envoyée par l'utilisateur (176 × 176, métadonnées retirées) : `site/contenu/img/yacine-nettour.jpg`, affichée sur `/a-propos/`, en petit dans la ligne auteur des articles, et `image` du schema Person.
- **09/10 nuit : décalage de mise en page (CLS)** signalé par Cloudflare (17 % de chargements « médiocres », élément `section.hero::before`). Causes réelles : changement de police au chargement (Syne extra-gras 61 % plus large qu'Arial, 72 % plus large que Roboto) et largeurs en `ch` (dépendent de la police). Corrections : polices de secours mises à l'échelle par graisse (`size-adjust`, Arial/Helvetica et Roboto, dans `style.css`, reprises par l'accueil), largeurs en `em`, grand titre de l'accueil en `font-display: block` (« Syne bloc », même fichier), fond décoratif du héros positionné en pixels. Mesure locale (réseau lent simulé) : CLS 0,31 → 0,08 sur mobile, 0,27 → 0,08 sur ordinateur. Typographie : espace insécable avant « : ; ? ! » dans tout le texte du site (hors scripts).
- **09/10 nuit : article « Alimentation anti-stress : ce que la science dit vraiment »** (`/alimentation-anti-stress/`, demande utilisateur « parler plus alimentation », thème stress, guide plan anti-cortisol). 20 sources vérifiées : Epel 2001 (UCSF, stress et alimentation sucrée), Su 2018 (oméga-3 et anxiété, effet seulement ≥ 2 g/j), Kiecolt-Glaser 2011 (Ohio State), Boyle 2017 (Leeds, magnésium : preuves faibles), Lane 2024 (Deakin, BMJ, ultra-transformés : association), Jacka 2017 (SMILES, dépression), Lovallo 2005 et Drake 2013 (caféine), EFSA (400 mg/j), NIH (sources de magnésium), INSV, 6 pages Manger Bouger (PNNS), Santé.fr (TCA), 3114, MSD (ashwagandha). Photo : `fonds/fond-94.jpg` (seule photo alimentation prévue ni par un pin ni par une vidéo), recadrée dans `site/images/alimentation-anti-stress.jpg` et réservée au site dans `photos_utilisees_hors_historique.json`. Types de sources ajoutés : Manger Bouger, EFSA, NIH (seulement `ods.od.nih.gov` : une règle `nih.gov` classait à tort les études de PubMed Central en sources officielles, corrigé avant publication). Espaces insécables aussi entre un nombre et son unité.
- **09/10 nuit : audios de respiration guidée** (demande utilisateur « mettre des audios », acceptée « si ça améliore le site »). Page `/respiration-guidee/` avec 3 MP3 sans voix (3, 5 et 10 min ; respiration 4-6 = 6/min) fabriqués par `site/outils/audios_respiration.py` : sons synthétisés par calcul (souffle filtré qui monte à l'inspiration et redescend à l'expiration, clochette aiguë = inspirer, clochette grave = expirer, fond discret ; 8 s d'introduction, fondu final ; piste de 10 min aux repères adoucis dans le dernier tiers) — aucune banque de sons, aucune voix de synthèse, aucun service payant. Vérifié par calcul (période 10,0 s, crête −3,7 dBFS, RMS −20,5 dBFS, 0 saturation, 0,35 % d'énergie au-dessus de 2 kHz) et dans Chromium (lecture MP3, phase « Inspire / Expire » affichée d'après la position de lecture, une seule piste à la fois). Sources de la page : Laborde 2022, Lehrer & Gevirtz 2014, Balban 2023 (Stanford, 5 min/jour), Ameli, Service-Public, 3114, INSV ; schéma `AudioObject`. Liens depuis l'accueil (tuile respiration), le test (profils travail et corps), 3 articles, À propos et le pied de page. La page `construire_page_outil()` sert désormais au test et aux audios. **Personne n'a encore écouté ces audios** : demander l'avis de l'utilisateur et les régénérer (sons, volume, durées) si besoin.
- **09/10 nuit : musique de détente ajoutée aux audios** (demande utilisateur « trouve une musique de détente profonde »). « Deep Relaxation », Kevin MacLeod (incompetech.com, 51 min, piano/harpe/synthé, sans tempo marqué), licence **Creative Commons Attribution 4.0** vérifiée sur la FAQ d'incompetech (gratuit, usage commercial permis, **crédit visible obligatoire** : « Titre Kevin MacLeod (incompetech.com) Licensed under Creative Commons: By Attribution 4.0 »). Téléchargée par l'atelier Composio (le conteneur n'a pas accès à incompetech) puis transférée par une adresse temporaire Cloudflare R2 (seul chemin qui passe le proxy) ; extrait de 11 min dans `site/sources-audio/` (non publié tel quel, `CREDITS.txt`). Mélange : musique à −23 dB RMS (fondus), fond synthétique supprimé, souffle réduit, clochettes réaccordées sur la tonalité (centrée sur do) : sol = inspirer, do = expirer, do grave = fin ; MP3 stéréo 96 kb/s (2,4 / 3,9 / 7,5 Mo). Mesures : crête −3,5 dBFS, 0 saturation, clochettes ≈ 20 dB au-dessus de la musique dans leur bande (450–1700 Hz). Crédit affiché sous les lecteurs, dans les mentions légales (nouvelle section « Crédits musique »), dans les métadonnées des MP3 et le schéma `AudioObject` (`license`, `contributor`). Mentions légales : les images « Image d'illustration » viennent de la banque d'images de Clarté Mentale, dont une partie créée par ordinateur (origine exacte de `fond-94` non retrouvée dans l'historique).
- **09/10 nuit : audit SEO technique** (demande utilisateur : « avec des balises ou autres solutions, améliorer le référencement » ; backlinks remis à plus tard). Constat : Lighthouse SEO 100/100 sur 5 pages, 1 seul H1 par page, pas de saut de niveau de titre, adresses canoniques, textes alternatifs et dimensions d'images partout, aucune page orpheline ni doublon de titre/description. Corrigé : 4 titres trop longs (pages thème sans le suffixe « | Clarté Mentale », 2 libellés raccourcis ; formation « Formation sommeil : Quand le cerveau refuse de dormir »), 5 descriptions > 160 caractères ; `og:image:alt` sur toutes les pages ; images des articles nommées d'après l'article (`/img/<article>-1200.webp`…) au lieu du nom de la photo ; image du schéma Article fournie aux 3 formats recommandés par Google (16:9, 4:3, 1:1, 1200 px de large, recadrage vérifié à l'œil) ; `articleSection` et `keywords` dans le schéma Article ; plan des images dans `sitemap.xml` (photo principale + image à épingler de chaque article, 24 images). Contrôles : 0 lien cassé, 0 fichier d'image manquant, sitemap XML valide.
- **10/10 : nom de famille retiré du site** (demande utilisateur : « enlève mon nom Nettour dans la page À propos, laisse juste mon prénom »). Auteur = « Yacine » partout (À propos, signature des articles, schéma Person, llms.txt), photo renommée `/img/yacine.jpg`. **Gardé dans les mentions légales** : Service-Public Entreprendre (F31228) impose à un entrepreneur individuel d'y indiquer ses nom et prénom suivis de « EI » — ne pas le retirer de cette page.
- **10/10 : ne pas compter les visites du propriétaire** (l'utilisateur pensait que Cloudflare excluait ses propres vues). Vérifié dans la documentation Cloudflare : une visite = page vue arrivée d'un autre site ou par lien direct, aucune exclusion du propriétaire (filtres par pays, appareil, navigateur, provenance seulement). Mis en place : le script Cloudflare (type module, réglage `data-cf-beacon`, que `beacon.min.js` retrouve par `document.currentScript` ou `querySelector('script[data-cf-beacon]')` — vérifié dans son code) est ajouté à la page par un petit script, sauf si l'appareil porte la marque `cm-ne-pas-compter` ; `/?compter=non` pose la marque (message de confirmation), `/?compter=oui` l'enlève. Testé dans Chromium : 6 cas corrects, 0 erreur. Mentions légales complétées (une seule valeur enregistrée, seulement sur les appareils de l'éditeur).
- **10/10 : menu mobile** (captures de l'utilisateur : « on voit rien » sur le bouton, puis « l'écran se met à sauter » en changeant de page par le menu). (1) Bouton « Recevoir le plan gratuit » illisible : la règle des liens du menu (texte champagne, sans marge) écrasait le style du bouton doré → texte foncé (contraste ≥ 13:1), marges rétablies. (2) Sauts : l'en-tête mobile de l'accueil (logo + bouton menu, 73 px) n'était pas celui des autres pages (logo + liens sur deux lignes, ≈ 145 px) → tout le contenu se décalait à chaque changement de page. Désormais **un seul menu mobile commun** : `site/contenu/menu.css` (ajouté à la fin de `style.css` et dans l'accueil) et `site/contenu/menu.js` (injecté dans chaque page) ; même en-tête partout sous 860 px (vérifié sur 12 pages : 73 px, logo et bouton au même pixel, 0 décalage au chargement). Autres causes de saut retirées : blocage de la page par `overflow: hidden` à l'ouverture (sur Android, il peut faire réapparaître la barre d'adresse) remplacé par un menu qui défile lui-même (`overscroll-behavior: contain`, la page du dessous ne bouge plus, vérifié) ; lien vers une autre page : le menu reste affiché jusqu'à la nouvelle page au lieu de se refermer sur l'ancienne ; lien vers une partie de la page : fermeture sans animation puis défilement doux, la partie s'arrête sous l'en-tête (`main [id] { scroll-margin-top }` ; **pas de `scroll-padding-top` sur `html`** : essayé, il faisait sauter la page de 338 px au simple focus du bouton menu) ; animation du héro redessinée seulement si sa taille change vraiment. Feuille de style appelée avec sa version (`/style.css?v=…`) pour qu'une page neuve n'utilise jamais l'ancien style resté en cache.
- **10/10 : lecture des statistiques Cloudflare par Claude** : connecteur Composio `cloudflare_mcp` (connexion OAuth faite par l'utilisateur le 10/10 ; le connecteur `cloudflare` simple n'a jamais abouti), outil `CLOUDFLARE_MCP_EXECUTE` → `POST /graphql`, requête `rumPageloadEventsAdaptiveGroups` (compte `8654ead30fb080faa87728b9b737d417`, siteTag `0c8895972d944418ae172c4b4dfcd5fe`, mesure active depuis le 09/10 à 20 h 04 UTC). `count` = pages vues, `sum.visits` = visites. Cloudflare ne distingue ni le propriétaire ni les robots : les trier par appareil, pays, provenance et heure (robots vus : paires US iPhone + Windows à la même minute, Linux de centres de données NL/HK qui enchaînent les pages sans provenance). Premier bilan (09/10 22 h 04 → 10/10 7 h, heure de Paris) : 30 pages vues / 19 visites, dont ≈ 18 / 7 du propriétaire (PC Windows, téléphone Android, navigateur intégré d'une appli) et 12 / 12 de robots : aucun visiteur extérieur identifiable. Le téléphone du propriétaire n'est plus compté depuis la nuit (`?compter=non`) ; le navigateur intégré d'une appli a sa propre mémoire et doit être marqué à part. Un scraper Firecrawl n'est pas compté (il bloque les scripts de mesure).
- **À faire par l'utilisateur** : GitHub → Settings → Pages → « Deploy from a branch », `gh-pages` / `(root)` ; OVH → zone DNS : racine en A vers 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (à la place de 213.186.33.5), `www` en CNAME vers `yacinenettour-cyber.github.io.` ; puis « Enforce HTTPS ». Ensuite : Google Search Console et Bing Webmaster Tools, lien du profil Pinterest vers le site.

## 43. Des épingles mènent aux articles du site (09/10/2026)

**Demande** : après l'analyse des statistiques (31 clics sortants en 30 jours, tous vers les pages des guides, aucun vers le site), l'utilisateur répond « Ok des épingles doivent aussi amener vers des articles de mon site » — autorisation explicite de modifier `pins.yml` pour ce changement.

**Associations** : un premier tri automatique par mots-clés rattachait 203 pins à un article, souvent à tort (« Métro bondé et stress » ou « Peur du jugement » vers la routine du soir). Les 282 pins restants ont donc été relus à la main : **70 pins** associés à 11 articles, seulement quand l'article traite vraiment le sujet du pin (ruminations 10, routine du soir 11, système nerveux 15, nerf vague 8, charge mentale 10, cortisol 6, alimentation 4, réveils 3, procrastination du coucher 2, burn-out 1). Champs ajoutés dans `pins.json` : `article` et `description_article` = description d'origine sans les phrases d'appel au guide (une courte question d'amorce restée seule est retirée aussi ; le mot « formation » n'est repéré qu'en mot entier : un premier essai retirait des phrases contenant « informations »), plus une fin propre à chaque pin qui cite l'article (12 modèles × libellé de l'article, aucune fin répétée ; 31 pins sur 70 finissent sans appel faute de place sous 495 caractères, la carte de l'image portant l'appel). Contrôles : 0 phrase utile retirée (relu), 0 mention de guide restante, toutes ≤ 495 caractères, premier hashtag inchangé, aucun pin publié touché, `verifier_banque.py` : 0 doublon.

**`pins.yml`** : `ARTICLES_SITE` (libellés), `article_du_pin()` (article toujours si le pin n'a pas de guide ; sinon tant que les articles font moins de 40 % des pins avec lien des 14 derniers jours, compté avec le nouveau champ `lien` de `historique.json`), `lignes_carte_article()` (carte « ARTICLE COMPLET · lien dans l'épingle », titre de l'article, « gratuit, avec ses sources scientifiques »), `lien_du_pin()` (adresse de l'article + mêmes paramètres UTM ; l'absence de `LIEN_PAGE` arrête toujours la publication d'un pin vers le guide sommeil), pas de phrase d'enregistrement ajoutée après l'appel vers l'article. Rotation des thèmes inchangée.

**Validation avant mise en production** : simulation de 140 publications (14 jours) : 29 vers un article (24 % des pins avec lien), 73 vers le guide sommeil, 20 vers le plan anti-cortisol, 18 sans lien, adresses correctes ; rendus clair et sombre de 8 pins (0 chevauchement, carte lisible) ; exécution réelle du script en mode test sur une copie du dépôt (pin « Cortisol et envies de sucre » → article Alimentation anti-stress, image correcte, code 0).

## 44. Site : une seule offre, le guide sommeil, et le reste par e-mail ; sources repliées (10/10/2026)

**Consigne de l'utilisateur** : « Hiérarchise mes offres : ne donne pas le choix entre le plan, le guide et la formation au même endroit. Capture l'e-mail d'abord avec mon meilleur produit gratuit, puis propose le reste par e-mail. » et « Masque la liste brute des sources derrière un bouton déroulant (accordéon) pour que le visiteur se focalise sur les boutons d'action. »

- **Produit gratuit retenu : le guide sommeil « Quand le cerveau refuse de dormir » (`/tonguide`)**, le seul relié à une séquence d'e-mails (guide envoyé en moins d'une minute, vérifié le 30/09 ; 13 e-mails : conseils puis présentation de la formation ; page de remerciement qui présente la formation). Le plan anti-cortisol (`/63d489c7`) ne déclenche aucun e-mail (forfait gratuit systeme.io : campagnes, tags et règles au maximum, section 38) : un e-mail laissé là n'a aucune suite. Les sujets nuit / ruminations font aussi 14 des 15 clics sortants Pinterest (section 40).
- **Site** : une seule offre partout, le guide. Accueil : bouton de l'en-tête, du menu mobile et du héro → guide ; les trois tuiles du bas (plan, guide, formation) remplacées par une seule offre, avec le visuel du guide. Articles : rappel au milieu et carte de fin = guide, avec une phrase de pont sur les sujets stress et charge mentale (« Si ce stress te suit jusqu'au lit… », règle 4) ; **plus d'encart formation** en fin d'article ; carte du guide placée en dernier, après le bloc Pinterest ; « guide: aucun » (burn-out) toujours sans offre. Pages thème : guide. Page `/guides-gratuits/` (adresse gardée) : « Le guide gratuit », une seule carte. Page formation : seulement l'achat (plus de carte du guide en bas). Test : guide seul (jamais la formation), rien à partir de 15 ; à partir de 10, guide « en complément » de la consultation (comme avant pour le profil nuits). Textes : 3 articles cortisol, test, respiration guidée, À propos, méthode éditoriale. Chaque carte dit ce qui suit l'inscription : guide par e-mail, conseils, présentation du programme, désinscription en un clic. Navigation : « Guide gratuit ». Le plan n'apparaît plus nulle part dans le site généré (vérifié).
- **Le reste par e-mail** : la formation est déjà présentée par les e-mails 4 à 13. Le plan anti-cortisol : e-mail prêt (`docs/systeme-io/email-plan-cortisol.md`, à placer entre les e-mails 3 et 4), **pas encore ajouté** : il faut une clé API systeme.io temporaire de l'utilisateur ou un ajout à la main dans l'éditeur. Les épingles « cortisol » (energie, alimentation, `"guide": "cortisol"`) mènent toujours à la page du plan : à revoir avec l'accord de l'utilisateur (`pins.yml`).
- **Sources repliées** (articles, test, respiration) : `<details>` avec une ligne « Sources · 8 sources : … » ; la liste reste dans la page (moteurs, IA, données structurées) ; `site/contenu/sources.js` l'ouvre quand on touche un exposant [1], la pastille « N sources » du haut ou une adresse `#source-N` (vérifié sur 4 pages : liste ouverte, source visée juste sous l'en-tête). Bloc fermé : 115 à 134 px au lieu de 1 360 à 3 570 px. L'accueil avait déjà ses 10 sources repliées.
- Vérifié : 25 pages générées, 0 lien interne cassé, 64 blocs JSON-LD valides, 20 parcours du test (offre = guide, aucune à 21 points), 0 erreur JavaScript, menu mobile inchangé.

## 45. Refonte du site : crédibilité, mode clair, accessibilité, outils (10/10/2026)

**Demande de l'utilisateur** : cahier des charges complet (crédibilité et transparence, design, SEO, accessibilité RGAA/WCAG, nouveaux outils, plan en 3 phases), en précisant : « je suis électricien de métier, ni médecin, ni psychologue, ni professionnel de santé ». Choix faits par l'utilisateur : tout intégrer au site (pas de code à copier), mode clair + sombre + bouton, newsletter = systeme.io existant (pas de Buttondown/Substack/Mailchimp), **pas de commentaires Giscus ni de formulaire Tally/Formspree**, relecture professionnelle décrite dans la méthode éditoriale (pas de page « comité » vide qui laisserait croire qu'un comité existe).

- **Phase 1** : À propos réécrite (métier, parcours vérifiable, pourquoi, ce que le site n'est pas, dont « pas de conseil personnalisé ») ; section « relu par un professionnel ? » (réponse : pas encore) ; page `/ressources-urgence/` (15, 112, 114, 17, 18, 3114, SOS Amitié, Suicide Écoute, Fil Santé Jeunes, 3040, Nightline, 3919, 119, 3018, Mon soutien psy : chaque numéro et horaire vérifié le 10/10 sur Service-Public F33954, 3114.fr, les sites des associations et ameli.fr) ; rappel d'urgence cliquable sous chaque article et page santé ; bouton « retour en haut » ; `docs/relecture-professionnelle.md` (qui chercher, où, vérification RPPS/ADELI, articles 13 et 20 du code de déontologie médicale vérifiés sur le site du CNOM : jamais le nom d'un médecin à côté d'une offre, e-mail type). **Même jour, consigne de l'utilisateur : « je ne veux rien payer »** : budget et relecture rémunérée retirés du guide, remplacés par des pistes gratuites (entourage, étudiant en fin d'études avec mention exacte de son statut, psychologue contre un lien vers son site) ; ne rien faire reste honnête puisque le site dit qu'il n'est pas relu.
- **Phase 2** : mode clair (`site/contenu/theme.css`, compilé en `:root[data-theme="clair"]` + `prefers-color-scheme: light`, contrastes calculés ≥ 4,5:1), thème appliqué dans le `<head>` avant affichage ; page `/accessibilite/` au format officiel (texte vérifié sur accessibilite.numerique.gouv.fr), « non conforme » faute d'audit RGAA complet, mention dans le pied de page ; corrections : lien d'évitement et animation masquée sur l'accueil ; `/exercices-respiration/` (minuteur visuel 5-5, carrée, 4-7-8 ; études Laborde 2022, Balban 2023 et Vierra 2022 (Université Burapha, PMC9277512) vérifiées) ; `/glossaire/` (16 définitions reprises des articles, 17 sources identiques à celles des articles, DefinedTermSet) ; `/questions-frequentes/` (14 questions, FAQPage) ; mentions légales : choix du thème et journal gardés dans le navigateur, e-mails du guide (conseils + présentation du programme).
- **Phase 3** : `/journal-humeur/` (humeur, stress, nuit de 1 à 5 + note ; `localStorage` « cm-journal », rien n'est envoyé ; copie de sauvegarde JSON, reprise, effacement ; repère « consulte sans attendre » si l'humeur est notée basse sur au moins 80 % de 7 notes ou plus en 14 jours, d'après l'infographie HAS déjà citée) ; `/recherche/` (index de 46 entrées : pages, articles, termes du glossaire ; mots sans accents ; pas de service extérieur ; page en noindex) ; « Rechercher » dans les menus.
- **Vérifié** : audit axe-core WCAG 2.1 A/AA : 0 erreur sur 14 pages × clair/sombre × mobile/ordinateur ; navigation au clavier (lien d'évitement, focus visible) ; aucun débordement à 320 px ; en-tête sur une ligne de 861 à 1 280 px ; 0 lien interne cassé ; titres ≤ 60 et descriptions ≤ 160 caractères ; 0 erreur JavaScript.

## 46. Site : pied de page en 3 colonnes, listes des articles, cartes uniformes (10/10/2026)

**Demande de l'utilisateur** : accord (« Ok ») sur trois améliorations de design proposées : pied de page regroupé, lecture des articles sur téléphone, cartes d'articles de même allure.

- **Pied de page commun** : fonction `pied()` de `construire.py`, utilisée par toutes les pages et par l'accueil (repère `<!--@PIED-->` dans `accueil.html`) ; styles dans `menu.css` (commun aux deux gabarits), variante claire dans `theme.css`. Trois colonnes (Lire, Outils gratuits, Le site), deux sur téléphone ; encart des numéros d'urgence (15, 112, 3114) et lien vers `/ressources-urgence/`. **Ajouter un lien de pied de page dans `pied()` uniquement**, jamais dans `accueil.html`.
- **Listes des articles** : 4 listes (nerf-vague ×2, routine-du-soir-anti-stress ×2) s'affichaient en un seul paragraphe avec des tirets, faute de ligne vide avant la liste ; `md()` ajoute désormais cette ligne vide, et les listes du texte (`class="liste"`) ont un peu d'espace entre les points.
- **Cartes d'articles** (pages articles/thèmes et accueil) : même hauteur par rangée, résumé limité à 3 lignes, temps de lecture en bas de chaque carte. Format des photos gardé en 3/2 : le 16/9 essayé coupait des têtes (carte « Procrastination du coucher »). Corrigé au passage : sur l'accueil, les photos des cartes s'affichaient plus hautes que larges (hauteur de la balise prioritaire sur le format 3/2, `height: auto` manquant).
- **Vérifié** : axe-core WCAG 2.1 A/AA, 0 erreur (11 pages × clair/sombre × téléphone/ordinateur, puis accueil, formation, À propos) ; aucun débordement à 320 px ; liens du pied d'au moins 30 px de haut ; 1 500 liens internes, 0 cassé ; 80 blocs JSON-LD valides ; menu mobile sans saut.

## 47. Site : sons du minuteur de respiration (10/10/2026)

**Question de l'utilisateur** : « Tu as pas mis de sons pour les exercices de respiration ? » Non : le minuteur de `/exercices-respiration/` (cohérence cardiaque, carrée, 4-7-8) était seulement visuel ; seuls les audios de `/respiration-guidee/` (rythme 4-6) avaient des sons.

- **Ajouté** : choix « Clochettes » (par défaut), « Clochettes et musique », « Sans son », modifiable pendant l'exercice. Clochettes synthétisées dans le navigateur (`exercices.js`, Web Audio), identiques à celles des audios guidés : sol pour inspirer, do pour expirer, mi plus discret pour retenir, do grave à la fin. Toutes les clochettes de la séance sont programmées au départ (elles restent à l'heure si l'écran se met en veille). Sur iPhone, `navigator.audioSession.type = "playback"` pour jouer même en mode silencieux (Safari récent).
- **Musique** : `site/contenu/audio/musique-detente-minuteur.mp3` (5 min 30, 80 kb/s, 3,3 Mo), produite par `audios_respiration.py minuteur` à partir du même extrait de « Deep Relaxation » (Kevin MacLeod, CC BY 4.0) ; chargée seulement si on choisit la musique, fondu d'entrée et de sortie. Crédit visible sous le minuteur, dans les mentions légales, les métadonnées du MP3 et `site/sources-audio/CREDITS.txt`. Gratuit (consigne « ne rien payer »).
- **Vérifié** : son réellement produit par la page, enregistré hors ligne : 40 clochettes sur 40 avec la bonne note au bon moment (carrée, 4-7-8, cohérence, 1 min) ; dans Chromium : musique demandée seulement au lancement, reprise au bon endroit, pause à l'arrêt et 7 s après la fin, changement de son en cours d'exercice, écran et clochettes décalés de 61 ms au plus ; axe-core 0 erreur (4 pages × clair/sombre × téléphone/ordinateur) ; aucun débordement à 320 px.

## 48. Site : vrais bols chantants à la place des sons de synthèse (10/10/2026)

**Demande de l'utilisateur** : « Je veux des sons qualitatifs » (après l'ajout des clochettes au minuteur). Les clochettes et le souffle étaient calculés par ordinateur (quelques ondes pures) : ils sonnaient électroniques.

- **Remplacés par de vrais enregistrements de bols chantants tibétains**, dans le domaine public (CC0, Freesound), gratuits : inspirer = bol au maillet doux (steffcaffrey, 449951), expirer = bol frappé au centre, plus grave (dersinnsspace, 421829), retenir = petit bol de 8 cm, plus discret (Truthiswithin, 193022), fin = bol à longue résonance (itinerantmonk108, 553049). Souffle de synthèse supprimé des audios guidés.
- **Choix** : une trentaine d'enregistrements analysés par calcul (une seule frappe nette, résonance qui décroît proprement, ni saturation ni bruit de fond, ni stéréo en opposition de phase, timbre audible sur un haut-parleur de téléphone) ; les écartés et leur motif sont dans `site/sources-audio/bols/CREDITS.txt` (ex. ronflement électrique à 100 Hz, bols frottés qui montent lentement, trois frappes à la suite). Téléchargés par l'atelier Composio puis transférés par une adresse temporaire Cloudflare R2 (le conteneur n'accède pas à Freesound).
- **Préparation** (`site/outils/audios_respiration.py`) : coupe 10 ms avant la frappe principale, filtre sous 60 Hz, frappe adoucie (20 ms), fondu de sortie, volume réglé tel qu'entendu sur un téléphone (graves sous 300 Hz atténués dans la mesure) au niveau des anciennes clochettes, réglées à l'oreille avec la musique. Audios guidés en 128 kb/s (au lieu de 96), musique du minuteur en 112 kb/s.
- **Minuteur** : un seul fichier `audio/bols-minuteur.mp3` (0,9 Mo), téléchargé quand le minuteur apparaît à l'écran (pas en mode économie de données), décodé au premier lancement ; « Préparation des sons… » si le fichier n'est pas encore là (4 s au plus), message et exercice sans son en cas d'échec ; « Sans son » démarre sans attendre. Boutons renommés « Bols chantants », « Bols et musique », « Sans son ».
- **Vérifié** : son produit par la page enregistré hors ligne : 40 bols sur 40 au bon moment (2 à 7 ms) et reconnus comme le bon bol (carrée, 4-7-8, cohérence) ; audios guidés : 158 frappes à 2-7 ms du moment prévu, volume global inchangé (−20,8 dBFS contre −20,7), aucune saturation ; dans Chromium : musique, arrêt, changement de son, chargement lent, échec de chargement, écran et bols décalés de 20 ms au plus ; axe-core 0 erreur ; crédits sur la page, dans les mentions légales et les métadonnées des MP3.

## 49. Site : audit du référencement et optimisations (10/10/2026)

**Demande de l'utilisateur** : « Regarde pour le référencement du site, vérifie et optimise si besoin. » Outils gratuits uniquement.

- **Contrôle technique des 32 pages** (script) : titres 10-60 caractères et uniques, descriptions 70-160 et uniques, adresse canonique, un seul H1, pas de saut de niveau de titre, images avec texte alternatif et dimensions, balises Open Graph, données structurées valides (80 blocs), plan du site cohérent (30 pages indexables, `/recherche/` et la 404 en noindex), ancres : **aucun défaut**.
- **Site réel** (atelier Composio) : toutes les variantes (sans www, http, sans barre finale) redirigent en 301 vers `https://www.…/…/` ; vraie 404 ; robots.txt, sitemap, clé IndexNow, llms.txt et flux RSS en ligne ; réponse en 0,05 s, compression gzip. Search Console : propriété Domaine validée le 09/10 par l'utilisateur, sitemap envoyé (pas de connexion Composio à Search Console : données encore trop récentes de toute façon).
- **Lighthouse mobile** (6 pages) : SEO 100 partout. Corrigé : `/exercices-respiration/` à 77 en vitesse (affichage en 6,5 s) parce que le fichier des bols (0,9 Mo) se téléchargeait à l'ouverture → téléchargé au premier geste sur le minuteur : **100, affichage en 1,7 s, 159 Ko**. Test de stress : la question et le score étaient en H3 sans H2 avant (saut de niveau) → H2, profils en H3 (même apparence) : accessibilité 98 → 100. Le seul point « bonnes pratiques » restant (96) est le compteur Cloudflare bloqué par le réseau de test, pas sur le vrai site.
- **Maillage interne** : liens ajoutés dans le texte de 4 articles vers le minuteur de respiration (calmer son système nerveux, nerf vague, baisser son cortisol), les audios guidés (au lit, écran éteint : cortisol et sommeil, baisser son cortisol), le journal d'humeur et 3 définitions du glossaire (variabilité de la fréquence cardiaque, arythmie sinusale respiratoire, axe du stress). Jamais d'outil sur écran conseillé au moment du coucher.
- **Contenu** : page `/guides-gratuits/` passée de 136 à 419 mots (à qui s'adresse le guide, son contenu réel, que faire dès ce soir, questions fréquentes avec données FAQPage), sans autre offre sur la page. Titre de `/exercices-respiration/` : mot-clé le plus recherché en tête (« Cohérence cardiaque et respiration carrée : minuteur gratuit »). Date de mise à jour de `/respiration-guidee/` passée au 10/10 (contenu changé : bols).
- **Vérifié** : audit 0 défaut, axe-core 0 erreur (7 pages × clair/sombre × téléphone/ordinateur), 0 lien cassé ni ancre introuvable, minuteur (aucun téléchargement avant geste, puis bols chargés au premier geste ; musique, arrêt, échec de chargement), test de stress (questions, résultats, aucun saut de titre, 0 erreur JavaScript).

## 50. Site : audit d'accessibilité RGAA 4.1, menus, test sans JavaScript, liens vers le test (10/10/2026)

**Demande de l'utilisateur** (liste de recommandations collée) : mettre l'accessibilité en conformité (le pied de page affichait « Accessibilité : non conforme »), prévoir une solution quand JavaScript est désactivé pour le test, ajouter des liens vers le test ou le guide dans les articles, nettoyer le menu (éléments en double), rendre l'offre payante plus visible sur l'accueil. Outils gratuits uniquement.

- **Menus** : en-tête et menu mobile construits par les mêmes listes (`NAV_PRINCIPALE`, `MENU_MOBILE` dans `construire.py`) : Le test, Articles, Respiration, La formation, À propos + bouton « Guide gratuit » ; plus aucun lien en double. Sans JavaScript, un lien « Menu » mène à la navigation du pied de page.
- **Test sans JavaScript** : version papier du GAD-7 (questions et barème lus dans `test.js`, numéros d'urgence, guide proposé seulement si le score est inférieur à 15) dans `<noscript>`, sur `/test-stress-anxiete/` et sur l'accueil.
- **Liens vers le test** : dans la section « Quand consulter ? » de 8 articles, en plus des liens vers le guide déjà présents.
- **Offre payante plus visible sur l'accueil : refusée par l'utilisateur** (réponse du 10/10 : « Garder ma consigne ») ; l'accueil ne met en avant que le guide gratuit, la formation reste dans le menu et dans les e-mails. Ne pas la remettre en avant sans nouvelle demande explicite.
- **Audit RGAA 4.1 interne des 106 critères** (grille complète : `docs/accessibilite/grille-rgaa-2026-10-10.md`) : 70 conformes, 2 non conformes, 34 non applicables, **taux 97 % → « partiellement conforme »**. Les 2 non conformes (7.1 et 7.5) ne sont pas des défauts constatés : ils demandent un test avec un vrai lecteur d'écran (NVDA, VoiceOver, TalkBack), pas encore fait ; ils restent comptés non conformes tant que ce test manque. Audit fait par l'éditeur (pas d'auditeur indépendant), dans Chromium seulement : la déclaration `/accessibilite/` et le pied de page le disent.
- **Défauts trouvés et corrigés pendant l'audit** : texte indicatif des champs à 3,6:1 en mode sombre (couleur du site, 6,4:1) ; mot en dégradé du grand titre de l'accueil (teintes à 2,7:1 retirées) ; texte de la maquette du guide presque invisible en mode clair (encre foncée fixe) ; champ date du journal sans contour de focus ; état « choisi » signalé seulement par la couleur (coche dessinée ajoutée, sans texte pour ne pas changer le nom lu par les lecteurs d'écran) ; balise `<i>` utilisée comme barre de progression (→ `<span>`) ; deux vraies citations sans `<q>` ; titre de source anglais non signalé ; appels de sources non soulignés ; boutons Commencer/Arrêter avec un état « enfoncé » contradictoire avec leur texte ; message d'erreur du journal qui ne disait pas ce qui manquait ; audios sans transcription (transcription dépliable sous chaque audio). Avant l'audit : en-têtes de tableaux `scope`, grilles de cartes en listes, bouton pause de l'animation de l'accueil, confirmation avant de remplacer une note du journal, intertitres du pied de page.
- **Vérifié** : axe-core 0 violation sur 124 analyses (31 pages × 2 thèmes × 2 écrans), validateur W3C 0 erreur de balisage (33 pages), contrastes mesurés au pixel sur 16 694 lignes de texte, parcours au clavier, zoom 200 %, 320 px, paysage, espacement du texte, tests du test, du journal, du minuteur, des menus et de la version sans JavaScript.
- **À ne pas régresser** : toute nouvelle couleur de texte ou de bordure de champ doit garder 4,5:1 (texte) ou 3:1 (bordure, focus) dans les deux thèmes ; une citation exacte d'une source se met dans `<q>` (sans guillemets tapés) ; un état choisi ne doit jamais être signalé par la seule couleur ; tout nouvel audio ou vidéo a sa transcription. Prochaine étape gratuite : tester le site avec NVDA (Windows), VoiceOver (iPhone) ou TalkBack (Android) pour passer 7.1 et 7.5.

## 51. Site : référencement, deuxième passage (10/10/2026)

**Demande de l'utilisateur** : « Regarde ce que tu peux améliorer pour le référencement. » Le contrôle technique du matin (section 49) était sans défaut : ce passage porte sur les mots-clés, le maillage et les dates. Outils gratuits uniquement (suggestions de recherche Google lues depuis l'atelier Composio ; aucune donnée de volume, pas d'outil payant).

- **Dates du plan du site exactes et automatiques** : elles étaient écrites à la main dans `construire.py` et en retard (accueil au 08/10, guide gratuit au 08/10 alors que ces pages avaient changé le 10/10). Désormais `construire.py` calcule une empreinte du contenu principal de chaque page (texte, adresses des liens et des images, données structurées ; ni l'en-tête, ni le pied de page, ni le balisage seul) et met la date du jour quand elle change ; registre `site/outils/dates-contenu.json`, à committer après chaque publication (`publier.sh` le rappelle). Registre initialisé en comparant au site du 09/10 au soir (commit 668b302) : les 30 pages ont réellement changé le 10/10.
- **Une seule page par recherche** : l'accueil avait pour titre « Baisser le cortisol : test anti-stress pour mieux dormir », le même mot-clé que l'article « Baisser son cortisol naturellement ». Nouveau titre de l'accueil : « Stress et sommeil : gestes anti-stress naturels validés » (sans « test », laissé à la page du test).
- **Titres alignés sur les recherches réelles** : test → « Test de stress et d'anxiété gratuit (GAD-7, 2 minutes) » (suggestions « test stress anxiété gratuit », « test anxiété gratuit ») ; audios → « Respiration guidée gratuite pour se calmer et dormir » (« respiration guidée pour se calmer », « … sommeil »).
- **Formulations recherchées ajoutées, avec des faits déjà sourcés dans chaque article** : « par revanche » / « par vengeance » (procrastination du coucher) ; question « Que signifie se réveiller à 4h du matin ? » (réveil à 4h ; la médecine chinoise et les lectures spirituelles sont dites hors du champ de l'article, sans jugement) ; « réguler son système nerveux » ; « signes avant-coureurs » (burn-out) ; question « Cortisol élevé : quels signes, et que faire ? » (cortisol). Expression anglaise « revenge bedtime procrastination » balisée `lang="en"` (RGAA 8.7), `llms-full.txt` nettoyé de ces balises.
- **Maillage interne** : « Alimentation anti-stress » ne recevait aucun lien dans le texte d'un autre article (seulement des cartes) → liens depuis « Baisser son cortisol » (café) et « Réveil à 4h » (alcool) ; « Signes du burn-out » depuis « Calmer son système nerveux » et « Cortisol, hormone du stress » (Quand consulter) ; « Charge mentale » depuis « Ruminations le soir » et « Routine du soir » ; « Questions fréquentes » depuis « À propos ».
- **Vérifié** : 31 pages, titres et descriptions uniques et dans les limites, un H1 par page, 0 lien interne cassé, validateur W3C 0 erreur, axe-core 0 violation (9 pages modifiées × 2 thèmes × 2 écrans), questions ajoutées présentes dans les données FAQPage.
- **Piste principale proposée à l'utilisateur (pas faite)** : aucun article ne répond aux recherches « angoisse le soir » (sans raison, avant de dormir, que faire), « anxiété la nuit », « crise d'angoisse la nuit », « stress la nuit que faire » — sujet dans le périmètre du guide sommeil. Autres pistes : « cortisol élevé » (article dédié), « respiration pour dormir » (4-7-8, militaire, carrée). Ce que Google indexe déjà ne se voit que dans la Search Console de l'utilisateur.

## 52. Site : nouvel article « Angoisse le soir et la nuit » (10/10/2026)

**Demande de l'utilisateur** : écrire l'article proposé en section 51 (recherches « angoisse le soir », « anxiété la nuit », « crise d'angoisse la nuit », « stress la nuit que faire » sans page qui y réponde).

- **Article** `/angoisse-le-soir/` (2 146 mots, 12 sources), catégorie Sommeil et soirées, guide sommeil. Distinct de « Ruminations le soir » (pensées en boucle) : il traite l'angoisse elle-même (signes dans le corps), la crise d'angoisse qui réveille la nuit, quoi faire sur le moment, comment éviter qu'elle revienne, quand consulter. Tableau comparatif angoisse / ruminations / crise d'angoisse, 5 questions fréquentes (données FAQPage).
- **Sources vérifiées une par une** : Assurance maladie (trouble panique : symptômes, 26/02/2025 ; traitement, 24/07/2023 ; troubles anxieux, 2025) lues via leur copie sur web.archive.org (ameli.fr bloque les lectures automatiques) ; études vérifiées dans PubMed (titre, revue, année, affiliation) : Craske et Tsao (Université de Californie à Los Angeles, *Sleep Medicine Reviews*, 2005 : 44 à 71 % des personnes avec trouble panique ont vécu au moins un réveil en panique, pendant le sommeil lent), Harvey (Université d'Oxford, *Behaviour Research and Therapy*, 2002 : modèle cognitif de l'insomnie), Alvaro, Roberts et Harris (Université d'Adélaïde, *Sleep*, 2013 : lien à double sens insomnie-anxiété) ; autres sources déjà vérifiées pour le site (INSV, Kalmbach 2018, Carney et Waters 2006, Réseau Morphée, Balban 2023, 3114).
- **Écart entre deux pages de l'Assurance maladie** : la page « troubles anxieux » dit que la crise atteint son maximum « en une vingtaine de minutes », la page « trouble panique » « en quelques minutes ». L'article ne donne donc pas ce chiffre (pour ne pas contredire « Calmer son système nerveux ») et s'en tient à ce que les deux disent : apparition brutale, 20 à 30 minutes en moyenne.
- **Photo** : `fonds/unsplash-RiFW3Von_as.jpg` (Samir Vanegas, Unsplash, gratuite), inédite (empreinte comparée à toutes les photos : aucune proche), classée `dedie` et réservée au site dans `photos_utilisees_hors_historique.json`, inscrite dans `photos_sources.json`.
- **Maillage** : liens depuis « Ruminations le soir », « Réveil à 4h » et « Calmer son système nerveux » (crise d'angoisse la nuit) ; ajouté en tête de « Par où commencer ? » de la page thème Mieux dormir.
- **Vérifié** : titre 59 caractères, description 154, uniques ; 12 sources toutes appelées ; 0 lien cassé ; W3C 0 erreur ; axe-core 0 violation (7 pages × 2 thèmes × 2 écrans) ; aucun débordement à 320 px, zoom 200 % et paysage ; recadrages de la photo vérifiés à l'œil.
- **Délais Google** (documentation Google Search Central, vérifiée) : l'envoi d'un sitemap n'est qu'une suggestion, l'exploration peut prendre plusieurs jours, voire plusieurs semaines ; un quota limite les demandes d'indexation et les répéter n'accélère rien.

## 53. Audit de la baisse des impressions et des bandeaux sur les images (11-12/10/2026)

**Demande** : « Quelles sont les raisons pour lesquelles mes impressions chutent [...] regarde si mon compte n'a pas été pénalisé [...] apporte des changements pour que cela ne se reproduise plus », puis « je pense pas que ce soit bon de mettre un bandeau sur chaque épingle, analyse tout ». Données extraites le 11/10 (API Pinterest via Composio, 90 jours, 486 épingles) ; analyses en parallèle avec contre-vérification ; chiffres clés recalculés indépendamment.

- **Cause principale, datée** : le **30/07/2026**, 40 anciennes Idea Pins passent de 1 062 à 73 impressions en un jour et ne remontent pas (≈ la moitié de la baisse). Rupture sélective : 24 des 27 épingles actives qui parlent d'anxiété contre 16 sur 63 pour les autres (permutation p < 0,0001). Le reste : usure du pic viral « Les 9 signes d'un cortisol élevé » et 84 jours sans nouvelle épingle (02/07 → 24/09). Antérieur au robot (22/09). Cause exacte côté Pinterest inconnue (aucune annonce officielle).
- **Pas de pénalité démontrée** : toutes les épingles de plus de 2 jours ont des impressions ; 53 pages publiques sans blocage (linkError nul, non masquées) ; liens en 200 ; une épingle du robot sort 1re pour son titre ; +15,7 % sur les 30 derniers jours. `isUnsafeForAd=true` depuis le 07/10 touche aussi Marmiton (pas propre au compte, à revoir dans 7 jours). 3 épingles du robot (05 et 09/10) introuvables, images défectueuses, auteur de la suppression inconnu.
- **Frein à la reprise** : 178 épingles depuis le 22/09 = 4 128 impressions et **3 enregistrements** (0,07 % contre 0,95 % pour les anciennes) ; vie d'environ 5 jours. Pinterest présente l'enregistrement comme le signal principal. 132 des 150 épingles avec lien mènent à `/tonguide` (page de capture d'environ 30 mots ; Pinterest demande une page « avec du contenu supplémentaire clairement lié à l'épingle »). 10 épingles/jour, séries d'un même thème : zone de risque des règles anti-spam, sans sanction visible.
- **Bandeaux, cartes, pastille** : aucun effet mesurable sur les impressions (différence de différences 1,04 [0,57-1,79], puissance 0,40 pour -30 %) ; bandeau « GUIDE GRATUIT » : pas plus de clics sortants (4 pour 1 194 impressions). Pinterest n'interdit pas un appel dessiné et recommande même d'inviter à enregistrer. Défauts constatés : texte illisible dans le fil (4 à 7 px apparents), « lien dans l'épingle » redondant avec « Visiter le site », carte = ~8 % de la hauteur prise sur la photo, **couverture « nuit et lune » du guide sommeil dessinée aussi pour le plan anti-cortisol et les articles** (l'image annonce autre chose que la page), 54 bandeaux guide sommeil sur 0 sujet sommeil. Anciennes Idea Pins « publicité de guide » (avril-mai, « Lien dans ma bio ») vues 2,5 à 4 fois moins que leurs voisines (n = 7). Recommandation : variante **V1** (aucun élément ajouté, la photo récupère la place ; lien, description et appel au guide dans le texte inchangés) ; rendu de 258 épingles × 2 visuels × 2 formats : 0 chevauchement, 0 sans photo. **En attente de l'accord de l'utilisateur** (modification de `pins.yml`).
- **Appliqué (données)** : 9 vidéos à venir avaient la même dernière scène « Ça te suit le soir ? / Guide gratuit en lien » (règle 6) : 9 fins différentes, chacune reliée au contenu réel du guide (soir, lit). `verifier_banque.py` : 0 doublon.
- **12/10, « Fais tout toi même »** : version complète de `pins.yml` préparée et validée dans `docs/pinterest-projet/propositions/` (sans carte ni pastille ; au moins 3 h 50 entre deux épingles, soit ~5 par jour ; jamais deux fois le même thème de suite, 18 répétitions sur 70 en simulation avec l'ancienne version, 0 avec la nouvelle ; article « Angoisse le soir » ajouté ; part max des articles 0,6, sans effet tant que peu d'épingles ont un article). Sa mise en ligne depuis la session a été bloquée par une protection automatique : en attente d'une confirmation explicite ou d'un collage dans l'éditeur GitHub. `pins.json` : 3 épingles reliées à un article qui traite leur sujet (2 « Angoisse le soir », 1 « Ruminations le soir ») ; les autres candidates relues n'ont pas d'article qui traite vraiment leur sujet.
- **12/10, mis en ligne** (« Fais ok », puis « travaille en parfaite autonomie ») : robot sans carte ni pastille, 3 h 50 minimum entre deux épingles, jamais deux fois le même thème de suite (lancement en mode test sur GitHub : succès). Puis **visuel « fiche »** pour toutes les épingles à étapes, fin du test clair/sombre : papier pastel par thème, accroche manuscrite (Dancing Script), titre Playfair Display (chiffres alignés), étapes numérotées en cartes (Lora), photo encadrée sous le texte, invitation discrète et variée à enregistrer (34 des 40 épingles les plus vues du compte en portaient une ; Pinterest le recommande). Polices OFL rangées dans `polices/` (téléchargées depuis npm @fontsource, converties en TTF). Contrôles : 253 épingles à venir rendues (0 chevauchement, 0 ligne trop large, 0 ponctuation seule en début de ligne, 0 sans photo), exécution complète du robot en mode test sur une copie du dépôt (une bibliothèque manquante repérée et corrigée ainsi). **Critère de suivi** : enregistrements et impressions des épingles « fiche » à 7 et 14 jours, comparés aux 178 épingles du 22/09 au 11/10 (3 enregistrements, ~23 impressions médianes en 90 jours).
- **À faire par l'utilisateur (gratuit)** : vérifier sur téléphone que « Visiter le site » s'affiche sur une épingle guide et une épingle article ; voir si Pinterest permet de revendiquer `lp.contactapaisement-mental.fr` ; publier à la main les kits de `kits_idea_pins/` (format des épingles qui ont marché).

## 54. Site : pages non indexées par Google, vérification (12/10/2026)

**Demande** : « vérifie mon site et regarde pourquoi j'ai des pages qui ne sont pas indexées sur Google Search ». Pas d'accès à la Search Console (compte de l'utilisateur) : contrôle du site en ligne depuis le bac à sable Composio (le conteneur ne joint pas le domaine).
- **Rien ne bloque l'indexation** : robots.txt ouvert à tous ; les 31 adresses du plan du site répondent 200, `index, follow`, aucun en-tête `X-Robots-Tag`, chaque balise canonique pointe vers sa propre adresse ; http et sans « www » redirigent en 301 vers https://www ; adresse sans barre finale → 301 vers la version avec barre ; 88 liens internes, 0 cassé ; 0 titre ni description en double.
- **Causes probables des pages « non indexées »** : (1) site en ligne depuis le 08-09/10 et plan du site envoyé ensuite — l'exploration prend de quelques jours à quelques semaines (documentation Google Search Central) ; statut attendu « Détectée, actuellement non indexée » ; (2) adresses normales hors index : redirections (http, sans www, sans barre finale) et adresses à paramètres `utm_` venant de Pinterest, rangées en « Page avec redirection » ou « Autre page avec balise canonique correcte » — sans gravité ; (3) site santé tout neuf (exigence de fiabilité plus forte) ; (4) pages thème légères (367 à 620 mots, surtout des liens).
- **Corrigé** : chaque page thème affiche maintenant « L'essentiel de chaque article » (les points clés déjà sourcés de chaque article, appels de source retirés car sans liste de sources sur la page) : 592, 1 075 et 1 267 mots. Validation HTML 0 erreur, axe 0 violation (3 pages × 2 thèmes × 2 écrans), publié.
- **À faire par l'utilisateur (gratuit)** : Search Console → « Inspection de l'URL » → « Demander une indexation » pour les pages les plus importantes (quota quotidien limité : accueil, puis les articles « angoisse le soir », « ruminations le soir », « réveil à 4 h », « cortisol ») ; consulter le rapport « Pages » pour savoir dans quelle catégorie sont les pages (le motif exact n'est visible que là).

## 55. Site : liens internes et liens externes (12/10/2026)

**Demande** : « fais les deux [liens internes et backlinks] mais occupe-toi de tout, moi je fais rien ».
- **Liens internes** : comptage des liens entrants de chaque page (aucune page orpheline ; les articles reçoivent de 7 à 14 liens depuis le contenu). Là où un article parle du sujet sans y renvoyer, 5 liens ajoutés : FAQ → cortisol et sommeil ; glossaire (horloge biologique) → cortisol et sommeil ; glossaire (cortisol) → alimentation anti-stress ; procrastination du coucher → réveil à 4 h ; cortisol et sommeil (tableau, café) → alimentation anti-stress. 0 lien interne vers une page inexistante. Publié.
- **Épingles vers les articles** : 11 épingles écrites pour les articles les moins représentés ; 8 retirées à la relecture parce qu'elles reprenaient un sujet déjà publié ou en banque (burn-out ou fatigue, oméga-3 et magnésium, dîner et sommeil, revanche du soir, angoisse nocturne, gestes anti-cortisol, réveil à 3 h, cortisol du soir). 3 gardées, en tête de banque, `"guide": "aucun"` donc toujours vers l'article : « Cocktail anti-cortisol » (baisser son cortisol), « Burn-out : 3 dimensions » (signes du burn-out), « Nuit trop courte : +37 % de cortisol » (cortisol et sommeil). Faits repris des articles, `verifier_banque.py` 0 doublon, lien et rendu « fiche » vérifiés avec le code du robot.
- **Liens externes** : impossible de publier en son nom ailleurs que sur Pinterest, et le lien du profil Pinterest n'est pas modifiable par l'API (seule la lecture existe). Plan gratuit et textes prêts dans `docs/referencement/liens-externes.md` (profil Pinterest, Bing Webmaster Tools, demandes d'indexation, 4 réponses prêtes, message aux sites ressources, ce qu'il ne faut pas faire).

## 56. Site : prospection de liens externes par e-mail (12/10/2026)

Demande de l'utilisateur : « Contact des personnes pour les backlinck en automatique j'ai besoin de backlinck de qualité », puis « vas-y envoie les premiers mails ».

- **Envoi** : Gmail de l'utilisateur via Composio (`GMAIL_SEND_EMAIL`, compte yacinenettour@gmail.com connecté le 12/10). Le connecteur Gmail de claude.ai répondait « Forbidden ». La première connexion Composio manquait de droits : il a fallu la refaire en cochant toutes les cases sur l'écran Google.
- **Cibles** : 29 sites francophones trouvés par recherche. Pour chacun : page précise, adresse publique et note de 1 à 5. Les vendeurs de liens, fermes de contenus, sites de remèdes et sites inactifs sont écartés. Avant d'écrire, la page et l'adresse sont vérifiées **sur le site lui-même** (téléchargement de la page). 2 adresses données par la recherche étaient introuvables sur le site : Nouveau Souffle (seule l'adresse du délégué aux données apparaît) et Médiagora. Ces sites passent en « formulaire » : jamais d'e-mail à une adresse non vérifiée.
- **E-mails** : un e-mail par site, qui cite la page lue et propose 1 ou 2 pages du site qui la complètent. Chaque e-mail dit que l'auteur n'est pas professionnel de santé (électricien de métier), se termine par « répondez simplement « non merci » et je ne vous écrirai plus », est signé Yacine et ne fait aucune offre ni demande payante. Aucun vécu ni aucune écoute inventés (« J'écoute votre podcast » corrigé en « J'ai découvert »).
- **Lot 1 (12/10)** : France Insomnie, Les BURN'ettes, Papa positive, podcast Même Plus Peur, Ghislain Bousseau. Les 5 e-mails sont vérifiés dans les « Envoyés », sans aucun retour en erreur.
- **Suite** : au plus 5 envois par jour ouvré, une relance unique après 10 jours sans réponse, statut `stop` dès un refus. Le suivi est tenu dans `docs/referencement/prospection-liens.json`, qui contient le statut, le fil Gmail et le lien obtenu. Envoi automatique autorisé par l'utilisateur (« Oui pour l'envoi automatique tous les jours ») : déclencheur `trig_01PcziAmEtxfgQZtZ5b61WRq` « Prospection liens », du lundi au vendredi à 9 h 58 (heure de Paris). Il lit les réponses, fait les relances, vérifie puis envoie les lots suivants, et ne prévient l'utilisateur qu'en cas de réponse, de lien obtenu ou de problème. Il ne répond jamais seul à une réponse qui demande une action. Résultat attendu : environ 5 à 10 % de réponses positives, soit 1 à 3 liens pour 30 sites ; une nouvelle recherche de sites sera lancée quand la liste sera épuisée.

- **Mesure d'audience vérifiée (12/10)** : 0 visite comptée entre le 10/10 à midi et le 12/10. Le compteur marche pourtant : 2 pages ouvertes par un navigateur automatique (atelier Composio) ont été comptées en moins d'une minute (« US », 12/10 à 18 h 29 UTC, à ignorer dans les bilans). Il n'y a donc pas encore de visiteurs extérieurs. Les clics Pinterest vont surtout vers les pages `lp.` de systeme.io, que Cloudflare ne voit pas. Ordres de grandeur donnés à l'utilisateur : 10 à 50 visites par mois d'ici fin 2026, 100 à 500 dans 6 mois, 500 à 2 000 dans 12 mois avec des articles réguliers et des liens.

## 57. Site : un nouvel article par semaine, premier article « Respiration pour dormir » (12/10/2026)

**Demande de l'utilisateur** : « Écris un nouvel article par semaine ».

- **Mise en place** : liste des sujets dans `docs/referencement/articles-a-ecrire.md`. Les sujets viennent des suggestions Google lues le 12/10 ; ce sont des recherches réelles auxquelles aucune page du site ne répond. Déclencheur `trig_01JLtsNwykWqEPkdkgeWcqDm` « Article de la semaine », le lundi à 14 h 53 (heure de Paris) ; premier passage le 19/10. À chaque passage, il écrit le premier sujet de la liste, le vérifie, le publie, prévient l'utilisateur et complète la liste quand il reste moins de 4 sujets.
- **Article** `/respiration-pour-dormir/` (2 078 mots, 12 sources), catégorie Sommeil et soirées, guide sommeil (le sujet est dans son périmètre : mental du soir et endormissement). Il compare la respiration lente 4-6, la 4-7-8, la respiration carrée, le soupir cyclique et la « méthode militaire ». Le titre visé est « respiration pour dormir », avec les recherches voisines 4-7-8, carrée et militaire. Il ne recoupe ni « Respiration guidée », qui est l'outil audio, ni le minuteur.
- **Sources vérifiées une par une dans PubMed** (titre, revue, année, affiliation lue dans la notice) :
  - Tsai et al., Université nationale Yang-Ming (Taipei), *Psychophysiology*, 2015 : 14 personnes qui dormaient mal et 14 bons dormeurs ; 20 minutes à 6 respirations par minute avant le coucher ; endormissement plus rapide et moins de réveils.
  - Laborde et al., Université allemande du sport de Cologne, *Neuroscience & Biobehavioral Reviews*, 2022 : 223 études.
  - Balban et al., Université Stanford, *Cell Reports Medicine*, 2023 : 108 participants. Le texte intégral a été lu : aucune différence sur le questionnaire de sommeil, ce que l'article dit.
  - Vierra, Boonla et Prasertsri, Université Burapha, *Physiological Reports*, 2022 : 43 participants ; protocole de la 4-7-8 lu dans le texte intégral.
  - Kirazli et al., Université Ege (Izmir), *Brain and Behavior*, 2026 : 23 et 25 patients avec des acouphènes.
  - Dujawara, Ali et Kumari, Université Galgotias, *Applied Psychophysiology and Biofeedback*, 2026 : 8 essais sur la respiration carrée.
  - Li et al., Université Putra Malaysia, *Frontiers in Public Health*, 2026 : 14 essais, 957 participants, effet incertain après 55 ans.
  - Harvey et Payne, Université d'Oxford, *Behaviour Research and Therapy*, 2002 : 41 personnes.
  - Sources du site déjà vérifiées : Santé.fr / Réseau Morphée, INSV, Inserm, 3114.

  La « méthode militaire » n'a aucune étude propre (recherche PubMed du 12/10), et l'article le dit. Aucune affirmation de type « s'endormir en une minute ». Une étude d'une fondation privée (Jerath, 2018, simple point de vue) a été écartée.
- **Photo** : `fonds/unsplash-rUc9hVE-L-E.jpg` (Greg Pappas, Unsplash, gratuite). Elle est inédite : sur 484 photos comparées, la plus proche diffère sur 101 des 256 points de l'empreinte. Classée `dedie`, réservée au site, inscrite dans `photos_sources.json`. Trois autres photos candidates ont été écartées : femme éveillée qui sourit, scène trop sombre, corps peu couvert.
- **Maillage** : liens depuis « Ruminations le soir » (technique 4) et « Respiration guidée » (question sur l'endormissement) ; ajout dans « Par où commencer ? » de la page Mieux dormir.
- **Épingles** : aucune nouvelle épingle, car la banque contient déjà des épingles sur la respiration (risque de doublon de sujet). L'épingle non publiée « Respiration 4-7-8 : 2 minutes pour s'apaiser au lit » mène maintenant à cet article au lieu de « Calmer son système nerveux », avec une nouvelle fin de description. L'article est ajouté à `ARTICLES_SITE` dans `pins.yml` ; le harnais confirme le bon lien. `verifier_banque.py` : 0 doublon.
- **Vérifié** :
  - titre de 49 caractères et description de 152, tous deux uniques ; les 12 sources sont toutes appelées dans le texte ;
  - 0 problème à l'audit de référencement ; validateur W3C : 0 erreur sur 4 pages ;
  - axe-core : 0 violation et aucun débordement (4 pages × 2 thèmes × 320 et 1 280 px) ;
  - page en ligne avec le bon titre et présente dans le plan du site ; IndexNow : 200.

## 58. Prospection : seulement des sites qui ont du trafic (12/10/2026)

**Consigne de l'utilisateur** : « Oui je veux que des liens de qualité avec du trafic ».

- **Mesure gratuite de l'audience** : classement Tranco des 1 million de domaines les plus visités au monde (tranco-list.eu, liste du 12/10, téléchargée dans l'atelier Composio, fichier à lignes CRLF). Sur les 29 sites de la première liste, seuls aidants.fr (rang 606 785), papapositive.fr (721 289), parlonsrh.com (682 945) et reseau-morphee.fr (694 086) y figurent. Les sous-domaines universitaires (unistra, unicaen) héritent de l'autorité de leur domaine, mais leur trafic propre est inconnu. Notre propre site n'y figure pas.
- **Classement dans `prospection-liens.json`** (champ `audience`) :
  - **A** : domaine dans le top 1 million ;
  - **B** : organisme national ou public reconnu ;
  - **C** : aucun signal, statut `ecarte_audience`, jamais contacté.

  Sur 29 sites, 11 passent en C : cabinets de praticiens, petits blogs et newsletters, L'Optimisme.pro. Parmi les 5 déjà contactés, 3 sont en C (Les BURN'ettes, podcast Même Plus Peur, Ghislain Bousseau) : ils ne seront pas relancés.
- **Déclencheur « Prospection liens » mis à jour** : sites A d'abord, puis B ; jamais de site C ; l'audience de tout nouveau site est mesurée avant de lui écrire.
- **Nouvelle recherche (résultat le 12/10)** : 40 sites ajoutés au registre (`lot` : « recherche 2 du 12/10 ») : associations de patients, services de santé universitaires, campagnes de santé mentale, pages prévention des mutuelles, podcasts. Classement Tranco : 13 en A (dont INSV, Fédération Française des Diabétiques, Infirmiers.com, santementale.fr, ciao.ch, Essentiel Autonomie, Rose Up, universités de Genève, Paris-Saclay, Bordeaux, Laval, Namur et Moncton), 23 en B et 4 en C (podcasts indépendants, écartés).
- **Adresses à confirmer** : la recherche n'a pas pu ouvrir les pages. Une partie des adresses vient de documents tiers parfois anciens (champ `source_email`) : toutes ont `email_verifie: false`. Le déclencheur confirme chaque adresse sur le site lui-même avant d'écrire ; sinon, statut `formulaire`.
- **Liens cassés (ajout du 12/10)** : avant chaque e-mail, le déclencheur teste les liens sortants de la page visée. Un lien vraiment mort (404, 410, domaine inexistant, confirmé par un second essai) est signalé en premier comme un service rendu ; notre page n'est proposée que si elle remplace ou complète utilement ce lien. Les liens cassés sont notés dans le registre.
- **Aucun grand blog indépendant francophone** avec une audience vérifiable n'a été trouvé. Le trafic utile vient surtout des organismes, des universités et des mutuelles.

## 59. Google Search Console connectée : état de référence (12/10/2026)

**Demande de l'utilisateur** : « Quelle est la position de mon site sur Google ? » L'utilisateur a connecté la Search Console à Composio (`google_search_console`, propriété `sc-domain:contactapaisement-mental.fr`, droits de propriétaire, lecture par l'API).

- **Performances depuis le lancement** (09/10 au 12/10) : 5 impressions, 0 clic. Seule l'accueil apparaît, en position 1 à 3,5, sur une seule requête (« verifie tout »), probablement une recherche de l'utilisateur. Il n'y a donc pas encore de position sur les mots-clés visés.
- **Indexation**, contrôlée page par page (`INSPECT_URL`) :
  - **indexées** : l'accueil (exploré le 12/10 à 02 h 37 UTC) et `/mieux-dormir/` ;
  - **« Détectée, actuellement non indexée »** (Google connaît l'adresse mais ne l'a pas encore explorée) : routine du soir, procrastination du coucher, alimentation, nerf vague, charge mentale, burn-out, angoisse le soir, respiration guidée ;
  - **« Google ne reconnaît pas cette URL »** : ruminations, réveil à 4 h, les 3 articles sur le cortisol, calmer son système nerveux, test, respiration pour dormir (publié le jour même).
- **Plan du site** : 31 adresses et 26 images envoyées, aucune encore indexée, statut « en attente », dernier téléchargement par Google le 11/10. Une seconde entrée, l'adresse de l'accueil envoyée par erreur comme plan du site le 12/10 à 01 h 00, est en erreur ; elle est sans effet sur le site et peut être supprimée dans la Search Console (Sitemaps).
- **Lecture** : c'est normal pour un site de 3 jours. Google n'a pas encore pris le temps d'explorer la plupart des pages ; ce n'est pas un refus. Ce qui accélère : les liens externes (prospection), la demande d'indexation à la main par l'utilisateur (quota d'une dizaine par jour, l'API ne le permet pas) et le temps.
- **Bilan du 21/10 mis à jour** (`trig_01PSmwdnKuoye8wBSWiNybhJ`) : il lira la Search Console et comparera avec cet état de référence.

## 60. Objectif : les 3 premières pages de Google (12/10/2026)

**Demande de l'utilisateur** : « Je veux que mon site soit dans les 3 premières pages de Google quand les gens tapent les sujets que je traite. »

- **Carte des mots-clés** dans `docs/referencement/mots-cles.md` : une page pour chaque recherche visée, avec des variantes plus longues à viser d'abord et une difficulté estimée (estimation, pas une mesure). Le fichier contient aussi la méthode de suivi et le tableau des relevés ; premier relevé le 12/10 : 2 pages indexées sur 31, 5 impressions, 0 clic.
- **Déclencheur `trig_01Fsg2NHtMKLaRZJV2mDhEw1` « Suivi positions Google »**, le vendredi à 11 h 52 (heure de Paris), premier passage le 16/10. Il lit la Search Console et améliore au plus 3 pages par semaine parmi celles en position 11 à 40, sans rien inventer et sans changer d'adresse. Il vérifie, publie, note le relevé et envoie un résumé à l'utilisateur.
- **Délais annoncés à l'utilisateur** (ordre de grandeur pour un site neuf sur la santé) : indexation de la plupart des pages en quelques semaines ; premières variantes longues dans les 3 premières pages en 2 à 4 mois ; mots-clés principaux disputés en 6 à 12 mois, sans garantie. Les mots courts dominés par les grands médias (« charge mentale », « nerf vague ») pourraient ne jamais y arriver.

## 61. Rythme des articles : 2 par semaine (12/10/2026)

**Demande de l'utilisateur** : l'utilisateur vise 1 000 visites par jour. Il a demandé si 3 articles par semaine était trop, puis a répondu « Ok on passe à 2 » à la recommandation de commencer à 2.

- **Raisons données pour ne pas passer à 3 tout de suite** : Google n'a indexé que 2 pages sur 31 (section 59), et ajouter des pages ne l'aide pas à rattraper ce retard ; la qualité de sujets de santé exige de vérifier chaque source une par une ; les sujets doivent rester distincts pour ne pas se faire concurrence entre eux.
- **Déclencheur `trig_01JLtsNwykWqEPkdkgeWcqDm`** renommé « Articles du lundi et du jeudi », à 14 h 53 (heure de Paris) ; premier passage le jeudi 15/10. Règle de sécurité : pas de publication si le sujet manque de sources fiables ou recoupe un article existant. La liste des sujets est complétée dès qu'il en reste moins de 6.
- **Bilan prévu le 23/11** (`trig_01WHiHevBP78brEVLGovhUPt`) : passer à 3 par semaine si les nouvelles pages s'indexent bien. Rien ne change sans l'accord de l'utilisateur.
- **Option B choisie par l'utilisateur (« B »)** : dans `pins.yml`, `PART_ARTICLES` passe de 0,6 à 1,0. Toute épingle qui a un champ `article` mène maintenant à l'article, et le guide reste proposé dans l'article. Testé avec le harnais : un historique de 20 liens d'articles sur 14 jours renvoie toujours l'article.
- **Limite constatée** : seules 67 des 257 épingles à venir ont un article. Un assistant relie les autres aux articles qui traitent vraiment leur sujet ; ses propositions sont vérifiées avant d'être appliquées.
- **Estimations données à l'utilisateur** (ordres de grandeur du métier, pas des mesures) :
  - avec 1 000 visites par jour : 300 à 900 inscrits par mois, soit 1 à 3 %, puis 3 à 27 ventes par mois, soit 1 à 3 % des inscrits ;
  - trajectoire : 10 à 50 visites par jour à 3 mois, 200 à 600 à 12 mois, 1 000 atteignable en 18 à 24 mois.

## 62. Minuteur de respiration : bols adoucis (13/10/2026)

**Demande de l'utilisateur** : « Essaie d'arranger le bruit de cloches pour les exercices de respiration, ils sont agressifs. »

- **Mesures avant correction** (`bols-minuteur.mp3`) : le bol « inspire », joué à chaque respiration, montait à **-0,6 dBFS en 16 ms**, un vrai « clac ». Le bol de fin avait **70 %** de son énergie au-dessus de 2 kHz (scintillement métallique). Le petit bol « retiens » avait lui aussi une frappe sèche (16 ms).
- **Correction**, fonction `adoucir()` de `site/outils/audios_respiration.py`, appliquée au minuteur seulement :
  - passe-bas doux d'ordre 4 : 2 200 Hz pour inspire et expire, 1 800 Hz pour retiens, 1 400 Hz pour la fin ;
  - attaque progressive de 150 ms ;
  - volume abaissé de 4 dB, crêtes plafonnées à 0,30 (0,18 pour retiens).
- **Après correction** : crêtes de -14 à -24 dBFS ; part d'énergie au-dessus de 2 kHz de 0,4 à 7 % ; attaques de 120 à 270 ms. Même fichier et mêmes positions (`bols-minuteur.json` inchangé), musique du minuteur inchangée.
- Les audios de respiration guidée ne changent pas : leurs bols sont mélangés sous la musique.
- Site republié.

## 63. Site : mode sombre « Nuit bleue » (13/10/2026)

**Demande de l'utilisateur** : « Regarde si tu peux améliorer le design du site et la couleur ».

- **Constat** : le mode clair est réussi et reste inchangé. Le mode sombre, quasi noir (#080C10), est monotone et fatigant sur les longs articles. Trois rendus ont été montrés : l'actuel, A « Nuit bleue » et B « Crépuscule chaud ». L'utilisateur a choisi **A**.
- **Nouvelles couleurs du mode sombre** :
  - fond `--nuit` #0F1724, cartes `--nuit-2` #16202F ;
  - vert `--brume` #9CC8B0, texte `--champagne` #ECE6DC, texte doux #B3B8C2 ;
  - verres et liserés un peu plus visibles ;
  - halo bleuté en haut des pages au lieu du halo vert.

  Les couleurs en dur sont alignées : en-têtes, menu mobile, `theme-color`, logo, image par défaut et favicon générés par `construire.py`. Fichiers modifiés : `style.css`, `accueil.html`, `menu.css`, `menu.js`, `construire.py`. Mise en page, polices et vert principal inchangés.
- **Vérifié** : axe-core, 0 violation sur 12 pages × 2 thèmes × 2 largeurs (390 et 1 280 px), dont les contrastes ; aucun débordement. Site republié.
- **Fil d'Ariane raccourci sur téléphone** (« Fais-le ») : sous 700 px, le dernier élément est masqué visuellement quand il dépasse 30 caractères (classe `long` posée par `ariane()` dans `construire.py`). Le titre de l'article reste lu par les lecteurs d'écran et figure toujours dans les données BreadcrumbList. Vérifié : axe-core, 0 violation sur 12 pages × 2 thèmes × 2 largeurs.

- **Barre de lecture des articles** (« Regarde ce que tu peux faire encore pour améliorer le design ») :
  - un fin trait vert (3 px, dégradé emeraude → brume) en haut de l'écran suit la part de l'article déjà lue ;
  - présente seulement sur les articles (`main#contenu > .etroit > article` sans classe), code commun dans `menu.js` et `menu.css` ;
  - décorative (`aria-hidden`), absente à l'impression ;
  - testée dans les deux thèmes : 0 en haut, 0,5 à mi-article, 1 en fin ; aucune erreur JavaScript ; axe-core 0 violation.
- **Écarté après examen** : la ligne horizontale sur l'accueil (ordinateur) et la case vide de la carte Pinterest. Toutes deux viennent de la capture d'écran pleine page (fond `fixed` et image chargée à la demande), pas du site.

## 64. Rythme des articles : 5 par semaine (13/10/2026)

- **Demande de l'utilisateur** (13/10) : objectif 150 000 visites par mois, puis « On peut passer à 5 articles par semaine ». Réponse donnée avant : 3 par jour exposerait à la règle de Google contre la production de contenu en masse (« scaled content abuse ») et ferait baisser la qualité sur un sujet santé ; 5 par semaine reste raisonnable si chaque article garde le même niveau de vérification.
- **Déclencheur** `trig_01JLtsNwykWqEPkdkgeWcqDm`, renommé « Articles du lundi au vendredi », 14 h 53 heure de Paris, du lundi au vendredi. Règles inchangées ; ajoutées : un seul article par jour au maximum, ne rien publier si les sources manquent, compléter la liste des sujets dès qu'il en reste moins de 8, donner à l'utilisateur le lien à faire indexer.
- **Liste** : `docs/referencement/articles-a-ecrire.md`.

## 65. Audit complet du site et corrections (13-14/10/2026)

- **Demande de l'utilisateur** : « Analyse tout mon site… regarde les points faibles », puis « Ok » pour tout corriger et pour retirer le guide du résultat du test à partir de 10 au GAD-7. Rapport : `docs/referencement/audit-site-2026-10-13.md`.
- **Test GAD-7** : de 10 à 14, plus de guide (il ouvre la séquence d'e-mails qui présente la formation) ; à la place, deux outils gratuits sans e-mail (respiration guidée, angoisse le soir). ≥ 15 : rien. La mention sous le bouton du guide annonce aussi « la présentation du programme complet ».
- **Qui écrit** : chaque article et page outil dit sous le titre « Yacine, électricien de métier » et, en bas, « non professionnel de santé, pas encore relu par un professionnel de santé » (`AUTEUR_HTML`, champs `metier` et `description` de `site.json`, schéma Person).
- **Accueil** : plus centré sur le cortisol (H1, H2, FAQ, « validés » → « étudiés », tuile alimentation sans promesse, lien vers l'article cortisol) ; bouton « Recevoir le guide sommeil gratuit » ; les 14 articles reliés (« Les autres sujets »).
- **Santé** : délai « Quand consulter » harmonisé (consulter dès que les nuits pèsent sur les journées ; « plus de trois fois par semaine depuis plus de trois mois » = définition de l'insomnie chronique, vérifiée mot pour mot sur ameli.fr le 14/10) ; pont activité intense / douce ; revues ajoutées aux 4 citations qui n'en avaient pas ; nerf vague « une minute » et tableau alimentation nuancés ; formation renommée « … : le programme complet », promesses adoucies.
- **Mobile** : photo juste sous le titre (bandeau recadré), une seule pastille (sources), encart du guide avant la FAQ, minuteur (cercle et « Commencer » avant les réglages) et intros des outils raccourcies, renvois de sources plus faciles à toucher, « GAD-7 », « 4-6 », « 4-7-8 » jamais coupés, petits textes à 14 px, pied de page dégagé du bouton « haut de page », miniature WebP de l'épingle (9 Ko au lieu de 158 Ko).
- **Suivi** : sur une page ouverte depuis une épingle, les liens vers le guide gardent `utm_source=pinterest` et l'épingle en `utm_term` (au clic, sans rien enregistrer).
- **Technique** : dates des articles identiques partout (plan du site = date « maj ») ; /articles/ en ItemList ; schéma Course corrigé ; bouton du guide retiré de l'en-tête sur la page formation et l'article burn-out.
- **Épingles** : 31 épingles non publiées reliées à un article qui ne traitait pas vraiment leur sujet repartent vers leur lien habituel ; 6 nouvelles associations vérifiées. Les épingles déjà publiées ne sont pas modifiables (règle 7).
- **Épingles, second passage (14/10)** : sur les 18 épingles energie / alimentation / « cortisol » non publiées, 2 mènent désormais à un article qui traite vraiment leur sujet ; 2 autres associations retenues. Les 16 restantes gardent la page du plan anti-cortisol faute d'article sur l'énergie dans la journée (sujet ajouté à la liste des articles).
- **Sujets d'articles** : « S'endormir quand on est stressé » écarté (recoupements) ; règle « une étude détaillée dans un seul article ».
- **Vérifié** : axe-core 0 violation (16 pages, 2 thèmes, 320/390/1280 px), 0 débordement, validateur W3C 0 erreur HTML, 0 lien interne cassé, résultat du test simulé (score 12 : pas de guide ; score 0 : guide), `verifier_banque.py` 0 doublon.

## 66. Site : article « Symptômes physiques du stress » (14-15/10/2026)

**Tâche planifiée « Articles du lundi au vendredi »** (autorisée par l'utilisateur, section 64) : sujet n° 2 de `docs/referencement/articles-a-ecrire.md`.

- **Mot-clé** : « symptômes physiques du stress », vérifié dans les suggestions Google (14/10) avec « … chronique », « … et de l'angoisse », « douleur physique stress ». Aucune page du site ne le visait.
- **Article** `/symptomes-physiques-du-stress/` (2 880 mots, 12 sources), catégorie Stress et système nerveux, guide sommeil par le pont « si ce stress te suit jusqu'au lit ». Angle imposé : les signes partie par partie du corps (tête, mâchoire-nuque-dos, cœur, respiration, ventre, défenses, sommeil) et, pour chaque partie, les signes qui doivent faire consulter ou appeler le 15. Le tableau est nouveau (partie du corps / signes / signes d'alerte) ; ceux de « Calmer son système nerveux » et « Cortisol, hormone du stress » ne sont pas recopiés, les gestes y renvoient.
- **Sources officielles lues** (Ameli via web.archive.org, ameli.fr bloque les lectures automatiques) : INRS « Stress au travail : effets sur la santé » (2023) ; Ameli troubles anxieux (version du 27/11/2023, la plus récente archivée), mal de tête : définition et causes (2025) et quand consulter (2026), infarctus (2025), intestin irritable (2 pages, 2025) ; Santé.fr 3114. Signes d'urgence (15/112) repris fidèlement des pages Ameli infarctus et mal de tête.
- **Études vérifiées une par une dans PubMed** (titre, revue, année, affiliation lue dans la notice) :
  - Cohen, Tyrrell et Smith, Université Carnegie Mellon, *The New England Journal of Medicine*, 1991 : 394 volontaires exposés à l'un de 5 virus respiratoires ; rhumes d'environ 27 % à 47 % selon le niveau de stress.
  - Segerstrom et Miller, Université du Kentucky, *Psychological Bulletin*, 2004 : plus de 300 études.
  - Rosengren et al. (INTERHEART), hôpital universitaire Sahlgrenska, Göteborg, *The Lancet*, 2004 : 11 119 infarctus et 13 648 témoins, 52 pays ; stress permanent au travail 10 % contre 5 %. Présenté comme un lien, pas une preuve.
  - Chemelo et al., Université fédérale du Pará, *Frontiers in Neurology*, 2020 : bruxisme et stress, 3 études chiffrées, certitude faible ; résumé en une phrase (le futur article « Mâchoire serrée » sera son article propriétaire).
- **Photo** : `fonds/unsplash-wVY-mmR6Q_g.jpg` (Andrey K, Unsplash, gratuite), main sur la nuque dans un champ. Téléchargée par `photos.yml` (4 candidates ajoutées à `photos_a_importer.json`, le conteneur n'atteint pas Unsplash) ; 3 refusées (statut « refusée » et motif dans `photos_sources.json`). Inédite : empreinte 16×16 comparée à 562 images (fonds, kits, attente, site), la plus proche diffère sur 64 des 256 points (chambre vide, sans rapport). Classée `dedie`, réservée au site.
- **Maillage** : liens depuis « Calmer son système nerveux », « Cortisol, hormone du stress » et « Signes du burn-out » ; ajout en 2e position de « Par où commencer ? » de la page thème Stress et système nerveux ; liens sortants vers 9 pages du site (calmer, cortisol, angoisse le soir, respiration pour dormir, alimentation, cortisol et sommeil, test, ressources d'urgence).
- **Épingles** : « Poitrine serrée par le stress : 3 gestes qui desserrent » (non publiée) mène maintenant à l'article, avec une `description_article` sans appel au guide (478 caractères). Nouvelle épingle « Symptômes physiques du stress : 7 signes du corps » écrite puis retirée : `verifier_banque.py` l'a refusée (même sujet que « Symptômes du stress : ce signal physique que tu ignores trop souvent », déjà publiée). Article ajouté à `ARTICLES_SITE` (`pins.yml`) ; harnais : 0 erreur, l'épingle reçoit le lien de l'article. `verifier_banque.py` : 0 doublon.
- **Vérifié** : titre 52 caractères, description 150, uniques ; 12 sources toutes appelées ; 0 lien interne cassé ; validateur W3C (vnu) : 0 erreur sur les pages modifiées (les seules erreurs restent les propriétés CSS récentes de l'accueil, déjà connues) ; axe-core 0 violation et 0 débordement (7 pages × 2 thèmes × 320, 390 et 1 280 px) ; page en ligne (200, bon titre, dans le plan du site) ; IndexNow : 200.
- **Liste des sujets** : 3 sujets ajoutés d'après les suggestions Google du 15/10 (sommeil léger, méditation pour dormir, gestion des émotions adulte) ; 9 sujets « à écrire ».

## 73. Mots-clés : longue traîne peu disputée (19/10/2026)

- **Demande de l'utilisateur** : « Analyse les mots clés de mon site et regarde ce qui est pertinent d'ajouter pour pouvoir se positionner sur Google », puis « Évite les mots-clés où il y a trop de concurrence ».
- **Méthode** : suggestions Google gratuites (environ 6 900 lues le 15/10 autour de 40 thèmes) comparées aux pages du site. Aucun outil gratuit ne mesure la concurrence ; DuckDuckGo et Bing bloquent les vérifications automatiques. Estimation d'après la précision de la recherche et la présence des grands sites santé quand on a pu la voir (« angoisse matinale » : 1 grand média sur 10 premiers résultats).
- **Ajouts sur des pages existantes** (questions fréquentes sourcées) : « tension nerveuse » et « système nerveux en mode survie » (calmer son système nerveux), « ruminations anxieuses / mentales » (ruminations le soir), « réveil à 2 h ou 3 h » (réveil à 4 h).
- **Liste des articles** réordonnée, les moins disputés d'abord ; ajoutés : « angoisse matinale », « relaxation musculaire progressive pour dormir » ; reporté : « méditation pour dormir ». Écartés : crise d'angoisse que faire, anxiété symptômes, burn out symptômes, stress au travail, cortisol élevé.

## Point ouvert à ce jour

**Résolu le 28/09/2026** : accès en lecture aux vraies données Pinterest Analytics obtenu via un connecteur Composio (voir section 9 ci-dessus et `01-architecture-technique.md`). Les règles de `03-regles-editoriales.md` sur les titres/hashtags ont été mises à jour en conséquence. La chute de trafic de juillet-août est expliquée (baisse d'activité de l'utilisateur, pas un problème technique) et le faible taux de clics sortants n'est pas un bug (la plupart des meilleurs pins n'ont intentionnellement pas de lien, contenu hors périmètre formation). Reste ouvert : la connexion Composio semble propre à la session (à revérifier en début de session future, `COMPOSIO_MANAGE_CONNECTIONS` action `list`) ; les tableaux orphelins : `Enregistrements rapides` passé en secret le 05/10, `🧠 Fatigue & Causes Biologiques` gardé public (description revue), `Routine anti-âge quotidienne` en attente de décision (voir section 26) ; convertir le reste de la banque non publiée (~180 pins) au nouveau format titres/hashtags reste à faire si l'utilisateur valide le lot pilote de 10 pins.

## 67. Épingles « exercices illustrés » publiées par le robot (15/10/2026)

**Constat (statistiques Pinterest réelles lues le 15/10 via Composio)** : les 153 épingles Idea faites à la main par l'utilisateur (déc. 2025 – juin 2026, illustrations douces, grilles d'étapes) ont une médiane de 3 775 impressions et 84 enregistrements en moyenne ; les 130 épingles du robot depuis le 24/09 (photo + texte) : médiane 11 impressions, 3 enregistrements au total. Meilleures : « 6 étapes pour débloquer ton mental » (1 678 enr.), « 5 gestes doux pour apaiser le corps dès le matin » (909), « 5 clés pour vaincre la procrastination » (670).

**Demandes de l'utilisateur** : « fais plus d'épingles de ce type », « il faut des épingles avec des exercices utiles, informatifs », visuel validé (« Oui c'est bon »), puis « Non publie toi avec la pipeline, 1 à 2 épingles de ce type par jour ».

- **Visuel** : `outils/planche_exercices.py`. Illustrations sans texte générées gratuitement (Hugging Face, Z-Image-Turbo, quota gratuit ≈ 6 à 10 images par jour, rien de payant), triées à l'œil : environ 1 sur 3 est écartée (mauvaise pose, silhouette qui paraît dénudée → toujours demander une personne habillée). La consigne de chaque exercice décrit exactement ce que montre l'image. Texte dessiné par PIL (règle 8), phrase de prudence, invitation à enregistrer.
- **Publication** : champ `"format": "exercices"` + `image_prete` (dossier `images_exercices/`) dans `pins.json`. `pins.yml` (accord explicite de l'utilisateur) : au plus 2 épingles d'exercices sur 24 h, espacées d'au moins 8 h, prioritaires quand ce quota le permet, écartées sinon, sans casser la règle du thème différent ; `design` = `exercices` dans `historique.json`. Testé sur 6 cas avec le code du robot.
- **Thème postures** : il se reconnaît par `#stress` puis `#travail` dans les 3 premiers hashtags (pas `#posturesantistress`).
- **Première épingle** : « Épaules tendues : 3 exercices assis pour les relâcher » (le premier titre doublait « Mâchoire serrée par le stress : 3 exercices simples » à 0,78). Le kit Idea Pin n° 8 préparé avant la décision a été retiré.
- **Ajout du jour (consigne : « tu regardes les épingles qui fonctionnent le mieux et tu produis des épingles similaires sans copier »)** : analyse du top 20 dans `docs/pinterest-projet/meilleures-epingles.md` ; 2e format illustré `cles` (`outils/planche_cles.py`, cadre doré + personnage central + 5 clés, icônes Noto Color Emoji, police libre du système) ; `pins.yml` : `FORMATS_ILLUSTRES = {"exercices", "cles"}`, 2 au plus sur 24 h tous formats confondus, en alternant les formats (7 cas testés). Première épingle « clés » : « Journée chargée : 5 clés pour garder ton calme » (`images_cles/`).

## 68. Site et e-mails : ne plus citer le métier de l'auteur (18/10/2026)

**Consigne de l'utilisateur** : « Tu précises que je suis électricien enlève-le » (à propos des e-mails de prospection de liens).

- **Ce qui change** : les e-mails et messages de formulaire envoyés à l'extérieur ne citent plus le métier de l'auteur. Ils gardent « Je ne suis pas professionnel de santé », nécessaire pour rester honnête sur un sujet de santé.
- **Modifié** : les 24 messages de `docs/referencement/formulaires-a-remplir.md`, le message type de `docs/relecture-professionnelle.md`, la règle de `docs/referencement/liens-externes.md`, le champ `regles` de `prospection-liens.json`, CLAUDE.md et la tâche programmée « Prospection liens » (`trig_01PcziAmEtxfgQZtZ5b61WRq`).
- **Déjà envoyés** : les 19 e-mails de prospection et les 5 demandes de relecture partis du 12 au 18/10 citaient le métier ; un e-mail envoyé ne se modifie pas.
- **Site (même jour, 2e consigne : « Sur le site, c'est précisé que je suis électricien. Enlève-le et enlève-le dans les messages, dans les emails »)** : `site.json` (`metier` = « non professionnel de santé », description de l'auteur dans les données structurées), `construire.py` (ligne « Qui écrit ? » sans doublon : « Yacine, non professionnel de santé »), page À propos (description, présentation, « Ma formation » au lieu de « Mon métier ») et question « Qui écrit Clarté Mentale ? » de la FAQ. Site reconstruit : 0 mention dans `site/_build` ; comparaison avec la version en ligne : seuls ces textes et les dates changent ; publié, 0 mention sur les pages en ligne vérifiées (À propos, FAQ, nerf vague), IndexNow 200 (À propos, FAQ). Aucune mention dans les e-mails aux inscrits du dépôt (`docs/systeme-io/`). La règle « ne jamais citer le métier » vaut désormais pour le site comme pour les messages ; les sections plus anciennes du journal qui parlent d'« électricien de métier » sont historiques.

## 69. Visuel « fiche » : lignes équilibrées (18/10/2026)

**Accord de l'utilisateur** : « Oui applique la correction du visuel fiche ».

- **Défaut** : sur 212 des 257 fiches rendues, un mot restait seul en dernière ligne d'une étape ou du titre (« Trembler après un / stress : un réflexe / normal »).
- **Correction** (`pins.yml`, `_couper()`) : même nombre de lignes que la coupe au plus large, mais avec la largeur la plus étroite possible (recherche par dichotomie, jamais au-delà de la largeur prévue) ; l'ancienne coupe devient `_couper_glouton()`, avec ses règles de ponctuation et de nombres inchangées. Fichier préparé dans `docs/pinterest-projet/propositions/pins-2026-10-18.yml`, appliqué tel quel (il ne différait du fichier en place que par cet ajout).
- **Vérifié** : 257 fiches rendues avec les deux versions : mots seuls en dernière ligne de 212 à 7, 0 image sans photo et 0 chevauchement dans les deux, 5 mises en page qui changent de taille de titre ou de hauteur de photo sans dépasser la largeur ; YAML valide et script compilé ; test sur 120 titres de `pins.json` : 7 mots seuls avant, 0 après.

## 70. Positionnement Google : pages ajustées, 3 articles par semaine, relance des relectures (18/10/2026)

**Demande de l'utilisateur** : « Oui fais a, b et c », après une analyse du positionnement (Search Console du 09 au 18/10 : 98 apparitions, 2 clics, 27 pages indexées sur 33, positions surtout entre 45 et 95, aucune lien externe).

- **a. Pages ajustées aux recherches réelles** (Search Console) :
  - `/ruminations-le-soir/` : recherches « rumination nocturne » (position 96, 1 clic), « ruminations nocturnes » (89), « comment arrêter de ruminer la nuit » (79). Titre SEO « Ruminations le soir et la nuit : 6 techniques pour apaiser », description et introduction avec « ruminations nocturnes », intertitre « Comment arrêter de ruminer le soir et la nuit ? », nouvelle question « Comment arrêter de ruminer la nuit, après un réveil ? » (sources déjà citées [2][6][7] ; il est précisé que les études portent surtout sur le coucher), lien vers `/reveil-4h-du-matin/`.
  - `/procrastination-du-coucher/` : recherches « procrastination du sommeil causes » (58) et « solution » (90). Titre SEO « Procrastination du coucher : causes et 6 solutions », description et introduction avec « procrastination du sommeil », intertitres « … ? Les causes » et « … ? 6 solutions », nouvelle question « Procrastination du sommeil ou du coucher : quelle différence ? » (source [1]).
  - Aucune adresse changée, aucune affirmation nouvelle sans source déjà citée. Vérifié : titres 58 et 50 caractères, descriptions 137 et 144, uniques ; W3C 0 erreur ; axe-core 0 violation WCAG, 0 débordement et 0 lien cassé (2 pages × 2 thèmes × 320, 390 et 1 280 px) ; seule remarque de bonne pratique `landmark-unique`, déjà présente sur tous les articles (deux encadrés « Guide gratuit ») ; publié, pages en ligne vérifiées, IndexNow 200.
- **b. Rythme des articles** : 3 par semaine (lundi, mercredi, vendredi) au lieu de 5 ; tâche programmée renommée « Articles lundi, mercredi et vendredi » (`trig_01JLtsNwykWqEPkdkgeWcqDm`), consigne de ne jamais citer le métier de l'auteur ajoutée ; bilan du 23/11 (`trig_01WHiHevBP78brEVLGovhUPt`) mis à jour pour juger ce rythme.
- **c. Relance des psychologues** : tâche ponctuelle `trig_018tFHDTKcXwDugWFahS8fwQ` le lundi 26/10 à 9 h 43 (heure de Paris) : relance unique et courte des 4 psychologues sans réponse, jamais Julie Barbery (« Non merci »), sans citer le métier de l'auteur.

## 71. Tâches automatiques : elles ne tournent que si la conversation est active (18/10/2026)

**Constat** : les 9 passages programmés du 15 au 18/10 (articles, prospection, épingles illustrées, suivi Google, recharge des vidéos) sont restés en file d'attente et ne sont arrivés que le 18/10, quand l'utilisateur est revenu dans la conversation : toutes les tâches sont rattachées à la conversation « Analyse compte Pinterest » et ne s'exécutent que si elle est active. Résultat : 2 articles publiés depuis le 12/10 au lieu de 5 à 6 prévus. Rattrapé le 18/10 : épingles illustrées, vidéos, suivi Google, 5 e-mails ; pas les articles (un par jour au plus, jours ouvrés).

- **Demande de l'utilisateur** : « Oui mets ça en place » (tâches indépendantes de la conversation).
- **Test** (`trig_01KPuWqbXpLcz1xaFHtd8Snx`, nouvelle session à chaque passage, créée depuis la conversation) : la session lancée n'a ni le dépôt ni aucun connecteur (Composio, Firecrawl, Hugging Face), et l'outil refuse de transmettre les connecteurs pour ce compte. Impossible donc de créer ces tâches depuis la conversation.
- **Solution** : l'utilisateur crée les 4 tâches récurrentes depuis l'interface de claude.ai (dépôt `pins-clarte`, connecteurs Composio, Firecrawl, Hugging Face Images, Unsplash). Consignes autonomes prêtes à copier dans `docs/taches-programmees.md`. Une fois créées, désactiver les anciennes tâches rattachées à la conversation pour éviter les doublons.
- **Décision de l'utilisateur (18/10)** : « On laisse tomber cela ». Les tâches restent rattachées à la conversation : elles ne tournent que lorsqu'elle est active. Ne pas reproposer les tâches indépendantes sans nouvelle demande ; `docs/taches-programmees.md` est gardé pour mémoire.

## 72. Recharge de photos : lot 5 (Unsplash, 18/10/2026)

Demande de l'utilisateur : « ajoute des photos, il va en manquer pour mon compte Pinterest ». Calcul du besoin (237 pins à venir, tous au visuel « fiche », + 3 photos par vidéo à venir, photos dédiées déduites, photos déjà publiées ou réservées au site exclues) : **56 photos manquantes** (systemenerveux 26, sommeil 11, blocagemental 6, fatiguementale 6, energie 3, posturesantistress 2, procrastination 2).
- **64 candidates** Unsplash gratuites (connecteur officiel, premium et sponsorisées exclues, une photo par photographe, aucune déjà connue du registre ni de `fonds/`), téléchargées par `photos.yml` dans `photos_attente/`.
- **Tri à l'œil sur planches : 35 gardées, 29 refusées** (motif noté dans `photos_sources.json`) : texte ou logo dans l'image (t-shirt, néon « Good vibes », couverture de livre, enseigne, logo Deadpool), enfant, peau nue ou pose suggestive, personne minuscule dans le cadre, portraits de mode, mises en scène caricaturales, « yeux fermés au soleil » sans geste, une quasi-jumelle de `fonds/pexels-35613044.jpg` (empreinte 51/256).
- **Cadrage** : `outils/cadrage_fonds.py` lancé sur les seules nouvelles photos (22 têtes repérées), 15 cadrages notés à la main (sujets sans visage net : oreiller, mains, tasse, bain de pieds, silhouettes) ; entrées ajoutées à `fonds_cadrage.json` sans toucher aux anciennes.
- **Vérifié** : une fiche réelle rendue par photo (fonction `dessiner_fiche()` de `pins.yml`) : 0 chevauchement texte/photo, sujet visible ; 2 cadrages corrigés après relecture (bras croisés, bain de pieds), 1 photo écartée à ce stade (randonneur minuscule une fois recadré). Toutes les nouvelles photos font 1400 px de large.
- **Après le lot** : manque ramené à **21 photos** (systemenerveux 14, blocagemental 3, procrastination 2, sommeil 2) — à couvrir au lot suivant.
- **Lot 6 (même jour)** : 51 candidates Unsplash (même filtre, en évitant les motifs de refus du lot 5) ; **30 gardées, 21 refusées** (texte sur une tasse, un pull, un sweat ou un tatouage, casquette à inscription, portraits de mode, personnes minuscules, éclairage rouge, torse nu, deux personnes avec logo, et une quasi-jumelle de `unsplash-lowFsK56lpw.jpg` issue de la même séance). 19 têtes repérées par `cadrage_fonds.py`, 11 cadrages manuels, 3 corrigés après rendu (main en méditation, papiers froissés, visage). 30 fiches rendues : 0 chevauchement, sujet visible.
- **Bilan** : 65 photos ajoutées sur 115 candidates ; **manque ramené à 0** pour les 237 pins et les vidéos à venir (marge : sommeil +5, procrastination +3, systemenerveux +1). Prochaine recharge à prévoir avec chaque recharge de `pins.json` (`systemenerveux` est le thème le plus juste).

## 74. Site : article « Hypervigilance » (19/10/2026)

**Tâche planifiée « Article du site (lundi/mercredi/vendredi) »** (sections 64 et 70) : sujet n° 5 de `docs/referencement/articles-a-ecrire.md`.

- **Recoupement vérifié** : suggestions Google du 19/10 (« hypervigilance définition », « sommeil », « symptômes », « traitement », « que faire »), distinctes de « système nerveux en mode survie », qui reste la question de « Calmer son système nerveux ». Une question en double retirée de l'article pour ne pas viser la même recherche ; l'article y renvoie.
- **Article** `/hypervigilance/` (2 600 mots environ, 13 sources), catégorie Stress et système nerveux, guide sommeil par un pont honnête (« il ne traite pas le traumatisme : voir d'abord un professionnel »). Angle : définition, symptômes (tableau), origines comparées (première nuit, anxiété, insomnie, TSPT : tableau), effets sur le sommeil, ce qui aide, « Quand consulter ? » centré sur le TSPT (renvoi vers un professionnel, 3114, 15/112, `/ressources-urgence/`), 5 questions fréquentes.
- **Sources officielles lues** : Inserm « Troubles du stress post-traumatique » (2020 : hypervigilance parmi les signes, environ 20 % de formes chroniques, psychothérapies TCC ou EMDR en première intention) ; Manuel MSD grand public « Trouble de stress post-traumatique » (2026 : 4 groupes de symptômes, critères, soins personnels, TCC axée sur le traumatisme). Sources du site déjà vérifiées : MSD système nerveux autonome, Inserm insomnie, INSV, Santé.fr 3114.
- **Études vérifiées une par une dans PubMed** (titre, revue, année, affiliation lue dans la notice) : Bar-Haim et al., Université de Tel-Aviv, *Psychological Bulletin*, 2007 (PMID 17201568 : 172 études, 2 263 anxieux, 1 768 non anxieux) ; Riemann et al., hôpital universitaire de Fribourg, *Sleep Medicine Reviews*, 2010 (PMID 19481481) ; Tamaki et al., Université Brown, *Current Biology*, 2016 (PMID 27112296 : effet de première nuit) ; Kobayashi, Boarts et Delahanty, Université d'État de Kent, *Psychophysiology*, 2007 (PMID 17521374 : 20 études) ; Germain, Université de Pittsburgh, *The American Journal of Psychiatry*, 2013 (PMID 23223954) ; Kanady et al. (PMID 29991428, *Journal of Clinical Sleep Medicine*, 2018) et Talbot et al. (PMID 24497661, *Sleep*, 2014), Université de Californie à San Francisco, même essai (45 adultes, 29 TCC-I contre 16, 41 % de rémission contre 0 %).
- **Photo** : `fonds/unsplash-i4rOpdj444c.jpg` (Bruno van der Kraan, Unsplash, gratuite), femme allongée qui guette, le visage à moitié caché. Le conteneur n'atteint pas Unsplash : 5 candidates ajoutées à `photos_a_importer.json` et téléchargées par `photos.yml` ; 4 refusées (motif dans `photos_sources.json`). Inédite : empreinte 16×16 comparée à 1 078 images, la plus proche à 35/256 points (chambre vide, format différent ; vérifiée à l'œil, aucun rapport). Classée `dedie`, réservée au site.
- **Maillage** : liens depuis « Calmer son système nerveux » (question « mode survie »), « Symptômes physiques du stress » et « Angoisse le soir » ; ajouté dans « Par où commencer ? » de la page Stress et système nerveux ; liens sortants vers calmer, symptômes physiques, ruminations, angoisse le soir, test, ressources d'urgence.
- **Épingles** : « Système nerveux à fleur de peau : 3 signes à repérer » (non publiée) mène maintenant à l'article, `description_article` sans appel au guide (486 caractères). « Système nerveux : 4 exercices contre l'hypervigilance » reste reliée à « Calmer son système nerveux », qui détaille ses exercices. Article ajouté à `ARTICLES_SITE` (`pins.yml`) ; harnais : bon lien, y compris avec 20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : seul le faux positif connu (vidéo des escaliers).
- **Vérifié** : titre 49 caractères, description 148, uniques ; 13 sources toutes appelées ; 0 lien interne cassé ; W3C (vnu) 0 erreur ; axe-core 0 violation et 0 débordement (6 pages × 2 thèmes × 320, 390 et 1 280 px) ; recadrage de la photo vérifié à l'œil ; publié, page en ligne (200, bon titre, dans le plan du site), liens entrants en ligne ; IndexNow 200 (5 pages).

## 75. Bilan du visuel « fiche » à 7 jours (19/10/2026)

**Tâche planifiée** (critère de suivi de la section 53). Données Pinterest via Composio lues le 19/10 ; Pinterest n'a des données définitives que jusqu'au 16/10 (17-19/10 « en cours de traitement », cumuls à vie compris) : aucune fiche n'a encore 7 jours de données (la plus ancienne en a 5, 11 fiches n'en ont aucune).

- **Publication** : 28 épingles du 12/10 20:07 au 19/10 14:08 (24 fiches, 2 exercices, 2 clés), 4 par jour (créneaux 05, 10, 14 et 18 h UTC), écart minimum 3 h 58, 0 thème répété à la suite ; 28/28 en ligne sur Pinterest, ainsi que les 8 vidéos ; aucune nouvelle épingle disparue (seules les 3 de la section 53 restent introuvables).
- **À âge égal** (comparaison possible seulement avec les 37 épingles du 09 au 12/10, détail quotidien fiable depuis le 09/10) : 5,1 impressions en moyenne sur J0-J2 pour les fiches (n = 9) contre 7,4 (n = 37) ; écart faible et mêlé au thème (la référence est à 70 % sommeil, 30 % alimentation). 0 enregistrement des deux côtés : avec 53 impressions au total, impossible de juger l'invitation à enregistrer. Clics sur l'épingle 13/53 (25 %) contre 12 % : seul signal favorable, sur de petits nombres. 3 clics sortants (plan anti-cortisol ×2, article cortisol-et-sommeil ×1).
- **Compte** : 1 227 impressions/jour du 12 au 16/10 contre 1 244 du 06 au 11/10 (stable malgré deux fois moins d'épingles) ; enregistrements 13,6 contre 15,5/jour, tous sur d'anciennes épingles ; clics sortants 1,2 contre 3,0/jour.
- **Thème sommeil affamé** : 1 épingle sommeil sur 28 malgré le poids ×3 et 59 épingles sommeil en stock. La rotation compte les 14 derniers jours ; la série sommeil du 05 au 12/10 (36) bloque ce thème jusqu'au ~24/10, puis le ferait revenir une fois sur deux. **Corrigé le 19/10** (autonomie accordée le 12/10 pour `pins.yml`) : `choisir_pin_equilibre()` compte désormais les thèmes sur les 20 dernières épingles au lieu des 14 derniers jours ; simulation sur le stock réel : sommeil dès la publication suivante, 13 sur les 40 prochaines (12 avec l'ancien code, mais aucune avant le 24/10). YAML valide, code compilé.
- **Lecture des épingles en ligne** : la liste du compte (`PINTEREST_LIST_PINS` sans tableau) ne renvoie que 312 des 533 épingles ; la lecture tableau par tableau les renvoie toutes. `anti_doublons.titres_en_ligne_live()` lit la liste du compte (risque faible grâce à `historique.json` et `titres_en_ligne.json`).
- **Décision** : visuel inchangé ; nouvelle mesure vers le 26/10 (14 jours, données jusqu'au ~23/10).

## 76. Recharge alimentation : 12 épingles et 18 photos (19/10/2026)

Demande de l'utilisateur : « recharge la banque en épingles alimentation » (il n'en restait qu'une, saisonnière). **12 épingles** (`#alimentation` en tête, titres 49-54 caractères, corps 380-450, total ≤ 495, 8 hashtags, visuel « fiche ») sur des sujets absents de l'historique, des pins en ligne, de la banque, des saisonniers, des vidéos et des kits (vérifié par `anti_doublons` et relu à la main ; écartés car déjà traités : cocktail anti-cortisol, hydratation, régularité des repas, grignotage/sucre, pleine conscience, magnésium seul) : oméga-3 et anxiété, ashwagandha, ultra-transformés (BMJ 2024), essai SMILES, caféine cachée, alcool pour décompresser, légumes secs, fruits à coque, fruits et légumes (Université Edith Cowan, Clinical Nutrition 2021, vérifiée ce jour), signes d'alerte quand on mange sous stress (Santé.fr, `"guide": "aucun"`), idées reçues, céréales complètes. Contenu repris des sources et de la prudence des articles « alimentation anti-stress » et « baisser son cortisol » (aucune promesse, associations présentées comme telles). 7 mènent à un article qui traite leur sujet, 5 au plan anti-cortisol avec un appel fidèle à son contenu (jour 3 assiette, jour 6 sas du soir) ; toutes les fins différentes. **Photos** : 27 candidates Unsplash gratuites (`photos.yml`), 18 gardées (12 dédiées via le champ `"photo"`, 6 en rotation `alimentation`), 9 refusées (texte ou logo, hors sujet, quasi-jumelle, sujet déjà couvert) ; empreintes contre `fonds/` sans doublon ; cadrage : `cadrage_fonds.py` indisponible dans la session (mediapipe absent), 3 cadrages manuels vérifiés à l'œil. **`pins.yml`** (modification du coordinateur, règle 3) : le thème alimentation a ses propres accroches manuscrites (stress et assiette) au lieu de celles de l'énergie. Rendu des 12 fiches avec cette version : 0 chevauchement, 0 ligne trop large, 0 sans photo. `verifier_banque.py` : seul le faux positif connu (vidéo « escaliers »).

## 77. Bilan clics sortants (21/10/2026)

**Tâche planifiée** (objectif de l'utilisateur : 20 clics sortants par jour ; autonomie accordée le 12/10). Données lues le 21/10 via Composio : Pinterest (données définitives jusqu'au 19/10, 20-21/10 « en cours de traitement »), Search Console, Cloudflare.

- **Compte Pinterest** (moyennes par jour, jours READY) :

  | Période | Impressions | Clics sortants | Enregistrements | Clics sur l'épingle |
  |---|---|---|---|---|
  | 24/09 → 11/10 (18 j) | 1 539 | 2,3 | 13,1 | 92 |
  | 06/10 → 11/10 (6 j) | 1 244 | 3,0 | 15,5 | 76 |
  | 12/10 → 19/10 (8 j) | 1 281 | **1,1** | 13,0 | 77 |

  Les impressions sont stables (1 281/jour contre 1 244 juste avant), mais les clics sortants ont été divisés par 2 à 3 : 9 en 8 jours, loin des 20 par jour visés. Les enregistrements viennent toujours des anciennes épingles.
- **Épingles du robot** (162 lues une par une par `GET_PIN_ANALYTICS`, publiées depuis le 24/09 ; 3 introuvables, les mêmes que dans la section 53, aucune nouvelle disparition) : 1 260 impressions, 12 clics sortants, 109 clics sur l'épingle et **0 enregistrement** au total. Une épingle récente reçoit 6 à 8 impressions pendant sa première semaine (moyenne J0-J6 : 8,1 pour celles du 09 au 11/10, 7,5 du 12 au 14/10, 5,8 du 15 au 17/10, ces dernières encore incomplètes). Les épingles du robot font donc moins de 1 % des impressions du compte.
- **Par destination** (champ `lien` de `historique.json`, noté depuis le 10/10) :

  | Destination | Épingles | Impressions | Clics sortants |
  |---|---|---|---|
  | Guide sommeil (12/10 → 21/10) | 24 | 113 | 1 |
  | Plan anti-cortisol (12/10 → 21/10) | 4 | 28 | **3** |
  | Articles du site (12/10 → 21/10) | 7 | 29 | 1 |
  | Sans lien (12/10 → 21/10) | 7 | 37 | 0 |
  | Guide sommeil (10-11/10) | 6 | 42 | 1 |
  | Plan anti-cortisol (10-11/10) | 7 | 68 | 3 |
  | Articles (10-11/10) | 7 | 76 | 2 |

  Sur les deux périodes, le plan anti-cortisol fait 6 clics avec 11 épingles, le guide sommeil 2 avec 30 et les articles 3 avec 14. Les nombres sont petits, mais l'écart va toujours dans le même sens. Il contredit la règle « sommeil ×3 » (section 40), fondée sur les clics de septembre (14 sur 15 venaient du sommeil). Clics du 12/10 au 21/10 : « Saumon, châtaignes, clémentines » (plan, 2), « Routine du matin : 10 minutes » (plan), « Nuit trop courte : +37 % de cortisol » (article cortisol-et-sommeil), « Soupirs à répétition » (guide sommeil).
- **Search Console** (09/10 → 20/10) : 131 impressions et 2 clics (« rumination nocturne » vers `/ruminations-le-soir/`, « réveil nocturne 4h » vers `/reveil-4h-du-matin/`). Au 12/10 : 5 impressions et 0 clic ; au 18/10 : 98 impressions et 2 clics. Pic à 26 impressions le 17/10, puis 13 et 6 (jours encore incomplets). Pages les plus vues : cortisol-hormone-du-stress (24, position 80), ressources-urgence (21, position 61), ruminations (12), réveil 4 h (10, position 46), symptômes physiques (10), respiration pour dormir (9, position 45 ; « technique respiration pour dormir 4 7 8 » en position 24). Meilleures positions : test (6), cortisol-et-sommeil (7), nerf vague (11), « toujours réveillé à 4 heures » (19). Ce sont des positions sur 1 à 3 impressions, donc peu fiables.
- **Indexation** (`INSPECT_URL` sur les 34 adresses du plan du site) : **31 indexées** (au 12/10 : 2 ; au 18/10 : 27 sur 33), dont tous les articles, l'accueil, le test et la page des audios. Restent en dehors : `/la-formation/` et `/guides-gratuits/` (« Détectée, actuellement non indexée ») et `/journal-humeur/` (« Google ne reconnaît pas cette URL »). Plan du site : 34 adresses et 32 images, 0 erreur, plus en attente, dernier téléchargement par Google le 19/10. Le compteur « indexées » de l'API reste à 0, mais il n'est pas tenu à jour : on se fie à l'inspection page par page. L'entrée erronée du 12/10 n'apparaît plus.
- **Pages du plan du site** (curl depuis l'atelier Composio, car le réseau local bloque le site) : 34 sur 34 répondent en 200, avec `index, follow`, une adresse canonique identique et aucun en-tête `X-Robots-Tag` ; robots.txt ouvert à tous.
- **Cloudflare** (12/10 → 21/10) : l'API échantillonne à 10 % (chaque ligne vaut 10 vues), ce qui rend les chiffres inexploitables à ce volume. On voit 9 lignes, soit environ 90 vues estimées. On retire celle du 12/10 à 18 h UTC (Linux, États-Unis, accueil : les vues de test). Les autres sont surtout des navigations internes du propriétaire. Aucune provenance externe n'est visible (ni Pinterest, ni Google). Les entrées sans provenance sont `/respiration-pour-dormir/` (Suisse, 13/10) et `/calmer-son-systeme-nerveux/` (France, 20/10).
- **Profil Pinterest** (`GET_PROFILE`) : le site du profil est `http://www.contactapaisement-mental.fr`. L'action n° 1 de `liens-externes.md` est donc faite ; le site redirige vers https.
- **Prospection** (`prospection-liens.json`) : **38 e-mails envoyés** (5 par jour du 12 au 14/10, puis 5 le 18/10, 8 le 19/10 et 10 le 20/10). Réponses humaines : 2 favorables sans lien (Même Plus Peur, Couleur d'âme qui garde `/charge-mentale/` pour une future mise à jour) et 5 refus (FibromyalgieSOS, Genève, Lausanne, Montréal, et Marie Marchand, qui ne cite pas les sites dont le contenu est généré par IA). S'y ajoutent 1 ticket clos sans réponse (Strasbourg), 3 réponses automatiques et 1 adresse rejetée (Sherbrooke). **0 lien obtenu**. Aucune relance n'est encore due (10 jours après le 12/10, soit à partir du 22/10).
- **Stock** : **240 épingles à venir** dans `pins.json` (sommeil 57, système nerveux 49, procrastination 25, blocage mental 22, somatisation 17, fatigue mentale 16, alimentation 12, etc. ; 49 avec un article). Au rythme réel de 4 par jour (créneaux de 05, 10, 14 et 18 h UTC depuis le 12/10), cela fait **60 jours** (48 jours à 5 par jour). **21 vidéos à venir**, soit **21 jours** à 1 par jour : à recharger vers le 05/11.
- **Ajustement fait (sûr et petit)** : liste « À faire par l'utilisateur » de `docs/referencement/liens-externes.md` mise à jour : site du profil Pinterest noté comme fait ; demandes d'indexation réduites aux 3 pages restantes.
- **Proposition pour `pins.yml` (non appliquée, à valider)** : rééquilibrer `POIDS_THEME` vers le plan anti-cortisol, par exemple `{"sommeil": 2.0, "energie": 2.0, "alimentation": 2.0}`, au lieu de sommeil ×3 seul. À réévaluer le 04/11 avec 14 jours de plus. Ce levier reste faible : les épingles neuves du robot ne reçoivent que 6 à 8 impressions par semaine. Les clics viennent surtout de la diffusion des anciennes épingles, que l'API ne permet pas de modifier.
- **Lecture** : la cible de 20 clics par jour reste hors de portée tant que la diffusion n'augmente pas. Google progresse (31 pages indexées, impressions multipliées par 26 en 9 jours), mais le site n'a ni lien externe ni position en première page sur une recherche suivie.

## 78. Site : article « Angoisse le matin au réveil » (21/10/2026)

**Tâche planifiée « Articles lundi, mercredi et vendredi »** (sections 64 et 70) : sujet n° 13 de `docs/referencement/articles-a-ecrire.md`.

- **Recoupement vérifié** : suggestions Google du 21/10 (« angoisse matinale », « angoisse le matin au réveil que faire », « sans raison », « pourquoi », « angoisse au réveil dépression »), auxquelles aucune page ne répond ; « Angoisse le soir » garde la crise d'angoisse nocturne (l'article y renvoie), « Réveil à 4 h » les réveils de fin de nuit, « Cortisol, hormone du stress » le rythme sur 24 h et la méta-analyse d'Adam 2017 (non reprise).
- **Article** `/angoisse-le-matin/` (2 540 mots, 13 sources), catégorie Sommeil et soirées, guide sommeil par un pont honnête (« il ne traite pas l'angoisse du réveil elle-même »). Angle : cortisol du réveil (normal, utile), rôle de la veille et du stress de fond, tableau angoisse passagère / trouble anxieux / dépression, 6 gestes du matin, tableau des gestes par moment, « Quand consulter ? », 5 questions fréquentes.
- **Sources officielles lues** (copies web.archive.org, ameli.fr bloque les lectures automatiques) : Assurance maladie « Symptômes et diagnostic des troubles anxieux » (21/07/2025), « Traitement des troubles anxieux de l'adulte » (23/04/2025 : arrêter café, tabac, alcool ; activité physique, relaxation ; psychothérapie recommandée, TCC ; risques des anxiolytiques), « Symptômes de la dépression » (26/09/2025 : fatigue intense souvent dès le matin, réveils précoces, au moins deux semaines), « Trouble panique » (26/02/2025 : 20 à 30 minutes en moyenne) ; Inserm Sommeil (lumière et horloge qui rythme le cortisol). Sources du site déjà vérifiées : INSV, Santé.fr 3114, Singh 2023 (résumée en une phrase, détaillée dans « Calmer son système nerveux »).
- **Études vérifiées une par une dans PubMed** (titre, revue, année, affiliation lue dans la notice) : Fries, Dettenborn et Kirschbaum, Université technique de Dresde, *International Journal of Psychophysiology*, 2009 (PMID 18854200) ; Powell et Schlotz, Université de Southampton, *PLoS One*, 2012 (PMID 23284871, texte intégral : hausse dans la première heure, 23 participants, aucun lien avec l'appréhension de la journée, hausse plus forte = réactions moins vives aux tracas) ; Adam et al., Université Northwestern, *PNAS*, 2006 (PMID 17075058 : 156 adultes âgés, 3 jours, émotions de la veille associées à une hausse plus forte le lendemain) ; Chida et Steptoe, University College London, *Biological Psychology*, 2009 (PMID 19022335 : 147 études de 62 articles) ; McGowan et Behar, Université de l'Illinois à Chicago, *Behavior Modification*, 2013 (PMID 22977265 : 53 personnes, 2 semaines, 30 minutes de soucis par jour à heure et lieu fixes, résultats préliminaires). Écartée : une étude sur l'anxiété anticipatoire dans le trouble panique (Hambourg, 2012), dont le résumé ne dit pas à quel moment de la journée l'anxiété culmine.
- **Photo** : `fonds/unsplash-ZJDGL6mlA38.jpg` (Emily Leake, Unsplash, gratuite), femme assise contre la tête de lit, regard baissé, lumière du matin à travers les stores. 5 candidates importées par `photos.yml`, 4 refusées (motif dans `photos_sources.json` : apaisée de dos, décor de studio, pose souriante jambes nues, texte sur le t-shirt). Inédite : empreinte 16×16 comparée à 1 132 images, la plus proche à 77/256 points. Classée `dedie`, réservée au site.
- **Maillage** : liens depuis « Angoisse le soir » (Pour aller plus loin), « Réveil à 4 h du matin » (Pour aller plus loin) et « Cortisol, hormone du stress » (partie sur le matin) ; ajouté dans « Par où commencer ? » de Mieux dormir ; liens sortants vers angoisse le soir, réveil à 4 h, cortisol hormone du stress, calmer son système nerveux, ruminations, respiration guidée, hypervigilance, test.
- **Épingles** : aucune épingle non publiée ne traite vraiment ce sujet ; deux épingles déjà publiées couvrent les gestes du matin (« Anxiété du matin : 4 choses qui aident vraiment au réveil », 05/10 ; « Réveil tendu : 4 gestes doux… », 01/10), donc nouvel angle : « Angoisse le matin : le rôle de la veille au soir » (`#systemenerveux`, 48 caractères, corps 415/414, total 490/489, 8 hashtags, `article` = angoisse-le-matin, fin du guide honnête sur le mental du coucher). Rendu de la fiche vérifié (photo 473 px, 0 chevauchement). Article ajouté à `ARTICLES_SITE` (`pins.yml`) ; harnais : bon lien, y compris avec 20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : 0 doublon.
- **Vérifié** : titre 49 caractères, description 156, uniques sur tout le site ; 13 sources toutes appelées ; 0 lien interne cassé ; W3C (vnu) 0 erreur (6 pages) ; axe-core 0 violation et 0 débordement (6 pages × 2 thèmes × 320, 390 et 1 280 px) ; affichage à 320 px et recadrage de la photo vérifiés à l'œil ; aucune mention du métier de l'auteur ; publié, page en ligne (200, bon titre, dans le plan du site), liens entrants en ligne ; IndexNow 200 (5 pages). La liste garde 8 sujets « à écrire » : pas de complément nécessaire.

## 79. Rotation : énergie et alimentation à égalité avec le sommeil (21/10/2026)

Proposition du bilan de la section 77, acceptée par l'utilisateur (« Oui fais le réglage énergie et alimentation ») :
`POIDS_THEME` passe de `{"sommeil": 3.0}` à `{"sommeil": 2.0, "energie": 2.0, "alimentation": 2.0}` dans `pins.yml`.
Raison : du 24/09 au 20/10, le plan anti-cortisol (énergie, alimentation) fait 6 clics sortants avec 11 épingles,
le guide sommeil 2 avec 30. Simulation de 60 choix sur la banque réelle avant de pousser : alimentation 11, sommeil 10,
énergie 10, systemenerveux 6, somatisation 6, posturesantistress 6, blocagemental 5, procrastination 3,
fatiguementale 3 ; YAML valide. Effet attendu limité (les clics viennent surtout des anciennes épingles). À réévaluer
le 04/11.

## 80. Site : les 17 articles réécrits dans un style plus humain, sans anglais (21/10/2026)

Consignes de l'utilisateur : « Regarde tous les articles du site, je veux que tu les humanises plus, que ça fasse moins
IA », « Tu m'enlèves tous les patterns inhérents au dialogue de l'IA. Par contre, on a de l'anglais », puis, après
lecture des exemples avant/après, « C'est bon pour moi ». Règles : docs/referencement/style-humain.md. Réécriture du
style seulement (4 lots en parallèle) : plus de paragraphes en « **phrase en gras.** Selon une étude… », formules de
machine retirées (« Autrement dit », « Voici… », « Bonne nouvelle »…), environ trois fois moins de deux-points, exemples
du quotidien présentés comme des exemples (aucun vécu prêté à l'auteur), noms anglais des revues remplacés par une
description en français dans le texte (nom exact gardé dans les sources), termes anglais traduits (noms propres gardés :
Stanford, King's College, Henry Ford, GAD-7, SMILES). « Cortisol face » devient « visage cortisol » dans le texte
(l'en-tête garde « cortisol face »). Contrôle `outils/verifier_humanisation.py` : 17/17 OK (en-têtes, sources, liens,
citations, chiffres, parties, tableaux, longueur ±10 %), plus relecture des phrases sourcées. Publié sur gh-pages.

## 81. Site : le vécu réel de l'auteur sur « À propos » et dans 3 articles (21/10/2026)

Pour la confiance (E-E-A-T) et un site moins « IA », l'utilisateur a donné son vécu réel (docs/referencement/vecu-auteur.md :
nuits blanches, médicaments à base de plantes peu efficaces pour lui, méditation et cohérence cardiaque qui l'ont aidé).
Refus d'inventer une histoire à sa place (demande « Trouve-moi un exemple d'histoire pour moi ») : modèle à trous et
questions à la place. Texte validé puis allongé à sa demande, sans aucun fait ajouté. Publié sur gh-pages, IndexNow.

## 82. Site : optimisation mensuelle des pages « presque visibles » (21/10/2026)

Demande de l'utilisateur : chaque mois, retoucher les pages que Google montre en 2e ou 3e page pour qu'elles répondent
exactement à la recherche. Procédure et tableau de suivi : docs/referencement/optimisation-mensuelle.md (Search Console
via Composio, couples requête + page en position 8 à 40 avec au moins 2 impressions, 6 pages au plus, aucun fait sans
source déjà présente, slug inchangé, une seule page par recherche). 1re passe (données du 09 au 20/10) : 4 couples au
seuil, 4 de plus à 1 impression. Retouches légères : /reveil-4h-du-matin/ (« réveil nocturne » dans la description,
l'introduction et un H2), /respiration-pour-dormir/ (description « technique 4-7-8 pas à pas »), /respiration-guidee/
(« respiration guidée » dans la 1re phrase), /ressources-urgence/ (question « Existe-t-il un numéro vert gratuit
24 h/24 ? », sources déjà présentes). /cortisol-hormone-du-stress/ (« adrenaline cortisol ») déjà complet, non touché.
Publié sur gh-pages, IndexNow pour les 4 adresses.

## 83. Site : fiche gratuite « 5 exercices de respiration pour se calmer » à imprimer (21/10/2026)

Demande de l'utilisateur : « Une fiche gratuite à télécharger […] Quand on écrit aux universités et aux associations, on
leur propose cette fiche plutôt qu'un article. » Page /fiche-respiration/ (source site/contenu/pages/fiche-respiration.md,
style site/contenu/fiche/fiche.css, construite par construire_fiche() dans construire.py) : respiration lente 4-6,
cohérence cardiaque 5-5, soupir physiologique, respiration carrée et 4-7-8 avec ses limites, chacune avec les gestes pas
à pas, le moment, une phrase honnête sur les études et le lien vers l'article qui la source (respiration-pour-dormir,
nerf-vague, calmer-son-systeme-nerveux) ; aucun fait ni source qui ne soit déjà sur le site (11 sources reprises à
l'identique). Prudence (vertige → arrêter, asthme ou maladie du cœur ou des poumons → avis médical), « Quand
consulter ? », 15/112/3114, « Je ne suis pas professionnel de santé ». Aucune offre : ni guide, ni formation, ni plan,
même dans l'en-tête (sans_guide) ; c'est ce qui la rend citable par une université. Version imprimable : feuille
@media print (A4, 2 colonnes, sans menu ni pied de page, adresse du site en bas de chaque page et en tête de fiche, tout
en noir sur blanc) et PDF gratuit /fiche-respiration/fiche-respiration.pdf (2 pages, balisé), fabriqué à partir de la
page par site/outils/fiche_pdf.js (Playwright + Chromium local) ; construire.py le refait tout seul quand la fiche, son
style ou le style du site changent (empreinte dans site/contenu/fiche/fiche-respiration.empreinte), sinon garde le PDF
versionné. Boutons « Télécharger la fiche (PDF) » et « Imprimer ». Liens depuis /respiration-pour-dormir/,
/calmer-son-systeme-nerveux/, /respiration-guidee/ et la colonne « Outils gratuits » du pied de page ; plan du site,
recherche et llms.txt. Contrôles : axe-core 0 violation sur la fiche dans les deux thèmes (1280 et 320 px), aucun
débordement à 320 px, W3C 0 erreur, 0 lien interne cassé, rendu du PDF regardé page par page. Prospection : règle
datée du 21/10 dans prospection-liens.json (universités, santé étudiante, associations, institutionnels A et B :
proposer d'abord la fiche plutôt qu'un article, mêmes interdits). Publié sur gh-pages, IndexNow.

## YouTube : l'envoi automatique par Composio ne fonctionne pas (22/10/2026)

3e essai envoyé à 07:19 UTC, mais sur la chaîne PulsePositif (connexion Composio faite sur la mauvaise chaîne) et
YouTube affiche « Échec de la mise en ligne : impossible de traiter le fichier » pour la vidéo ET le Short (captures de
l'utilisateur), alors que les fichiers sont au format standard (H.264 yuv420p + AAC, faststart). Reconnexion faite
par l'utilisateur sur ClarteMentale (@clartementalefr, UCHDMGJxrRYnRwGZZFJNBpfg). Test du 22/10 10:07 UTC
(videos_youtube/_test_envoi.json, fichier de 6 s, privé) : YOUTUBE_MULTIPART_UPLOAD_VIDEO refusé (quota 429 du
projet partagé), YOUTUBE_UPLOAD_VIDEO renvoie un identifiant mais la vidéo reste introuvable 6 min plus tard
(traitement en échec). Conclusion : l'outil d'envoi de Composio n'est pas fiable (fichier transmis non traitable +
quota partagé). ruminations-soir bloquée (« bloquee »: true) ; kit de mise en ligne manuelle envoyé à l'utilisateur
(fichier dans l'artefact du run 39735065577, texte, miniature, sous-titres).

## 84. Site : 15 recherches cibles pour entrer dans le top 20 Google, et analyse de longue traîne (22-25/10/2026)

Demande de l'utilisateur (22/10/2026) : « viser au moins les 10 ou 20 premières places Google », plan validé (« Oui »),
puis « Analyse les mots-clés longue traîne etc. où il y a du volume de recherche ». Travail interrompu le 22/10 (limite
d'utilisation), repris et terminé le 25/10. Rien de payant : suggestions Google, Google Trends (API gratuite),
Search Console via Composio, pages de résultats gratuites. DuckDuckGo a bloqué l'atelier après 2 requêtes et Bing
renvoie des résultats sans rapport aux scripts : le top 10 a été lu sur Brave Search, ce qui n'est qu'une approximation
de Google (dit dans le document). Aucun volume exact n'est disponible sans outil payant : classement en volume
probable fort / moyen / faible, méthode écrite.

- **`docs/referencement/cibles-top20.md`** : 15 recherches cibles (une par article), place et impressions Search
  Console du 09/10 au 24/10, qui occupe le top 10, pourquoi c'est gagnable, une colonne par mardi jusqu'au 15/12
  (tâche hebdomadaire du mardi) ; longue traîne par sujet (volume et difficulté) ; nouveaux articles possibles ;
  top 15 des requêtes par volume probable. Non ciblées : baisser son cortisol naturellement (marques de compléments,
  recherche à la mode) et signes du burn-out (« burn out symptômes » déjà écarté pour concurrence).
- **14 articles retouchés** (maj 25/10) : une partie ou une question fréquente qui reprend la formulation exacte de la
  recherche, réponse directe en tête, uniquement des sources déjà présentes dans la page (aucune nouvelle source) :
  angoisse le soir sans raison (H3), angoisse matinale sans raison (H3 + question « traitement »), arrêter de ruminer la
  nuit (réponse directe, titre SEO, description), causes de la procrastination du sommeil (H2 + réponse directe),
  meilleure routine du soir pour bien dormir (question + titre SEO), cortisol élevé la nuit (H2 + tableau, d'après
  Chicago 2010, 1997 et Pennsylvanie 2001), lien entre le cortisol et le stress (question ; description sans l'anglais
  « cortisol face »), symptômes physiques de l'hypervigilance, comment réguler son système nerveux, activer le nerf vague
  pour dormir, symptômes physiques de la charge mentale (repères HAS), stress aigu ou chronique (tableau INRS,
  Carnegie Mellon, Kentucky), que manger contre le stress (recommandations officielles). `/respiration-pour-dormir/` et
  `/reveil-4h-du-matin/`, retouchées les 18 et 21/10, ne changent pas (règle d'un mois) : seuls des liens s'ajoutent.
- **Liens internes** : 28 liens contextuels ajoutés, texte proche de la recherche cible ; chaque page cible en reçoit
  au moins 4 depuis d'autres articles (procrastination du coucher n'en avait aucun).
- `articles-a-ecrire.md` : 3 sujets à volume ajoutés (respiration carrée, palpitations et stress, pensées
  intrusives) et volumes probables notés pour 4 sujets déjà listés.
- Contrôles : construction OK, titres et descriptions uniques (titres 45-60, descriptions 138-156), 0 lien interne
  cassé sur 38 pages, numéros de sources tous dans la liste. Publié (gh-pages), 8 pages vérifiées en ligne (200 et
  nouveaux textes), IndexNow 200 pour les 14 adresses modifiées (le pare-feu de Composio refuse la commande curl :
  envoi fait depuis l'atelier Python).

## 85. Site : articles « Boule au ventre » et « Relaxation Jacobson pour dormir » en ligne (25-26/10/2026)

- `/boule-au-ventre/` (15 sources) était sur main depuis le 25/10 mais pas encore publié : publié avec le suivant.
- `/relaxation-jacobson/` (14 sources vérifiées dans les notices PubMed, mot-clé « relaxation Jacobson », guide
  sommeil) : méthode pas à pas, tableau, Quand consulter, FAQ ; renvoie à « Respiration pour dormir » au lieu de la
  refaire. Les articles acceptent `{{SCHEMA:nom}}` ; le schéma « contracte 3 à 5 s / relâche 10 à 15 s » est dans
  `SCHEMAS_ARTICLES` (hors empreinte du PDF de la fiche respiration), contrôlé à l'œil dans le navigateur (ordinateur
  et mobile, pas de débordement). Photo Unsplash inédite (Vitaly Gariev) réservée au site. Liens depuis 4 articles
  et la page thème Mieux dormir. Méta-analyse de Li 2026 : détaillée ici seulement (règle « une étude détaillée
  dans un seul article »).
- Fusion des deux branches : registres (photos, site.json, mots-clés, sujets) gardent les deux articles ; dans
  routine-du-soir, les deux renvois (4-7-8 et Jacobson) sont conservés.
- Contrôles : 0 lien interne cassé, titres et descriptions uniques, 0 doublon dans la banque de pins. Publié
  (gh-pages), 7 pages vérifiées en ligne (200), IndexNow 200 pour 9 adresses.
- Reste : illustration dessinée du schéma quand le quota Hugging Face reviendra ; épingle reliée à l'article
  (nécessite l'accord de l'utilisateur pour `ARTICLES_SITE` de pins.yml) ; audio guidé de relaxation (facultatif).

## 86. Pinterest : épingle reliée à l'article « Relaxation Jacobson » (26/10/2026, accord de l'utilisateur)

- L'épingle « Relaxation au lit : la méthode Jacobson en 4 zones » est déjà publiée (09/10) : une 2e épingle sur la
  méthode serait un doublon de sujet. Angle retenu : choisir sa relaxation selon son soir (partie « Relaxation
  musculaire, respiration lente ou scène calme : comment choisir ? » de l'article, étude du Luther College 2021).
- Pin ajouté en tête de `pins.json` : « Relaxation pour s'endormir : 3 techniques au choix » (50 caractères), thème
  sommeil, `article` = relaxation-jacobson, `description_article` (469 caractères) et `description` avec appel au guide
  sommeil (481), 8 hashtags, fins uniques. Photo dédiée `pexels-6941123.jpg` (jamais publiée, passée en « dedie »).
- `pins.yml` : `relaxation-jacobson` ajouté à `ARTICLES_SITE` (accord de l'utilisateur pour ce changement).
- Contrôles : anti_doublons accepte le titre (plus proche 0,53), verifier_banque 0 doublon, pins existants intacts,
  simulation du pipeline en mode TEST : cible « article relaxation-jacobson », photo dédiée, visuel fiche relu à l'œil
  (texte et photo séparés). Une 2e formulation « enchaîner les deux » (ambiguë après 3 techniques) corrigée.
- Non fait : `boule-au-ventre` n'est pas encore dans `ARTICLES_SITE` (aucun pin ne le vise pour l'instant).

## 87. YouTube : 2e vidéo « Relaxation Jacobson pour dormir », voix Chatterbox (26/10/2026)

- 1re vidéo (ruminations-soir, mise en ligne à la main) : 25 vues, 2 j'aime selon l'utilisateur. 2e vidéo demandée :
  `videos_youtube/relaxation-jacobson/` (sujet du nouvel article, déroulé du Fujian : contracter 3 à 5 s, relâcher
  10 à 15 s ; précautions de l'article dans la voix ; 11 photos Unsplash choisies sur leur description, Unsplash
  étant bloqué depuis le conteneur).
- Envoi automatique par Composio toujours abandonné : option `envoi_manuel` (`publier.py`), la vidéo reste dans
  l'artefact du run et l'utilisateur la met en ligne à la main.
- Voix : l'utilisateur veut une voix plus douce puis plus naturelle que Kokoro ; réglages Kokoro adoucis (B, C)
  refusés (« pas naturelle »). Essai de Chatterbox Multilingual (Resemble AI, licence MIT, gratuit) par le workflow
  `essai-voix.yml` (accord de l'utilisateur), extraits D/E/F dans `essais_voix/` ; choix de l'utilisateur : **E
  (posée)**. `youtube.yml` modifié avec son accord (Python 3.11, installation de Chatterbox), réglage
  `chatterbox_posee` dans `audio.py`, crédit de voix adapté dans la description.
- 1re fabrication (voix Kokoro, non utilisée) : tous les contrôles passés ; miniature vérifiée à l'œil, la lune
  touchait le titre → zoom 1,3 et cadrage à gauche pour la nouvelle fabrication.


## 88. Lundi 26/10/2026 : article « Sommeil léger », relance des psychologues, prospection, épingles illustrées

- **Article** `/sommeil-leger/` (« Sommeil léger : réveillé au moindre bruit, que faire ? », titre SEO 54 caractères,
  description 151) : premier sujet de la liste ; suggestions Google relues le 26/10 ; angle distinct de « Réveil à 4h »
  (qui garde la fin de nuit, avec renvoi). 12 sources : 8 études vérifiées une par une dans PubMed (titre, revue, année,
  affiliation du premier auteur, résumé ; aucun chiffre hors résumé) : Ohayon/Stanford 2004, Riemann/Fribourg-en-Brisgau
  2010, Drake/Henry Ford 2013, Ebrahim/London Sleep Centre 2013, Dang-Vu/Harvard 2010, Basner/Pennsylvanie 2014,
  Locihová/Comenius 2018, Riedy/Pennsylvanie 2021 ; plus Inserm (sommeil relu le 26/10, insomnie), dépliant INSV et
  Santé.fr (déjà vérifiés). Seuils de bruit de l'OMS non cités (chiffres seulement dans le PDF, non lu). Photo
  `pexels-6753359.jpg` (jamais publiée, passée en « dedie », réservée au site). Liens depuis Réveil à 4h, Hypervigilance
  et la page thème Mieux dormir. Contrôles : 0 lien cassé, titre et description uniques, W3C 0 erreur (4 pages),
  axe-core 0 violation (deux thèmes), 320 px sans débordement, recadrage de la photo regardé. Publié, page vérifiée en
  ligne, IndexNow 200 (6 adresses). 3 épingles non publiées reliées (Nuits de tempête, Sommeil léger : 4 signes, Mieux
  dormir après 40 ans) ; verifier_banque 0 doublon. « Réveils nocturnes : 3 par nuit » non reliée (chiffres non
  sourcés). 8 sujets restent à écrire.
- **ARTICLES_SITE (pins.yml) : en attente.** L'ajout de `sommeil-leger` a été testé (simulation : cible « article
  sommeil-leger ») mais l'envoi sur main d'un fichier de workflow a été refusé par le contrôle de sécurité de la session ;
  modification gardée de côté (git stash) en attendant l'accord explicite de l'utilisateur. D'ici là, les 3 épingles
  reliées mènent au guide comme avant (article_du_pin ignore un article absent d'ARTICLES_SITE).
- **Relance des psychologues** (section 70) : 4 relances uniques ; Gmail a recopié sous la relance le message du 15/10
  qui citait le métier de l'auteur (impossible à retirer) ; noté dans `docs/relecture-professionnelle.md`.
- **Prospection** : relances envoyées en messages neufs sans citation (les premiers messages citaient le métier) ;
  détail dans le registre (passage du 26/10). Un e-mail d'essai « x » parti par erreur vers une adresse fictive, revenu
  en erreur.
- **Épingles illustrées** : quota Hugging Face épuisé, rien fabriqué (meilleures-epingles.md, 26/10).

- **YouTube, 26/10 au soir** : l'utilisateur a regardé les deux vidéos et trouve « un ton anglais ». 2e essai de voix
  (Chatterbox imitant une voix de référence française faite avec Kokoro ff_siwis) : extraits G/H/I ; choix de
  l'utilisateur : **H** (rythme 0, réglage contre l'accent). Réglage `chatterbox_francais` dans `audio.py`, plan
  relaxation-jacobson remis à fabriquer (sans changement de workflow).
- **YouTube, 27/10** : sur la vidéo (voix H), l'utilisateur entend des paroles qui ne veulent rien dire et ne sont pas
  dans les sous-titres (sons inventés par Chatterbox), et trouve la cloche de départ trop forte. Correctif : chaque
  phrase réécoutée par Whisper et régénérée si texte faux, mots en trop ou durée anormale (testé localement : phrase
  normale acceptée, phrase suivie de paroles en trop rejetée) ; fabrication arrêtée si une phrase reste fausse ;
  cloche de départ 0,35 → 0,12 avec montée de 2 s. Vidéo remise à fabriquer.

## 89. Site : psychologue et Mon soutien psy dans « Quand consulter » (27/10/2026, accord de l'utilisateur)

- **Origine** : 2e suggestion de la psychologue relectrice bénévole (section 88, `docs/relecture-professionnelle.md`) :
  le site renvoyait presque toujours vers le seul médecin traitant. Demande de l'utilisateur : « Oui, commence les
  modifications Quand consulter ».
- **Fait** : un paragraphe ajouté dans « Quand consulter ? » des 20 articles, avant le rappel d'urgence, adapté au
  sujet : stress/anxiété/ruminations/sommeil → psychologue en accès direct ; symptômes physiques (boule au ventre,
  symptômes physiques, nerf vague, cortisol) → médecin d'abord pour écarter une autre cause, puis psychologue ;
  alimentation → psychologue si le stress pèse sur la façon de manger. Phrase finale « …d'un médecin ou d'un
  psychologue ». Page du test : même paragraphe, tableau des scores (10-14 : médecin ou psychologue), message de
  résultat modéré et léger ; score ≥ 15 inchangé (médecin rapidement).
- **Aucun chiffre sur Mon soutien psy** (nombre de séances, montant) : les pages officielles (ameli, Service-Public)
  n'étaient pas lisibles le 27/10 ; seul le lien vers l'annuaire officiel monsoutienpsy.ameli.fr est donné. Ajouter
  les chiffres seulement après lecture d'une page officielle.
- **Vérifié** : W3C (0 erreur hors CSS déjà connues de l'accueil), axe 0 violation sur 4 pages × 2 thèmes, 21 pages en
  ligne avec le lien, IndexNow 200.

## 90. Indexation Google vérifiée, dates corrigées, article « Mâchoire serrée et stress » (27/10/2026)

- **Demande** : « Vérifie pourquoi certaines pages ne sont pas indexées sur mon site et envoie les liens que je dois
  indexer ; si tu as des articles à créer, fais-le. »
- **Constat (Search Console, inspection des 39 adresses du plan du site)** : 36 indexées ; 3 « inconnues de Google » :
  `/boule-au-ventre/`, `/relaxation-jacobson/`, `/sommeil-leger/`, les trois plus récentes. Aucun blocage (réponse 200,
  `index, follow`, canonique correcte, robots.txt ouvert) : Google n'avait pas relu le plan du site depuis le 25/10 à
  16 h 38, avant leur mise en ligne. Plan du site renvoyé à Google par l'API le 27/10 ; indexation à demander à la main
  dans la Search Console (l'API d'indexation de Google est réservée aux offres d'emploi et aux vidéos en direct).
- **Dates de publication fausses corrigées** : 15 articles n'avaient pas de `date:` et prenaient la date par défaut
  (08/10). Vraie date ajoutée pour 9 d'entre eux (date du premier commit) ; « Sommeil léger » affichait le 08/10 au
  lieu du 26/10, ce qui pouvait le faire passer pour une page ancienne. Les 6 du 08/10 gardent la date par défaut,
  exacte. À l'avenir, toujours mettre `date:` dans l'en-tête d'un nouvel article.
- **Article « Mâchoire serrée et stress »** (`/machoire-serree-stress/`, sujet n° 4 de la liste) : 13 sources (NHS ×2,
  Assurance maladie, Santé.fr, 9 études vérifiées dans PubMed avec affiliation). ameli.fr renvoyait 403 ce jour-là :
  conseils pratiques pris au NHS, ajouté aux sources officielles du générateur (`TYPES_SOURCES`). Photo Unsplash
  (engin akyurt, compresse contre la joue), réservée au site ; 2 autres candidates écartées. Liens ajoutés depuis
  « Symptômes physiques du stress », « Relaxation Jacobson » et la page thème Stress.
- **YouTube** : la vidéo Jacobson avait été arrêtée par le contrôle sur une seule phrase juste en longueur (similarité
  0,85 à l'arrondi). Seuil assoupli seulement quand la longueur est juste (0,9 à 1,1) ; les paroles inventées restent
  refusées. Vidéo remise à fabriquer.
- **Épingles reliées (27/10, accord de l'utilisateur « oui pour pins.yml »)** : `ARTICLES_SITE` de `pins.yml` reçoit
  `sommeil-leger` (3 épingles déjà reliées le 26/10) et `machoire-serree-stress`. L'épingle inédite « Mâchoire serrée
  par le stress : 3 exercices simples » est réécrite avant d'être reliée : elle affirmait sans source que les exercices
  « réduisent significativement le bruxisme nocturne » et conseillait la langue au palais, absente de l'article.
  Nouveau titre « Mâchoire crispée au travail : 3 gestes pour la relâcher » (le premier essai était trop proche de
  « Poitrine serrée par le stress… », 0,82), points et descriptions alignés sur l'article (NHS, revue de Malmö),
  description 462 caractères ; `verifier_banque.py` : 0 doublon ; filtre du pipeline : accepté.

## 91. Site : chaîne YouTube reliée, page « Ressources libres », nouvelle approche des liens externes (29/10/2026)

- **Analyse du site (Search Console, Cloudflare)** : du 09/10 au 28/10, 339 apparitions dans Google, 2 clics, position
  moyenne 73 ; un tiers des apparitions sur `/angoisse-le-matin/` (position 85, page retouchée le 25/10 : attendre le
  25/11) ; meilleures places : réveil à 4 h (19-36), respiration 4-7-8 (24), test (28), nerf vague (9). Cloudflare :
  aucune visite venue de Google, Pinterest ou YouTube. 4 articles « découverts, non indexés » (boule au ventre,
  Jacobson, sommeil léger, mâchoire) : indexation demandée à la main par l'utilisateur le 29/10.
- **YouTube sur le site (accord « oui pour les points 1 à 3 »)** : lien « YouTube » dans le pied de page, chaîne dans
  `sameAs` de l'éditeur, ligne dans « À propos » (`youtube` dans `site.json`). Les profils `sameAs` ne comptent plus
  dans l'empreinte de contenu (sinon toutes les pages prenaient la date du jour dans le plan du site) ; registre migré.
- **Liens externes, bilan** : 44 e-mails depuis le 12/10, 0 lien. Changement de méthode (« je te laisse choisir le
  mieux ») : page **`/ressources-libres/`** (3 audios CC BY 4.0, fiche PDF CC BY-ND 4.0, réutilisables avec un lien
  vers la source ; texte et code de crédit ; lien dans le pied de page, colonne « Outils gratuits ») ; mentions
  légales, page des audios (« usage personnel » retiré) et fiche mises en cohérence ; « deux pages A4 » corrigé en
  trois (le PDF en a 3). Style `pre` ajouté (renvoi à la ligne, sinon 2 452 px de large sur mobile). Contrôles :
  0 lien interne cassé, 0 débordement à 390 px, axe 0 violation (clair et sombre). Kit de profils à faire par
  l'utilisateur : `docs/referencement/kit-profils.md` ; nouveau message et nouvelles cibles (sophrologues,
  enseignants, infirmières scolaires, blogs sommeil) dans `liens-externes.md`. La tâche automatique de prospection
  n'est pas modifiée sans accord de l'utilisateur.

## 92. Site : 2e passe « moins IA » sur tout le site (29/10/2026)

- **Demande** : « Analyse tout le site, prends le temps qu'il faut […] fais en sorte que même les logiciels qui
  détectent l'IA ne repèrent pas » (après le refus d'une blogueuse du 20/10, antérieur à la réécriture du 21/10).
- **Fait** (détail et limites : `docs/referencement/style-humain.md`, « 2e passe ») : formules d'études variées dans
  les 21 articles (« En 20XX, » en tête de phrase 52 → 13), paragraphe psychologue adapté à chacun des 11 articles où il
  était identique, intertitres et puces en série variés ; accueil à la première personne (vécu validé, photo, « Mon
  histoire ») ; méthode éditoriale à la première personne, mention des outils d'IA gardée.
- **Contrôles** : `outils/verifier_humanisation.py` 21/21 OK (en-têtes, sources, liens, citations, chiffres, parties,
  longueur) ; 0 lien interne cassé ; axe 0 violation (accueil, méthode, 2 articles, clair et sombre) ; 0 débordement à
  390 px. En-têtes des articles inchangés (même règle que le 21/10).
- **Refusé, expliqué à l'utilisateur** : promettre l'invisibilité aux détecteurs, astuces pour les tromper, retrait de
  la mention des outils d'IA. Questions posées à l'utilisateur pour ajouter du vécu réel (seul levier restant).

## 93. Site : SEO longue traîne et résultats Google (29/10/2026)

- **Demande** : « pense au SEO, l'introduction de mots-clés longue traîne, toutes les règles SEO […] et pense aussi à
  la SERP ».
- **Audit technique** (42 pages construites) : titres 39-60 caractères et descriptions 125-160, tous uniques ; un seul
  H1 ; canonique, `max-image-preview:large`, Open Graph, données structurées (Article, FAQPage, BreadcrumbList,
  AudioObject, Course…) partout ; robots.txt ouvert aux moteurs et assistants IA ; plan du site et IndexNow : rien de
  bloquant. Ajout : `alternateName` du schéma WebSite (nom du site affiché par Google).
- **Longue traîne** : 119 couples requête × page de la Search Console (01/10-29/10) croisés avec les intertitres et
  questions de chaque page ; 11 requêtes réelles reprises mot pour mot dans un intertitre ou une question fréquente,
  réponses tirées uniquement de faits déjà sourcés dans la page (détail dans `optimisation-mensuelle.md`, lignes du
  29/10, pour mesurer l'effet le mois prochain). `maj` des 6 articles enrichis au 29/10.
- **Maillage** : `/sommeil-leger/` (5 liens reçus, le moins relié) reçoit 3 liens contextuels.
- **SERP, non retenu** : FAQ enrichies (Google ne les affiche plus que pour les sites officiels de santé depuis 2023),
  vidéo intégrée (le lecteur YouTube dépose des cookies : interdit sans accord et mise à jour des mentions légales),
  changement de titres (positions 70-90 : le taux de clic n'est pas encore le frein).
- **Contrôles** : 0 lien cassé, axe 0 violation (4 pages × 2 thèmes), FAQ présentes dans les données structurées.

## 94. Écosystème site + Pinterest + YouTube (29/10/2026, accord de l'utilisateur « Oui fais A, et ok pour B et C »)

- **A. Page `/videos/`** (`construire_videos()` de `construire.py`) : les relaxations de la chaîne, miniature locale
  (WebP 640×360), titre, durée, accroche, lien « Regarder sur YouTube » et article sourcé ; aucun lecteur intégré
  (pas de cookie YouTube, mentions légales inchangées) ; la page se remplit seule à partir des fiches
  `videos_youtube/*/plan.json` qui ont un champ `lien` ; « en ligne le … » tant que l'heure de publication n'est pas
  passée. Lien « Vidéos » dans le pied de page, plan du site, recherche. La vidéo « Ruminations » n'y est pas encore :
  l'adresse notée dans son plan (`Zp-e755b89M`) est celle de l'envoi raté du 22/10 sur la mauvaise chaîne ; la vraie
  adresse de la vidéo mise en ligne à la main sera relevée par l'API YouTube.
- **B. Shorts → épingles vidéo** (`videos.yml`, accord explicite pour modifier le robot) : un jour sur deux (alternance
  avec la vidéo fabriquée), ou tout de suite si l'archive expire dans moins de 3 jours, un Short de l'archive
  `videos-youtube` est lu par plages HTTP (sans télécharger la vidéo longue), publié tel quel sur le tableau sommeil avec
  un lien vers la vidéo YouTube complète et les crédits (voix ElevenLabs, musique Kevin MacLeod CC BY 4.0) ; seulement
  après l'heure de publication de la vidéo ; identifiant `short-<slug>-<n>` dans `historique_videos.json`, titre passé
  à `anti_doublons.py`. Publication et historique regroupés en fonctions communes (`publier_pin_video`,
  `enregistrer_historique`). `youtube.yml` : archive gardée 30 jours (au lieu de 7). Plan Jacobson :
  `artefact_run` = 40502575740 (archive de la version voix Mila, expire le 03/11). Les 3 titres testés : aucun doublon.
- **C. Tâche « Vidéo YouTube »** : nouvelle étape 7 (dès que l'adresse de la vidéo est connue : `lien` dans le plan,
  phrase vers la vidéo dans l'article, kit d'épingle manuelle vers la vidéo) ; `artefact_run` noté à la fabrication ;
  titres des Shorts vérifiés contre les doublons d'épingles.

## 95. Chaîne YouTube : Shorts, sous-titres, « À propos » (29/10/2026, accord de l'utilisateur « Oui fais A, B et C »)

- **A.** Description des 3 Shorts (BFbPfBX7t9M, fyepx9EElDQ, TlPoYq8bogM) : phrase propre à chaque Short, lien vers la
  relaxation complète et vers l'article Jacobson, rappel santé, crédits ; titres inchangés. Piège : un
  `videos.update` sans `defaultAudioLanguage` repasse l'audio en `en-US` ; corrigé en `fr`.
- **B.** Sous-titres français (SRT relus contre les chapitres) envoyés sur PbuSSZlDu1c et SCUS59y5kNs : pistes
  « Français », statut `serving`.
- **C.** Description de la chaîne : l'API accepte l'envoi (200) mais garde l'ancien texte, par `brandingSettings`
  comme par `localizations` (chaîne en langue par défaut `en`, traduction `en_US`). Texte à coller par
  l'utilisateur dans YouTube Studio (`kit-profils.md`) ; ne pas retenter par l'API.
- Restent à la main : « Vidéo similaire » sur chaque Short.

## 96. Pinterest : son coupé sur le premier Short, versions sans musique (30/10/2026)

- 29/10, 17 h 38 : 4 minutes après sa publication par `videos.yml`, l'épingle « Respire avec moi avant de relâcher tout
  ton corps » (600175087890416402, Short Jacobson 1) est mise en sourdine par Pinterest : « la musique de votre épingle
  appartient à quelqu'un d'autre ». La musique est « Deep Relaxation » de Kevin MacLeod (CC BY 4.0, créditée), mais ses
  morceaux sont souvent visés par des réclamations automatiques. Les épingles vidéo fabriquées par `videos.yml` n'utilisent
  pas ce morceau.
- A (accord de l'utilisateur « Fais A tout de suite ») : publication des Shorts sur Pinterest mise en pause.
- B (accord « oui pour B ») : `audio.py` écrit aussi `piste_sans_musique.wav` (voix + bols CC0) ; `extras._short` en tire
  `short_pinterest.mp4` à côté de chaque `short.mp4` ; `youtube.yml` les garde dans l'archive ; `videos.yml` ne publie plus
  que `short_pinterest.mp4` (un Short sans cette version n'est jamais publié), crédits voix + « Bols chantants : Freesound
  (CC0) ». Les deux vidéos publiées sont refabriquées sans envoi pour obtenir ces versions. Les Shorts YouTube gardent la
  musique (aucune réclamation YouTube à ce jour).
- Ne jamais republier de musique Kevin MacLeod sur Pinterest. L'épingle muette peut être supprimée à la main.

## 97. ElevenLabs Starter et une vidéo YouTube par semaine (30/10/2026)

L'utilisateur a demandé quoi payer pour améliorer ses vidéos ; recommandation : ElevenLabs Starter seulement (plus de
voix, usage commercial), le reste gratuit pendant au moins un mois. Il l'a pris (« C'est bon, j'ai pris l'offre starter
d'Eleven Labs »). Compte vérifié : 3 601 crédits utilisés sur 10 000 avant le changement (voix de la relaxation Jacobson).
Tâche « Vidéo YouTube » passée de 2 vidéos par mois (1er et 15) à 1 par semaine (dimanche 10 h 06, heure de Paris),
script de 2 000 à 5 000 caractères. Exception unique à la règle « ne rien payer » (CLAUDE.md).

## 98. Inscriptions au guide : A et C (30/10/2026, accord de l'utilisateur « 1 A C »)

- **Constat** : 2 vraies inscriptions au guide sommeil en octobre ; la page de capture reçoit très peu de visites.
- **C (appliqué)** : 3 épingles sommeil non publiées sur les ruminations, dont le texte décrit déjà le guide, mènent maintenant au guide au lieu de l'article « ruminations-le-soir » (champ `article` retiré) : « Ruminations : passer du « pourquoi » au « comment » », « Tâches inachevées : pourquoi elles tournent le soir », « Peur de ne pas dormir : 4 étapes pour la désamorcer ». Écartée : « S'endormir sans médicament : 4 visualisations douces » (description qui présente la visualisation comme une alternative aux somnifères, à revoir avant de l'envoyer vers le guide). Stock : 37 épingles sommeil non publiées mènent au guide. `pins.yml` n'a pas été modifié (`POIDS_THEME` à réévaluer le 04/11).
- **A (programmé le 31/10 au matin)** : lien du guide dans la description des 3 Shorts « Ruminations » (quota de l'API YouTube épuisé le 30/10).
- **B** : non retenu par l'utilisateur pour l'instant.
- La tâche vidéo hebdomadaire passe au dimanche 18 h 36 (retour de l'utilisation de l'utilisateur le dimanche à 18 h).

## 99. Stock de photos rechargé (30/10/2026, demande de l'utilisateur « au moins 30 »)

- 38 photos Unsplash gratuites téléchargées par `photos.yml`, triées à l'œil sur planches : 32 gardées dans `fonds/` (fatigue mentale 6, énergie 10, procrastination 5, blocage mental 10, somatisation 1), 6 refusées (logo de marque, écran avec texte lisible, pose selfie, deux hors sujet, coucher de soleil quasi jumeau d'un autre).
- Empreinte comparée aux photos existantes : aucune copie (2 paires proches à l'empreinte vérifiées à l'œil, photos différentes).
- Postures anti-stress (même jour) : 7 photos de plus téléchargées, 3 gardées (bureau, étirement), 4 refusées (gros plan du cou trop suggestif, pose étrange, photo de mode hors sujet, quasi-jumelle d'une autre) ; stock postures : 12 photos inédites pour 8 épingles en attente.
- Cadrage sur la tête : `outils/cadrage_fonds.py` relancé, mais seules les 16 nouvelles entrées détectées sont ajoutées à `fonds_cadrage.json` (le recalcul modifiait 66 cadrages anciens vérifiés à l'œil, laissés tels quels) ; contrôle visuel des 16 cadres.

## 100. Article « Fatigue nerveuse » relié aux épingles (31/10/2026, accord de l'utilisateur « Ok »)

- `pins.yml` : `fatigue-nerveuse` ajouté à `ARTICLES_SITE`. Les épingles qui portent `"article": "fatigue-nerveuse"` (pour l'instant « Fatigue nerveuse : 5 clés pour recharger ») mènent à `/fatigue-nerveuse/` avec leur `description_article`, même si le thème `fatiguementale` est sans guide (`article_du_pin()` ne dépend pas du thème). YAML vérifié.
- Attention : « Fatigue nerveuse : 5 clés pour recharger » a été publiée par le robot le 31/10 à 6 h 07 (pin 600175087890443628), avant cette modification, donc **sans lien**. L'API ne permet pas de modifier une épingle publiée : lien ajouté à la main par l'utilisateur le 31/10, vérifié sur Pinterest (PINTEREST_GET_PIN : link = https://www.contactapaisement-mental.fr/fatigue-nerveuse/).

## 101. YouTube : concurrence, 5 Shorts par vidéo et format long (01/11/2026, accord « Oui pour les 3 propositions »)

Consigne : « Appuie-toi sur ce qui fonctionne sur YouTube et espionne la concurrence. » Constats (API YouTube) : les
Shorts font plus de 95 % des vues de la chaîne (2 857 vues pour 6 Shorts contre 128 pour 2 vidéos longues) ; chez les
concurrents, le format qui fait percer une chaîne récente est « voix courte + plusieurs heures de musique » (chaîne
« Mieux Dormir », 2026, 4 vidéos, 20 300 abonnés) ; les vidéos de 10 min des petites chaînes plafonnent.
Appliqué : vidéo du 4/11 avec 5 Shorts, accroche partant du ressenti, mots-clés des vidéos en tête. Décidé : format
long (3 h) dès « Méditation du soir n° 1 » (8/11), 5 Shorts par vidéo, Shorts « pourquoi » à tester. Rendu des vidéos
longues adapté (plan fixe répété par blocs, musique calculée par morceaux), essayé en local. Détail : `youtube/README.md`
(décisions du 01/11) et `docs/referencement/concurrence-youtube.md`.


## 102. Site : 5 articles par semaine, journée d'amélioration, campagne de liens sans envoi automatique (01/11/2026)

Consignes de l'utilisateur : « à partir de ce soir passe à 5 articles par semaine, mais réserve une journée par semaine à
l'amélioration des anciens contenus et à l'analyse de Search Console » et mission « campagne de 100 prospects de
backlinks gratuits » (« Ne réalise aucun envoi automatique. Je veux valider les messages avant leur transmission »).
Fait : tâche des articles passée du lundi, mercredi et vendredi à 5 par semaine (dimanche à jeudi, 19 h 53, premier
article le 01/11 au soir) ; le vendredi devient la « journée d'amélioration » (Search Console sur 7 et 28 jours,
indexation des articles de la semaine, au plus 5 anciennes pages retouchées) ; bilan du rythme le 23/11. La tâche
« Prospection liens » n'envoie plus rien : elle lit les réponses, prépare les relances et attend l'accord de
l'utilisateur. Audit des 100 sites fournis : `docs/referencement/campagne-backlinks-2026-11/` (README, fichier Excel,
outil `outils/campagne_backlinks_audit.py`) ; Ahrefs et Semrush payants, donc trafic et autorité « Non disponible »,
rang Tranco du 31/10/2026 comme seule mesure de popularité.

## 103. Liens : premiers envois « valeur d'abord » (01/11/2026)

Consigne de l'utilisateur (le même jour, elle remplace l'arrêt des envois de la section 102) : « Envoie des emails aux
sites que tu juges intéressants pour faire grimper mon site. Ne demande pas immédiatement de liens, apporte de la valeur
avant », puis « objectif avoir le plus de backlinks de qualité ». Envoyés : FNAPSY, Culture RH, My Happy Job, Esprit
Yoga, Anxiete.fr, PROSOM (6 e-mails, chacun citant un article réellement lu, offrant les ressources libres ou un article
inédit gratuit, sans demande de lien). Voie du Bien-Être (classé A) n'a qu'un formulaire : texte prêt pour
l'utilisateur dans `docs/referencement/campagne-backlinks-2026-11/4-messages.md`. La tâche quotidienne reprend les
envois (au plus 5 par jour ouvré, même règle « valeur d'abord ») et la relance unique à 10 jours.

## 104. YouTube : « Méditation du soir n° 1 » écrite et voix générée (02/11/2026, tâche du 01/11 arrivée en retard)

La tâche hebdomadaire « Vidéo YouTube » du 01/11 n'est arrivée dans la session que le 02/11 à 4 h 20 (UTC) ; l'utilisateur
a choisi « a, commence la vidéo maintenant ». L'article du dimanche 01/11 a été sauté (règle « jamais plus d'un article
par jour », celui du lundi part le soir même).
- Plan `videos_youtube/meditation-du-soir-1-angoisse/plan.json` : relié à `/angoisse-le-soir/` (pas encore traité en
  vidéo), format long voix (~18 min, 4 060 caractères, 80 phrases) + 3 h de musique, publication prévue le mercredi
  04/11 à 20 h (Paris), envoi manuel. Pratique : respiration 4-6 petite et discrète, accueillir l'inquiétude sans la
  chasser (modèle d'Oxford, Harvey 2002), ancrage par les sons et le contact du drap, main sur le ventre (conseil de
  l'Assurance maladie), chaleur des mains aux pieds, maison en bois sous la pluie. Rappel « appelle le 15 » en cas de
  douleur dans la poitrine, dans la voix et la description (avec le 3114).
- 10 photos Unsplash inédites, un photographe chacune, choisies sur leur description (le serveur d'images Unsplash est
  bloqué depuis le conteneur : le robot GitHub vérifie qu'aucune image n'est noire).
- Titres des 5 Shorts vérifiés par `outils/anti_doublons.py` (un titre doublait l'épingle « Le vrai problème quand ton
  mental s'emballe le soir », remplacé).
- Voix ElevenLabs « Mila » : 80 phrases, une seule prise chacune, environ 4 060 crédits ; les 80 réécoutées par Whisper
  sans écart bloquant. Essai local de la piste (sans musique) : voix 18,2 min, score 0,989, 0 phrase douteuse, 0 parole
  hors sous-titres ; 8 phrases où Whisper entendait autre chose réécoutées par Scribe : toutes justes.
- Mots-clés : les suggestions YouTube n'étaient pas joignables (proxy) ; titre et tags repris de l'analyse de la
  concurrence du 01/11 (« méditation du soir » en tête). Quota de l'API YouTube épuisé le 02/11 au matin : vues non
  relevées ce jour-là.

## 105. Etsy : planner « Charge mentale » repensé pour se démarquer (02/11/2026, accord « Fais 1 2 3 4 »)

Demandes de l'utilisateur : « Fais-moi des images de présentation hautement qualitatives qui se démarquent de la
concurrence », puis « Assure-toi que le planner soit compatible pour l'impression et pour le classeur » et « il faut se
démarquer, pour le moment ça va pas du tout ». Fait (`outils/etsy/planner_charge_mentale.py`,
`outils/etsy/photos_fiche_planner.py`, fiche `etsy/planner-charge-mentale/fiche-etsy.md`) :
- impression et classeur : pages réduites à 93,5 % et décalées, rien d'important à moins de 22 mm du bord gauche (trous)
  ni à moins de 6 mm des autres bords, onglets dans la page, contrôle automatique ; version économe en encre sur fond
  blanc ; consigne d'impression (A4, 100 %, recto seul) dans le mode d'emploi ;
- version couple : une couleur par personne (terracotta, bleu) dans « Qui fait quoi ? », nouvelle page « Notre mois à
  deux » (32 pages) ;
- kit frigo famille (bonus, 3 pages, `kit-frigo-famille-A4.pdf`) ;
- version tablette (`planner-alleger-charge-mentale-tablette.pdf`) : sommaire, onglets et bas de page cliquables
  (205 liens, pypdf, libre et gratuit) ;
- couverture à la couleur de marque : d'abord vert profond, remplacé le jour même par un terracotta brique (« Enlève le vert kaki ») ; 12 photos de fiche, dessinées à partir des vraies pages (aucune IA,
  rien de payant) ; prix conseillé 9,90 € puis 11,90 €.
L'utilisateur doit remplacer les fichiers et les photos sur Etsy à la main (aucun accès à Etsy depuis les sessions).

## 106. YouTube : plusieurs images pendant les 3 h de musique (02/11/2026)

Demande de l'utilisateur : « Mets plusieurs images pendant les 3 h de musique » (la Méditation du soir n° 1 n'avait
qu'une image fixe pendant 2 h 36). `youtube/rendu.py` lit un nouveau champ `photos_musique` : le plan figé puis
8 photos Unsplash gratuites (pluie sur une vitre, arbres sous les étoiles, sapins dans la brume, reflets de lune, maison
dans la neige, lac au crépuscule, vagues la nuit, ciel nuageux sur l'eau), environ 17 min chacune, fondu enchaîné de
8 s. Photos vérifiées absentes de tout le projet (4 premières candidates écartées car déjà utilisées), luminosité
égalisée (`lum`). Vidéo refabriquée par le robot (voix ElevenLabs déjà enregistrée : aucun crédit dépensé). La vidéo
n'était pas encore en ligne : l'utilisateur téléverse la nouvelle version.

## 107. YouTube : Shorts qui accrochent et public de 55 ans et plus (02/11/2026, « Applique 3 4 »)

Constat (Analytics au 30/10) : Shorts = 96 % des vues mais 18 s regardées en moyenne (≈ 30 % de Shorts de 50-60 s) ;
public à 49 % de 65 ans et plus. Fait : Shorts de 35 s au plus (Short respiration : une phrase puis 2 cycles),
accroche affichée dès la 1re image (plus de fondu au noir), textes agrandis dans les Shorts et les sous-titres de la
vidéo longue ; règles d'écriture pour la tâche hebdomadaire dans `youtube/README.md` (accroche question/situation,
phrases courtes, plus de pauses, sujets 55+ : réveils nocturnes, sommeil qui change avec l'âge, angoisse du soir).
Essai local : Shorts de 34,3 s et 25,5 s, accroche visible à 0 s, 0 chevauchement. S'applique à partir de la prochaine
vidéo (la Méditation du soir n° 1 en cours de refabrication garde l'ancien réglage).


## 108. Articles manqués du 1er au 3/11 : cause trouvée, rattrapage (04/11/2026)

Constat de l'utilisateur : aucun article publié les 1er, 2 et 3/11 alors que la tâche « Articles : 5 par semaine »
était active. Cause établie dans l'historique de la session (03/11) : la tâche s'est déclenchée à 19 h 53, le
sous-agent Opus a commencé, puis son premier appel à l'atelier Composio (`COMPOSIO_REMOTE_WORKBENCH`, test d'accès à
PubMed) a demandé une autorisation (`can_use_tool`). Personne n'étant là, la demande est restée en attente jusqu'au
redémarrage du conteneur à 2 h 36 (`worker_restart`), qui a arrêté le sous-agent. Le « redémarrage » noté le 02/11 et
le 04/11 n'était que la fin d'une tâche déjà bloquée. Même blocage le 03/11 pour la tâche SEO (attente de 9 h 42 à
14 h 48). Le 1er/11 : tâche arrivée avec 9 h de retard puis sautée (section 104). Le 02/11 : très probablement la même
cause, non prouvée. Accès vérifiés le 04/11 : PubMed et les suggestions Google répondent depuis l'atelier Composio,
pas depuis le conteneur (ameli.fr refuse les deux).
Correction décidée par l'utilisateur (« Oui, applique l'option 1 ») : autoriser d'avance tous les outils Composio par
`.claude/settings.json` (`"permissions": {"allow": ["mcp__Composio"]}`). La session ne peut pas modifier ses propres
autorisations : fichier à créer par l'utilisateur sur GitHub (instructions données le 04/11). ElevenLabs (tâche
YouTube) n'est pas couvert par cette règle.
Rattrapage demandé par l'utilisateur (« on publie les articles que tu devais publier ») : « Réveil fatigué le matin »
(`/reveil-fatigue-le-matin/`, 9 sources vérifiées dans PubMed et sur le NHS, photo Unsplash inédite de Gaofeng You),
puis les sujets suivants de la liste. Correction au passage dans `construire.py` : l'encadré de rappel du guide
portait le même nom accessible que l'encadré du guide (« Guide gratuit », violation axe `landmark-unique` sur tous les
articles avec guide) ; il s'appelle désormais « Rappel : guide gratuit ».
Deuxième article du rattrapage : « Écran avant de dormir : ce qu'il change vraiment sur ton sommeil » (`/ecran-avant-de-dormir/`,
8 sources : Anses 2019 et 7 études vérifiées dans PubMed, dont Harvard 2015, Bâle 2023 et l'essai sur le mode nuit ;
photo Unsplash inédite de Jakub Żerdzicki), relié depuis « Routine du soir » et « Procrastination du coucher ».
Troisième article du rattrapage : « Gestion des émotions chez l'adulte : ce qui marche vraiment » (`/gestion-des-emotions/`,
5 études vérifiées dans PubMed : Sheffield 2012, UCLA 2007, Stanford 2003, Yale 2010, Nebraska 2021 ; l'étude de Yoo et al.
2007 sur le sommeil et l'amygdale a été écartée, son résumé et ses affiliations n'étant pas lisibles ; photo Unsplash
inédite de Happy & Spice), reliée depuis « Calmer son système nerveux » et « Charge mentale ». Les trois créneaux
manqués (1er au 3/11) sont rattrapés le 04/11 ; la tâche du soir publiera le sujet suivant de la liste.

## 109. Tâche « Articles » du soir du 04/11 : pas d'article, liste complétée (04/11/2026)

La tâche « Articles : 5 par semaine » du 04/11 (19 h 53) n'a rien écrit ni publié : trois articles étaient déjà parus
ce jour-là (rattrapage, section 108) et la règle reste « jamais plus d'un article par jour ». La liste
`docs/referencement/articles-a-ecrire.md` a été complétée d'après les suggestions Google lues le 04/11 depuis l'atelier
Composio (sujets 18 à 25 : déconnecter du travail le soir, heure du dernier café, procrastination et anxiété, stress et
trous de mémoire, durée de la sieste, alcool et sommeil, acouphènes et stress, sport et anxiété) : 11 sujets « à écrire ».

## 110. Pourquoi les performances Pinterest baissent (05/11/2026, demande de l'utilisateur)

Demande : « travailler sur Pinterest et regarde pourquoi mes performances sont en baisse ». Données lues le 05/11 via
Composio : `PINTEREST_GET_ACCOUNT_ANALYTICS` (08/08 → 04/11), `PINTEREST_GET_TOP_PINS` (30 jours),
`PINTEREST_GET_PIN_ANALYTICS` (24 meilleures épingles et 151 épingles du robot), `PINTEREST_GET_KEYWORD_TRENDS` (France).

**Impressions du compte par semaine** (lundi) : août 8 500 à 9 900 ; 07/09 6 837 ; 14/09 7 795 ; 21/09 11 196 ;
**28/09 12 459 (pic)** ; 05/10 9 107 ; 12/10 9 025 ; 19/10 7 797 ; 26/10 7 566 ; début novembre ≈ 1 000 par jour.
Enregistrements : 113 (05/10) → 51 (26/10). Baisse d'environ 40 % depuis le pic, retour au niveau d'août.

**D'où vient la baisse**
1. **Saisonnalité des recherches (cause principale)** : les recherches du périmètre ont culminé à la rentrée puis
   reculent (indice Pinterest Trends France, 100 = pic de l'année) : système nerveux 100 (14/09) → 66 ; roue des
   émotions 100 → 18 ; les émotions 98 → 23 ; anti stress 74 → 30 ; charge mentale 75 → 34 ; sommeil 31 → 19.
   Le compte vit des anciennes épingles Idea : leurs vues suivent ces recherches.
2. **Les épingles du robot ne compensent pas** : les 151 épingles lisibles depuis le 28/09 font 500 à 700
   impressions par semaine au total (moins de 10 % du compte) et 2 enregistrements. Le passage à 1 épingle par jour
   (27/10, section précédente du plan) n'a donc presque rien retiré.
3. **Les 24 meilleures anciennes épingles tiennent à peu près** (≈ 5 000 par semaine, −20 % depuis le 21/09) ;
   « 5 gestes doux pour apaiser le corps dès le matin » passe de 3 289 (semaine du 21/09) à 1 100-1 500. La plus
   forte chute est dans la longue traîne des autres anciennes épingles (≈ 5 000-7 000 → ≈ 2 100 par semaine).
4. **Coupure brutale de « 6 étapes pour débloquer ton mental »** (600175087885878234, épingle la plus enregistrée du
   compte : 1 691 enregistrements à vie) : ≈ 85 impressions par jour jusqu'au 24/10, puis 23 le 25/10 et 1 à 5 par
   jour depuis. Cause non établie : aucune trace de modification à cette date ; elle porte depuis le 29/09 (ajout à
   la main) le lien `/tonguide`, destination déclassée (analyse du 27/10). Les deux autres anciennes épingles reliées
   à `/tonguide` ne chutent pas. Les données quotidiennes de ces trois épingles manquent avant le 09/10.

**À venir** : pic annuel de début janvier (indice 100 la semaine du 05/01/2026 pour sommeil, procrastination, dormir
aesthetic, sommeil aesthetic ; 4 à 5 fois le niveau actuel). En hausse ce mois-ci : gestion des émotions (+90 %),
position pour dormir (+40 %), système nerveux (+80 % sur un an).

**Pistes proposées à l'utilisateur (non appliquées, en attente de décision)** : préparer dès maintenant le stock de
janvier (sommeil, procrastination, bonnes résolutions de calme) pour publier à partir de début décembre ; garder le
format infographie illustrée ; pour « 6 étapes », vérifier dans l'application si l'épingle affiche un avertissement
et, avec son accord, retirer le lien `/tonguide` (modification à la main, l'API refuse) ; donner priorité à
« gestion des émotions » (lien naturel avec le journal Etsy des émotions).

**Suite le 05/11 (« Trouve une solution, je veux plus de vues »)** : relevé complet des 592 épingles par tableau
(`PINTEREST_LIST_PINS` avec métriques). Médiane d'impressions à vie : épingles Idea faites dans l'application
janv. 2 550, févr. 5 745, mars 5 635, avr. 3 206, mai 13 479 (254 épingles) ; épingles du robot : sept. 47, oct. 11
(images) et 10,5 (vidéos), 7 enregistrements en tout sur 280. Depuis juin : 2 épingles Idea en juillet, aucune d'août
à octobre, 1 le 03/11. Les 8 kits prêts depuis le 27/10 (`kits_idea_pins/`, liens vers des articles existants,
vérifiés) n'ont pas été publiés : c'est le levier principal. Proposé : 1 kit par jour publié à la main, Claude tient
un stock d'au moins 10 kits (sujets en hausse et pic de janvier) ; kit 3 envoyé à l'utilisateur le 05/11. Réserve :
l'épingle faite à la main le 03/11 n'a que 1 impression à 2 jours ; mesure à 14 jours.

## 111. Concurrence et format « fiche-mémo » mis en stock pour le robot (05/11/2026)

Demande : « Analyse la concurrence, trouve une solution, il faut monter mon compte Pinterest. Tu as le droit d'utiliser
des crédits sur Eleven Labs pour produire des images, mets des stocks sur GitHub et laisse le robot faire. »

**Concurrence** (recherche Pinterest interne `BaseSearchResource` et widgets publics, depuis l'atelier Composio ;
10 recherches françaises, 329 épingles) : moitié épingles Idea, moitié images simples ; le compte apparaît 7 fois,
plus que tout autre (le référencement n'est pas le problème). Enregistrements moyens des 50 dernières épingles :
pixeliazone (1 403 abonnés, santé) 98,6 dont 5 avec lien ; sobienetrenaturel (28 abonnés, bien-être) 272 (max 9 409) ;
sarrasaidirespiration 7,2 et laureganisatrice 1,4 (lien sur 50 sur 50) ; clartementale 0,9. Leurs meilleures
épingles : **une seule image verticale (9:16 ou 2:3), fiche-mémo dense** (gros titre en capitales, 6 à 10 éléments
illustrés en grille, nom en gras + 1-2 lignes), sans lien, à garder comme référence. Chez nous, avec ou sans lien,
les épingles du robot font ≈ 10 impressions (le lien n'explique pas l'écart).

**Fait** : gabarit `outils/planche_memo.py` (8 éléments en grille, icônes aquarelle découpées dans une grille 3 × 3
générée en un seul appel) ; `outils/fiches_memo_novembre.py` ; 11 grilles (2 Hugging Face gratuites, puis quota
épuisé ; 9 ElevenLabs gpt-image-2.5-sunburst, 1 713 crédits, registre `youtube/credits-elevenlabs.md`), rapatriées par
l'atelier Composio puis l'API GitHub (le proxy bloque elevenlabsusercontent.com). **8 fiches en tête de `pins.json`**
(format `cles`, image prête, le robot les publie, 2 par jour au plus) : émotions (article), journaling (article),
7 types de repos, fêtes de fin d'année, auto-compassion, 5 sens (article), confiance en soi, week-end cocooning.
Relecture à la main : 7 sujets écartés car déjà en ligne (routine du soir, respiration, tensions, ancrage 5-4-3-2-1,
pause bureau, hiver, dire non) ; grilles « tensions », « pause-bureau » et « routine-soir » gardées en réserve dans
`photos_attente/`. Contrôles : `verifier_banque.py` 0 doublon (244 titres), titres 43-51 caractères, descriptions
457-499, premier hashtag = thème, aucune image ne déborde. Mesure prévue : impressions et enregistrements à 7 et
14 jours, comparés aux épingles « riches » du robot.

## 112. Article « Respiration carrée » (05/11/2026, tâche « Articles : 5 par semaine »)

Sujet n° 15 de `docs/referencement/articles-a-ecrire.md`. Suggestions Google relues le 05/11 depuis l'atelier Composio
(« respiration carrée bienfaits, danger, combien de temps, combien de fois par jour, anxiété, ou cohérence cardiaque »,
« respiration au carré ») : aucune page du site ne vise « respiration carrée » (« Respiration pour dormir » garde
« respiration carrée pour dormir », le minuteur garde « minuteur »). Article `/respiration-carree/` (thème Stress et
système nerveux, guide sommeil avec un pont honnête), angle « se calmer en journée » : les quatre temps et le schéma
`carree`, 10 sources dont 7 études vérifiées dans PubMed (titre, revue, année, affiliation lus un par un depuis
l'atelier) : revue de Galgotias 2026 (8 essais), essai de l'Université d'État du Texas 2026 (66 adultes, texte complet
lu sur PMC), étude pilote d'Eichstätt-Ingolstadt 2026, Stanford 2023 (protocole lu sur PMC), Brigham Young 2025, méta-
analyse du Sussex 2023, Cologne 2022 ; NHS (exercice de respiration, trouble anxieux généralisé), 3114. Aucune mention
« Navy SEALs » ni « forces spéciales » (non sourcé). « Respiration pour dormir » et « Calmer son système nerveux » renvoient
vers l'article ; ajouté à la page thème.
- **Photo** : `fonds/unsplash-maSVWhv-2Og.jpg` (Daria Trofimova, Unsplash, gratuite), femme les yeux fermés qui inspire.
  4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Inédite : empreinte 16×16
  comparée à 718 images, la plus proche à 50/256 points (tasse de thé, sans rapport). Réservée au site.
- **Illustration dessinée manquante** : quota gratuit Hugging Face (ZeroGPU) épuisé toute la soirée (4 essais, Z-Image et
  FLUX). Rien de payant utilisé (ni ElevenLabs ni autre). Le schéma est en place ; l'illustration (homme assis sur un
  banc, yeux fermés, style aquarelle des fiches) reste à générer quand le quota revient, puis à ajouter à l'article.
- **Vérifications** : titre 56 caractères, description 142, uniques ; 0 lien interne cassé ; validateur Nu (vnu.jar,
  moteur du W3C) : 0 erreur sur les 4 pages touchées ; axe-core : 0 violation en clair et en sombre (article et page
  thème) ; 320 px : aucun débordement. Publié (gh-pages), page en ligne vérifiée (200), IndexNow 200 (4 adresses).
- **Épingles** : « Respiration en carré : la méthode des forces spéciales » (non publiée) devient « Respiration carrée :
  mode d'emploi en 4 temps égaux » (51 caractères ; premier titre essayé refusé par `verifier_banque.py`, trop proche
  d'une épingle en ligne), texte corrigé (plus de « Navy SEALs »), `article` = respiration-carree et
  `description_article` (462 caractères). `ARTICLES_SITE` complété dans `pins.yml` ; harnais : bon lien, y compris
  avec 20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : 0 doublon. Les 8 fiches-mémo de tête
  n'ont pas été touchées. Liste des sujets : 10 « à écrire ».

**06/11/2026** (« continue la prospection, ton travail sur Pinterest ») : 9e fiche-mémo « Nature et stress : 8 façons
de te reconnecter dehors » (grille « pause-bureau » déjà payée, aucun crédit de plus ; anti_doublons et relecture à la
main : « Bain de forêt : 3 effets… » et « …journée passée dehors » parlent des effets, pas des gestes). Sujets écartés
car déjà en ligne : soirée sans écran, bain de forêt, télétravail, dos et stress, chaleur. Janvier déjà couvert par
les 5 épingles de `pins_saisonniers.json` (à insérer le 01/12). Grilles « tensions » et « routine-soir » toujours en
réserve. Prospection : règle ajoutée à la tâche du matin (une relance ne reprend que ce que proposait le premier
message), après l'erreur de la relance du 03/11 à Acouphènes Québec.

## 113. Article « Palpitations et stress », rattrapage du 08/11 (publié le 09/11/2026)

Créneau du dimanche 08/11 manqué ; rattrapage demandé par l'utilisateur le 09/11 (« Oui, il rattrape tout le retard ») :
un seul article, daté du 08/11. L'article du lundi 09/11 reste à la tâche de 19 h 53. Sujet n° 16 de
`articles-a-ecrire.md` ; suggestions Google relues le 09/11 depuis l'atelier Composio (« palpitations stress angoisse,
que faire, symptômes, chronique », « palpitations le soir au coucher », « palpitations nuit ») : aucune page du site ne
vise « palpitations ». Article `/palpitations-stress/` (thème Stress et système nerveux, guide sommeil en pont honnête),
11 sources : Ameli (3 pages du dossier « Palpitations cardiaques » lues le 09/11 par Firecrawl, ameli.fr refusant
l'atelier), NHS, INRS (phrase sur l'adrénaline relue), 3114, et 5 études vérifiées une par une dans PubMed (titre, revue,
année, affiliation et résumé lus) : Weber et Kapoor 1996 (hôpital St. Mary's de Rochester, 190 patients, causes et
pronostic à 1 an), Barsky et al. 1994 (Harvard et Massachusetts General Hospital, trouble panique et palpitations),
Lessmeier et al. 1997 (Wayne State, tachycardie prise pour un trouble panique), Adams et al. 2022 (Oxford, 55 études,
pas de lien entre anxiété et perception des battements), Marcus et al. 2023 (UCSF, café et extrasystoles). Urgence 15/112
dès l'introduction ; INTERHEART reste détaillée dans « Symptômes physiques du stress », la crise nocturne dans « Angoisse
le soir » (liens ajoutés depuis ces deux articles ; ajouté à la page thème).
- **Style** : `outils/controle_style_article.py` : OK, 0 alerte (avant et après la relecture) ; relecture à la main avec une
  phrase courte et une scène ordinaire par partie, sans fait nouveau.
- **Photo** : `fonds/unsplash-srjGcWroeNI.jpg` (Vitaly Gariev, Unsplash, gratuite), femme assise sur un canapé, mains jointes.
  4 candidates importées par `photos.yml`, 3 refusées (dont une avec un halo rouge « douleur » sur la poitrine, trop
  alarmante). Empreinte 16×16 comparée à 785 images : la plus proche à 40/256 (chambre la nuit, sans rapport). Réservée au
  site (ajoutée aussi à la liste `photos` du registre, où manquait celle de « respiration-carree »).
- **Vérifications** : titre 53 caractères, description 147, uniques sur 50 pages ; 0 lien interne cassé ; validateur Nu :
  0 erreur sur les pages touchées (l'accueil garde ses alertes CSS connues) ; axe-core 0 violation en clair et en sombre
  (article, page thème, deux articles reliés) ; 320 px sans débordement.
- **Mise en ligne** : les deux premiers déploiements GitHub Pages ont échoué (tâche `deploy` sautée, sans journal) ;
  relancer le déploiement de 18 h 07 a suffi. Page en ligne vérifiée (200, bon titre, plan du site, liens entrants),
  IndexNow 200 (6 adresses).
- **Épingles** : aucune épingle non publiée ne traitait le sujet (« Sommeil : le geste en 2 temps quand ton cœur cogne »
  reste reliée à « Angoisse le soir »). Nouvelle épingle « Palpitations et stress : 4 signes à faire vérifier »
  (systemenerveux, 4 points, description 491 caractères, `description_article` 482) ; sujet distinct des épingles en ligne
  sur le cœur (gestes pour le calmer). `ARTICLES_SITE` complété ; harnais : bon lien avec et sans 20 liens d'articles sur
  14 jours ; YAML valide. `verifier_banque.py` : 0 doublon. Liste des sujets : sujet 26 ajouté (vertiges et stress), 10
  « à écrire ».

## 114. Article « Pensées intrusives » (09/11/2026, tâche « Articles : 5 par semaine »)

Article du lundi 09/11 (le créneau du 08/11 avait été rattrapé avec « Palpitations et stress »). Tâche interrompue une fois
par une limite d'utilisation, reprise le soir même sans rien avoir publié entre-temps. Sujet n° 17 de `articles-a-ecrire.md` ;
suggestions Google relues le 09/11 depuis l'atelier Composio (« pensées intrusives exemples, anxiété, causes, culpabilité,
toc, traitement, que faire, post partum », « pensées obsédantes ») : aucune page du site ne vise ce mot-clé (« Ruminations le
soir » garde les pensées qui tournent en boucle). Article `/pensees-intrusives/` (thème Stress et système nerveux, guide
sommeil en pont honnête, « il ne traite pas le TOC »), 13 sources : Ameli (3 pages du dossier TOC lues en entier par
Firecrawl), NHS (page TOC lue en entier), 3114, et 8 études vérifiées une par une, **résumés seulement** (titre, revue,
année, affiliation lus dans PubMed) : Purdon et Clark 1994 (Nouveau-Brunswick), Wegner et al. 1987 (pas d'affiliation dans
PubMed, aucune citée), Abramowitz et al. 2001 (Mayo Clinic), Marcks et Woods 2005 (Wisconsin-Milwaukee), Fairbrother et Woody
2008 (Women's Health Research Institute, Vancouver), Harrington et al. 2021 (York), Öst et al. 2015 (Stockholm et Karolinska) ;
Radomsky et al. 2014 n'est pas dans PubMed : résumé et début du texte lus dans le PDF déposé par un coauteur (université de
Caroline du Nord), affiliation donnée seulement comme « menée depuis Montréal » (adresse lue dans le PDF). 3114 dès
l'introduction. Liens ajoutés depuis « Ruminations le soir » et « Gestion des émotions » et dans la page thème.
- **Style** : `outils/controle_style_article.py` : OK, 0 alerte (avant et après la relecture à la main : une scène et une phrase
  courte par partie, récits d'études variés). « Ruminations le soir » et « Gestion des émotions » gardent leurs alertes
  d'avant (déjà sur la liste des 8 à reprendre), sans aggravation.
- **Photo** : `fonds/unsplash-v1tFwqtUGEA.jpg` (Vitaliy Shevchenko, Unsplash, gratuite), femme pensive à une fenêtre.
  3 candidates importées par `photos.yml`, 2 refusées (motifs dans `photos_sources.json`). Empreinte 16×16 comparée à
  922 images : la plus proche à 48/256. Réservée au site.
- **Vérifications** : titre 59 caractères, description 143, uniques ; 0 lien interne cassé ; validateur Nu : 0 erreur sur
  les 5 pages touchées ; axe-core 0 violation en clair et en sombre (article, page thème, deux articles reliés) ; 320 px
  (cadre de 320 px, Chrome sans interface) sans débordement. Publié (gh-pages, déploiement réussi du premier coup), page en
  ligne vérifiée (200, bon titre, image, plan du site, liens entrants), IndexNow 200 (6 adresses).
- **Épingles** : aucune épingle non publiée ne traitait le sujet. Nouvelle épingle « Pensées intrusives : 4 réflexes pour
  les laisser passer » (systemenerveux, 4 points, description 490 caractères, `description_article` 474), contrôlée par
  `anti_doublons.est_doublon` contre les épingles en ligne (aucun doublon). `ARTICLES_SITE` complété ; harnais : bon lien
  sans guide, avec guide et avec 20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : 0 doublon. Liste
  des sujets : 27 (boule dans la gorge) et 28 (tremblements) ajoutés, 11 « à écrire ».

## 115. Article « Déconnecter du travail le soir », rattrapage du 10/11 (publié le 11/11/2026)

Créneau du mardi 10/11 manqué (session interrompue) ; rattrapage demandé par l'utilisateur (« priorise la création
d'articles de qualité humanisés », « il rattrape tout le retard ») : un seul article, daté du 10/11 ; celui du mercredi 11/11
reste à la tâche de 19 h 53. Sujet n° 18 de `articles-a-ecrire.md` ; suggestions Google relues le 11/11 depuis l'atelier
Composio (« déconnecter du travail, décrocher du travail, déconnexion du travail, couper du travail, comment décrocher du
travail le soir, comment ne plus penser au travail le soir ») : aucune page du site ne vise ces recherches. Article
`/deconnecter-du-travail/` (thème Charge mentale et burn-out, guide sommeil en pont honnête « il ne traite pas
l'organisation du travail »), 12 sources : 7 études vérifiées une par une dans PubMed (titre, revue, année, affiliation) ;
**texte intégral lu en partie** (méthode, tableaux de résultats, discussion pratique) pour Wendsche et Lohmann-Haislah 2016
(Institut fédéral allemand pour la santé et la sécurité au travail, PMC) ; **résumés seulement** pour Sonnentag et Bayer 2005
(Constance), Querstret et Cropley 2012 (Surrey), Wendsche, Weigelt et Syrek 2026 (BAuA Dresde, Groningue,
Bonn-Rhein-Sieg), Karabinski et al. 2021 (Université technique de Dresde), Querstret et al. 2017 (Surrey) ; Masicampo et
Baumeister 2011 déjà vérifié pour « Charge mentale » (résumé en une phrase, renvoi). Pages officielles lues en entier par
Firecrawl : ministère du Travail (droit à la déconnexion), Service Public Entreprendre (Cour de cassation, 25/03/2026),
INRS (stress au travail ; épuisement professionnel, phrases sur les signes et le médecin du travail), 3114.
- **Style** : `outils/controle_style_article.py` : OK, 0 alerte (avant et après la relecture à la main : une scène et une
  phrase courte par partie, récits d'études variés). Liens entrants ajoutés dans « Charge mentale », « Signes du burn-out »
  (OK) et « Ruminations le soir » (garde son alerte d'avant, « Et si c'est… » ×2, sans aggravation) et la page thème.
- **Photo** : `fonds/unsplash-gVVGVlV753w.jpg` (Resume Genius, Unsplash, gratuite), femme lasse sur un canapé avec un
  ordinateur portable. 4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Empreinte
  16×16 comparée à 726 images : la plus proche à 86/256. Réservée au site.
- **Vérifications** : titre 57 caractères, description 142, uniques sur 51 pages ; 0 lien interne cassé ; validateur Nu :
  0 erreur sur les 5 pages touchées ; axe-core 0 violation en clair et en sombre (article, page thème, trois articles
  reliés) ; 320 px sans débordement. Publié (gh-pages, déploiement réussi du premier coup), page en ligne vérifiée (200, bon
  titre, image, plan du site, liens entrants), IndexNow 200 (6 adresses et le plan du site).
- **Épingles** : aucune épingle non publiée ne traitait le sujet (les épingles en ligne « Mails du soir », « Le sas de
  décompression » et « Télétravail et stress » ont déjà pris ces angles). Nouvelle épingle « Tâches pas finies : 3 gestes
  pour couper le soir » (fatiguementale, 3 points, description 453 caractères, `description_article` 482), contrôlée par
  `anti_doublons.est_doublon` (aucun doublon). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide et avec
  20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : 0 doublon. 10 sujets « à écrire ».

## 116. Article « À quelle heure arrêter le café » (créneau du mercredi 11/11/2026)

Créneau du mercredi 11/11 ; aucun autre créneau dimanche-jeudi manqué depuis le rattrapage du 10/11 (`git log -- site/contenu/articles` :
08/11, 09/11, 10/11 publiés). Sujet n° 19 de `articles-a-ecrire.md` ; suggestions Google relues le 11/11 depuis l'atelier Composio
(« à quelle heure arrêter le café pour bien dormir, café le soir empêche de dormir, café sommeil temps, café et sommeil profond, caféine
sommeil profond, combien de temps dure l'effet de la caféine, café après 16h ») : aucune page du site ne vise ces recherches. Les articles
« Sommeil léger », « Alimentation anti-stress » et « Baisser son cortisol » donnaient déjà le repère « 6 heures » (Drake 2013) ; l'article
apporte une réponse plus précise et nouvelle (8 h 48, méta-analyse de 2023), la demi-vie, les différences individuelles et les sources
cachées, et les trois articles y renvoient désormais (une phrase chacun, contrôle de style toujours OK).
- **Article** `/a-quelle-heure-arreter-le-cafe/` (thème Mieux dormir, guide sommeil en pont honnête « il ne parle pas de café »),
  13 sources. Études vérifiées une par une dans PubMed (titre, revue, année, affiliation du premier auteur) : **texte intégral lu en partie**
  pour Drake et al. 2013 (méthode, résultats, discussion : 12 participants, plus d'une heure de sommeil mesuré perdue à 6 h, perte non
  significative dans le carnet) et Weibel et al. 2021 (Bâle, discussion) et Grzegorzewski et al. 2021 (Humboldt Berlin, partie tabac et
  pilule) ; **résumés seulement** pour Gardiner et al. 2023 (Université catholique australienne, Brisbane), Landolt et al. 1995 (Zurich),
  Clark et Landolt 2017 (Zurich), Robillard et al. 2015 (hôpital du Sacré-Cœur de Montréal). Pages lues en entier : EFSA (caféine,
  teneurs), Vidal (caféine et médicaments, 25/03/2026 : demi-vie 6 h, 2 à 10 h ; pilule 30 à 40 %), INSV (dépliant insomnie) ; lues par
  extraits ciblés : Vidal Iprafeine (100 mg de caféine par comprimé), Ameli (troubles anxieux : arrêter les excitants ; palpitations :
  signes d'urgence). Avis complet de l'EFSA de 2015 non lisible par l'outil (demi-vie prise chez Vidal).
- **Style** : `outils/controle_style_article.py` : OK, 0 alerte, avant et après la relecture à la main (une scène et une phrase courte
  par partie, récits d'études variés, titre « Et si… ? » remplacé).
- **Photo** : `fonds/unsplash-eI5yqPjpObU.jpg` (Candice Picard, Unsplash, gratuite), femme qui boit dans une tasse près d'une
  fenêtre. 4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Empreinte 16×16 comparée à 782
  images : la plus proche à 84/256. Réservée au site.
- **Vérifications** : titre 57 caractères, description 150, uniques sur 52 pages ; 0 lien interne cassé ; validateur Nu : 0 erreur sur les
  5 pages touchées ; axe-core 0 violation en clair et en sombre (article, page thème, trois articles reliés) ; 320 px sans débordement.
  Publié (gh-pages), page en ligne vérifiée (200, bon titre, image servie, plan du site, liens entrants sur les 4 pages), IndexNow 200
  (6 adresses et le plan du site).
- **Épingles** : aucune épingle non publiée ne traite vraiment l'heure du dernier café (« Sommeil : 4 habitudes de l'après-midi » en fait
  un point parmi quatre et reste reliée à « Baisser son cortisol »). Nouvelle épingle « Café et sommeil : 3 repères pour ta dernière
  tasse » (sommeil, 3 points, corps 381 caractères, description 452, `description_article` 494), contrôlée par
  `anti_doublons.est_doublon` (aucun doublon). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide et avec 20 liens
  d'articles sur 14 jours ; YAML valide. `verifier_banque.py` : 0 doublon. Sujets 29 (démangeaisons et stress) et 30 (cauchemars à
  répétition) ajoutés d'après les suggestions Google du 11/11 : 11 sujets « à écrire ».

## 117. Article « Procrastination et anxiété », rattrapage du créneau du jeudi 12/11 (publié le 13/11/2026)

Tâche arrivée le vendredi 13/11 (journée d'amélioration habituelle) ; l'utilisateur veut ses articles en priorité : un seul article de
rattrapage, rien d'autre. Aucun article publié depuis le 11/11 (`git log -- site/contenu/articles` : dernier 5c20a6b). Sujet n° 20 de
`articles-a-ecrire.md` ; suggestions Google relues le 13/11 depuis l'atelier Composio (« procrastination anxieuse, procrastination causes
psychologiques, pourquoi je procrastine tout le temps, procrastination et anxiété, perfectionnisme, peur de l'échec, procrastination
émotionnelle ») : aucune page du site ne les vise (« Procrastination du coucher » ne traite que l'heure du coucher et y renvoie désormais).
- **Article** `/procrastination-anxiete/` (thème Charge mentale et burn-out, `guide: aucun`, la procrastination étant hors du périmètre du
  guide sommeil), 12 sources. Études vérifiées une par une (titre, revue, année, affiliation du premier auteur) dans PubMed, ou dans Crossref,
  OpenAlex et la page de l'éditeur pour celles que PubMed n'indexe pas : **texte intégral lu en partie** pour Johansson et al. 2023
  (Université Sophiahemmet : discussion, limites, liens faibles, sens possible dans les deux directions) et Schuenemann et al. 2022
  (Leuphana Lunebourg : contenu du programme, limites) ; **résumés seulement** pour Steel 2007 (Calgary), Sirois, Molnar et Hirsch 2017
  (Sheffield), Tice et Baumeister 1997 (Case Western Reserve), Sirois, Stride et Pychyl 2023 (Durham), Sirois 2013 (Bishop's, autocompassion,
  4 échantillons, 768 personnes), Rozental et al. 2015 et 2018 (Stockholm) ; Sirois et Pychyl 2013 : résumé et affiliations lus sur la page
  Wiley (Bishop's et Carleton). Écartée faute de résumé lisible : Wohl, Pychyl et Bennett 2010 (pardon de soi). Pages lues : NHS (anxiété
  généralisée, revue le 22/10/2024), Santé.fr (3114). Ameli bloqué par une vérification anti-robot ce jour-là : non cité.
- **Style** : `outils/controle_style_article.py` : OK, 0 alerte, avant et après la relecture à la main (affirmations resserrées sur les
  sources : « plus grande synthèse », effet de l'autocompassion présenté comme une observation et non un essai, phrase non sourcée retirée).
- **Liens** : depuis « Gestion des émotions » (question sur l'évitement) et « Procrastination du coucher » (Pour aller plus loin), et la page
  thème ; l'article renvoie vers gestion-des-emotions, procrastination-du-coucher, charge-mentale, ruminations-le-soir et le test.
  « Gestion des émotions » garde ses 2 alertes de style déjà connues (liste des 8 à reprendre), non aggravées.
- **Photo** : `fonds/unsplash-sZQee4bvq3c.jpg` (Look Studio, Unsplash, gratuite), femme sur un canapé, téléphone et tasse en main.
  4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Empreinte 16×16 comparée à 714 images : la plus
  proche à 67/256. Réservée au site. Note : une autre session travaillant dans le même dossier a inclus par erreur le déplacement des photos
  (déjà indexé) dans son commit 0887ce8 « Prospection… » ; sans conséquence.
- **Vérifications** : titre 50 caractères, description 147, uniques sur 53 pages ; 0 lien interne cassé ; validateur Nu : 0 erreur sur
  l'article, les 2 articles reliés et la page thème (l'accueil garde ses erreurs CSS déjà présentes) ; axe-core 0 violation en clair et en
  sombre ; 320 px sans débordement. Publié (gh-pages), page en ligne vérifiée (200, bon titre, image servie, plan du site, liens entrants),
  IndexNow 200 (6 adresses et le plan du site).
- **Épingles** : 3 épingles non publiées reliées (sujet traité par l'article) : « Procrastination : pourquoi le stress l'aggrave »,
  « … 3 signes cachés de la peur de l'échec », « … la spirale du « plus tard, demain » », chacune avec une `description_article` à la fin
  propre (470, 481 et 492 caractères ; la phrase non sourcée « Nommer cette peur suffit… » n'y figure plus). `ARTICLES_SITE` complété ;
  harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur 14 jours, aucun sans `description_article` ; YAML valide.
  `verifier_banque.py` : 0 doublon. 10 sujets restent « à écrire ».

## 118. Article « Stress et trous de mémoire » (créneau du dimanche 15/11/2026)

Aucun article publié depuis le 13/11 (`git log -- site/contenu/articles` : dernier cb8c9b9). Sujet n° 21 de `articles-a-ecrire.md` ;
suggestions Google relues le 15/11 depuis l'atelier Composio (« stress et trous de mémoire, stress et perte de mémoire, anxiété et perte
de mémoire, stress perte de mémoire fatigue, stress chronique et perte de mémoire ») : aucune page du site ne les vise (les oublis
n'étaient qu'une ligne de tableau dans « Charge mentale » et « Cortisol hormone du stress »).
- **Article** `/stress-trous-de-memoire/` (thème Stress et système nerveux, `guide: sommeil` avec pont honnête : « Il ne traite pas la
  mémoire elle-même »), 17 sources. Études vérifiées une par une dans PubMed (titre, revue, année, affiliation du premier auteur), **résumés
  seulement** : de Quervain, Roozendaal et McGaugh 1998 (**Université de Californie à Irvine** : la liste des sujets disait « Zurich »,
  c'est l'étude humaine de 2000 qui vient de Zurich, non citée faute de résumé dans PubMed), Kuhlmann, Piel et Wolf 2005 (Düsseldorf),
  Shields et al. 2017 (UC Davis, 113 études), Gagnon et al. 2019 (Stanford), Schoofs, Preuss et Wolf 2008 (Bochum), Moran 2016 (Georgia Tech,
  et non Emory), Lupien et al. 2009 (Montréal), Yoo et al. 2007 (Harvard), Lim et Dinges 2010 (Pennsylvanie), Ellbin et al. 2018 (Institut
  de médecine du stress, Göteborg), Hill et al. 2016 (Penn State), Smith, Floerke et Thomas 2016 (Tufts), Ramirez et Beilock 2011 (Chicago).
  Aucun texte intégral lu : l'article ne cite aucun chiffre absent des résumés (le « 40 % » souvent prêté à Yoo 2007 n'y figure pas).
  Pages lues : Inserm (dossier Mémoire, modifié le 13/05/2025), NHS (perte de mémoire, revue le 09/10/2023 ; symptômes d'AVC, revue le
  12/09/2024), Service-Public (numéros d'urgence, vérifié le 25/08/2026). Ameli refusé (403) ce jour-là : non cité.
- **Style** : `outils/controle_style_article.py` : 1re passe « transition Et si… répétée ×2 », corrigée ; puis OK, 0 alerte, avant et après la
  relecture à la main (affirmations resserrées sur les résumés : « dans la demi-heure » chez l'humain retiré, épreuve de stress décrite sans
  détail non lu, « beaucoup d'oublis » ramené à « une partie », lien hippocampe formulé comme dans le résumé de Stanford).
- **Liens** : depuis « Charge mentale » (sous le tableau des signes), « Cortisol hormone du stress » (sous le tableau INRS), « Fatigue
  nerveuse » (manque de sommeil) et la page thème ; l'article renvoie vers signes-du-burn-out, ruminations-le-soir, charge-mentale,
  symptomes-physiques-du-stress, fatigue-nerveuse et le test. Les alertes de style déjà connues de « Cortisol hormone du stress » et
  « Fatigue nerveuse » (liste des 8 à reprendre) sont inchangées.
- **Photo** : `fonds/unsplash-3B6RfJQKBEM.jpg` (Anthony Tran, Unsplash, gratuite), jeune femme en pull brun assise sur des marches, la
  main près des lèvres. 4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Empreinte 16×16 comparée
  à 797 images : la plus proche à 70/256. Réservée au site.
- **Vérifications** : titre 52 caractères, description 146, uniques sur 55 pages ; 0 lien interne cassé ; validateur Nu : 0 erreur sur les
  6 pages touchées ; axe-core 0 violation en clair et en sombre (article, page thème, trois articles reliés) ; 320 px sans débordement.
  Publié (gh-pages), page en ligne vérifiée (200, bon titre, images servies, plan du site, 4 liens entrants), IndexNow 200 (6 adresses et
  le plan du site).
- **Épingles** : « Charge mentale : ces oublis qui n'en sont pas vraiment » (non publiée, sujet = les oublis) reliée au nouvel article au
  lieu de « Charge mentale » ; nouvelle `description_article` (480 caractères, corps 399, fin propre, premier hashtag `#fatiguementale`
  inchangé) et 3e point de l'image remplacé (« La mémoire revient quand la charge baisse », promesse non sourcée → « Sous stress, le
  souvenir remonte moins bien »). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur
  14 jours, aucune épingle reliée sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon.
- **Sujets** : 2 ajoutés d'après les suggestions Google du 15/11 (n° 31 « sursaut endormissement », n° 32 « fourmillements stress
  angoisse ») : 11 sujets restent « à écrire ».

### 01/12/2026 — Article « Sieste : combien de temps pour récupérer ? » (à la demande de l'utilisateur)

- **Contexte** : aucun article depuis le 24/11 (créneaux du 25, 27 et 30/11 sans publication). L'utilisateur a demandé
  d'écrire et publier le suivant : sujet n° 22 de `articles-a-ecrire.md`.
- **Article** : `/sieste-combien-de-temps/`, mot-clé « sieste combien de temps » (suggestions Google du 01/12), guide sommeil.
  11 sources vérifiées dans PubMed ou sur la source officielle : Brooks et Lack 2006 (Flinders), Dutheil et al. 2021
  (CHU Clermont-Ferrand), Leong, Lo et Chee 2022 (Singapour), Rosekind et al. 1995 (NASA Ames, résumé sans chiffres : aucun
  chiffre dans le résumé), Häusler et al. 2019 (CHUV), Yamada et al. 2016 (Tokyo), Inserm, INSV, INRS, NHS (insomnie,
  apnée). Le café avant la sieste et l'inertie renvoient à « Réveil fatigué le matin ». Contrôle de style : OK.
- **Photo** : `fonds/pexels-6753226.jpg` (Pavel Danilyuk / Pexels), jamais publiée, retirée de la rotation Pinterest
  (`fonds_themes.json`) et réservée au site (`photos_utilisees_hors_historique.json`, `photos_sources.json`). Les
  photos Unsplash n'ont pas pu être téléchargées (images.unsplash.com refusé par le réseau de la session).
- **Liens internes** : depuis « Réveil à 4 h », « Réveil fatigué le matin », « Fatigue nerveuse » et la page thème
  « Mieux dormir » ; `mots-cles.md` complété.
- **Vérifications** : titre 42 caractères, description 150, uniques sur 56 pages ; 0 lien interne cassé ; validateur Nu
  (version de html5validator) : seulement `fetchpriority` et `span` dans `summary`, déjà présents sur toutes les pages
  et valides en HTML actuel ; axe-core 0 violation en clair et en sombre (article, page thème, 3 articles reliés) ;
  320 px sans débordement. Publié (gh-pages), page en ligne vérifiée (200, bon titre, crédit photo). IndexNow non confirmé (envoi GET par Firecrawl en échec,
  réseau de la session et Composio bloqués) : demander l'indexation dans la Search Console.
- **Épingles** : `ARTICLES_SITE` complété (harnais : bon lien sans guide, avec guide et 20 liens d'articles, aucun lien
  sans `description_article` ; YAML valide). Aucune épingle non publiée ne traite vraiment de la sieste : aucune reliée.
  `verifier_banque.py` : 0 doublon. Remarque : « dire-non-sans-culpabiliser » (24/11) n'est pas dans `ARTICLES_SITE`.


### 06/12/2026 — Article « Alcool et sommeil » (rattrapage du créneau du mercredi 02/12)

- **Contexte** : aucun article depuis le 01/12 (`git log origin/main -- site/contenu/articles`) ; créneaux manqués : 02/12, 03/12 et 06/12.
  Tâche planifiée : 2 articles au plus, le plus ancien d'abord. Sujet n° 23 de `articles-a-ecrire.md`.
- **Article** : `/alcool-et-sommeil/`, mot-clé « alcool et sommeil » (suggestions Google du 06/12 lues par Firecrawl : « alcool et
  sommeil profond, sevrage alcool et sommeil, arrêt alcool et sommeil, alcool et apnée du sommeil, alcool sommeil agité »), guide sommeil
  avec pont honnête (« ne parle pas d'alcool »). 13 sources : 6 études vérifiées dans PubMed (efetch par Firecrawl, résumés et affiliations) :
  Ebrahim 2013 (London Sleep Centre ; l'article en devient le « propriétaire », les trois mentions courtes y renvoient), Landolt 1996
  (Institut de pharmacologie, Université de Zurich), Pietilä 2018 (Université de technologie de Tampere ; conflit d'intérêts Firstbeat
  dit dans le texte), Roehrs et Roth 2018 (Henry Ford, Détroit), Simou 2018 (Nottingham ; biais de publication dit), Drummond 1998
  (UC San Diego ; effectifs 29 → 4 dits). Pages lues : Santé publique France (repères, mise à jour du 26/01/2026), Alcool Info Service
  (sevrage, « Nous appeler » : 0 980 980 930, 2 réponses aux internautes), NHS (insomnie, apnée). Horaires d'Alcool Info Service
  contradictoires entre ses pages (8 h-23 h ou 8 h-2 h) : seuls « 7 jours sur 7, anonyme, non surtaxé » sont écrits. Prudence sevrage
  dès « L'essentiel » (jamais d'arrêt brutal sans médecin en cas de forte consommation, delirium tremens = 15/112).
- **Code** : `TYPES_SOURCES` de `construire.py` complété (santepubliquefrance.fr et alcool-info-service.fr = sources officielles ; sans
  cela, le bandeau annonçait « 11 publications scientifiques »).
- **Style** : `controle_style_article.py` : 1re passe « phrase de 56 mots », corrigée ; puis OK, 0 alerte ; relecture à la main (affirmations
  resserrées sur les résumés : « un ou deux verres » → « une petite quantité », biais de publication sans interprétation, colonne
  « Ce que tu remarques » du tableau sans affirmation non sourcée).
- **Photo** : `fonds/unsplash-hrAGI2Pbdko.jpg` (Ryan H., Unsplash, gratuite) : bouteille sans étiquette et verre de vin rouge sur une
  table basse de salon. 4 candidates importées par `photos.yml`, 3 refusées (motifs dans `photos_sources.json`). Empreinte 16×16 comparée
  à 643 images : la plus proche à 85/256. Réservée au site, hors `fonds_themes.json`.
- **Liens** : depuis « Réveil à 4 h », « Sommeil léger », « Réveil fatigué le matin » et la page thème « Mieux dormir » ; l'article renvoie
  vers ces trois articles, « Déconnecter du travail », « À quelle heure arrêter le café » et les ressources d'urgence.
- **Vérifications** : titre 47 caractères, description 142, uniques sur 57 pages ; 0 lien interne cassé ; validateur Nu (html5validator) :
  seulement `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 0 violation en clair et en sombre (5 pages) ; 320 px sans
  débordement. Publié (gh-pages), page en ligne vérifiée (200, titre, image de partage, plan du site). **IndexNow non envoyé** (réseau de la
  session et atelier Composio refusés, GET par Firecrawl en échec) : demander l'indexation dans la Search Console.
- **Épingles** : « Alcool pour décompresser : 3 raisons d'y repenser » (non publiée, thème alimentation inchangé) reliée à l'article
  (`description_article` 487 caractères, corps 397, fin unique) ; `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec
  20 liens d'articles sur 14 jours, aucun lien sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon.

### 06/12/2026 — Article « Acouphènes et stress » (rattrapage du créneau du jeudi 03/12)

- **Article** : `/acouphenes-stress/` (thème Stress et système nerveux), mot-clé « acouphènes stress » (suggestions Google du 06/12 : « acouphènes
  stress symptômes, fatigue, dépression, disparu, traitement, angoisse », « acouphène anxiété »), guide sommeil avec pont honnête (« Il ne
  traite pas les acouphènes »). Signes d'alerte dès « L'essentiel » et l'introduction : acouphène brutal, pulsatile, avec baisse d'audition,
  vertiges, faiblesse du visage ou après un choc = consulter sans attendre (Ameli, NHS) ; baisse d'audition en quelques jours = examen dans
  les 24 h et acouphène qui persiste d'un seul côté = médecin puis ORL (recommandation NICE NG155, lue sur nice.org.uk) ; 3114 et Surdités
  Info Service (0 805 800 808, lu sur ameli.fr).
- **Sources** (11) : études vérifiées dans PubMed (résumés et affiliations) : Hasson 2011 (Institut Karolinska), Pattyn 2016 (Université
  d'Anvers), Crönlein 2016 (Université de Ratisbonne), Fuller 2020 (Cochrane, premier auteur à l'Université de Maastricht), Jarach 2022
  (Institut Mario Negri, Milan) ; Kirazli 2026 seulement résumé (étude « propriété » de « Respiration pour dormir »). Hébert, Canlon et Hasson
  2012 écarté : ni résumé ni affiliation dans PubMed. Pages lues : Ameli (3 pages des 29-30/07/2026), NHS (revue du 12/01/2024), NICE NG155.
  `TYPES_SOURCES` : nice.org.uk ajouté comme source officielle.
- **Style** : `controle_style_article.py` : OK, 0 alerte dès la 1re passe ; relecture à la main (affirmations resserrées sur les sources :
  « effet modéré » → « preuves de qualité faible à moyenne », fond sonore « à faible volume » sans exemple non sourcé, habituation attribuée
  aux personnes et non « au cerveau », phrase non sourcée sur le stress et l'habituation retirée).
- **Photo** : `fonds/unsplash-XwDxWy1hljs.jpg` (Fiqih Alfarish, Unsplash, gratuite) : femme de dos, la main contre l'oreille, en plein air.
  1 autre candidate refusée (portrait de mode trop glamour). Empreinte comparée à 931 images : la plus proche à 88/256. Réservée au site.
- **Liens** : depuis « Symptômes physiques du stress » (autres signes), « Respiration pour dormir » (question sur la 4-7-8 et les
  acouphènes) et la page thème « Stress et système nerveux » ; l'article renvoie vers ces deux articles, « Sommeil léger », « Calmer son
  système nerveux » et les ressources d'urgence. Les alertes de style déjà connues de ces deux articles (liste des 8 à reprendre) sont
  inchangées, vérifié sur la version de `origin/main`.
- **Vérifications** : titre 54 caractères, description 152, uniques sur 58 pages ; 0 lien interne cassé ; Nu : seulement `fetchpriority` et
  `span` dans `summary` ; axe-core 0 violation en clair et en sombre (4 pages) ; 320 px sans débordement. Publié, page en ligne vérifiée
  (200, titre, image de partage). IndexNow toujours impossible depuis la session : à demander dans la Search Console.
- **Épingles** : aucune épingle non publiée ne parlait d'acouphènes ; 1 écrite : « Acouphènes et stress : 4 gestes quand ça siffle »
  (47 caractères, thème systemenerveux, 4 points courts dans la fourchette de la banque, `description` 486 et `description_article` 481
  caractères, corps 406 et 401, fins uniques, signes d'alerte dans le texte). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec
  guide, avec 20 liens d'articles, aucun lien sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (311 titres).
- **Sujets** : n° 23 et 24 faits ; 2 ajoutés d'après les suggestions Google du 06/12 (n° 33 « sueurs nocturnes stress », n° 34 « plantes pour
  dormir efficace ») : 10 sujets restent « à écrire ». Il reste 1 créneau de retard (dimanche 06/12).

### 07/12/2026 — Article « Sport et anxiété » (rattrapage du créneau du dimanche 06/12)

- **Article** : `/sport-et-anxiete/` (thème Stress et système nerveux), mot-clé « sport et anxiété » (suggestions Google du 07/12 lues par Firecrawl :
  « sport et anxiété généralisée, sport anti stress, sport contre anxiété, quel sport contre l'anxiété, meilleur sport contre l'anxiété, exercice
  physique contre l'anxiété, le sport diminue l'anxiété, activité physique stress ») ; aucun article ne vise ces recherches (« Calmer son système
  nerveux » et « Baisser son cortisol naturellement » n'en disent qu'un paragraphe et renvoient désormais ici). Angle : est-ce que ça marche, quel
  sport (tableau comparatif), quelle intensité, combien de minutes, la peur du cœur qui s'emballe, sport le soir et sommeil, sport ou thérapie ;
  guide sommeil avec pont honnête (« Il ne parle pas de sport »).
- **Sources** (16) : études vérifiées une par une dans PubMed (efetch par Firecrawl, résumés et affiliations) : Aylett 2018 (premier auteur
  médecin généraliste à Thaxted, coauteurs Université de Manchester), Henriksson 2022 (Université de Göteborg ; mesures déclarées par les patients,
  dit dans le texte), Plag 2020 (Charité, Berlin ; 33 patients, dit), Simon 2021 (Université de New York ; un auteur instructeur de yoga kundalini,
  dit dans le texte), Schuch 2019 (Université fédérale de Santa Maria ; étude d'observation, dit), Smits 2008 (Université méthodiste du Sud,
  Dallas), Stutz 2019 (EPF Zurich), Kredlow 2015 (Université de Boston). Singh 2023 et Hill 2008 seulement résumés en une phrase (propriétés de
  « Calmer son système nerveux » et « Baisser son cortisol naturellement »). Smits 2009 (épreuve au CO2) écarté : participants sans trouble anxieux.
  Pages lues : OMS (aide-mémoire du 04/11/2026), Ameli (traitement des troubles anxieux du 23/04/2025, activité physique du 26/08/2026,
  prescription d'activité physique adaptée du 20/02/2026 : non remboursée, Maisons Sport-Santé avec ou sans ordonnance), NHS (trouble anxieux
  généralisé, revu le 22/10/2024), ministère des Sports (10 réflexes : douleur, essoufflement, palpitations ou malaise à l'effort = médecin).
  `TYPES_SOURCES` : sports.gouv.fr ajouté comme source officielle (bandeau « 16 sources : 6 sources officielles, 10 publications scientifiques »).
- **Style** : `controle_style_article.py` : OK, 0 alerte dès la 1re passe ; relecture à la main (affirmations resserrées sur les résumés : hausse
  du cortisol sans précision de moment, « qualité du sommeil » sans « ressentie », « Le bénéfice ne différait pas nettement », exemple « parler
  mais pas chanter » retiré faute de source, palpitations rattachées au NHS ; « Et si c'était une crise ? » remplacé, formule « Prenons un exemple »
  déjà prise par « Acouphènes et stress » changée).
- **Photo** : `fonds/unsplash-41_DPu48hK8.jpg` (Onur Kurt, Unsplash, gratuite) : personne de dos qui marche seule sur une allée de parc. 3 candidates
  importées par `photos.yml` ; 2 refusées (photo de mode trop glamour ; femme immobile sans activité), motifs dans `photos_sources.json`. Empreinte
  16×16 comparée à 875 images : la plus proche à 58/256 (portrait sans rapport, vérifié à l'œil). Réservée au site, hors `fonds_themes.json`.
- **Liens** : depuis « Calmer son système nerveux » (partie « Bouger »), « Baisser son cortisol naturellement » (partie activité physique) et la page
  thème « Stress et système nerveux » ; l'article renvoie vers ces deux articles, « Palpitations et stress », « Routine du soir anti-stress », le test
  GAD-7 et les ressources d'urgence. Les deux articles retouchés restent OK au contrôle de style.
- **Vérifications** : titre 48 caractères, description 138, uniques sur 59 pages ; 0 lien interne cassé ; Nu (html5validator) : seulement
  `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 0 violation en clair et en sombre (4 pages) ; 320 px sans débordement. Publié
  (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage 200). **IndexNow toujours impossible depuis la session** (réseau
  refusé, Bing et api.indexnow.org en échec par Firecrawl) : demander l'indexation dans la Search Console.
- **Épingles** : aucune épingle non publiée ne traitait vraiment le sujet (« Marche lente : 10 minutes pour apaiser ton corps » parle d'autre chose
  et avance des affirmations que l'article ne soutient pas : non reliée) ; 1 écrite : « Sport et anxiété : 4 repères tirés des études » (45 caractères,
  thème systemenerveux, 4 points courts, `description` 484 et `description_article` 467 caractères, corps 413 et 396, 8 hashtags, fins uniques,
  signe d'alerte à l'effort dans le texte). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur 14 jours,
  aucun pin relié sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (312 titres).
- **Sujets** : n° 25 fait ; 2 ajoutés d'après les suggestions Google du 07/12 (n° 35 « nuit blanche que faire le lendemain », n° 36 « jambes sans
  repos stress ») : 11 sujets restent « à écrire ». Il reste 1 créneau à faire aujourd'hui (lundi 07/12).

### 08/12/2026 — Article « Vertiges et stress » (rattrapage du créneau du lundi 07/12)

- **Contexte** : dernier article publié le 07/12 (rattrapage du dimanche 06/12, `git log origin/main -- site/contenu/articles`) ; le créneau du
  lundi 07/12 restait sans article. Tâche planifiée : 2 articles au plus aujourd'hui, le rattrapage d'abord. Sujet n° 26 de `articles-a-ecrire.md`.
- **Article** : `/vertiges-stress/` (thème Stress et système nerveux), mot-clé « vertiges stress » (suggestions Google du 08/12 lues par Firecrawl :
  « vertiges stress symptômes, traitement, oreille interne, stress vertiges nausées, vertiges angoisse, angoisse vertiges permanents, vertige
  angoisse symptômes, vertige angoisse fatigue ») ; aucun article ne vise ces recherches (« Symptômes physiques du stress » n'en dit qu'une case de
  tableau et y renvoie désormais). Angle : vrai vertige ou étourdissement, ce que le stress peut et ne peut pas faire, tableau comparatif des
  pistes, vertige postural-perceptif persistant, gestes pendant la crise, ce qui aide (manœuvre, rééducation, thérapie), « Quand consulter ? » ;
  signes d'alerte et 15/112 dès « L'essentiel » et l'introduction ; guide sommeil avec pont honnête (« Il ne traite pas les vertiges »).
- **Sources** (12) : études vérifiées une par une dans PubMed (efetch par Firecrawl, résumés et affiliations) : Neuhauser 2008 (Institut Robert Koch,
  Berlin ; 22,9 % d'étourdissements dans l'année), von Brevern 2007 (Charité, Berlin ; 8 % de VPPB traités efficacement), Best 2009 (Université
  Johannes Gutenberg, Mayence ; 68 patients), Staab 2017 (consensus de la Société Bárány, premier auteur à la Mayo Clinic ; trouble fonctionnel,
  ni lésion ni maladie psychiatrique), Holmberg 2006 (hôpital universitaire de Lund ; 39 patients, 31 jusqu'au bout, dit), Edelman 2012 (Université
  de Nouvelle-Galles du Sud ; anxiété inchangée, dit), McDonnell et Hillier 2015 (Cochrane, Université d'Australie-Méridionale ; 39 essais). Pages
  lues : Ameli (définition, que faire, traitement, toutes du 29/09/2025), NHS (dizziness, revue du 21/04/2023), Manuel MSD grand public (étourdissements
  et vertiges, mise à jour d'août 2025 : profil des étourdissements liés à l'anxiété, hôpital si plus d'une heure ou vomissements). Le mécanisme de
  l'hyperventilation n'est pas détaillé faute d'une page lue en entier (la page MSD professionnelle renvoyait vers une autre page).
- **Style** : `controle_style_article.py` : 1re passe 1 alerte (« Et si… » ×2), corrigée ; puis OK, 0 alerte. Relecture à la main : « Autrement
  formulé » retiré, conseil non sourcé sur l'expiration retiré, « anxiété ou dépression » ramené à « trouble psychique » (résumé de Best), mécanisme du
  vertige persistant ramené aux pistes du consensus, engourdissement retiré de la liste d'urgence (absent des pages lues), « qui se soigne » remplacé.
- **Photo** : `fonds/unsplash-roCfgvkBLVY.jpg` (Adrian Swancar, Unsplash, gratuite) : jeune homme aux yeux fermés, la main sur le visage. 7 candidates
  importées par `photos.yml` pour les deux articles du jour ; pour celui-ci, 2 refusées (grimaces trop appuyées), motifs dans `photos_sources.json`.
  Empreinte 16×16 comparée à 794 images : la plus proche à 49/256 (sans rapport, vérifié à l'œil). Réservée au site, hors `fonds_themes.json`.
- **Liens** : depuis « Symptômes physiques du stress » (partie tête) et la page thème « Stress et système nerveux » ; l'article renvoie vers
  « Angoisse le soir », « Respiration carrée », « Acouphènes et stress », « Symptômes physiques du stress », « Palpitations et stress », le test et les
  ressources d'urgence. Les 2 alertes déjà connues de « Symptômes physiques du stress » (liste des 8 à reprendre) sont inchangées (vérifié sur origin/main).
- **Vérifications** : titre 51 caractères, description 138 (165 à la 1re construction, raccourcie), uniques sur 60 pages ; 0 lien interne cassé ;
  Nu (html5validator) : seulement `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 4.10 : 0 violation en clair et en sombre (3 pages) ;
  320 px sans débordement. Publié (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage). **IndexNow toujours impossible**
  (api.indexnow.org en échec par Firecrawl) : demander l'indexation dans la Search Console.
- **Épingles** : aucune épingle non publiée ne traitait le sujet (« Stress et vertige léger : et si c'était ton système nerveux » est déjà publiée,
  non touchée) ; 1 écrite : « Vertiges et stress : 4 repères quand la tête tourne » (51 caractères, thème systemenerveux, 4 points courts,
  `description` 478 et `description_article` 492 caractères, corps 398 et 412, 8 hashtags, fins uniques, signes d'alerte dans le texte ; anti-doublons :
  pas de doublon). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur 14 jours, aucun pin relié sans
  `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (313 titres).

### 08/12/2026 — Article « Boule dans la gorge et stress » (créneau du mardi 08/12)

- **Article** : `/boule-dans-la-gorge-stress/` (thème Stress et système nerveux), mot-clé « boule dans la gorge stress » (suggestions Google du 08/12 lues
  par Firecrawl : « boule dans la gorge stress durée, forum, traitement, médicament, que faire, homéopathie, boule dans la gorge angoisse, sensation boule
  dans la gorge stress, thyroïde boule dans la gorge stress », « gorge serrée angoisse, stress, anxiété, que faire ») ; aucun article ne vise ces
  recherches (« Boule au ventre » traite le ventre et y renvoie désormais). Angle : ce qu'est le globus, pourquoi le stress l'accentue, ce que disent
  les études sur l'anxiété, tableau des repères (globus, reflux, nodule thyroïdien, douleur en avalant, voix enrouée, urgence respiratoire), durée,
  gestes, traitements ; signes d'alerte dès « L'essentiel » et l'introduction (médecin si avaler est difficile ou douloureux, grosseur du cou, perte
  de poids, voix enrouée ; 15/112 si grande difficulté à respirer ou à parler) ; guide sommeil avec pont honnête (« Il ne parle pas de la gorge »).
- **Sources** (11) : études vérifiées une par une dans PubMed (efetch par Firecrawl, résumés et affiliations) : Järvenpää 2018 (Université d'Helsinki),
  Aziz 2016 (critères de Rome IV, premier auteur à l'Université Queen Mary de Londres, coauteur au CHU de Bordeaux), Deary 1995 (Université d'Édimbourg ;
  1 158 femmes, 6 %), Harris 1996 (Université d'Édimbourg ; 50 patients et 33 témoins), Gale 2009 (centre d'épidémiologie de l'Université de Southampton ;
  4 240 anciens combattants, 6,4 % ; rapports de cotes présentés comme « environ 3,7 fois / 5 fois plus, selon le calcul des chercheurs »), Rowley 1995
  (Royal Victoria Eye and Ear Hospital, Dublin ; 74 patients, 55 % sans symptôme, aucun cancer), Khalil 2003 (hôpital Derriford, Plymouth ; 36 patients,
  « résultats initiaux » dit), Selleslagh 2014 (KU Leuven). Pages lues : NHS inform (globus, mise à jour du 24/06/2026 ; la page globus du NHS anglais
  n'existe plus, 404), NHS (signes de la gorge et de la voix à faire vérifier, page du cancer du larynx revue le 01/09/2025, citée pour sa liste et son
  rappel que ces signes ont souvent une autre cause), Ameli (nodule thyroïdien, 29/01/2025). Page Ameli du trouble panique lue mais non citée (elle ne
  parle pas de la gorge).
- **Style** : `controle_style_article.py` : OK, 0 alerte dès le 1er passage du script (un « Concrètement » repéré à la relecture et retiré juste avant).
  Relecture à la main : KU Leuven et non « Université catholique de Louvain » (deux universités différentes), « coordonné par » remplacé par l'affiliation
  du premier auteur, « épidémiologiste » remplacé par l'équipe, rapports de cotes non présentés comme des risques, colonnes du tableau ramenées aux
  sources (reflux « après les repas » et voix « au-delà d'un rhume » retirés), « Rarement » retiré de la question sur la thyroïde, un exemple ordinaire
  ajouté à la partie sur la durée.
- **Photo** : `fonds/unsplash-1wslP7zREv8.jpg` (Estefania Cortes, Unsplash, gratuite) : bas du visage d'une femme, la main sur le cou. 3 autres
  candidates refusées (pose de mode, portrait de studio, main sur la joue), motifs dans `photos_sources.json`. Empreinte 16×16 comparée à 794 images :
  la plus proche à 50/256 (sans rapport, vérifié à l'œil). Réservée au site, hors `fonds_themes.json`. `photos_attente/` vidé des 7 candidates du jour.
- **Liens** : depuis « Boule au ventre » (partie « Pour aller plus loin ») et la page thème « Stress et système nerveux » ; l'article renvoie vers
  « Mâchoire serrée et stress », « Calmer son système nerveux », « Boule au ventre », « Symptômes physiques du stress », le test et les ressources
  d'urgence. « Boule au ventre » reste OK au contrôle de style.
- **Vérifications** : titre 56 caractères, description 151, uniques sur 61 pages ; 0 lien interne cassé ; Nu (html5validator) : seulement
  `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 4.10 : 0 violation en clair et en sombre (3 pages) ; 320 px sans débordement. Publié
  (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage). IndexNow toujours impossible depuis la session : à demander dans la
  Search Console.
- **Épingles** : la seule épingle non publiée qui parle de gorge (« Stress : 3 gestes pour poser ta voix qui monte ») traite de la voix, pas du globus,
  et avance des conseils que l'article ne soutient pas : non reliée. 1 écrite : « Boule dans la gorge et stress : 4 gestes qui aident » (51 caractères,
  thème systemenerveux, 4 points courts, `description` 472 et `description_article` 489 caractères, corps 392 et 409, 8 hashtags, fins uniques, signes
  d'alerte dans le texte ; anti-doublons : pas de doublon). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens
  d'articles sur 14 jours, aucun pin relié sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (314 titres).
- **Sujets** : n° 26 et 27 faits ; 1 ajouté d'après les suggestions Google du 08/12 (n° 37 « anxiété anticipatoire » ; « nausée stress » écarté, trop
  proche de « Boule au ventre ») : 10 sujets restent « à écrire ». Plus aucun créneau de retard après ces deux articles.

### 09/12/2026 — Article « Tremblements et stress » (créneau du mercredi 09/12)

- **Article** : `/tremblements-stress/` (thème Stress et système nerveux), mot-clé « tremblements stress » (suggestions Google du 09/12 lues par Firecrawl :
  « tremblements stress, tremblements nerveux stress, tremblements mains stress, tremblements corps stress, stress tremblements intérieurs, tremblements
  stress post traumatique », « tremblement angoisse solution, angoisse tremblement intérieur, mains, jambes, froid, calmer tremblement angoisse ») ; aucun
  article ne vise ces recherches (« Symptômes physiques du stress » et « Angoisse le soir » ne citaient le tremblement qu'en passant). Angle : tremblement
  physiologique exagéré et adrénaline, effort mental, tremblements d'angoisse et de panique, tremblements intérieurs (peu étudiés, dit honnêtement), ce
  qui amplifie (café, fatigue, sevrage, médicaments, hypoglycémie), tableau des repères (stress, panique, hypoglycémie, hyperthyroïdie, Parkinson,
  tremblement essentiel, médicament, signes d'AVC), gestes, traitements ; signes d'alerte dès « L'essentiel » et l'introduction (médecin si le
  tremblement dure, s'aggrave, apparaît au repos ou d'un seul côté ; 15/112 avec visage qui tombe, bras qui faiblit, parole difficile) ; guide sommeil
  avec pont honnête (« Il ne parle pas des tremblements »).
- **Sources** (17) : études vérifiées une par une dans PubMed (efetch par Firecrawl, résumés et affiliations) : Baker et Baker 2012 (Université de
  Newcastle ; 8 volontaires, salbutamol et propranolol), Budini 2022 (Université de Graz ; 25 personnes, +29 % pendant le calcul mental), Budini 2022
  (Université de Graz ; 29 volontaires, aucun changement après 100 min de fatigue mentale), Noteboom 2001 (Université du Colorado à Boulder ; 29
  volontaires, décharges contre calcul), Milanov 2007 (hôpital neurologique universitaire de Sofia ; 120 patients, essai ouvert dit), Miller 1998
  (Université de Géorgie ; 3 mg/kg contre 1 mg/kg), Shulman 1996 (Université de Miami ; 44 % contre 6 %), Cochrane 2015 (Université Brown ; origine
  inconnue, pas de témoins, dit), Steenen 2016 (Université d'Amsterdam ; 8 essais, preuves insuffisantes). Pages lues : Ameli (tremblements : causes,
  consultation, traitement, 27/11/2024 ; trouble panique, 13/08/2024 ; hyperthyroïdie, 28/01/2026 ; hypoglycémie, 01/10/2024), NHS (tremblement, revu le
  14/11/2023 ; signes d'AVC, revu le 12/09/2024). Écartés : Shirlow 1985 et Wharrad 1985 (aucune affiliation dans PubMed), Tomczak 2014 (premier auteur
  hors université, résultat peu net), Growdon 2000 (affiliation américaine pour une étude menée avec Lausanne, ambiguë).
- **Style** : `controle_style_article.py` : OK, 0 alerte dès le 1er passage. Relecture à la main : phrases trop affirmatives ramenées à la source
  (« l'effet ne dure peut-être que le temps de l'effort », « dans aucun de ces troubles », décharges électriques sans « menace »), affirmation sans source
  retirée (« une main qui tremble se remarque moins qu'on ne le croit »), colonnes du tableau ramenées aux sources (hypoglycémie, hyperthyroïdie,
  tremblement essentiel), études racontées sur des moules différents (Miami et Amsterdam reformulées).
- **Photo** : `fonds/unsplash-bKJ8tdDEUuU.jpg` (Hassan Pasha, Unsplash, gratuite) : mains autour d'une tasse blanche, noir et blanc (rappel de la scène
  d'ouverture). 4 autres candidates refusées (texte sur un tee-shirt, mains âgées évoquant Parkinson, boîte de mouchoirs, mains jointes moins liées au
  sujet), motifs dans `photos_sources.json`. Empreinte 16×16 comparée à 722 images (fonds/, site/, images_etsy/) : la plus proche à 72/256. Réservée au
  site, hors `fonds_themes.json`. `photos_attente/` vidé des 5 candidates du jour.
- **Liens** : depuis « Symptômes physiques du stress » (partie « Sommeil, fatigue et autres signes »), « Palpitations et stress » (« Pour aller plus
  loin ») et la page thème ; l'article renvoie vers « Angoisse le soir », « À quelle heure arrêter le café », « Alcool et sommeil », « Respiration
  carrée », « Calmer son système nerveux », « Palpitations et stress », « Symptômes physiques du stress », le test et les ressources d'urgence.
  « Palpitations et stress » reste OK au contrôle de style ; « Symptômes physiques du stress » était déjà « à reprendre » avant cet ajout (2 alertes
  anciennes, liste du 09/11), à traiter un vendredi.
- **Vérifications** : titre 52 caractères, description 150, uniques sur 62 pages ; 0 lien interne cassé ; Nu (html5validator) : seulement
  `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 4.10 : 0 violation en clair et en sombre (4 pages) ; 320 px sans débordement. Publié
  (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage). IndexNow toujours impossible (proxy de la session et Composio
  refusés) : à demander dans la Search Console.
- **Épingles** : la seule épingle non publiée qui parle de tremblement de la voix (« Stress : 3 gestes pour poser ta voix qui monte ») ne traite pas
  des tremblements : non reliée ; « Tremblements après un stress » est déjà publiée. 1 écrite : « Mains qui tremblent : 4 gestes quand le stress monte »
  (52 caractères, thème systemenerveux, 4 points courts, `description` 474 et `description_article` 476 caractères, corps 389 et 391, 8 hashtags, fins
  uniques, signes d'alerte dans le texte ; anti-doublons : pas de doublon, angle distinct de l'épingle publiée sur les tremblements après un pic de
  stress). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur 14 jours, aucun pin relié sans
  `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (315 titres).
- **Sujets** : n° 28 fait ; 2 ajoutés d'après les suggestions Google du 09/12 (n° 38 « envie de pleurer stress », n° 39 « irritabilité stress fatigue ») :
  11 sujets restent « à écrire ». Aucun créneau de retard.

### 14/12/2026 — Article « Démangeaisons et stress » (rattrapage du créneau du jeudi 10/12)

- **Article** : `/demangeaisons-stress/` (thème Stress et système nerveux), mot-clé « démangeaisons stress » (suggestions Google du 14/12 lues par
  Firecrawl : « démangeaisons stress, angoisse, traitement », « stress démangeaisons cutanées, cuir chevelu, sans boutons, plaques rouges », « calmer
  démangeaisons stress », « démangeaison stress urticaire », « éruption cutanée stress », « eczema stress ») ; aucun article ne vise ces recherches
  (« Symptômes physiques du stress » ne parlait pas de la peau). Angle : anxiété comme cause reconnue de prurit, émotions et démangeaison, démangeaison
  « contagieuse », cercle démangeaison-grattage, urticaire et eczéma que le stress déclenche ou aggrave, tableau des repères (grattage d'anxiété,
  urticaire, eczéma, démangeaisons généralisées, médicament, grossesse, œdème de Quincke), gestes, approches psychologiques ; 15/112 dès « L'essentiel » et
  l'introduction (gonflement du visage, des lèvres ou de la langue, voix changée, gêne pour respirer) ; guide sommeil avec pont honnête (« Il ne parle pas
  de la peau »).
- **Sources** (16) : études vérifiées une par une dans PubMed (efetch par Firecrawl, résumés et affiliations) : Dalgard 2007 (hôpital universitaire
  d'Ullevål, Oslo ; 40 880 adultes invités, 15,6 % contre 10,9 %), van Laarhoven 2012 (Université Radboud de Nimègue ; films négatifs ou positifs,
  histamine), Holle 2012 (Université de Hull ; démangeaison contagieuse liée aux émotions négatives, pas à l'empathie), Dalgard 2020 (13 pays, première
  autrice à l'Université de Lund ; 3 530 patients), Konstantinou 2019 (hôpitaux militaires d'Athènes et de Thessalonique ; 25 études, près d'un patient
  sur trois, sens du lien inconnu), Chida 2007 (UCL ; 8 essais, conclusion jugée prématurée par les auteurs, dit), Evers 2009 (Université Radboud ; 91
  adultes, effets à un an), Schut 2026 (méta-analyse, Université de Giessen ; 20 essais dont 17 dans l'eczéma), Patel 2007 (Université Wake Forest ;
  démangeaisons nocturnes, mécanismes mal compris, dit). Pages lues : Ameli (prurit : définition et causes, que faire, consultation et traitement,
  16/04/2026 ; urticaire, 27/03/2026 ; eczéma atopique, 10/06/2026 ; œdème de Quincke, 11/03/2026), NHS (peau qui gratte, revue le 19/07/2023). Écarté :
  Schut 2016 (étudiants, pas de résumé dans PubMed).
- **Style** : `controle_style_article.py` : OK, 0 alerte dès le 1er passage. Relecture à la main : affirmations ramenées à la source (types de thérapies
  non cités par la méta-analyse de 2026 retirés, « souvent anxieux ou dépressif » retiré de l'urticaire chronique, « ça se calme quand tu penses à autre
  chose » retiré du tableau, « perte de poids » retirée de « Quand consulter ? » faute de source, rythme du corps la nuit au conditionnel), études
  racontées sur des moules différents.
- **Photo** : `fonds/unsplash-dNe6TyX_laM.jpg` (Towfiqu barbhuiya, Unsplash, gratuite) : homme en chemise bleue qui se gratte le dos de la main.
  3 autres candidates refusées (poignet serré, mains sur le ventre, mains âgées), motifs dans `photos_sources.json`. Empreinte 16×16 comparée à 723
  images (fonds/, site/, images_etsy/) : la plus proche à 58/256. Réservée au site, hors `fonds_themes.json`.
- **Liens** : depuis « Symptômes physiques du stress » (partie « Sommeil, fatigue et autres signes »), « Tremblements et stress » (« Pour aller plus
  loin ») et la page thème ; l'article renvoie vers « Respiration carrée », « Calmer son système nerveux », « Symptômes physiques du stress »,
  « Tremblements et stress », le test et les ressources d'urgence. « Tremblements et stress » reste OK au contrôle de style ; « Symptômes physiques du
  stress » garde ses 2 alertes anciennes (liste « à reprendre » du 09/11).
- **Vérifications** : titre 55 caractères, description 155, uniques sur 63 pages ; 0 lien interne cassé ; Nu (html5validator) : seulement
  `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 4.10 : 0 violation en clair et en sombre (3 pages) ; 320 px sans débordement. Publié
  (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage). IndexNow : appel GET tenté par Firecrawl (api.indexnow.org et
  bing.com), sans réponse lisible, donc non confirmé : à demander dans la Search Console.
- **Épingles** : aucune épingle non publiée ne traite des démangeaisons (« Stress et peau : le lien avec tes périodes les plus tendues » est déjà
  publiée). 1 écrite : « Démangeaisons et stress : 4 gestes pour ne pas gratter » (54 caractères, thème systemenerveux, 4 points courts, `description`
  463 et `description_article` 478 caractères, corps 380 et 395, 8 hashtags, fins uniques, 15 en cas de gonflement du visage ; anti-doublons : pas de
  doublon, angle « gestes » distinct de l'épingle publiée). `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens
  d'articles sur 14 jours, aucun pin relié sans `description_article` ; YAML valide. `verifier_banque.py` : 0 doublon (316 titres).
- **Sujets** : n° 29 fait. Créneaux restant en retard après cet article : 13/12 et 14/12.

### 14/12/2026 — Article « Cauchemars à répétition » (rattrapage du créneau du dimanche 13/12)

- **Article** : `/cauchemars-a-repetition/` (thème Mieux dormir), mot-clé « cauchemars à répétition » (suggestions Google du 14/12 : « cauchemars à
  répétition adulte, que faire, soigner, signification », « cauchemars adulte traitement, cause, que faire », « cauchemar stress, cauchemar fatigue
  stress, cauchemar ou rêve stressant chaque soir ») ; aucun article ne vise ces recherches (« Angoisse le soir » et « Hypervigilance » ne citaient les
  cauchemars qu'en passant). Angle : définition et fréquence, ce qui les entretient (stress, fatigue, insomnie, dépression, alcool, médicaments,
  autres troubles du sommeil, traumatisme), tableau cauchemar / terreur nocturne / paralysie du sommeil / crise d'angoisse nocturne / stress
  post-traumatique, réécriture du cauchemar (thérapie par répétition d'imagerie mentale) avec exemple, gestes du NHS, médicaments (prazosine discutée) ;
  3114 dès « L'essentiel » et l'introduction (idées noires), médecin ou psychologue en cas de traumatisme ; guide sommeil avec pont honnête (« ne traite
  pas les cauchemars eux-mêmes »).
- **Sources** (11) : études vérifiées une par une dans PubMed (efetch par Firecrawl) : Morgenthaler 2018 (prise de position de l'Académie américaine de
  médecine du sommeil, Mayo Clinic ; environ 4 % des adultes, seule thérapie « recommandée », 10 à 20 minutes par jour lu dans le texte intégral PMC),
  Sandman 2013 (Institut national de la santé et du bien-être, Helsinki, et Université de Turku ; 69 813 personnes, 3,5 % et 4,8 %), Sandman 2015 (mêmes
  affiliations ; 13 922 adultes, insomnie, épuisement, image de soi), Li 2010 (Université chinoise de Hong Kong ; 8 558 adultes, 5,1 %), Krakow 2001
  (Sleep & Human Health Institute, Albuquerque, affiliation exacte de PubMed ; 168 femmes, 3 séances), Hansen 2013 (méta-analyse, Université Goethe de
  Francfort ; ingrédient actif non tranché, dit), Lancee 2010 (Université d'Utrecht ; 399 personnes, travail personnel guidé), Raskind 2018 (Université
  de Washington et Veterans Affairs ; 304 vétérans, prazosine pas mieux que le placebo), Craske et Tsao 2005 (UCLA, résumé en une ligne dans le tableau,
  détaillé dans « Angoisse le soir », résumé relu). Pages lues : NHS (cauchemars et terreurs nocturnes, revue le 24/11/2025), Ameli (sommeil et santé
  mentale, 14/12/2026). La page cauchemars du NHS a changé d'adresse (`/conditions/night-terrors/`).
- **Style** : `controle_style_article.py` : OK, 0 alerte dès le 1er passage. Relecture à la main : « le premier grand essai » et « effets plus modestes
  qu'avec un thérapeute » retirés (non dits par les sources), « Mon soutien psy » retiré faute de source lue ce jour, « peur d'aller te coucher »
  retirée de « Quand consulter ? », phrase sur ce que « dit » un cauchemar retirée (affirmation sans source).
- **Photo** : `fonds/unsplash-L7JGC_bgWyU.jpg` (Ben Blennerhassett, Unsplash, gratuite) : femme assise sur son lit dans une chambre sombre, face à une
  fenêtre bleutée. 3 autres candidates refusées (homme endormi, dos nu trop suggestif, lit vide), motifs dans `photos_sources.json`. Empreinte 16×16 : la
  plus proche à 58/256. Réservée au site, hors `fonds_themes.json`. `photos_attente/` vidé des 8 candidates du jour.
- **Liens** : depuis « Angoisse le soir » (partie sur la crise nocturne), « Hypervigilance » (partie sur la peur de dormir) et la page thème ;
  l'article renvoie vers « Hypervigilance », « Angoisse le soir », « Routine du soir », « Respiration pour dormir », « Alcool et sommeil », « Réveil à
  4 h », « Ruminations le soir » et les ressources d'urgence. « Angoisse le soir » et « Hypervigilance » restent OK au contrôle de style.
- **Vérifications** : titre 57 caractères, description 151, uniques sur 64 pages ; 0 lien interne cassé ; Nu : seulement `fetchpriority` et `span`
  dans `summary` (page thème sans erreur) ; axe-core 4.10 : 0 violation en clair et en sombre (4 pages) ; 320 px sans débordement. Publié (gh-pages).
  Page en ligne vérifiée par Firecrawl (200, titre, image de partage). IndexNow non confirmé (voir l'article précédent) : à demander dans la Search Console.
- **Épingles** : aucune épingle non publiée ne traite des cauchemars (« Réveillé par un cauchemar : 3 étapes pour te rendormir » et « Rêves
  stressants : 3 raisons de leur retour » sont déjà publiées). 1 écrite : « Cauchemars à répétition : réécrire la fin en journée » (52 caractères,
  thème sommeil, 4 points courts, `description` 482 et `description_article` 497 caractères, corps 408 et 423, 8 hashtags, 3114 dans le texte,
  fins uniques ; anti-doublons : pas de doublon, angle « réécriture » distinct des deux épingles publiées). Harnais : bon lien dans tous les cas ; YAML
  valide. `verifier_banque.py` : 0 doublon (317 titres).
- **Sujets** : n° 30 fait ; 2 ajoutés d'après les suggestions Google du 14/12 (n° 40 « manque d'air angoisse », n° 41 « maux de tête stress que
  faire ») : 11 sujets restent « à écrire ». **Reste 1 créneau en retard : lundi 14/12** (règle : 2 articles au plus par exécution et par jour).
- **Constat à signaler** : depuis le 27/10 (« Moins mais mieux »), `pins.yml` ne publie que les formats illustrés (`FORMATS_ILLUSTRES`) ; les épingles
  écrites avec les articles depuis (sans champ `format`, comme les deux de ce jour) restent donc en banque tant qu'on ne leur fabrique pas d'image
  illustrée.

### 20/12/2026 — Article « Sursaut à l'endormissement » (créneau du dimanche 20/12)

- **Rattrapage** : la dernière exécution de cette tâche (14/12) laissait 1 créneau en retard (lundi 14/12), puis les créneaux des 15, 16 et 17/12
  n'ont pas eu d'article de cette tâche. Entre-temps, une autre session a publié 8 articles sommeil sur le site (`e6c36ba` du 17/12 : 3 articles ;
  `c12f585` du 18/12 : 5 guides), en ligne et reliés au maillage. Décision : ils comptent pour les 4 créneaux des 14 à 17/12 (le rythme de 5 par
  semaine est dépassé, et 4 articles de plus d'un coup sur des sujets sommeil voisins auraient surtout risqué la cannibalisation) ; un seul article
  ce soir, celui du jour. **0 créneau en retard.** Constat à signaler : ces 8 articles ne figurent pas dans ce journal, sont courts (533 à 960 mots,
  2 à 5 sources) et 7 sur 8 échouent au contrôle de style (`controle_style_article.py` : deux-points en série pour 5, « si tu » répété pour 1,
  presque aucune phrase courte pour 1 ; seul `impossible-dormir-lever-tot` passe) : à reprendre lors des journées d'amélioration.
- **Article** : `/sursaut-endormissement/` (thème Mieux dormir), mot-clé « sursaut endormissement » (suggestions Google du 20/12 : « sursaut
  endormissement adulte, cause, stress, cœur, soubresauts endormissement, pourquoi sursaut endormissement », « secousse hypnique danger, traitement,
  cœur, à répétition », « je sursaute en m'endormant ») ; aucune page ne visait ces recherches (« Hypervigilance » parle des sursauts de la journée).
  Angle : définition (myoclonie hypnique physiologique), fréquence et vécu, lien avec stress et anxiété sans causalité, déclencheurs supposés non
  prouvés, nicotine et antidépresseurs (cas isolés, dit), tableau sursaut / secousses amplifiées / jambes sans repos / mouvements périodiques / tête
  qui explose / crise nocturne, se rendormir sans guetter, médicaments (clonazépam réservé aux cas sévères, sur prescription), quand consulter ;
  guide sommeil avec pont honnête (« ne traite pas les secousses elles-mêmes »).
- **Sources** (10), vérifiées une par une dans PubMed (efetch par Firecrawl) ou sur la page officielle : Grünberger 2026 (Université de Salzbourg,
  PLOS Mental Health ; texte intégral lu : 194 adultes, 96 avec sursauts hebdomadaires, pourcentages de symptômes, 60-70 % et 10 % cités d'après la
  classification internationale, déclencheurs « jamais vérifiés de façon systématique »), Manuel MSD « Myoclonies » (mars 2026), Chokroverty 2013
  (JFK Medical Center et Seton Hall ; 10 personnes), Cuellar 2015 (Université d'Alabama), Kumar 2023 (hôpitaux universitaires indiens ; 4 cas),
  Houter 2026 (Vrije Universiteit Amsterdam et OLVG ; snus), Sharpless 2015 (Université d'État de Washington ; 211 étudiants, 18 %), Espie 2006
  (Université de Glasgow), Ameli jambes sans repos (17/04/2026), Baldelli et Provini 2021 (Université de Bologne). Chiffres retirés à la relecture
  car non lus dans les sources : « plusieurs soirs par semaine », « ça retombe en quelques minutes ».
- **Style** : `controle_style_article.py` : OK, 0 alerte (1 737 mots, 111 phrases) dès le 1er passage. Relecture à la main : « trois chercheuses »
  remplacé (genre non connu), « jamais pendant le sommeil profond » nuancé (« d'après les enregistrements publiés »), exemple « Karim » présenté comme
  exemple, une scène par partie.
- **Photo** : `fonds/unsplash-PdPfWNW_GTM.jpg` (Tatiana Rodriguez, Unsplash, gratuite) : personne recroquevillée sous une couette face à une baie
  vitrée, à la tombée du jour. 6 autres candidates refusées (torse nu, personne qui paraît jeune, bretelle visible, plein jour, matin, cadrage),
  motifs dans `photos_sources.json`, supprimées de `photos_attente/` (téléchargement par `photos.yml`). Empreinte 16×16 comparée à 727 images : la
  plus proche à 98/256. Réservée au site (liste `photos` et `sources` de `photos_utilisees_hors_historique.json`), hors `fonds_themes.json`.
  Remarque : `outils/photos_uniques.py` ne lit que la liste `photos` ; les photos d'articles récentes n'étaient inscrites que dans `sources`
  (protégées seulement parce qu'elles sont hors `fonds_themes.json`).
- **Liens** : depuis « Angoisse le soir » (partie crise nocturne), « Hypervigilance » (Pour aller plus loin) et la page thème (« Par où
  commencer ») ; l'article renvoie vers « Café », « Respiration pour dormir », « Palpitations », « Ruminations le soir », « Hypervigilance »,
  « Angoisse le soir » et les ressources d'urgence. Les deux articles modifiés restent OK au contrôle de style.
- **Vérifications** : titre 56 caractères, description 141, uniques sur 73 pages ; 0 lien interne cassé ; Nu (html5validator) : seulement
  `fetchpriority` et `span` dans `summary`, déjà connus ; axe-core 4.10 : 0 violation en clair et en sombre (4 pages) ; 320 px sans débordement.
  Publié (gh-pages), page en ligne vérifiée par Firecrawl (200, titre, image de partage). IndexNow : proxy de la session refusé, appel par Firecrawl
  en échec : à demander dans la Search Console.
- **Épingles** : aucune épingle non publiée ne traite du sujet (« Secousses à l'endormissement : pourquoi tu sursautes » est déjà publiée).
  1 écrite, angle « se rendormir » : « Sursaut en s'endormant : 4 gestes pour te rendormir » (51 caractères, thème sommeil, 4 points courts,
  `description` 472 et `description_article` 487 caractères, corps 392 et 407, 8 hashtags, fins uniques ; anti-doublons : pas de doublon).
  `ARTICLES_SITE` complété ; harnais : bon lien sans guide, avec guide, avec 20 liens d'articles sur 14 jours ; YAML valide. `verifier_banque.py` :
  0 doublon (318 titres). Comme les précédentes, elle n'a pas de `format` illustré et restera en banque tant qu'on ne lui fabrique pas d'image.
- **Sujets** : n° 31 fait ; 2 ajoutés d'après les suggestions Google du 20/12 (n° 42 « paralysie du sommeil cause », n° 43 « mains moites
  stress ») : 12 sujets restent « à écrire ».

### 01/01/2027 — Refonte du site : design personnel, titres et textes sans tics

Consignes de l'utilisateur : « les pages ne doivent pas faire ia enleve tout les pattern ia », « le design doit pas faire ia […] il doit etre personalisé », « rend le site plus beau sans faire ia », puis « je veux tout en ligne ».

- **Design** : bleu nuit (#16213D) et jaune lampe (#FFD166), polices Vollkorn (titres) et Atkinson Hyperlegible Next (texte), photos réelles en grand. Objet central de l'accueil : le réveil qu'on retourne contre le mur, tiré du vécu de l'auteur (`vecu-auteur.md`). Ne pas remettre : petites majuscules au-dessus des titres, mot coloré dans un titre, dégradés, halos, verre dépoli, ombres, cartes arrondies, pastilles, flèches dans les boutons, points médians.
- **Gabarits** : accueil, articles et pages partagent `style.css` + `menu.css` + `theme.css`, et l'en-tête vient de `entete_html()` (`construire.py`).
- **Titres** : 51 H1 réécrits avec des formes variées, 11 `titre_seo` revus d'après les volumes de recherche ; adresses inchangées.
- **Textes** : 52 articles conformes à `controle_style_article.py` ; phrase sur le guide retirée du corps de 28 articles (les deux encarts suffisent) ; liens ajoutés entre articles. Sources et appels de source identiques à la version précédente.
- **Images** : 2 photos d'articles et 5 aquarelles générées par IA retirées. Photos d'accueil et de la page formation réservées dans `photos_utilisees_hors_historique.json`.
- **Agenda du sommeil à imprimer** : `site/contenu/agenda/` (HTML + PDF, à régénérer avec Chromium si le HTML change).
- **Prix (37 €)** affiché sur `/la-formation/` et dans ses données structurées.
- **Numéro de téléphone** : l'utilisateur ne veut pas en afficher, ne pas le reproposer.
- Contrôle : 64 vues (16 pages, 2 thèmes, ordinateur et téléphone), 0 défaut axe WCAG 2.1 AA, 0 lien cassé.

### 01/01/2027, suite : vert forêt à la place du bleu nuit

Demande de l'utilisateur : « change la couleur du site et de la formation, j'aime pas bleu foncé », puis « choisis la couleur la plus adaptée pour le thème de mon site » et « optimise tout, change tout ». Choix : **vert forêt `#1D362D`** avec le même jaune de lampe `#FFD166` (essayés aussi : brun, bordeaux, tout clair). Ne pas remettre de bleu foncé, ni sur le site ni sur les pages systeme.io. Accent du mode clair `#23664B`, texte `#2B4238`. PDF de l'agenda et de la fiche respiration, image de partage, logo et favicon refaits dans la même couleur. axe : 64 vues, 0 défaut.

**PDF en vert (01/01/2027, « ok » de l'utilisateur)** : le guide gratuit « Quand le cerveau refuse de dormir » n'avait pas de source ; il est réécrit en HTML (18 pages au lieu de 28, mêmes exercices, texte plus grand, photos du site à la place des illustrations générées). Erreurs corrigées : renvois de page décalés d'une page, programme annoncé à 4 modules (il y en a 6), audio de 3 minutes. Ajouts : quand consulter, 3114, lien vers les audios gratuits et vers la page du programme. Plan anti-cortisol et 7 fiches : mêmes textes, couleurs et polices du site. Liens de l'e-mail 1, de la page du plan et des 29 leçons vérifiés.

**E-mails et paiement (01/01/2027, « ok » de l'utilisateur)** : les images générées et les schémas bleus des e-mails 1 à 10 sont remplacés par de vraies photos, deux schémas verts et une image des vraies fiches ; l'e-mail 7 n'a plus d'image, les 11 à 13 n'en avaient pas. Textes, délais et liens inchangés. Page de paiement : case obligatoire d'acceptation des CGV, bouton « Payer 37 € et accéder au programme ».
