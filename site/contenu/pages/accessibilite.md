---
titre: Déclaration d'accessibilité
titre_seo: Accessibilité : déclaration et résultats des tests du site
description: Accessibilité de Clarté Mentale : site partiellement conforme au RGAA (97 %), résultats de l'audit du 10 octobre 2026, contenus non accessibles et contact.
---
Clarté Mentale s'engage à rendre le site www.contactapaisement-mental.fr accessible à tous, y compris aux personnes qui naviguent au clavier, avec un lecteur d'écran ou avec un grand zoom. C'est une démarche volontaire, qui suit le référentiel général d'amélioration de l'accessibilité (RGAA) et les règles internationales WCAG 2.1.

Cette déclaration s'applique au site www.contactapaisement-mental.fr.

## État de conformité

Le site www.contactapaisement-mental.fr est **partiellement conforme** avec le RGAA version 4.1 : un audit interne des 106 critères donne un taux de conformité de **97 %**.

Cet audit a été fait le 10 octobre 2026 par l'éditeur du site lui-même, pas par un auditeur indépendant. **Il portait sur l'ancienne version du site.** Le design a changé le 1er janvier 2027 : depuis, seul le test automatique a été refait, et l'audit complet reste à refaire. Aucun défaut n'y a été constaté sur les critères applicables ; les 2 critères comptés non conformes sont ceux qui demandent un test avec un vrai lecteur d'écran, pas encore fait.

## Résultats des tests

### Depuis la refonte du 1er janvier 2027

Le test automatique axe-core (règles WCAG 2.1, niveaux A et AA) a été passé sur 16 pages, en mode clair et en mode sombre, sur ordinateur et sur téléphone de 360 pixels de large. Il n'a relevé aucune erreur sur ces 64 analyses, et aucune page ne défile horizontalement. Un outil automatique ne repère qu'une partie des problèmes.

### Audit du 10 octobre 2026, sur l'ancienne version

L'audit interne révèle que :

- 70 critères sont respectés, 2 ne sont pas encore vérifiés (comptés non conformes) et 34 ne s'appliquent pas à ce site, sur les 106 critères du RGAA ;
- le taux de conformité est de 97 % (70 critères respectés sur 72 applicables).

| Vérification | Résultat |
|---|---|
| Test automatique axe-core (règles WCAG 2.1, niveaux A et AA) : 31 pages, mode clair et mode sombre, téléphone et ordinateur | Aucune erreur sur 124 analyses ; un outil automatique ne repère qu'une partie des problèmes |
| Validation du code HTML (validateur du W3C) | Aucune erreur sur les 33 pages |
| Contraste des textes | Mesuré au pixel sur 16 694 lignes de texte de 15 pages : au moins 4,5:1 partout (3:1 pour les grands titres), dans les deux modes |
| Contraste des éléments d'interface | Contour du focus 9,4:1 en mode sombre et 5,7:1 en mode clair ; bordures des champs 3,4:1 au moins |
| Navigation au clavier | Lien « Aller au contenu » sur chaque page, contour visible sur chaque élément atteint, aucun piège, menu mobile fermé par la touche Échap |
| Structure | Un seul titre principal par page, intertitres sans saut de niveau, zones de page balisées, listes et citations balisées, passages en anglais signalés |
| Zoom, petits écrans et espacement | Aucun défilement horizontal à 320 pixels de large, au zoom 200 % ni en paysage ; aucun texte coupé quand on augmente l'espacement des lettres, des mots et des lignes |
| Tableaux | En-têtes de colonnes et de lignes déclarés ; sur téléphone, chaque cellule affiche l'intitulé de sa colonne |
| Animations | Animations réduites quand l'appareil le demande. L'ancienne animation de l'accueil a été retirée en janvier 2027 : le réveil ne bouge que si on le touche |
| Test de stress et d'anxiété | Réponses sous forme de boutons qui annoncent leur état ; le focus passe sur chaque nouvelle question ; version papier quand JavaScript est désactivé |
| Journal d'humeur et minuteur de respiration | Choix qui annoncent leur état (avec une coche visible), champs obligatoires indiqués par écrit, message d'erreur qui dit ce qui manque, confirmation avant de remplacer ou d'effacer des notes ; sons du minuteur facultatifs, l'étape restant écrite à l'écran |
| Audios de respiration | Sans parole ; une transcription sous chaque audio décrit tout son déroulé |

## Contenus non accessibles

### Non-conformités

- **Restitution par les lecteurs d'écran non encore vérifiée** (critères 7.1 et 7.5) : le test, le minuteur, le journal et le menu ont été vérifiés dans l'arbre d'accessibilité du navigateur (noms, rôles, états, messages de statut), mais pas encore avec NVDA, VoiceOver ou TalkBack. Ces deux critères restent comptés non conformes tant que ce test n'est pas fait.

### Contenus non soumis à l'obligation d'accessibilité

- **Documents cités en source** : certaines sources des articles sont des documents PDF publiés par d'autres organismes (Haute Autorité de santé, Institut national du sommeil et de la vigilance…) ; leur accessibilité ne dépend pas de ce site.

### Hors de ce site

- **Pages hébergées par systeme.io** : l'inscription au guide gratuit et la page de paiement du programme sont fournies par ce service ; leur accessibilité n'a pas été vérifiée.
- **Guide gratuit en PDF** : envoyé par e-mail, il n'a pas encore été vérifié (ordre de lecture, balisage). Si tu ne peux pas le lire, écris-moi : je t'enverrai son contenu sous une autre forme.

## Établissement de cette déclaration

Cette déclaration a été établie le 10 octobre 2026 et mise à jour le 1er janvier 2027.

| Élément | Détail |
|---|---|
| Technologies utilisées | HTML, CSS, JavaScript |
| Environnement de test | Chromium (le moteur de Google Chrome) : ordinateur de 1 280 pixels de large, téléphone de 390 et 320 pixels, mode clair et mode sombre. Pas encore de test avec Firefox, Safari ni avec un lecteur d'écran |
| Outils | axe-core (test automatique), validateur HTML du W3C, mesure des contrastes au pixel, parcours au clavier, arbre d'accessibilité du navigateur, vérifications manuelles critère par critère |
| Pages de l'échantillon | Accueil, tous les articles, articles « Nerf vague » et « Alimentation anti-stress », page thème « Mieux dormir », test de stress et d'anxiété, exercices de respiration, respiration guidée, journal d'humeur, recherche, glossaire, questions fréquentes, ressources d'urgence, la formation, guide gratuit, À propos, mentions légales, accessibilité |

## Lire ou écouter avec un autre support

Le [premier exercice de la formation](/la-formation/#soir-1) existe aussi en version texte, sous la vidéo. Les [audios de respiration](/respiration-guidee/) sont téléchargeables et leur rythme est expliqué sur la page. Pour un support à imprimer, la [fiche A4](/fiche-respiration/) est disponible séparément. Ces formats ne modifient pas les résultats de l’audit d’accessibilité de cette page.

## Retour d'information et contact

Si tu n'arrives pas à accéder à un contenu ou à un service du site, écris à [yavo88@hotmail.com](mailto:yavo88@hotmail.com) : je t'oriente vers une solution, ou je t'envoie le contenu sous une autre forme.

## Voie de recours

Si tu m'as signalé un défaut d'accessibilité qui t'empêche d'accéder à un contenu ou à un service, et que tu n'as pas obtenu de réponse satisfaisante, tu peux saisir le [Défenseur des droits](https://www.defenseurdesdroits.fr/).
