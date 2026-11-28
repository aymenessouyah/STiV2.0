// Tableaux de données (déclarés avec [])
var jours = ["dimanche", "lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi"];
var mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
var types = ["Lente (AC)", "Rapide (DC)", "Ultra-rapide (DC)"];
var tarifs = [0.35, 0.55, 0.75];
var tarifsAbonne = [0.28, 0.45, 0.65];
var puissances = [22, 50, 150];
var videos = ["media/lente.mp4", "media/rapide.mp4", "media/ultra.mp4"];
var champs = ["nom", "email", "tel", "immat"];

// Q2 : chaînes vides et espaces
function estVide(ch) {
  return ch.trim() == "";
}

function supprimerEspaces(ch) {
  while (ch.indexOf(" ") != -1) {
    ch = ch.replace(" ", "");
  }
  return ch;
}

// Q3 : caractères construits avec leur code, parcours avec substring
function construireChaine(debut, fin) {
  var s = "";
  for (var code = debut; code <= fin; code++) {
    s = s + String.fromCharCode(code);
  }
  return s;
}

function tousChiffres(ch) {
  if (ch.length == 0) {
    return false;
  }
  var chiffres = construireChaine(48, 57);
  for (var i = 0; i < ch.length; i++) {
    if (chiffres.indexOf(ch.substring(i, i + 1)) == -1) {
      return false;
    }
  }
  return true;
}

// Q4 : numéro mobile tunisien (8 chiffres commençant par 2, 4, 5 ou 9)
function verifierTelephone(tel) {
  tel = supprimerEspaces(tel);
  if (tel.length != 8 || !tousChiffres(tel)) {
    return false;
  }
  return "2459".indexOf(tel.substring(0, 1)) != -1;
}

// Q5 : adresse e-mail
function verifierEmail(mail) {
  var a = mail.indexOf("@");
  var p = mail.lastIndexOf(".");
  if (mail.indexOf(" ") != -1) {
    return false;
  }
  if (a < 1 || a != mail.lastIndexOf("@")) {
    return false;
  }
  if (p < a + 2) {
    return false;
  }
  if (p > mail.length - 3) {
    return false;
  }
  return true;
}

// Q6 : immatriculation « 123 TUN 4567 »
function verifierImmat(immat) {
  immat = immat.trim();
  var p1 = immat.indexOf(" ");
  var p2 = immat.lastIndexOf(" ");
  if (p1 < 1 || p1 == p2) {
    return false;
  }
  var num = immat.substring(0, p1);
  var serie = immat.substring(p1 + 1, p2).toUpperCase();
  var ordre = immat.substring(p2 + 1);
  if (serie != "TUN") {
    return false;
  }
  if (!tousChiffres(num) || num.length > 3) {
    return false;
  }
  if (!tousChiffres(ordre) || ordre.length > 4) {
    return false;
  }
  return true;
}

// Q7 : dates
function creerDate(valeur) {
  if (valeur.length != 10 || valeur.substring(4, 5) != "-" || valeur.substring(7, 8) != "-") {
    return null;
  }
  var a = parseInt(valeur.substring(0, 4), 10);
  var m = parseInt(valeur.substring(5, 7), 10);
  var j = parseInt(valeur.substring(8, 10), 10);
  if (isNaN(a) || isNaN(m) || isNaN(j)) {
    return null;
  }
  var d = new Date(a, m - 1, j);
  if (d.getFullYear() != a || d.getMonth() != m - 1 || d.getDate() != j) {
    return null;
  }
  return d;
}

function ecartJours(d) {
  var auj = new Date();
  auj = new Date(auj.getFullYear(), auj.getMonth(), auj.getDate());
  return Math.round((d - auj) / 86400000);
}

function verifierDate(valeur) {
  if (isNaN(new Date(valeur))) {
    return false;
  }
  var d = creerDate(valeur);
  if (d == null) {
    return false;
  }
  var e = ecartJours(d);
  return e >= 0 && e <= 30;
}

// toString() commence par le jour en anglais : « Mon Nov 30 2026 ... »
function numeroJour(d) {
  return "SunMonTueWedThuFriSat".indexOf(d.toString().substring(0, 3)) / 3;
}

// Q8 : heure « HH:MM » entre 06:00 et 21:59
function verifierHeure(valeur) {
  if (valeur.length != 5 || valeur.substring(2, 3) != ":") {
    return false;
  }
  var h = parseInt(valeur.substring(0, 2), 10);
  var m = parseInt(valeur.substring(3, 5), 10);
  if (isNaN(h) || isNaN(m)) {
    return false;
  }
  return h >= 6 && h < 22 && m >= 0 && m <= 59;
}

// Q9 : calculs avec l'objet Math
function calculerCout(energie, tarif) {
  return Math.round(energie * tarif * 100) / 100;
}

function calculerDuree(energie, puissance) {
  return Math.ceil(energie / puissance * 60);
}

// Q10 : attributs checked, disabled, readOnly, src, muted
function activerBouton() {
  document.getElementById("valider").disabled = !document.getElementById("cgu").checked;
}

function changerVideo(k) {
  document.getElementById("video").src = videos[k];
}

function couperSon() {
  document.getElementById("video").muted = document.getElementById("sourdine").checked;
}

function jouerSon(fichier) {
  document.getElementById("son").src = fichier;
}

function verrouiller(etat) {
  for (var i = 0; i < champs.length; i++) {
    document.getElementById(champs[i]).readOnly = etat;
  }
  document.getElementById("valider").disabled = etat;
  document.getElementById("modifier").disabled = !etat;
}

// Q11 : affichage (attribut value) et contrôle global
function afficherErreurs(liste, idZone) {
  var texte = "";
  for (var i = 0; i < liste.length; i++) {
    texte = texte + "Erreur : " + liste[i] + "\n";
  }
  document.getElementById(idZone).value = texte;
}

function controler() {
  var erreurs = [];
  var nom = document.getElementById("nom").value;
  var email = document.getElementById("email").value;
  var tel = document.getElementById("tel").value;
  var immat = document.getElementById("immat").value;
  var date = document.getElementById("date").value;
  var heure = document.getElementById("heure").value;
  var energie = parseFloat(document.getElementById("energie").value);
  var k = parseInt(document.getElementById("type").value, 10);
  var abonne = document.getElementById("abonne").checked;

  if (estVide(nom)) {
    erreurs[erreurs.length] = "le nom est obligatoire";
  }
  if (!verifierEmail(email)) {
    erreurs[erreurs.length] = "adresse e-mail invalide";
  }
  if (!verifierTelephone(tel)) {
    erreurs[erreurs.length] = "téléphone invalide (8 chiffres commençant par 2, 4, 5 ou 9)";
  }
  if (!verifierImmat(immat)) {
    erreurs[erreurs.length] = "immatriculation invalide (exemple : 123 TUN 4567)";
  }
  if (!verifierDate(date)) {
    erreurs[erreurs.length] = "date invalide (entre aujourd'hui et dans 30 jours)";
  }
  if (!verifierHeure(heure)) {
    erreurs[erreurs.length] = "heure invalide (entre 06:00 et 21:59)";
  }
  if (isNaN(energie) || energie < 1 || energie > 100) {
    erreurs[erreurs.length] = "énergie invalide (entre 1 et 100 kWh)";
  }

  afficherErreurs(erreurs, "erreurs");
  if (erreurs.length > 0) {
    document.getElementById("resume").value = "";
    jouerSon("media/erreur.wav");
  } else {
    var d = creerDate(date);
    var tarif = tarifs[k];
    var formule = "sans abonnement";
    if (abonne) {
      tarif = tarifsAbonne[k];
      formule = "abonné";
    }
    var cout = calculerCout(energie, tarif);
    var duree = calculerDuree(energie, puissances[k]);
    document.getElementById("resume").value = "Réservation le " + jours[numeroJour(d)] + " " + d.getDate() + " " + mois[d.getMonth()] + " " + (d.getYear() + 1900) + " à " + heure + ", borne " + types[k] + " (" + formule + ") : coût estimé " + cout.toFixed(2) + " DT, durée estimée " + duree + " min.";
    jouerSon("media/ok.wav");
    verrouiller(true);
  }
  return false;
}
