# Thousand Labs

Site officiel : **https://thousandlabs.github.io/**

Page d'accueil de Thousand Labs. Dès l'arrivée, le visiteur choisit entre « Nos applications » (ScoreUp mis en avant) et « Nos services ». La section « Qui sommes-nous » présente l'équipe ; elle figure aussi sur la carte, et les deux textes doivent rester identiques.

Nos applis (prix affichés sur chaque carte, essai gratuit de 72 h à 5 jours selon l'appli) :

- [ScoreUp](https://thousandlabs.github.io/ScoreUp/) : révisions (82 séries, 21 ateliers d'exercices corrigés, examen blanc) ; offre Examens 2 000 F pour 1 mois, à vie 5 000 F
- [Grand Line](https://thousandlabs.github.io/Grand-Line/) : apprentissage de l'anglais du niveau A1 au C2 (3 000 F)
- [Budget Flow](https://thousandlabs.github.io/Budget-Flow/) : finances personnelles et petits projets
- [Nexus Track](https://thousandlabs.github.io/Nexus-Track/) : suivi des ventes et répartition des gains
- [Power Log](https://thousandlabs.github.io/Power-Log/) : consommation d'électricité Woyofal / Senelec
- [Tone Dial](https://github.com/ThousandLabs/Tone-Dial) : lecteur de musique Android hors ligne et sans publicité (essai gratuit 72 h, puis 1 000 F)

Et nos services de configuration de téléphone ([section Nos services](https://thousandlabs.github.io/#services)) :

- Pack Nika : YouTube sans pub, Duolingo à énergie illimitée et blocage des pubs sur Android (5 000 FCFA), brochure `Pack-Nika.pdf`
- Pack Lite : YouTube sans pub, Duolingo en version web (sans pub, 5 cœurs) et blocage des pubs sur iPhone (5 000 FCFA), brochure `Pack-Lite.pdf`

Les brochures des services se génèrent depuis `brochures/` : contenu dans `services.js`, puis `node build.js` (Playwright et police Inter).

`thousand-labs-qr.png` : QR code qui mène à la page d'accueil.

[thousandlabs.github.io/qr](https://thousandlabs.github.io/qr/) : page qui affiche en grand un QR code menant à la carte ([thousandlabs.github.io/carte](https://thousandlabs.github.io/carte/)), à ouvrir sur les tableaux interactifs des classes pour que les élèves le scannent.

Sous l'archipel, la carte présente dans l'ordre : ScoreUp (priorité) avec de vrais écrans et un quiz de 5 questions, Grand Line avec ses écrans, « YouTube sans publicité » (démonstration avant / après, Pack Nika et Pack Lite, le pack adapté à l'appareil du visiteur en premier), Tone Dial (aperçu à écouter, `carte/beethoven-5.mp3` : 5e symphonie de Beethoven, œuvre du domaine public, arrangement original Thousand Labs réalisé avec la banque de sons FluidR3 GM), puis Budget Flow, Power Log et Nexus Track, et enfin l'achat en 3 étapes. Chaque offre n'y apparaît qu'une fois. `carte/apercu.jpg` est l'image affichée quand on partage le lien.

Le quiz reprend des questions du catalogue de ScoreUp. « Défier un ami » envoie un lien `carte/?defi=droit-16#quiz` (matière et note), sans aucune donnée personnelle. Les écrans sont dans `carte/ecrans/` : à refaire si ScoreUp ou Grand Line changent beaucoup d'apparence.

L'île ScoreUp de la carte (le campus) est modélisée dans Blender, lumière calculée d'avance : fichiers dans `carte/campus/`, chargés après l'ouverture de la page (environ 1,5 Mo), scripts dans `sources/ile-campus/` (`cuire.py`, puis `emballe.py`). Son relief simplifié, `CAMPUS` dans `carte/index.html`, sert en attendant et si le chargement échoue. Les six autres îles sont calculées sur l'appareil (`relief`), avec leurs arbres, maisons et voiliers (`garnir`, `maison`, `voilier`, `pylone`).

`mesure.js` : compte les visites et les boutons touchés sur l'accueil et la carte (identifiant tiré au hasard, sans nom ni numéro). Les chiffres se lisent dans Thousand Admin, Statistiques, onglet Site.
