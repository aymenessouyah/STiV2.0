/* v713 — la capsule « Recharge VE : correction HTML5/CSS3, JavaScript et SQL »
   (14:14, v712) reçoit sa carte dans les listes de vidéos des cours PHP et
   SQL, aux côtés des capsules Recharge précédentes (quatre pages PHP 11:06
   et Synthèse n°2 12:01) : en v712 elle n'y figurait que par un lien texte
   dans la carte du sujet, donc invisible dans la liste des vidéos. */
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

const read = p => readFileSync(p, 'utf8');
const SLUG = 'capsule-recharge-projet';
const MP4 = 'capsule-correction-recharge-projet-v712.mp4';

test('v713 : la capsule 14:14 a sa carte dans la liste des vidéos du cours PHP', () => {
  const cours = read('cours/php.html');
  const zone = cours.split('<section id="videos"')[1].split('</section>')[0];
  assert.ok(zone.includes(`data-video-state="${SLUG}"`), 'pastille d’état de la carte');
  assert.ok(zone.includes(`data-video-open="${SLUG}"`), 'bouton de lecture');
  assert.ok(zone.includes(`data-video-duree="${SLUG}">14:14</span>`), 'durée 14:14');
  assert.ok(zone.includes(`../assets/videos/${MP4}`), 'lien de téléchargement');
  /* Ordre de lecture du projet : parties 1 à 3, puis la partie PHP (11:06),
     puis la synthèse du cours (12:01) — les trois capsules sont voisines. */
  const iProjet = zone.indexOf(`data-video-state="${SLUG}"`);
  const iPhp = zone.indexOf('data-video-state="capsule-recharge-php"');
  const iSynthese = zone.indexOf('data-video-state="capsule-recharge-voiture"');
  assert.ok(iProjet > -1 && iProjet < iPhp && iPhp < iSynthese,
    'les trois capsules Recharge se suivent dans cet ordre');
});

test('v713 : la partie SQL de la capsule est annoncée dans la liste du cours SQL', () => {
  const cours = read('cours/sql.html');
  assert.ok(cours.includes(`data-video-state="${SLUG}"`), 'carte présente');
  assert.ok(cours.includes(`data-video-open="${SLUG}"`), 'bouton de lecture');
  assert.ok(cours.includes(`data-video-duree="${SLUG}">14:14</span>`), 'durée');
  assert.ok(cours.includes('partie SQL du projet pratique'), 'la carte annonce la partie SQL');
});

test('v713 : les deux pages repartent chez les appareils installés', () => {
  const sw = read('sw.js');
  assert.match(sw, /var VERSION_PUBLIEE = "v713";/);
  for (const page of ['./cours/php.html', './cours/sql.html'])
    assert.ok(sw.includes(`{ url: "${page}", revision: "capsule-recharge-projet-v713"`), page);
  /* Le lecteur et le catalogue, inchangés dans ce lot, gardent leur révision. */
  assert.ok(sw.includes('{ url: "./assets/js/protection.js", revision: "capsule-recharge-projet-v712"'));
  assert.ok(sw.includes('{ url: "./assets/js/app.js", revision: "capsule-recharge-projet-v712"'));
});
