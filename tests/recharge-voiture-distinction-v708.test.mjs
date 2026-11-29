/*
  v708 — signalement « c’est encore 11:06 » : la capture montrait l’ancienne
  capsule du TP pratique (base recharge, v706), ouverte depuis la carte
  « Recharge Véhicule électrique » de l’onglet Exercices. Les deux capsules
  portent désormais leur contexte et leur durée dans chaque libellé, et la
  carte de l’ancien TP donne aussi l’accès direct à la capsule du cours.
*/
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const read = p => readFileSync(p, 'utf8');
const ANCIEN = 'capsule-recharge-php';
const NOUVEAU = 'capsule-recharge-voiture';
const MP4_ANCIEN = 'capsule-correction-recharge-php-v706.mp4';
const MP4_NOUVEAU = 'capsule-synthese-recharge-voiture-v707.mp4';
const REVISION = 'capsule-recharge-projet-v712';

function extraireFonction(source, nom) {
  const debut = source.indexOf('function ' + nom + '(');
  assert.ok(debut > 0, `fonction ${nom} introuvable`);
  const ouverture = source.indexOf('{', debut);
  let profondeur = 0;
  for (let i = ouverture; i < source.length; i++) {
    if (source[i] === '{') profondeur++;
    else if (source[i] === '}') {
      profondeur--;
      if (profondeur === 0) return source.slice(debut, i + 1);
    }
  }
  throw new Error(`accolades non équilibrées pour ${nom}`);
}

test('v708 : la carte du TP pratique distingue les deux capsules et leurs durées', () => {
  const cours = read('cours/php.html');
  const carte = cours.split('<h3>Recharge Véhicule électrique</h3>')[1].split('</article>')[0];
  assert.match(carte, new RegExp(`data-video-open="${ANCIEN}"[^>]*>🎥 Capsule TP pratique : les 4 pages PHP \\(11:06\\)`));
  assert.ok(carte.includes(MP4_ANCIEN), 'le lien du TP garde le MP4 v706');
  /* v709 : la carte « Similaire Bac Pratique » ne propose que sa propre
     capsule ; celle du cours reste au chapitre 10 et dans la vidéothèque. */
  assert.ok(!carte.includes(`data-video-open="${NOUVEAU}"`), 'pas de raccourci 12:01 dans la carte du TP');
  assert.ok(!carte.includes(MP4_NOUVEAU), 'pas de MP4 du cours dans la carte du TP');

  const zone = cours.split('id="s10c"')[1].split('</section>')[0];
  assert.match(zone, /Durée 12:01 · capsule du cours/);
  assert.match(zone, /base <code>station<\/code>/);
  assert.match(zone, /TP pratique/);
  assert.match(zone, /base <code>recharge<\/code>, durée 11:06/);

  assert.match(cours, /<h2>Recharge Véhicule électrique — les quatre pages PHP \(TP pratique\)<\/h2>/);
  assert.match(cours, /<h2>Recharge voiture électrique — Synthèse PHP n°2 \(cours\)<\/h2>/);
});

test('v708 : les autres accès au sujet Bac pratique ne proposent que la capsule du TP (v709)', () => {
  const accueil = read('index.html');
  const details = accueil.split('<summary>Recharge Véhicule électrique — Projet pratique 6 h (/30)</summary>')[1].split('</details>')[0];
  assert.match(details, /Capsule TP pratique : les 4 pages PHP \(11:06\)/);
  assert.ok(!details.includes(`data-video-open="${NOUVEAU}"`), 'accueil : pas de raccourci 12:01 dans le bloc Bac pratique');
  assert.ok(!details.includes(MP4_NOUVEAU), 'accueil : pas de MP4 du cours dans le bloc Bac pratique');

  const series = read('exercices/series-exercices.html');
  const cartes = series.split('<h3>Recharge Véhicule électrique</h3>')
    .slice(1).map(s => s.split('</div></div>')[0]);
  const cartePhp = cartes.find(c => c.includes(`data-video-open="${ANCIEN}"`));
  assert.ok(cartePhp, 'carte PHP du catalogue des séries');
  assert.match(cartePhp, /Capsule TP pratique : les 4 pages PHP \(11:06\)/);
  assert.ok(!cartePhp.includes(`data-video-open="${NOUVEAU}"`), 'séries : pas de raccourci 12:01 dans la carte Bac pratique');
  assert.ok(!cartePhp.includes(MP4_NOUVEAU), 'séries : pas de MP4 du cours dans la carte Bac pratique');
});

test('v708 : le catalogue et le lecteur ne peuvent plus confondre les deux slugs', () => {
  const app = read('assets/js/app.js');
  const blocAncien = app.split(`id: "${ANCIEN}"`)[1].split('}')[0];
  const blocNouveau = app.split(`id: "${NOUVEAU}"`)[1].split('}')[0];
  assert.match(blocAncien, /\(TP pratique\)/);
  assert.match(blocAncien, /dureeTexte: "11:06"/);
  assert.ok(blocAncien.includes(MP4_ANCIEN));
  assert.match(blocNouveau, /Synthèse PHP n°2 \(cours\)/);
  assert.match(blocNouveau, /dureeTexte: "12:01"/);
  assert.ok(blocNouveau.includes(MP4_NOUVEAU));

  const lecteur = read('assets/js/lecteur-commun.js');
  assert.match(lecteur, new RegExp(`'${ANCIEN}': \\['php','[^']*\\(TP pratique\\)'\\]`));
  assert.match(lecteur, new RegExp(`'${NOUVEAU}': \\['php','[^']*Synthèse PHP n°2 \\(cours\\)'\\]`));

  /* slugPour parcourt les clés dans l’ordre de déclaration : vérifier sur la
     vraie fonction qu’un slug ne peut pas être happé par l’autre. */
  const cles = [...lecteur.matchAll(/^    '([^']+)': \[/gm)].map(m => m[1]);
  const meta = Object.fromEntries(cles.map(c => [c, ['php', c]]));
  const slugPour = new Function('meta', extraireFonction(lecteur, 'slugPour') + '; return slugPour;')(meta);
  assert.equal(slugPour(ANCIEN), ANCIEN);
  assert.equal(slugPour(NOUVEAU), NOUVEAU);
  assert.equal(slugPour(MP4_NOUVEAU), MP4_NOUVEAU,
    'le nom de fichier reste transmis au lecteur historique, qui le reconnaît par sa garde v707');

  const protection = read('assets/js/protection.js');
  assert.match(protection, /if \(estRechargePhp\) url = prefixeAssetsSTI\(\) \+ "videos\/capsule-correction-recharge-php-v706\.mp4";/);
  assert.match(protection, /if \(estRechargeVoiture\) url = prefixeAssetsSTI\(\) \+ "videos\/capsule-synthese-recharge-voiture-v707\.mp4";/);
  assert.match(protection, /if \(estRechargePhp\) titre = titreOpt \|\| "🎥 Recharge Véhicule électrique — les quatre pages PHP du corrigé \(TP pratique\)";/);
  assert.match(protection, /if \(estRechargeVoiture\) titre = titreOpt \|\| "🎥 Recharge voiture électrique — Synthèse PHP n°2 \(cours\)";/);
});

test('v708 : les fichiers clarifiés repartent chez les appareils installés', () => {
  const sw = read('sw.js');
  assert.match(sw, /var VERSION_PUBLIEE = "v713";/);
  /* v709 : les trois pages dont la carte Bac pratique change repartent avec
     leur propre révision ; le catalogue et le lecteur commun restent en v708. */
  for (const page of ['./index.html', './exercices/series-exercices.html'])
    assert.ok(sw.includes(`{ url: "${page}", revision: "capsule-recharge-projet-v712"`), page);
  /* v713 : la page PHP repart avec la carte vidéo de la capsule des parties 1 à 3. */
  assert.ok(sw.includes('{ url: "./cours/php.html", revision: "capsule-recharge-projet-v713"'));
  for (const page of ['./assets/js/app.js', './assets/js/lecteur-commun.js'])
    assert.ok(sw.includes(`{ url: "${page}", revision: "${REVISION}"`), page);
  /* v712 : le lecteur historique accueille la capsule des parties 1 à 3 et
     repart donc avec sa révision ; les MP4 des deux capsules ne changent pas. */
  assert.ok(sw.includes('{ url: "./assets/js/protection.js", revision: "capsule-recharge-projet-v712"'));
  assert.ok(sw.includes(`"./assets/videos/${MP4_ANCIEN}"`));
  assert.ok(sw.includes(`"./assets/videos/${MP4_NOUVEAU}"`));
});
