"""Les scènes de « Recharge VE — parties HTML5/CSS3, JavaScript et SQL ».

Même grammaire que les autres capsules du site : **la méthode à gauche**,
**le code du corrigé à droite**, révélé ligne par ligne, et un panneau
« ce que ça produit » sous le code. Les extraits sont ceux des fichiers du
corrigé ChargeTN (index.html, reservation.html, style.css, controle.js et
partie2_corrige.sql), raccourcis quand une ligne dépasserait l'écran, sans
jamais changer le code montré.
"""
from __future__ import annotations

from PIL import ImageDraw

from theme import (
    FOND, FOND_PANNEAU, FOND_PANNEAU_2, BORDURE, TEXTE, TEXTE_2, TEXTE_3,
    ORANGE, AMBRE, VIOLET, VERT, BLEU, ROSE, ROUGE_BORD,
    police, melange, boite_arrondie,
)
import dessin as G
from dessin import (
    LARGEUR, HAUTEUR, MARGE, GAUCHE, DROITE, BANDE,
    PAPIER, ENCRE, ROUGE_STYLO, CODE_FOND,
    fond, panneau, papier, console,
)
import narration as N

TOTAL = len(N.ORDRE)
X = GAUCHE[0] + 24
Y0 = GAUCHE[1] + 70
CODE_X = DROITE[0] + 48
CODE_Y = DROITE[1] + 86


def _apparait(p, seuil, duree=0.10):
    if p <= seuil:
        return 0.0
    return max(0.0, min(1.0, (p - seuil) / max(0.01, duree)))


def _entete(d, cle):
    d.text((MARGE, 42), "CAPSULE · PROJET PRATIQUE · HTML5 · CSS3 · JAVASCRIPT · SQL",
           font=police(18, True), fill=ORANGE)
    d.text((MARGE, 72), "Recharge VE — correction des parties 1 à 3",
           font=police(40, True), fill=TEXTE)
    d.text((MARGE, 134), f"{N.numero(cle)} · {N.SECTIONS[cle]['titre']}",
           font=police(22), fill=TEXTE_2)
    x1 = LARGEUR - MARGE
    d.text((x1, 48), f"ÉTAPE {N.numero(cle)} / {TOTAL}", font=police(21, True),
           fill=TEXTE_2, anchor="ra")
    y = 172
    d.rounded_rectangle([MARGE, y, x1, y + 6], radius=3, fill=(26, 38, 58))
    d.rounded_rectangle([MARGE, y, MARGE + (x1 - MARGE) * N.numero(cle) / TOTAL, y + 6],
                        radius=3, fill=ORANGE)


def _bandeau(d, gauche, droite, couleur=AMBRE):
    boite_arrondie(d, BANDE, rayon=16, fond=FOND_PANNEAU_2,
                   bord=melange(BORDURE, ORANGE, 0.35), largeur_bord=2)
    d.text((BANDE[0] + 26, (BANDE[1] + BANDE[3]) / 2), gauche, font=police(19),
           fill=TEXTE_3, anchor="lm")
    d.text((BANDE[2] - 26, (BANDE[1] + BANDE[3]) / 2), droite,
           font=police(20, True), fill=couleur, anchor="rm")


DONNEES = {
    "ouverture": {
        "gauche_titre": "le programme",
        "droite_titre": "le projet ChargeTN — 30 points",
        "accent": AMBRE,
        "gauche": [
            ("titre", "Quatre parties, deux vidéos"),
            ("", "1 · HTML5/CSS3 — 7 points (cette vidéo)"),
            ("", "2 · JavaScript — 8 points (cette vidéo)"),
            ("", "3 · SQL — 5 points (cette vidéo)"),
            ("", "4 · PHP — 10 points (la vidéo suivante)"),
            ("note", "L'annexe de l'énoncé fait foi :"),
            ("", "fonctions autorisées, interdits (split,"),
            ("", "charAt, push, foreach, array_keys)."),
        ],
        "code": [
            "ChargeTN/",
            "  index.html        → accueil + recherche",
            "  reservation.html  → le formulaire (partie 1)",
            "  style.css         → float, couleurs (partie 1)",
            "  controle.js       → contrôles (partie 2)",
            "  recharge.sql      → la base fournie",
            "  partie 3 (SQL)    → compléter la base",
            "  partie 4 (PHP)    → vidéo suivante →",
            "",
            "ressources : recharge.sql, style.css (vide),",
            "             logo.png, dossier media/",
        ],
        "sortie": ["un site complet, corrigé partie par partie"],
        "bande": ("on commence par les fondations", "HTML, CSS, JavaScript, SQL"),
    },
    "html_index": {
        "gauche_titre": "à retenir",
        "droite_titre": "index.html — la charpente et le tableau",
        "accent": BLEU,
        "gauche": [
            ("titre", "La structure sémantique imposée"),
            ("", "· header : logo 60 px + titre #titre"),
            ("", "· nav : 4 liens de classe lien"),
            ("", "· main : deux sections, puis footer"),
            ("note", "Le tableau rapporte 1 point :"),
            ("", "colspan=3, deux rowspan=3,"),
            ("", "classe gris une ligne sur deux."),
            ("", "5 types de champs dans le formulaire."),
        ],
        "code": [
            "<header>",
            '  <img src="logo.png" alt="Logo ChargeTN" width="60">',
            '  <h1 id="titre">ChargeTN : recharge de VE</h1>',
            "</header>",
            "<nav>",
            '  <a class="lien" href="index.html">Accueil</a>',
            '  <a class="lien" href="liste.php">Bornes</a>',
            '  <a class="lien" href="reservation.html">Réserver</a>',
            '  <a class="lien" href="ajout.php">Nouvelle recharge</a>',
            "</nav>",
            "<main><section><h2>Tarifs de recharge</h2>",
            '<tr><th colspan="3">Tarifs (DT/kWh)</th></tr>',
            '<tr><td rowspan="3">Sans abonnement</td>',
            "    <td>Lente (AC)</td><td>0,35</td></tr>",
            '<tr class="gris"><td>Rapide (DC)</td><td>0,55</td></tr>',
        ],
        "sortie": ["l'accueil : tarifs + recherche de bornes"],
        "bande": ("la sémantique d'abord", "puis les fusions du tableau"),
    },
    "html_reservation": {
        "gauche_titre": "les pièges",
        "droite_titre": "reservation.html — le formulaire contrôlé par JS",
        "accent": VIOLET,
        "gauche": [
            ("titre", "Même charpente, nouveau contenu"),
            ("", "· form#fr, novalidate, onsubmit controler()"),
            ("", "· 2 fieldset + legend, label for partout"),
            ("note", "Les identifiants sont imposés :"),
            ("", "nom, email, tel, immat, ville, type,"),
            ("", "date, heure, energie, cgu, valider…"),
            ("", "Un id faux = un champ introuvable."),
        ],
        "code": [
            '<form id="fr" onsubmit="return controler()" novalidate>',
            "  <fieldset><legend>Conducteur</legend>",
            '    <label for="nom">Nom et prénom</label>',
            '    <input type="text" id="nom" required>',
            '    <input type="email" id="email" required>',
            '    <input type="tel" id="tel" required>',
            '    <input type="text" id="immat" required>',
            "  </fieldset>",
            "  <fieldset><legend>Recharge</legend>",
            '    <input type="text" id="ville" list="villes">',
            '    <select id="type" onchange="changerVideo(this.value)">',
            '    <input type="date" id="date" required>',
            '    <input type="time" id="heure" required>',
            '    <input type="number" id="energie" min="1" max="100">',
            "  </fieldset>",
            '  <input type="submit" id="valider" disabled>',
            '  <textarea id="erreurs" readonly></textarea>',
            '  <video id="video" src="media/lente.mp4" controls muted>',
        ],
        "sortie": ["le formulaire prêt à être contrôlé par controle.js"],
        "bande": ("novalidate : le navigateur se tait", "JavaScript contrôle"),
    },
    "css3": {
        "gauche_titre": "les contraintes",
        "droite_titre": "style.css — les règles qui rapportent",
        "accent": VERT,
        "gauche": [
            ("titre", "Écrire tout, dans les règles"),
            ("", "· couleurs en hexadécimal uniquement"),
            ("", "· balise, .classe, #identifiant : les 3 sélecteurs"),
            ("", "· float (pas de flex), .gris (pas de :nth-child)"),
            ("note", "Le survol doit rester visible"),
            ("", "en noir et blanc : soulignement + fond,"),
            ("", "transition de 0,3 s."),
            ("", "@media 600 px : tout repasse en colonne."),
        ],
        "code": [
            "body { font-family: Arial; background-color: #f2f8f5; }",
            "#titre { display: inline-block; font-size: 26px; }",
            "nav { overflow: hidden; background-color: #064e3b; }",
            ".lien {",
            "  float: left; padding: 8px 15px;",
            "  background-color: #ffffff; color: #064e3b;",
            "  transition: background-color 0.3s;",
            "}",
            "a:hover { text-decoration: underline;",
            "          background-color: #f4b400; }",
            "table { border-collapse: collapse; }",
            "table th { background-color: #0b6e4f; color: #ffffff; }",
            ".gris { background-color: #dddddd; }",
            "#gauche { float: left; width: 60%; }",
            "#droite { float: right; width: 37%; }",
            "footer { clear: both; }",
            "@media (max-width: 600px) { .lien { float: none; } }",
        ],
        "sortie": ["menu horizontal, vidéo à droite, mobile en colonne"],
        "bande": ("float + overflow : hidden", "le couple de la mise en page"),
    },
    "js_chaines": {
        "gauche_titre": "la méthode",
        "droite_titre": "controle.js — tableaux et chaînes (Q1 à Q3)",
        "accent": AMBRE,
        "gauche": [
            ("titre", "Des briques qui servent partout"),
            ("", "· tableaux avec [] — jamais push"),
            ("", "· l'indice du select choisit la ligne"),
            ("note", "L'annexe autorise : substring,"),
            ("", "indexOf, String.fromCharCode, trim…"),
            ("", "et interdit split et charAt."),
            ("", "Fonctions pures : paramètre → true/false."),
        ],
        "code": [
            'var jours = ["dimanche", "lundi", ...];',
            'var types = ["Lente (AC)", "Rapide (DC)", "..."];',
            "var tarifs = [0.35, 0.55, 0.75];",
            "var puissances = [22, 50, 150];",
            'var champs = ["nom", "email", "tel", "immat"];',
            "",
            'function estVide(ch) { return ch.trim() == ""; }',
            "function supprimerEspaces(ch) {",
            '  while (ch.indexOf(" ") != -1)',
            '    ch = ch.replace(" ", "");',
            "  return ch;",
            "}",
            "function construireChaine(debut, fin) {",
            '  var s = "";',
            "  for (var code = debut; code <= fin; code++)",
            "    s = s + String.fromCharCode(code);",
            "  return s;",
            "}",
            "// tousChiffres : chaque substring(i, i+1) ∈ chiffres",
        ],
        "sortie": ["construireChaine(48, 57) → \"0123456789\""],
        "bande": ("découper, tester, réutiliser", "jamais de split"),
    },
    "js_controles": {
        "gauche_titre": "la méthode",
        "droite_titre": "controle.js — les trois formats (Q4 à Q6)",
        "accent": ROSE,
        "gauche": [
            ("titre", "Découper, puis contrôler chaque morceau"),
            ("", "· téléphone : 8 chiffres, premier ∈ 2, 4, 5, 9"),
            ("", "· e-mail : positions de @ et du dernier point"),
            ("note", "L'immatriculation se découpe"),
            ("", "avec indexOf et lastIndexOf :"),
            ("", "numéro (1-3), TUN, ordre (1-4)."),
            ("", "Tests de l'énoncé : les vérifier un par un."),
        ],
        "code": [
            "function verifierTelephone(tel) {",
            "  tel = supprimerEspaces(tel);",
            "  if (tel.length != 8 || !tousChiffres(tel))",
            "    return false;",
            '  return "2459".indexOf(tel.substring(0, 1)) != -1;',
            "}",
            "function verifierEmail(mail) {",
            '  var a = mail.indexOf("@");',
            '  var p = mail.lastIndexOf(".");',
            '  if (mail.indexOf(" ") != -1) return false;',
            '  if (a < 1 || a != mail.lastIndexOf("@"))',
            "    return false;",
            "  if (p < a + 2) return false;",
            "  if (p > mail.length - 3) return false;",
            "  return true;",
            "}",
            "function verifierImmat(immat) {",
            '  var p1 = immat.indexOf(" ");   // premier espace',
            '  var p2 = immat.lastIndexOf(" "); // dernier',
            '  var serie = immat.substring(p1 + 1, p2);',
            '  return serie.toUpperCase() == "TUN" && ...;',
            "}",
        ],
        "sortie": ["\"98 123 456\" → vrai · \"12345678\" → faux"],
        "bande": ("des positions, pas des devinettes", "@ et . se mesurent"),
    },
    "js_dates": {
        "gauche_titre": "les pièges",
        "droite_titre": "controle.js — dates et calculs (Q7 à Q9)",
        "accent": BLEU,
        "gauche": [
            ("titre", "Les mois commencent à zéro"),
            ("", "· new Date(a, m - 1, j) : ne pas oublier - 1"),
            ("", "· une date inventée se démasque en la relisant"),
            ("note", "31 février → 3 mars :"),
            ("", "getFullYear / getMonth / getDate"),
            ("", "ne retombent pas sur les mêmes nombres."),
            ("", "Coût : round au centime · durée : ceil."),
        ],
        "code": [
            "function creerDate(valeur) {",
            "  var a = parseInt(valeur.substring(0, 4), 10);",
            "  var m = parseInt(valeur.substring(5, 7), 10);",
            "  var j = parseInt(valeur.substring(8, 10), 10);",
            "  var d = new Date(a, m - 1, j);",
            "  if (d.getFullYear() != a || d.getMonth() != m - 1",
            "      || d.getDate() != j)",
            "    return null;",
            "  return d;",
            "}",
            "function verifierDate(valeur) {",
            "  var e = ecartJours(creerDate(valeur));",
            "  return e >= 0 && e <= 30;",
            "}",
            "function calculerCout(energie, tarif) {",
            "  return Math.round(energie * tarif * 100) / 100;",
            "}",
            "function calculerDuree(energie, puissance) {",
            "  return Math.ceil(energie / puissance * 60);",
            "}",
        ],
        "sortie": ["30 kWh × 0,55 → 16.50 DT · ÷ 22 kW → 82 min"],
        "bande": ("construire, relire, comparer", "le trio des dates sûres"),
    },
    "js_page": {
        "gauche_titre": "les attributs autorisés",
        "droite_titre": "controle.js — la page réagit (Q10 et Q11)",
        "accent": VIOLET,
        "gauche": [
            ("titre", "Six attributs, pas un de plus"),
            ("", "value · checked · disabled · readOnly · src · muted"),
            ("", "· la case CGU arme le bouton Valider"),
            ("note", "controler() ne soumet jamais :"),
            ("", "il affiche les erreurs, ou le résumé,"),
            ("", "joue le son, verrouille, return false."),
            ("", "Erreurs rangées par erreurs[erreurs.length]."),
        ],
        "code": [
            "function activerBouton() {",
            '  document.getElementById("valider").disabled =',
            '    !document.getElementById("cgu").checked;',
            "}",
            "function changerVideo(k) {",
            '  document.getElementById("video").src = videos[k];',
            "}",
            "function controler() {",
            "  var erreurs = [];",
            '  var energie = parseFloat(...("energie").value);',
            '  if (!verifierEmail(email))',
            '    erreurs[erreurs.length] = "e-mail invalide";',
            "  // ... téléphone, immat, date, heure, énergie",
            '  afficherErreurs(erreurs, "erreurs");',
            "  if (erreurs.length > 0) {",
            '    jouerSon("media/erreur.wav");',
            "  } else {",
            '    ...("resume").value = "Réservation le ...";',
            '    jouerSon("media/ok.wav");',
            "    verrouiller(true);",
            "  }",
            "  return false;",
            "}",
        ],
        "sortie": ["« Réservation le lundi 30 novembre 2026 … 13.50 DT »"],
        "bande": ("tout se joue dans la page", "le formulaire ne part pas"),
    },
    "sql_ldd": {
        "gauche_titre": "à retenir",
        "droite_titre": "SQL — définir la table recharge (LDD)",
        "accent": VERT,
        "gauche": [
            ("titre", "Définir avant de manipuler"),
            ("", "· idrec : PRIMARY KEY AUTO_INCREMENT"),
            ("", "· idborne : FOREIGN KEY vers borne"),
            ("note", "etat arrive avec DEFAULT 'libre' :"),
            ("", "les 10 bornes existantes sont"),
            ("", "mises à jour d'un seul coup."),
            ("", "CHECK (kwh > 0) : le serveur refuse."),
        ],
        "code": [
            "USE recharge;",
            "",
            "-- Q1 : la table des recharges",
            "CREATE TABLE recharge (",
            "  idrec INT PRIMARY KEY AUTO_INCREMENT,",
            "  idborne INT,",
            "  immat VARCHAR(15) NOT NULL,",
            "  daterec DATE NOT NULL,",
            "  kwh DECIMAL(5,1),",
            "  FOREIGN KEY (idborne) REFERENCES borne(idborne)",
            ");",
            "",
            "-- Q2 : l'état des bornes",
            "ALTER TABLE borne ADD etat VARCHAR(15)",
            "  DEFAULT 'libre';",
            "",
            "-- Q3 : une énergie toujours positive",
            "ALTER TABLE recharge ADD CHECK (kwh > 0);",
        ],
        "sortie": ["la base complétée, prête pour la partie PHP"],
        "bande": ("créer, ajouter, contraindre", "l'ordre des questions compte"),
    },
    "sql_lmd": {
        "gauche_titre": "les pièges",
        "droite_titre": "SQL — manipuler et interroger (LMD)",
        "accent": AMBRE,
        "gauche": [
            ("titre", "WHERE ou HAVING ?"),
            ("", "· WHERE filtre les lignes, avant le groupe"),
            ("", "· HAVING filtre les groupes, après COUNT/SUM"),
            ("note", "NULL ne se compare pas :"),
            ("", "la recharge en cours (kwh NULL)"),
            ("", "survit au DELETE … kwh < 5."),
            ("", "Sans WHERE, UPDATE touche tout."),
        ],
        "code": [
            "-- Q4 : les 7 recharges (la dernière : en cours)",
            "INSERT INTO recharge(idborne, immat, daterec, kwh)",
            "VALUES (1, '123 TUN 4567', '2026-11-18', 12.5),",
            "       (3, '234 TUN 8910', '2026-11-19', 35.0),",
            "       (6, '567 TUN 5566', '2026-11-26', NULL);",
            "",
            "-- Q5 : Sfax passe hors service",
            "UPDATE borne SET etat = 'hors service'",
            "WHERE ville = 'Sfax';",
            "",
            "-- Q6 : les toutes petites recharges",
            "DELETE FROM recharge WHERE kwh < 5;",
            "",
            "-- Q7 : les bornes utilisées plus d'une fois",
            "SELECT nomborne, COUNT(*), SUM(kwh)",
            "FROM borne b, recharge r",
            "WHERE b.idborne = r.idborne",
            "GROUP BY b.idborne, nomborne",
            "HAVING COUNT(*) > 1;",
        ],
        "sortie": ["Aéroport Tunis-Carthage : 2 · 63,4 — A1 Sousse : 2 · 97,0"],
        "bande": ("jointure + GROUP BY + HAVING", "le trio de la synthèse"),
    },
    "bilan": {
        "gauche_titre": "à emporter",
        "droite_titre": "les réflexes des trois parties",
        "accent": ORANGE,
        "gauche": [
            ("titre", "Ce qui rapporte des points"),
            ("", "· HTML : sémantique + identifiants exacts"),
            ("", "· CSS : float, .gris, hexadécimal"),
            ("", "· JS : découper, tester, réutiliser"),
            ("note", "Relisez l'annexe avant d'écrire :"),
            ("", "elle dit ce qui est autorisé."),
            ("", "Vérifiez chaque test publié du sujet."),
        ],
        "code": [
            "Partie 1 (7)  : header/nav/main/footer,",
            "                colspan, rowspan, .gris, float",
            "Partie 2 (8)  : substring, indexOf, fromCharCode",
            "                new Date, getMonth, getYear",
            "                value, checked, disabled, src",
            "Partie 3 (5)  : CREATE, ALTER, CHECK",
            "                INSERT, UPDATE, DELETE",
            "                jointure, GROUP BY, HAVING",
            "",
            "Partie 4 (10) : PHP — la vidéo suivante →",
            "  connexion.php, ajout.php,",
            "  liste.php, detail.php",
        ],
        "sortie": ["la suite : les quatre pages PHP du corrigé"],
        "bande": ("vous trouverez la partie PHP", "dans la vidéo suivante"),
    },
}


def _gauche(d, spec, p):
    panneau(d, GAUCHE, spec["gauche_titre"], accent=melange(BORDURE, spec["accent"], 0.55))
    papier(d, [GAUCHE[0] + 16, GAUCHE[1] + 56, GAUCHE[2] - 16, GAUCHE[3] - 16])
    y = Y0
    total = len(spec["gauche"])
    for i, (genre, texte) in enumerate(spec["gauche"]):
        seuil = 0.04 + 0.72 * i / max(1, total)
        k = _apparait(p, seuil, 0.10)
        if k <= 0:
            continue
        if genre == "titre":
            d.text((X, y), texte, font=police(23, True),
                   fill=melange(PAPIER, spec["accent"], k), anchor="la")
            y += 48
        elif genre == "note":
            d.text((X, y), texte, font=police(20, True),
                   fill=melange(PAPIER, ROUGE_STYLO, k), anchor="la")
            y += 40
        else:
            d.text((X, y), texte, font=police(19),
                   fill=melange(PAPIER, ENCRE, k), anchor="la")
            y += 38


def _code(d, spec, p):
    panneau(d, DROITE, spec["droite_titre"], accent=melange(BORDURE, spec["accent"], 0.55))
    console(d, [DROITE[0] + 16, DROITE[1] + 56, DROITE[2] - 16, 700])
    lignes = spec["code"]
    y = CODE_Y + 22
    if len(lignes) > 1:
        pas_y = min(30, (684 - y) / (len(lignes) - 1))
    else:
        pas_y = 30
    taille = 19 if pas_y >= 28 else 18 if pas_y >= 25 else 17 if pas_y >= 22 else 16
    for i, ligne in enumerate(lignes):
        seuil = 0.05 + 0.70 * i / max(1, len(lignes))
        k = _apparait(p, seuil, 0.07)
        if k <= 0:
            break
        actuel = p < seuil + 0.10
        if actuel and ligne.strip():
            boite_arrondie(d, [DROITE[0] + 28, y - pas_y / 2 + 2, DROITE[2] - 28, y + pas_y / 2 - 2],
                           rayon=7, fond=melange(CODE_FOND, spec["accent"], 0.16),
                           bord=melange(CODE_FOND, spec["accent"], 0.35), largeur_bord=1)
        couleur = VERT if ligne.strip().startswith(("//", "#", "--")) else TEXTE
        if ligne.strip().startswith(("<", "?>")):
            couleur = AMBRE
        visible = ligne[:max(1, int(len(ligne) * k + 0.999))] if ligne else ""
        d.text((CODE_X - 8, y), str(i + 1), font=police(taille - 4, True, mono=True),
               fill=melange(CODE_FOND, TEXTE_3, 0.8 * k), anchor="rm")
        d.text((CODE_X + 14, y), visible, font=police(taille, False, mono=True),
               fill=melange(CODE_FOND, couleur, k), anchor="lm")
        y += pas_y


def _sortie(d, spec, p):
    if p < 0.62:
        return
    k = _apparait(p, 0.62, 0.16)
    box = [DROITE[0] + 16, 716, DROITE[2] - 16, DROITE[3] - 16]
    boite_arrondie(d, box, rayon=14, fond=(8, 14, 22),
                   bord=melange(BORDURE, BLEU, 0.55 * k), largeur_bord=2)
    d.text((box[0] + 18, box[1] + 14), "ce que ça produit", font=police(15, True),
           fill=melange(CODE_FOND, BLEU, 0.9 * k), anchor="la")
    y = box[1] + 50
    for ligne in spec["sortie"]:
        d.text((box[0] + 22, y), ligne, font=police(18, True, mono=True),
               fill=melange(CODE_FOND, TEXTE_2, 0.95 * k), anchor="lm")
        y += 29


def dessiner(d: ImageDraw.ImageDraw, cle: str, p: float, t: float):
    fond(d, t)
    _entete(d, cle)
    spec = DONNEES[cle]
    _gauche(d, spec, p)
    _code(d, spec, p)
    _sortie(d, spec, p)
    gauche, droite = spec["bande"]
    _bandeau(d, gauche, droite, spec["accent"])


SCENES = {cle: dessiner for cle in N.ORDRE}
assert list(DONNEES) == N.ORDRE, "une scène par section, dans le même ordre"
