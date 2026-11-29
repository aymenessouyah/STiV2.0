# Recharge Véhicule électrique — parties HTML5/CSS3, JavaScript et SQL (vidéo)

Capsule de correction du projet pratique « Recharge Véhicule électrique »
(Similaire Bac Pratique, Lycée Rafèha, 4ᵉ SI, sujet v710 : 6 h, 30 points).
Elle corrige en détail les **trois premières parties** et annonce la partie
PHP, corrigée par la capsule `capsule-recharge-php` (« les quatre pages PHP
du corrigé », 11:06) :

* **à gauche la méthode** — les gestes, les rappels et les pièges ;
* **à droite le code du corrigé** — révélé ligne par ligne, avec ce qu'il produit.

## La trame : onze sections, une voix

| # | Section | Ce qui est dit | Ce qui est montré |
| --- | --- | --- | --- |
| 1 | `ouverture` | les 4 parties /30, le rôle de l'annexe, les interdits | l'arborescence ChargeTN |
| 2 | `html_index` | sémantique, tableau colspan/rowspan, formulaire de recherche | `index.html` |
| 3 | `html_reservation` | fieldset/legend, identifiants imposés, multimédia | `reservation.html` |
| 4 | `css3` | hexadécimal, float, `.gris`, `:hover`/`:focus`, `@media` | `style.css` |
| 5 | `js_chaines` | tableaux `[]`, chaînes (Q1-3), l'annexe à l'appui | `controle.js` |
| 6 | `js_controles` | téléphone, e-mail, immatriculation (Q4-6) | `controle.js` |
| 7 | `js_dates` | dates, heure, coût, durée (Q7-9) | `controle.js` |
| 8 | `js_page` | attributs autorisés, `controler()` (Q10-11) | `controle.js` |
| 9 | `sql_ldd` | CREATE TABLE, ALTER, CHECK (Q1-3) | `partie2_corrige.sql` |
| 10 | `sql_lmd` | INSERT, UPDATE, DELETE, GROUP BY/HAVING (Q4-7) | `partie2_corrige.sql` |
| 11 | `bilan` | les réflexes des 3 parties, puis : « Vous trouverez la suite de la correction de la partie PHP dans la vidéo suivante. » | le sommaire |

## La chaîne de fabrication

```
narration.py   les onze textes (≤ 1500 caractères par section)
    ↓  generate_speech → voix/<section>.mp3   (même voix que les capsules du sujet)
montage.py     voix-off.wav + calage.json + sous-titres.vtt
    ↓
scenes.py      une scène par section, dessinées par dessin.py
render.py      capsule-recharge-projet.mp4 (1920×1080, 30 i/s, H.264 + AAC mono)
    ↓
integrer.py    assets/videos/capsule-correction-recharge-projet-v712.mp4
               assets/subtitles/RechargeProjet-fr-v712.vtt
               + chapitres de protection.js
```

Commandes :

```bash
python3 outils/rechargeprojet/montage.py
python3 outils/rechargeprojet/render.py --durees outils/rechargeprojet/calage.json --plan
python3 outils/rechargeprojet/render.py --durees outils/rechargeprojet/calage.json --images /tmp/f
python3 outils/rechargeprojet/render.py --durees outils/rechargeprojet/calage.json \
        --audio outils/rechargeprojet/voix-off.wav \
        --sortie outils/rechargeprojet/capsule-recharge-projet.mp4
python3 outils/rechargeprojet/integrer.py
```

## Les conventions

* **La version est dans le nom des fichiers** (`v712`) : le service worker
  sert `.mp4` et `.vtt` en « cache d'abord ». Changer `VERSION_MEDIA` dans
  `integrer.py` à chaque refonte.
* **La voix est française** : les identifiants JavaScript/SQL sont transcrits
  dans `narration.texte_parle()` (« seubstringue », « guète élément baïe
  aïe di »…), tandis que les sous-titres gardent le nom exact du code.
* **Le corrigé fait foi** : les extraits des scènes sont ceux des fichiers
  déposés par l'enseignant (`corrige/site/*`, `corrige/partie2_corrige.sql`),
  raccourcis seulement quand une ligne dépasserait l'écran.
* **L'annexe de l'énoncé** (fonctions autorisées et interdites) est citée
  dans l'ouverture, la section chaînes et le bilan.
