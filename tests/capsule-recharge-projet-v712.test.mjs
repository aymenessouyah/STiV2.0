/* v712 — capsule « Recharge VE : correction des parties HTML5/CSS3,
   JavaScript et SQL » du projet pratique Recharge Véhicule électrique
   (Similaire Bac Pratique, 4ᵉ SI). Même format que la capsule PHP du même
   sujet (voix, code ligne par ligne, chapitres), elle corrige les parties
   1 à 3 et se termine en annonçant la partie PHP « dans la vidéo suivante ». */
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';

const read = p => readFileSync(p, 'utf8');
const SLUG = 'capsule-recharge-projet';
const MP4 = 'assets/videos/capsule-correction-recharge-projet-v712.mp4';
const VTT = 'assets/subtitles/RechargeProjet-fr-v712.vtt';

test('v712 : la capsule des parties 1 à 3 est livrée et réservée aux 4 SI', () => {
  assert.ok(existsSync(MP4) && readFileSync(MP4).length > 1_000_000, 'MP4 présent');
  assert.ok(existsSync(VTT) && read(VTT).startsWith('WEBVTT'), 'sous-titres présents');
  const app = read('assets/js/app.js');
  assert.ok(app.includes(`id: "${SLUG}"`), 'catalogue app.js');
  assert.ok(app.includes(`srcPrincipal: "${MP4}"`), 'source du catalogue');
  assert.ok(app.includes(`"${SLUG}": true`), 'registre des capsules');
  const lecteur = read('assets/js/lecteur-commun.js');
  assert.ok(lecteur.includes(`'${SLUG}':`), 'métadonnées lecteur commun');
  assert.ok(lecteur.includes(`slug === '${SLUG}'`), 'autorisation 4 SI');
  const protection = read('assets/js/protection.js');
  assert.ok(protection.includes(`videos/capsule-correction-recharge-projet-v712.mp4`), 'routage protection.js');
  assert.ok(protection.includes('subtitles/RechargeProjet-fr-v712.vtt'), 'track protection.js');
  const sw = read('sw.js');
  assert.ok(sw.includes(`"./${MP4}"`) && sw.includes(`"./${VTT}"`), 'paquet hors-ligne');
});

test('v712 : onze chapitres, une phrase de fin qui annonce la partie PHP', () => {
  const protection = read('assets/js/protection.js');
  const bloc = protection.split(`STI_CHAPITRES_MEDIA["${SLUG}"] = [`)[1].split('];')[0];
  assert.equal(bloc.split('{ t:').length - 1, 11, 'onze repères de chapitres');
  const vtt = read(VTT);
  assert.ok(vtt.includes('Vous trouverez la suite de la correction'), 'annonce de la suite');
  assert.ok(vtt.includes('partie PHP dans la vidéo suivante'), 'phrase de fin exacte');
  /* La capsule PHP annoncée existe bien : la promesse est tenue. */
  assert.ok(read('assets/js/app.js').includes('id: "capsule-recharge-php"'));
  /* L'annexe de l'énoncé est citée (ouverture + bilan au minimum). */
  assert.ok((vtt.match(/annexe/g) || []).length >= 2, 'mention de l’annexe');
});

test('v712 : les cartes du sujet proposent la capsule des parties 1 à 3', () => {
  for (const page of ['cours/php.html', 'cours/javascript.html', 'cours/sql.html',
                      'index.html', 'exercices/series-exercices.html']) {
    const html = read(page);
    assert.ok(html.includes(MP4.split('/').pop()), page);
    assert.ok(html.includes(`data-video-open="${SLUG}"`), page);
    assert.ok(html.includes('correction HTML, CSS, JavaScript et SQL'), page);
  }
  const sw = read('sw.js');
  assert.match(sw, /var VERSION_PUBLIEE = "v712";/);
});
