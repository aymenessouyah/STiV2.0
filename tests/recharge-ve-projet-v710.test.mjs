/* v710 — mise à jour du sujet « Recharge Voitures électriques » déposée par
   l’enseignant sur GitHub (commit « Add files via upload ») : l’épreuve devient
   un PROJET pratique de 6 heures sur 30 points, avec une nouvelle partie
   JavaScript (reservation.html + controle.js + multimédia). L’énoncé, les
   ressources et le corrigé sont remplacés ; le corrigé ZIP est régénéré pour
   contenir le site complet nouveau. */
import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

const read = p => readFileSync(p, 'utf8');
const BASE = 'exercices/sujets-bac/recharge_bac_pratique';
const sha = p => createHash('sha256').update(readFileSync(p)).digest('hex');

test('v710 : le nouveau sujet déposé est complet en clair (partie JavaScript comprise)', () => {
  for (const f of ['controle.js', 'reservation.html', 'index.html', 'style.css',
                   'connexion.php', 'ajout.php', 'liste.php', 'detail.php', 'logo.png',
                   'media/lente.mp4', 'media/rapide.mp4', 'media/ultra.mp4',
                   'media/ok.wav', 'media/erreur.wav'])
    assert.ok(existsSync(`${BASE}/corrige/site/${f}`), `corrige/site/${f}`);
  for (const f of ['recharge.sql', 'style.css', 'logo.png', 'media/lente.mp4',
                   'media/rapide.mp4', 'media/ultra.mp4', 'media/ok.wav', 'media/erreur.wav'])
    assert.ok(existsSync(`${BASE}/ressources/${f}`), `ressources/${f}`);
  /* Le fichier temporaire Word déposé par erreur ne fait pas partie du sujet. */
  assert.ok(!existsSync(`${BASE}/enonce/~WRL2283.tmp`));
  const js = read(`${BASE}/corrige/site/controle.js`);
  for (const fn of ['verifierTelephone', 'verifierEmail', 'verifierImmat', 'verifierDate',
                    'calculerCout', 'calculerDuree', 'controler'])
    assert.ok(js.includes(`function ${fn}`), fn);
  const lisezmoi = read(`${BASE}/LISEZMOI.txt`);
  assert.match(lisezmoi, /Partie 2 JavaScript = 8/);
  assert.match(lisezmoi, /Partie 4 PHP = 10/);
  /* v711 : le LISEZMOI annonce 6 h, comme l’énoncé élève (il disait 4 h). */
  assert.match(lisezmoi, /\(4eme SI, 6 h, \/30\)/);
  assert.ok(!lisezmoi.includes('4 h, /30'));

});

test('v710 : le corrigé ZIP régénéré contient le site complet, à l’octet près', () => {
  const liste = execFileSync('python3', ['-c', `
import zipfile, hashlib, json
z = zipfile.ZipFile("${BASE}/corrige/Recharge_VE_Corrige.zip")
print(json.dumps({i.filename: hashlib.sha256(z.read(i.filename)).hexdigest()
                  for i in z.infolist() if not i.is_dir()}))`], {encoding: 'utf8'});
  const entries = JSON.parse(liste);
  for (const [arc, h] of Object.entries(entries))
    assert.equal(sha(`${BASE}/${arc}`), h, arc);
  for (const nom of ['corrige/site/reservation.html', 'corrige/site/controle.js',
                     'corrige/site/media/lente.mp4', 'corrige/site/media/ok.wav',
                     'corrige/partie2_corrige.sql'])
    assert.ok(nom in entries, nom);
});

test('v710 : les pages annoncent le projet 6 h / 30 points, plus l’ancien 3 h', () => {
  for (const page of ['cours/php.html', 'cours/javascript.html', 'cours/sql.html'])
    assert.ok(read(page).includes('Projet pratique 6 h · sur 30 points'), page);
  const catalogue = read('exercices/series-exercices.html');
  assert.equal(catalogue.split('Projet pratique · 6 h · /30 · 4ᵉ SI</div><h3>Recharge Véhicule électrique</h3>').length - 1, 3);
  assert.ok(read('index.html').includes('Recharge Véhicule électrique — Projet pratique 6 h (/30)'));
  for (const page of ['cours/php.html', 'cours/javascript.html', 'cours/sql.html',
                      'index.html', 'exercices/series-exercices.html'])
    assert.ok(!read(page).includes('Recharge Véhicule électrique — TP pratique 3 h'), page);
  /* La partie PHP étant inchangée (seul le lien « Réserver » est ajouté à la
     navigation), la capsule du TP pratique reste la bonne référence. */
  for (const php of ['ajout.php', 'liste.php', 'detail.php']) {
    const code = read(`${BASE}/corrige/site/${php}`);
    assert.ok(code.includes('reservation.html'), php);
    assert.ok(code.includes('mysqli_query'), php);
  }
  const sw = read('sw.js');
  assert.match(sw, /var VERSION_PUBLIEE = "v713";/);
  for (const livrable of ['enonce/Enonce_Recharge_VE.pdf', 'Recharge_VE_Ressources.zip',
                          'corrige/Recharge_VE_Corrige.zip'])
    assert.ok(sw.includes(`{ url: "./${BASE}/${livrable}", revision: "recharge-ve-projet-v710"`), livrable);
});
