"""Texte de la voix off de « Recharge VE — parties HTML5/CSS3, JavaScript et SQL ».

Capsule de correction du projet pratique « Recharge Véhicule électrique »
(Similaire Bac Pratique, Lycée Rafèha, 4ᵉ SI) : elle corrige en détail les
trois premières parties du nouveau sujet — HTML5/CSS3 (7 points), JavaScript
(8 points) et SQL (5 points) — et se termine en annonçant la partie PHP,
corrigée dans la capsule suivante (« les quatre pages PHP du corrigé »).

Même formule que la capsule PHP du même sujet : la méthode à gauche, le code
du corrigé à droite, révélé ligne par ligne, avec des rappels dans chaque
partie et la mention de l'annexe de l'énoncé. Chaque section reste sous la
limite d'un clip de synthèse vocale (1 500 caractères).
"""
from __future__ import annotations

# L'ordre de lecture ; il sert aussi à numéroter les chapitres.
ORDRE = [
    "ouverture", "html_index", "html_reservation", "css3",
    "js_chaines", "js_controles", "js_dates", "js_page",
    "sql_ldd", "sql_lmd", "bilan",
]

SECTIONS = {
    "ouverture": {
        "titre": "Bienvenue — le projet ChargeTN, ses quatre parties, son annexe",
        "fichier": "ChargeTN",
        "segments": [("ouverture", [
            "Bienvenue dans STI Version 2.0.",
            "Aujourd'hui, nous corrigeons le nouveau projet pratique Recharge Véhicule électrique, le site ChargeTN.",
            "Le sujet compte quatre parties, sur trente points : HTML5 et CSS3 pour sept points, JavaScript pour huit, SQL pour cinq, PHP pour dix.",
            "Cette vidéo corrige en détail les trois premières parties : les deux pages HTML, la feuille de style, le fichier controle.js et les sept requêtes SQL.",
            "La partie PHP, elle, est corrigée dans la vidéo suivante, celle des quatre pages PHP du corrigé.",
            "Avant de commencer, ouvrez l'énoncé à la dernière page : son annexe liste les fonctions autorisées et celles qui sont interdites.",
            "Retenez dès maintenant les interdits : split et charAt en JavaScript, la méthode push pour les tableaux, et en PHP foreach et array_keys.",
            "À gauche, la méthode et les pièges ; à droite, le code du corrigé, révélé ligne par ligne.",
            "Pour chaque partie, nous ferons aussi les rappels qui rapportent des points le jour de l'épreuve.",
        ])],
    },
    "html_index": {
        "titre": "index.html — structure sémantique et tableau des tarifs",
        "fichier": "index.html",
        "segments": [("html_index", [
            "Partie 1, HTML5. La page d'accueil index.html suit la structure sémantique imposée.",
            "Un header avec le logo de soixante pixels, son texte alternatif, et le titre d'identifiant titre.",
            "Un nav de quatre liens de classe lien : Accueil, Bornes, Réserver, Nouvelle recharge.",
            "Un main qui contient deux sections, puis un footer avec le copyright du lycée.",
            "Rappel : les balises sémantiques header, nav, main, section et footer remplacent les div partout où l'énoncé les impose ; c'est un point facile.",
            "Première section : le tableau des tarifs. La première cellule fusionne les trois colonnes avec colspan égale trois.",
            "Ensuite, Sans abonnement et Abonné fusionnent chacun trois lignes avec rowspan égale trois : lente, rapide, ultra-rapide.",
            "Une ligne sur deux reçoit la classe gris : c'est elle que le CSS peindra, pas de sélecteur compliqué.",
            "Deuxième section : le formulaire de recherche, méthode get, action liste.php.",
            "On y trouve les cinq types de champs demandés : texte pour la ville, liste déroulante pour le type, deux boutons radio pour l'état,",
            " un champ number pour la puissance minimale, et une zone textarea pour la remarque.",
            "Vérifiez les noms des champs : ville, type, etat, pmin, remarque ; ce sont eux que la page PHP lira.",
        ])],
    },
    "html_reservation": {
        "titre": "reservation.html — le formulaire de réservation et le multimédia",
        "fichier": "reservation.html",
        "segments": [("html_reservation", [
            "La page reservation.html reprend les mêmes header, nav et footer que l'accueil : on copie la charpente, on change le contenu.",
            "Le formulaire a pour identifiant fr, l'attribut novalidate, et onsubmit retourne controler parenthèses.",
            "novalidate dit au navigateur : ne contrôle rien, c'est notre JavaScript qui s'en charge.",
            "Deux fieldset avec leur legend : Conducteur, puis Recharge. Rappel : fieldset groupe, legend lui donne son titre.",
            "Chaque champ a une étiquette label reliée par for, et l'identifiant imposé par le tableau de l'énoncé : nom, email, tel, immat, ville, type, date, heure, energie.",
            "La ville est reliée à une datalist de cinq villes ; le type est un select dont les valeurs zéro, un et deux serviront d'indices dans les tableaux JavaScript.",
            "Les deux boutons radio de la formule partagent le même name, formule, pour n'en cocher qu'un seul.",
            "La case des conditions déclenche activerBouton au clic ; les boutons valider et modifier commencent désactivés.",
            "Sous le formulaire, deux zones textarea en lecture seule : erreurs et resume, que seul le JavaScript remplira.",
            "À droite, la section d'identifiant droite accueille la vidéo, la case sourdine cochée, et l'audio sans source : les fichiers du dossier media arriveront par le code.",
            "Piège classique : un identifiant mal recopié, et getElementById ne trouve plus le champ ; recopiez le tableau de l'énoncé au caractère près.",
        ])],
    },
    "css3": {
        "titre": "style.css — float, couleurs hexadécimales et mise en page",
        "fichier": "style.css",
        "segments": [("css3", [
            "La feuille style.css commence vide dans les ressources : tout est à écrire, et l'énoncé impose ses contraintes.",
            "Des couleurs uniquement en hexadécimal : pas de rgb, pas de rgba. Ici, un vert profond, un jaune, et des fonds clairs.",
            "Trois familles de sélecteurs, comme demandé : la balise body pour la police et le fond de page,",
            " la classe point lien pour les liens du menu, et l'identifiant dièse titre pour la taille du titre.",
            "Le menu est horizontal grâce à float left sur les liens ; le nav reçoit overflow hidden pour contenir ses flottants.",
            "Au survol, deux point hover : le texte se souligne et le fond change, avec une transition de zéro virgule trois secondes.",
            "Rappel : le soulignement montre le survol même en noir et blanc ; ne misez jamais tout sur la couleur.",
            "Le tableau : border-collapse en collapse, bordures d'un pixel, en-têtes colorées à texte blanc, et la classe gris une ligne sur deux.",
            "Le formulaire : fieldset et champs arrondis avec border-radius, ombre portée box-shadow, et au focus un contour de trois pixels.",
            "La mise en page de reservation : gauche flotte à gauche avec soixante pour cent, droite flotte à droite avec trente-sept pour cent,",
            " la vidéo occupe toute sa section, et le footer passe dessous avec clear both.",
            "Enfin, la règle média max-width six cents pixels : plus aucun flottement, les liens et les sections prennent toute la largeur.",
        ])],
    },
    "js_chaines": {
        "titre": "controle.js — tableaux, chaînes et caractères (questions 1 à 3)",
        "fichier": "controle.js",
        "segments": [("js_chaines", [
            "Partie 2, JavaScript, dans le fichier externe controle.js, lié à reservation.html par la balise script.",
            "Question 1 : les tableaux de données, déclarés avec des crochets, jamais remplis avec push.",
            "jours et mois pour écrire les dates en lettres ; types, tarifs et tarifsAbonne pour les trois bornes ; puissances et videos dans le même ordre ; champs pour les zones à verrouiller.",
            "L'ordre compte : l'indice du select, zéro, un ou deux, choisit la ligne de chaque tableau.",
            "Question 2 : estVide teste si la chaîne, une fois trim appliqué, est égale à la chaîne vide.",
            "supprimerEspaces boucle avec while : tant que indexOf trouve un espace, replace le retire ; on répète jusqu'à disparition complète.",
            "Question 3 : construireChaine fabrique une chaîne à partir des codes de caractères, avec String.fromCharCode dans une boucle for.",
            "De quarante-huit à cinquante-sept, on obtient les dix chiffres, de zéro à neuf.",
            "tousChiffres s'en sert : chaîne non vide, et chaque caractère, extrait par substring de i à i plus un, doit appartenir aux chiffres.",
            "C'est ici que l'annexe de l'énoncé travaille pour vous : elle liste substring, indexOf et fromCharCode, et elle interdit split et charAt.",
            "Rappel : les fonctions de vérification reçoivent la valeur en paramètre et retournent true ou false ; elles ne lisent jamais la page directement.",
        ])],
    },
    "js_controles": {
        "titre": "controle.js — téléphone, e-mail, immatriculation (questions 4 à 6)",
        "fichier": "controle.js",
        "segments": [("js_controles", [
            "Questions 4 à 6 : les trois contrôles de format, qui réutilisent les briques précédentes.",
            "verifierTelephone supprime d'abord les espaces, puis exige exactement huit chiffres, dont le premier appartient à la chaîne deux, quatre, cinq, neuf.",
            "Testez avec l'énoncé : quatre-vingt-dix-huit, cent vingt-trois, quatre cent cinquante-six donne vrai ; un numéro commençant par un donne faux.",
            "verifierEmail raisonne avec des positions : a est l'indexOf de l'arobase, p le lastIndexOf du dernier point.",
            "Aucun espace ; un seul arobase, pas en première position ; un point après, avec au moins un caractère entre les deux ; et au moins deux caractères après le dernier point.",
            "ali arobase mail point tn passe ; ali arobase mail échoue, car il n'y a pas de point après l'arobase.",
            "verifierImmat découpe le format cent vingt-trois, TUN, quatre mille cinq cent soixante-sept.",
            "Le premier espace par indexOf, le dernier par lastIndexOf ; trois morceaux extraits par substring : le numéro, la série, l'ordre.",
            "La série, mise en majuscules, doit valoir TUN : les minuscules sont donc acceptées.",
            "Le numéro compte un à trois chiffres, l'ordre un à quatre ; mille deux cent trente-quatre TUN échoue, car le premier morceau est trop long.",
            "Rappel de méthode : on ne contrôle jamais un format d'un bloc ; on découpe, puis on contrôle chaque morceau avec les fonctions déjà écrites.",
        ])],
    },
    "js_dates": {
        "titre": "controle.js — dates, heure, coût et durée (questions 7 à 9)",
        "fichier": "controle.js",
        "segments": [("js_dates", [
            "Questions 7 à 9 : les dates et les calculs.",
            "creerDate reçoit la valeur du champ date, au format année, mois, jour séparés par des tirets.",
            "Elle découpe avec substring, convertit avec parseInt, puis construit new Date de a, m moins un, j.",
            "Le piège : JavaScript numérote les mois de zéro à onze ; sans le moins un, tout est décalé.",
            "Ensuite, on revérifie : si getFullYear, getMonth et getDate ne redonnent pas les mêmes nombres, la date n'existe pas.",
            "Le trente et un février devient le trois mars dans le calendrier ; la comparaison le démasque et la fonction retourne null.",
            "ecartJours mesure la distance à aujourd'hui en millisecondes, divisée par quatre-vingt-six millions quatre cent mille, arrondie avec Math.round.",
            "verifierDate exige alors un écart entre zéro et trente jours : ni passé, ni trop loin.",
            "numeroJour relit le toString de la date, qui commence par le jour anglais ; on le retrouve dans la chaîne des sept abréviations, divisée par trois.",
            "verifierHeure découpe heures et minutes et borne le service entre six heures et vingt et une heures cinquante-neuf.",
            "Question 9 : calculerCout multiplie énergie par tarif, arrondi au centime ; calculerDuree divise par la puissance, en minutes, arrondi au supérieur avec Math.ceil.",
            "Avec les valeurs de l'énoncé : trente kilowattheures à zéro virgule cinquante-cinq donnent seize dinars cinquante ; à vingt-deux kilowatts, quatre-vingt-deux minutes.",
        ])],
    },
    "js_page": {
        "titre": "controle.js — la page réagit : boutons, vidéo, sons (questions 10 et 11)",
        "fichier": "controle.js",
        "segments": [("js_page", [
            "Questions 10 et 11 : le lien entre le code et la page, uniquement par les attributs autorisés : value, checked, disabled, readOnly, src et muted.",
            "activerBouton lit la case cgu : le bouton valider est désactivé tant qu'elle n'est pas cochée.",
            "changerVideo reçoit l'indice du select et change le src de la vidéo grâce au tableau videos.",
            "couperSon recopie l'état de la case sourdine dans le muted de la vidéo ; jouerSon change le src de l'audio, qui démarre tout seul grâce à autoplay.",
            "verrouiller parcourt le tableau champs avec une boucle for : readOnly reçoit l'état demandé, valider et modifier échangent leurs rôles.",
            "afficherErreurs construit une ligne Erreur deux-points par message, et l'écrit dans le value de la zone reçue en paramètre.",
            "controler orchestre tout : il lit les champs, parseFloat pour l'énergie, parseInt pour le type, checked pour la formule abonné.",
            "Chaque échec ajoute un message dans le tableau erreurs, rangé par erreurs crochet erreurs point length.",
            "S'il y a des erreurs : on les affiche, on efface le résumé, et on joue erreur point wav.",
            "Sinon, on compose le résumé : le jour en lettres grâce à numeroJour et aux tableaux jours et mois, getYear plus mille neuf cents pour l'année,",
            " le coût avec toFixed deux, la durée estimée ; puis ok point wav, et verrouiller true fige le formulaire.",
            "Et controler retourne toujours false : le formulaire ne part jamais, tout se joue dans la page.",
        ])],
    },
    "sql_ldd": {
        "titre": "SQL — créer et compléter la base (LDD, questions 1 à 3)",
        "fichier": "partie2_corrige.sql",
        "segments": [("sql_ldd", [
            "Partie 3, SQL. On importe d'abord recharge point sql : la base recharge existe, avec typeborne et ses trois tarifs, et borne avec dix lignes.",
            "Question 1, langage de définition : créer la table recharge, qui enregistrera chaque recharge effectuée.",
            "idrec, clé primaire en auto-incrément ; idborne, clé étrangère vers borne ; immat, texte de quinze caractères, non nul ;",
            " daterec, une date non nulle ; et kwh, décimal de cinq chiffres dont un après la virgule.",
            "Rappel : la clé étrangère se déclare sur idborne, et elle référence idborne de la table borne ; les types se choisissent d'après les données à stocker.",
            "Question 2 : ALTER TABLE borne ajoute la colonne etat, texte de quinze, avec la valeur par défaut libre entre guillemets.",
            "Toutes les bornes existantes deviennent donc libres d'un coup, sans mise à jour ligne par ligne.",
            "Question 3 : ALTER TABLE recharge ajoute la contrainte CHECK, kwh supérieur à zéro.",
            "Une énergie négative ou nulle sera désormais refusée par le serveur lui-même.",
            "Attention à l'ordre : la contrainte sur kwh suppose que la table recharge existe ; les questions se suivent, ne les inversez pas.",
        ])],
    },
    "sql_lmd": {
        "titre": "SQL — remplir, corriger, interroger (LMD, questions 4 à 7)",
        "fichier": "partie2_corrige.sql",
        "segments": [("sql_lmd", [
            "Le langage de manipulation prend le relais.",
            "Question 4 : INSERT INTO recharge insère les sept recharges du tableau de l'énoncé, en nommant les colonnes.",
            "La dernière recharge est en cours : son kwh vaut NULL, le mot-clé, sans guillemets.",
            "Question 5 : UPDATE borne met l'état à hors service pour toutes les bornes de la ville de Sfax.",
            "Le WHERE ville égale Sfax, entre guillemets, limite la portée : sans lui, toutes les bornes basculeraient.",
            "Question 6 : DELETE FROM recharge supprime les recharges de moins de cinq kilowattheures : la recharge de trois virgule deux disparaît.",
            "Rappel fin : la recharge en cours survit, car comparer NULL à cinq ne donne ni vrai ni faux ; elle n'est donc pas supprimée.",
            "Question 7 : la requête de synthèse. On relie borne et recharge sur idborne, on groupe par borne, et HAVING ne garde que les groupes de plus d'une recharge.",
            "On affiche le nom, le nombre de recharges et la somme des kwh.",
            "Résultat avec les données fournies : Aéroport Tunis-Carthage, deux recharges, soixante-trois virgule quatre ; Autoroute A1 Sousse, deux recharges, quatre-vingt-dix-sept.",
            "Retenez la différence : WHERE filtre les lignes avant le groupe, HAVING filtre les groupes après COUNT et SUM.",
        ])],
    },
    "bilan": {
        "titre": "Bilan — les réflexes des trois parties, et la suite",
        "fichier": "ChargeTN",
        "segments": [("bilan", [
            "Bilan de ces trois parties.",
            "En HTML : la structure sémantique d'abord, les identifiants imposés au caractère près, et les fusions colspan et rowspan du tableau.",
            "En CSS : float pour aligner, la classe gris plutôt qu'un sélecteur interdit, des couleurs en hexadécimal, et le soulignement qui survit au noir et blanc.",
            "En JavaScript : des fonctions de vérification pures, paramétrées, qui découpent avec substring et indexOf ; jamais split, jamais charAt, jamais push.",
            "En SQL : définir avant de manipuler, nommer les colonnes dans les insertions, et ne jamais oublier le WHERE d'un UPDATE ou d'un DELETE FROM.",
            "Et partout, le même réflexe : relire l'annexe de l'énoncé avant d'écrire une fonction ; c'est elle qui dit ce qui est autorisé.",
            "Entraînez-vous avec les tests publiés dans le sujet : chaque fonction a son résultat attendu, vérifiez-les un par un.",
            "Il nous reste la quatrième partie, la plus lourde : les dix points du PHP, avec connexion.php, ajout.php, liste.php et detail.php.",
            "Vous trouverez la suite de la correction de la partie PHP dans la vidéo suivante.",
            "Bon travail, et à tout de suite dans la capsule PHP.",
        ])],
    },
}


def texte_segment(section: str, cle: str) -> str:
    for identifiant, phrases in SECTIONS[section]["segments"]:
        if identifiant == cle:
            return " ".join(phrases)
    return ""


def texte_section(section: str) -> str:
    return " ".join(texte_segment(section, cle) for cle, _ in SECTIONS[section]["segments"])


# ── Prononciation des identifiants JavaScript ──────────────────────────────
# La voix de synthèse est française : on transcrit les noms de fonctions et
# d'attributs qu'elle lirait de travers, tandis que les sous-titres gardent
# le nom exact du code.
PRONONCIATION = [
    ("getElementById", "guète élément baïe aïe di"),
    ("String.fromCharCode", "stringue frome tchar code"),
    ("fromCharCode", "frome tchar code"),
    ("lastIndexOf", "laste indexe of"),
    ("indexOf", "indexe of"),
    ("substring", "seubstringue"),
    ("toUpperCase", "tou eupeur kèïs"),
    ("parseFloat", "parse flote"),
    ("parseInt", "parse inte"),
    ("getFullYear", "guète foule yire"),
    ("getMonth", "guète monss"),
    ("getDate", "guète dèïte"),
    ("getYear", "guète yire"),
    ("toString", "tou stringue"),
    ("toFixed", "tou fixte"),
    ("Math.round", "masse ronde"),
    ("Math.ceil", "masse cile"),
    ("isNaN", "iz nane"),
    ("trim", "trime"),
    ("replace", "riplèïs"),
    ("checked", "tchèkte"),
    ("disabled", "dizèïbeulde"),
    ("readOnly", "ride onli"),
    ("muted", "mioutide"),
    ("autoplay", "oto plèï"),
    ("novalidate", "no validèïte"),
    ("onsubmit", "one seubmite"),
    ("onchange", "one tchèïndje"),
    ("onclick", "one clike"),
    ("fieldset", "filde sète"),
    ("legend", "lèdjeunde"),
    ("datalist", "data liste"),
    ("textarea", "texte èria"),
    ("colspan", "colspagne"),
    ("rowspan", "rospagne"),
    ("float", "flote"),
    ("overflow hidden", "oveurflô hidene"),
    ("border-radius", "bordeur rèïdieusse"),
    ("box-shadow", "boxe chadô"),
    ("clear both", "clire boss"),
    ("max-width", "maxe ouidss"),
    ("NULL", "nul"),
    ("CHECK", "tchèque"),
    ("HAVING", "havingue"),
    ("WHERE", "ouère"),
    ("UPDATE", "eupdèïte"),
    ("DELETE FROM", "dilite frome"),
    ("INSERT INTO", "inseurte intou"),
    ("ALTER TABLE", "olteur tèïbeul"),
    ("CREATE TABLE", "krièïte tèïbeul"),
    ("GROUP BY", "groupe baïe"),
    ("SUM", "seume"),
    ("COUNT", "kaonte"),
    ("FOREIGN KEY", "forèïne ki"),
    ("PRIMARY KEY", "praïmeuri ki"),
    ("AUTO_INCREMENT", "oto incrémente"),
    ("VARCHAR", "var tchar"),
    ("DECIMAL", "dèssimal"),
    ("DEFAULT", "difolte"),
    ("src", "sorse"),
]


def texte_parle(section: str) -> str:
    """Le texte réellement dit : les identifiants JavaScript et SQL y sont
    transcrits pour être prononcés correctement par la voix française."""
    texte = texte_section(section)
    for ecrit, dit in PRONONCIATION:
        texte = texte.replace(ecrit, dit)
    return texte


def nombre_caracteres() -> int:
    return sum(len(texte_section(s)) for s in ORDRE)


def numero(section: str) -> int:
    """Le numéro d'étape (1 → n) d'une section."""
    return ORDRE.index(section) + 1


# ── Sous-titres ────────────────────────────────────────────────────────────
_INSECABLE = "\u00a0"


def _typo(phrase: str) -> str:
    """Espace insécable avant les ponctuations doubles."""
    for signe in (":", ";", "?", "!", "»"):
        phrase = phrase.replace(f" {signe}", f"{_INSECABLE}{signe}")
    return phrase.replace("« ", f"«{_INSECABLE}")


def _replier(phrase, maxi=42):
    """Replie une phrase en lignes courtes, sans jamais couper un mot."""
    lignes, courant = [], ""
    for mot in _typo(phrase).split(" "):
        essai = (courant + " " + mot).strip()
        if len(essai) <= maxi or not courant:
            courant = essai
        else:
            lignes.append(courant)
            courant = mot
    if courant:
        lignes.append(courant)
    return lignes


def _decouper(phrases, lignes_max=2):
    """Une réplique = une phrase entière, repliée sur deux lignes au plus."""
    cues = []
    for phrase in phrases:
        lignes = _replier(phrase)
        for i in range(0, len(lignes), lignes_max):
            cues.append("\n".join(lignes[i:i + lignes_max]))
    return cues


def sous_titres(durees: dict, debuts: dict):
    """Renvoie [(début, fin, texte)] calés proportionnellement aux caractères."""
    entrees = []
    for section in ORDRE:
        debut = debuts.get(section, 0.0)
        duree = durees.get(section, 0.0)
        if duree <= 0:
            continue
        cues = []
        for cle, phrases in SECTIONS[section]["segments"]:
            cues.extend(_decouper(phrases))
        poids = [max(1, len(c.replace("\n", " "))) for c in cues]
        total = sum(poids)
        curseur = debut
        for cue, p in zip(cues, poids):
            d = duree * p / total
            entrees.append((curseur, curseur + d, cue))
            curseur += d
    return entrees


def _hms(secondes: float) -> str:
    ms = int(round(secondes * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def vtt(entrees) -> str:
    lignes = ["WEBVTT", ""]
    for debut, fin, texte in entrees:
        lignes += [_hms(debut) + " --> " + _hms(fin), texte, ""]
    return "\n".join(lignes)
