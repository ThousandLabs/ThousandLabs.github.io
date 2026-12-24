# Carte du code — site Thousand Labs

Site : https://thousandlabs.github.io/ — Dépôt : https://github.com/ThousandLabs/ThousandLabs.github.io

« Le site » désigne en général la carte (l'archipel), dans `carte/`. Chercher le repère avec `grep -n`, avec `cut -c1-200` : certaines lignes sont énormes.

| Sujet | Fichier › repère |
|---|---|
| Accueil classique | `index.html` › `class="badge"` (mise à la une), `card-links` (boutons) |
| Îles : textes, prix, boutons | `carte/index.html` › `const ILES`, ordre de visite : `const ORDRE` |
| Fiche d'une île | `carte/index.html` › `function montrer` |
| Boutons par besoin | `carte/index.html` › `id="besoins"` |
| ScoreUp, Grand Line, écrans à faire défiler | `carte/index.html` › `id="etudes"`, `class="ecrans"` ; images : `carte/ecrans/` (507 x 1040, webp) |
| Quiz et défi | `carte/index.html` › `const QUIZ`, `function question`, `function note`, `defi=` |
| Boutons Partager | `carte/index.html` › `const PARTS`, attribut `data-pa` |
| YouTube sans publicité, packs | `carte/index.html` › `id="sans-pub"` |
| Tone Dial, aperçu sonore | `carte/index.html` › `id="tone-dial"`, `async function lire` |
| Budget Flow, Power Log, Nexus Track | `carte/index.html` › `$("la")` (textes dans `ILES`) |
| Achat en 3 étapes | `carte/index.html` › `id="acheter"` |
| Relief et rendu 3D | `carte/index.html` › `function relief`, `function batir`, `function dessiner` |
| Île ScoreUp (campus) | `carte/campus/`, sources dans `sources/ile-campus/` |
| Mesure des visites et des clics | `mesure.js` › `function nom` ; nommer un bouton : `data-m="..."` |
| QR code des classes | `qr/index.html` |
| Brochures des packs | `brochures/services.js`, puis `node build.js` |

## À chaque changement visible

1. Un prix ou une durée d'essai figure à plusieurs endroits : `ILES`, la section de l'appli, `PARTS`, `id="acheter"`, `index.html`, `README.md`.
2. « Qui sommes-nous » doit rester identique sur l'accueil et la carte.
3. Refaire l'écran concerné dans `carte/ecrans/` si l'appli a changé d'apparence.

## Pièges connus

- Les prix contiennent des espaces insécables : une recherche avec des espaces simples ne les trouve pas.
- Garder les ancres `#etudes`, `#quiz`, `#sans-pub`, `#tone-dial` et `#liste` : l'accueil et les liens partagés y mènent.
- Vouvoiement partout ; seul le message « Défier un ami » tutoie, car il part d'un ami.

## Publication

Tout envoi sur `main` met le site en ligne (GitHub Pages), sans compilation ni cache à renouveler.
