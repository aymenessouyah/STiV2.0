import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync, existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read = p => readFileSync(p, 'utf8');

const BASE = 'exercices/sujets-bac/recharge_bac_pratique';
const PDF = `${BASE}/enonce/Enonce_Recharge_VE.pdf`;
const RES = `${BASE}/Recharge_VE_Ressources.zip`;
const COR = `${BASE}/corrige/Recharge_VE_Corrige.zip`;
const attendus = {
  [PDF]: '22bc04407707c90b97eb673a02e4a444c15db26bed66ac72040fd4ff069e4c0d',
  [RES]: '441a78dc11a9da8271c92381f6452e95aa447ffb873639dbb24ccabf8284609f',
  [COR]: 'cec33810dee00ef3c56f70d8b70a29ec0d318f873d3fc95389dcb348deedcdfd',
};

test('le sujet Recharge VE est livré : énoncé PDF, ressources ZIP et corrigé ZIP unique', () => {
  const manifest = JSON.parse(read('offline-complete-manifest.json')), sw = read('sw.js');
  for (const [path, sha] of Object.entries(attendus)) {
    const b = readFileSync(path);
    assert.equal(createHash('sha256').update(b).digest('hex'), sha, path);
    assert.ok(manifest.files.some(f => f.path === path && f.bytes === b.length), path);
    assert.ok(sw.includes(`"./${path}"`), path);
    assert.ok(sw.includes(`{ url: "./${path}", revision: "recharge-ve-projet-v710"`), path);
  }
  assert.equal(readFileSync(PDF).subarray(0, 5).toString(), '%PDF-');
  for (const zip of [RES, COR]) assert.equal(readFileSync(zip).subarray(0, 2).toString(), 'PK', zip);
  /* L'archive des ressources contient le kit de départ de l'élève. */
  const res = readFileSync(RES).toString('latin1');
  for (const nom of ['ressources/recharge.sql', 'ressources/style.css', 'ressources/logo.png'])
    assert.ok(res.includes(nom), nom);
  /* Le corrigé est UNE seule archive : le site complet + la partie SQL. */
  const cor = readFileSync(COR).toString('latin1');
  for (const nom of ['corrige/partie2_corrige.sql', 'corrige/site/index.html', 'corrige/site/connexion.php',
                     'corrige/site/ajout.php', 'corrige/site/liste.php', 'corrige/site/detail.php',
                     'corrige/site/style.css', 'corrige/site/logo.png'])
    assert.ok(cor.includes(nom), nom);
});

test('le sujet Recharge VE déposé par l’enseignant est présent en clair dans le dépôt', () => {
  for (const f of ['index.html', 'connexion.php', 'ajout.php', 'liste.php', 'detail.php', 'style.css', 'logo.png'])
    assert.ok(existsSync(`${BASE}/corrige/site/${f}`), f);
  for (const f of ['recharge.sql', 'style.css', 'logo.png'])
    assert.ok(existsSync(`${BASE}/ressources/${f}`), f);
  for (const f of ['enonce/Enonce_Recharge_VE.docx', 'corrige/Corrige_Recharge_VE.pdf',
                   'corrige/Corrige_Recharge_VE.docx', 'LISEZMOI.txt'])
    assert.ok(existsSync(`${BASE}/${f}`), f);
  const sql = read(`${BASE}/corrige/partie2_corrige.sql`);
  assert.match(sql, /USE recharge;/);
  assert.match(sql, /CREATE TABLE recharge \(/);
  assert.match(sql, /PRIMARY KEY AUTO_INCREMENT/);
  const fournies = read(`${BASE}/ressources/recharge.sql`);
  assert.match(fournies, /CREATE DATABASE recharge/);
  assert.match(fournies, /CREATE TABLE borne \(/);
  const cnx = read(`${BASE}/corrige/site/connexion.php`);
  assert.match(cnx, /"recharge"/);
});

test('le sujet Recharge VE porte la catégorie Similaire Bac Pratique sur toutes les pages', () => {
  for (const file of ['index.html', 'cours/javascript.html', 'cours/sql.html', 'cours/php.html', 'exercices/series-exercices.html']) {
    const html = read(file);
    /* Le catalogue, déjà dans exercices/, vise sujets-bac/… ; les autres pages visent le chemin complet. */
    assert.ok(html.includes('Enonce_Recharge_VE.pdf'), file);
    assert.ok(html.includes('Recharge_VE_Ressources.zip'), file);
    assert.ok(html.includes('Recharge_VE_Corrige.zip'), file);
    if (file !== 'exercices/series-exercices.html') assert.ok(html.includes(PDF), file);
    assert.ok(html.includes('<span class="badge-bac-pratique">Similaire Bac Pratique</span>'), file);
    assert.match(html, /\.badge-bac-pratique\{[^}]*#f97316|badge-bac-pratique\{[^}]*background:#ffedd5/, file);
  }
  /* Une carte par section (javascript, bdd, php) dans le catalogue des séries. */
  const catalogue = read('exercices/series-exercices.html');
  assert.equal(catalogue.split('<h3>Recharge Véhicule électrique</h3>').length - 1, 3);
  for (const id of ['javascript', 'bdd', 'php']) {
    const bloc = catalogue.split(`id="${id}"`)[1].split('</section>')[0];
    assert.ok(bloc.includes('sujets-bac/recharge_bac_pratique/enonce/Enonce_Recharge_VE.pdf'), id);
    assert.ok(bloc.includes('Recharge Véhicule électrique'), id);
  }
  /* Le sujet a son entrée dans la boîte « Similaire Bac Pratique » de l'accueil. */
  const accueil = read('index.html');
  const boite = accueil.split('id="similaire-bac-pratique"')[1].split('</article>')[0];
  assert.ok(boite.includes(PDF));
  assert.ok(boite.includes('Recharge Véhicule électrique — Projet pratique 6 h (/30)'));
  const bulle = accueil.split('id="sujets-bac-similaires"')[1].split('</article>')[0];
  assert.ok(!bulle.includes('recharge_bac_pratique'), 'le TP pratique reste hors de la bulle des sujets théoriques');
  /* Cases de suivi propres au nouveau sujet. */
  assert.match(read('cours/sql.html'), /data-exercise="tp-recharge-ve"/);
  assert.match(read('cours/php.html'), /data-exercise="tp-recharge-ve"/);
  assert.match(read('cours/javascript.html'), /data-exo-check="exo-js-tp-recharge-ve"/);
  /* v710 : toutes les pages portant la carte du sujet repartent avec la
     révision du projet (6 h / 30 points, partie JavaScript ajoutée). */
  const sw = read('sw.js');
  assert.ok(sw.includes('{ url: "./cours/javascript.html", revision: "capsule-recharge-projet-v712"'));
  /* v713 : la page SQL repart elle aussi avec la carte vidéo de la capsule. */
  assert.ok(sw.includes('{ url: "./cours/sql.html", revision: "capsule-recharge-projet-v713"'));
  for (const page of ['./exercices/series-exercices.html'])
    assert.ok(sw.includes(`{ url: "${page}", revision: "capsule-recharge-projet-v712"`), page);
  assert.ok(sw.includes('{ url: "./index.html", revision: "capsule-recharge-projet-v712"'));
  /* v713 : la page PHP repart avec la carte vidéo de la capsule des parties 1 à 3. */
  assert.ok(sw.includes('{ url: "./cours/php.html", revision: "capsule-recharge-projet-v713"'));
  assert.match(sw, /var VERSION_PUBLIEE = "v713";/);
});
