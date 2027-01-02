/**
 * RESET Videoflöde – mobilapp för att granska och flytta videor i Drive (Apps Script-webbapp).
 *
 * Länken innehåller en nyckel (k=…). Utan rätt nyckel händer ingenting. Nyckeln skapas av start()
 * och ligger bara i skriptets egenskaper – aldrig i koden, repot (som är publikt) eller chatten.
 *
 * Appen kan bara: visa videor i de fem Video-mapparna, flytta mellan Utkast, Organiskt – redo och
 * Betalt – redo, lägga en kopia i Betalt – redo, lägga en video från Utkast eller Betalt – redo i
 * papperskorgen (går att ångra), ladda upp nya videor till Utkast och spara önskemål till Claude. Den publicerar ingenting.
 */
var MAPP = {
  u: '1rXd0aWjWBiRgwmwCaX677hDb9e7mkgmA',  // 1 Utkast
  o: '1C8HdK6zpesxWx8cjRr2ztxLooiOe4KEZ',  // 2 Organiskt – redo
  p: '16deDgYEbGpmNdxmlbE2ixRfYwGnXyaPg',  // 3 Organiskt – publicerat (bara läsning)
  b: '1lQA9jQ-qThKje1PwUpiXh5XmbovZ3WCr',  // 4 Betalt – redo
  m: '142fcWtXWGPRYCNE6IGUg7nbBStIKck5l'   // 5 Betalt – använda i Meta (bara läsning)
};
var VIDEO_MAPP = '1oTg0H9sFLWFwf3GcYc-SNiFM9OWN10b3';
var FLYTT = {uo: 1, ub: 1, ou: 1, bu: 1};
var MAX_BIT = 6 * 1024 * 1024;
var API = 'https://www.googleapis.com/drive/v3/files';

/* ---------- Inställning (körs en gång i redigeraren) ---------- */
function start() {
  var p = egenskaper();
  if (!p.getProperty('MAPP')) p.setProperty('MAPP', DriveApp.createFolder('RESET Videoflöde – appens filer (rör inte)').getId());
  if (!p.getProperty('NYCKEL')) nyNyckel();
  else visaNyckel();
}
// Byter nyckel: den gamla länken slutar fungera direkt.
function nyNyckel() {
  egenskaper().setProperty('NYCKEL', (Utilities.getUuid() + Utilities.getUuid()).replace(/-/g, ''));
  visaNyckel();
}
function visaNyckel() {
  Logger.log('Klart! Lägg till detta sist i webbappens länk:\n\n?k=' + egenskaper().getProperty('NYCKEL'));
}

/* ---------- Sidan ligger på GitHub Pages (index.html) och anropar doPost ---------- */
function doGet() {
  return HtmlService.createHtmlOutput('<p style="font:18px sans-serif;padding:24px">RESET Videoflöde är igång. Appen har en egen adress.</p>');
}
var FRAN_SIDAN = {lista: lista, bilder: bilder, bit: bit, flytta: flytta, kopiera: kopiera, slang: slang, aterstall: aterstall, onska: onska, avbrytOnskan: avbrytOnskan,
  laddaStart: laddaStart, laddaBit: laddaBit, laddaAvbryt: laddaAvbryt};

/* ---------- Det sidan får göra ---------- */
function lista(k) {
  krav(k);
  var q = Object.keys(MAPP).map(function (m) { return fraga(MAPP[m]); });
  q.push(fraga(appMapp()));
  var svar = UrlFetchApp.fetchAll(q).map(function (r) {
    if (r.getResponseCode() !== 200) throw new Error('Drive svarade ' + r.getResponseCode());
    return JSON.parse(r.getContentText()).files;
  });
  var fv = {};
  svar.pop().forEach(function (f) { fv[f.name.replace(/\.\w+$/, '')] = {id: f.id, stl: +f.size, typ: f.mimeType}; });
  var ut = {mappar: {}, data: lasJson('data.json', {}), onskemal: oppna(), ladda: true, tal: true}, ok = {};
  Object.keys(MAPP).forEach(function (m, i) {
    ut.mappar[m] = svar[i].map(function (f) {
      var v = f.videoMediaMetadata || {}, p = fv[f.md5Checksum];
      ok[f.id] = 1; if (p) ok[p.id] = 1;
      return {id: f.id, fil: f.name, stl: +f.size, typ: f.mimeType, md5: f.md5Checksum, skapad: f.createdTime,
        sek: Math.round((v.durationMillis || 0) / 1000), fv: p || null};
    });
  });
  CacheService.getScriptCache().put('ok', JSON.stringify(Object.keys(ok)), 21600);
  return ut;
}

// Små bilder: {id: data-URI}
function bilder(k, ids) {
  krav(k);
  ids = ids.slice(0, 30).filter(synlig);
  if (!ids.length) return {};
  var ut = {}, lank = [];
  UrlFetchApp.fetchAll(ids.map(function (id) { return anrop(API + '/' + id + '?fields=id,thumbnailLink&supportsAllDrives=true'); }))
    .forEach(function (r, i) {
      var l = r.getResponseCode() === 200 && JSON.parse(r.getContentText()).thumbnailLink;
      if (l) lank.push({id: ids[i], url: l.replace(/=s\d+$/, '=s640')});
    });
  if (lank.length) UrlFetchApp.fetchAll(lank.map(function (l) { return anrop(l.url); })).forEach(function (r, i) {
    if (r.getResponseCode() === 200) ut[lank[i].id] = 'data:image/jpeg;base64,' + Utilities.base64Encode(r.getContent());
  });
  return ut;
}

// En bit av videofilen som base64. Då behöver mobilen ingen inloggning eller nyckel till Drive.
function bit(k, id, fran, till) {
  krav(k);
  if (!synlig(id)) throw new Error('Videon finns inte i flödet längre');
  fran = Math.floor(fran); till = Math.floor(till);
  if (!(fran >= 0 && till >= fran && till - fran < MAX_BIT)) throw new Error('Ogiltig del');
  var a = anrop(API + '/' + id + '?alt=media&supportsAllDrives=true');
  a.headers.Range = 'bytes=' + fran + '-' + till;
  var r = UrlFetchApp.fetchAll([a])[0], kod = r.getResponseCode();
  if (kod !== 206 && !(kod === 200 && fran === 0)) throw new Error('Drive svarade ' + kod);
  return Utilities.base64Encode(r.getContent());
}

// Uppladdning till Utkast, bit för bit. Drives uppladdningsadress stannar här; mobilen får bara ett id.
var UPP_MAX = 500 * 1024 * 1024, UPP_BIT = 8 * 1024 * 1024;
function laddaStart(k, o) {
  krav(k);
  var stl = Math.floor(o.stl), typ = String(o.typ || ''), namn = String(o.namn || '').replace(/[\/\\:*?"<>|\x00-\x1f]+/g, ' ').trim().slice(-120);
  if (!/^video\/[\w.+-]+$/.test(typ) || !namn) throw new Error('Bara videor kan laddas upp');
  if (!(stl > 0)) throw new Error('Filen är tom');
  if (stl > UPP_MAX) throw new Error('Videon är för stor (högst 500 MB)');
  var a = anrop('https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&supportsAllDrives=true&fields=id');
  a.method = 'post'; a.contentType = 'application/json; charset=UTF-8';
  a.headers['X-Upload-Content-Type'] = typ; a.headers['X-Upload-Content-Length'] = String(stl);
  a.payload = JSON.stringify({name: namn, mimeType: typ, parents: [MAPP.u]});
  var r = UrlFetchApp.fetchAll([a])[0], h = r.getAllHeaders(), url = h.Location || h.location;
  if (r.getResponseCode() !== 200 || !url) throw new Error('Drive svarade ' + r.getResponseCode());
  var uid = Utilities.getUuid();
  CacheService.getScriptCache().put('upp-' + uid, JSON.stringify({url: url, stl: stl}), 21600);
  return {uid: uid};
}
// Tar emot en bit. Utan innehåll: frågar Drive hur långt uppladdningen har kommit. Ger {klart} eller {id} när allt är framme.
function laddaBit(k, uid, fran, innehall) {
  krav(k);
  var u = uppladdning(uid), a = {url: u.url, method: 'put', headers: {}, muteHttpExceptions: true, followRedirects: false};
  if (innehall) {
    var b = Utilities.base64Decode(innehall);
    fran = Math.floor(fran);
    if (!(fran >= 0) || b.length > UPP_BIT || fran + b.length > u.stl) throw new Error('Ogiltig del');
    a.headers['Content-Range'] = 'bytes ' + fran + '-' + (fran + b.length - 1) + '/' + u.stl;
    a.contentType = 'application/octet-stream'; a.payload = b;
  } else a.headers['Content-Range'] = 'bytes */' + u.stl;
  var r = UrlFetchApp.fetchAll([a])[0], kod = r.getResponseCode();
  if (kod === 308) { var h = r.getAllHeaders(), m = /-(\d+)$/.exec(h.Range || h.range || ''); return {klart: m ? +m[1] + 1 : 0}; }
  if (kod !== 200 && kod !== 201) throw new Error('Drive svarade ' + kod);
  var id = JSON.parse(r.getContentText()).id;
  tillat(id);
  return {id: id};
}
function laddaAvbryt(k, uid) {
  krav(k);
  UrlFetchApp.fetchAll([{url: uppladdning(uid).url, method: 'delete', muteHttpExceptions: true}]);
  CacheService.getScriptCache().remove('upp-' + uid);
  return {};
}
function uppladdning(uid) {
  var u = CacheService.getScriptCache().get('upp-' + uid);
  if (!u) throw new Error('Uppladdningen finns inte längre. Börja om.');
  return JSON.parse(u);
}

function flytta(k, id, fran, till) {
  krav(k);
  if (!FLYTT[fran + till]) throw new Error('Den flytten är inte tillåten');
  return las(function () {
    iMapp(id, fran).moveTo(DriveApp.getFolderById(MAPP[till]));
    return {id: id};
  });
}

// Lägger en kopia i Betalt – redo. Originalet ligger kvar.
function kopiera(k, id, fran) {
  krav(k);
  if (fran !== 'u' && fran !== 'o' && fran !== 'p') throw new Error('Den kopian är inte tillåten');
  return las(function () {
    var f = iMapp(id, fran), finns = DriveApp.getFolderById(MAPP.b).getFilesByName(f.getName());
    if (finns.hasNext()) throw new Error('Videon ligger redan i Betalt');
    var kopia = f.makeCopy(f.getName(), DriveApp.getFolderById(MAPP.b));
    tillat(kopia.getId());
    return {id: kopia.getId()};
  });
}

// Papperskorgen. En fil som ägs av ett annat konto kan inte slängas härifrån – då flyttas den till "Inte aktuell".
function slang(k, id, fran) {
  krav(k);
  if (fran !== 'u' && fran !== 'b') throw new Error('Den mappen är skrivskyddad');
  return las(function () {
    var f = iMapp(id, fran);
    try { f.setTrashed(true); return {id: id, papperskorg: true}; }
    catch (e) { f.moveTo(inteAktuell()); return {id: id, papperskorg: false}; }
  });
}
function aterstall(k, id, till) {
  krav(k);
  if (till !== 'u' && till !== 'b') throw new Error('Ogiltig mapp');
  return las(function () {
    var f = DriveApp.getFileById(id);
    if (f.isTrashed()) { if (!har(f, MAPP[till])) throw new Error('Filen hör inte till flödet'); f.setTrashed(false); }
    else { if (!har(f, inteAktuell().getId())) throw new Error('Filen hör inte till flödet'); f.moveTo(DriveApp.getFolderById(MAPP[till])); }
    return {id: id};
  });
}

// Önskemål till Claude: {oid?, typ: 'ny'|'andring', id?, fil?, text, ljud?: {typ, b64}, ljudFil?}. En inspelning kan ersätta texten.
function onska(k, o) {
  krav(k);
  var text = String(o.text || '').trim().slice(0, 3000);
  if (o.typ !== 'ny' && o.typ !== 'andring') throw new Error('Skriv vad du önskar');
  var ljud = '';
  if (o.ljud) {
    var t = /^audio\/(mp4|webm|ogg|mpeg|aac)/.exec(String(o.ljud.typ)), b = String(o.ljud.b64 || '');
    if (!t || !b || b.length > 8e6) throw new Error('Inspelningen gick inte att spara');
    ljud = 'ljud-' + Utilities.getUuid() + '.' + t[1];
    DriveApp.getFolderById(appMapp()).createFile(Utilities.newBlob(Utilities.base64Decode(b), 'audio/' + t[1], ljud));
  } else if (/^ljud-[a-f0-9-]{36}\.\w+$/.test(o.ljudFil || '')) ljud = o.ljudFil;
  if (!text && !ljud) throw new Error('Skriv eller prata in vad du önskar');
  var sparat = las(function () {
    var l = lasJson('onskemal.json', []), r = null;
    l.forEach(function (x) { if (x.status !== 'klar' && (x.oid === o.oid || (o.typ === 'andring' && x.typ === 'andring' && x.id === o.id))) r = x; });
    if (!r) {
      if (l.filter(function (x) { return x.status !== 'klar'; }).length >= 50) throw new Error('För många önskemål väntar redan');
      r = {oid: Utilities.getUuid(), typ: o.typ, status: 'väntar', tid: new Date().toISOString()};
      if (o.typ === 'andring') { r.id = String(o.id); r.fil = String(o.fil || '').slice(0, 200); }
      l.push(r);
    }
    r.text = text;
    if (ljud) r.ljud = ljud; else delete r.ljud;
    sparJson('onskemal.json', l);
    return r;
  });
  if (sparat.status === 'väntar' && !sparat.vackt && vack(sparat.oid)) {
    sparat.vackt = true;
    try { andraOnskan(sparat.oid, function (x) { x.vackt = true; }); } catch (e) {}
  }
  return sparat;
}
// Väcker Claude direkt. Kräver skriptegenskapen VACK_TOKEN. Utan den, eller efter DYGN väckningar, byggs önskemålet kl 08.00.
var UPPGIFT = 'https://api.anthropic.com/v1/claude_code/routines/trig_012y5c3xHS4RDFNx3AxmmaNS/fire', DYGN = 8;
function vack(oid) {
  try {
    var p = egenskaper(), t = String(p.getProperty('VACK_TOKEN') || '').trim(), dag = new Date().toISOString().slice(0, 10), a = String(p.getProperty('VACK_DAG') || '').split(':'), n = a[0] === dag ? +a[1] : 0;
    if (!t || n >= DYGN) return false;
    var r = UrlFetchApp.fetchAll([{url: UPPGIFT, method: 'post', contentType: 'application/json', muteHttpExceptions: true,
      headers: {Authorization: 'Bearer ' + t, 'anthropic-version': '2023-06-01', 'anthropic-beta': 'experimental-cc-routine-2026-04-01'},
      payload: JSON.stringify({text: 'APP-ÖNSKEMÅL ' + oid})}])[0];
    if (r.getResponseCode() !== 200) { Logger.log('Claude svarade ' + r.getResponseCode()); return false; }
    p.setProperty('VACK_DAG', dag + ':' + (n + 1));
    return true;
  } catch (e) { return false; }
}
function andraOnskan(oid, fn) {
  return las(function () {
    var l = lasJson('onskemal.json', []), t = l.filter(function (x) { return x.oid === oid; });
    if (!t.length) throw new Error('önskemålet finns inte');
    t.forEach(fn);
    sparJson('onskemal.json', l);
    return {};
  });
}
function avbrytOnskan(k, oid) {
  krav(k);
  return las(function () {
    sparJson('onskemal.json', lasJson('onskemal.json', []).filter(function (x) { return x.oid !== oid || x.status === 'klar'; }));
    return {oid: oid};
  });
}

/* ---------- Ingång: sidan (kor) och Claude (tools/videoflode.py) ---------- */
function doPost(e) {
  try {
    var d = JSON.parse(e.postData.contents), ut;
    krav(d.k);
    if (d.action === 'kor') {
      if (!Object.prototype.hasOwnProperty.call(FRAN_SIDAN, d.fn) || !Array.isArray(d.args)) throw new Error('okänt anrop');
      ut = FRAN_SIDAN[d.fn].apply(null, [d.k].concat(d.args));
    } else if (d.action === 'lista') ut = lista(d.k);
    else if (d.action === 'data') { sparJson('data.json', d.data); ut = {}; }
    else if (d.action === 'ljud') {
      var o = oppna().filter(function (x) { return x.oid === d.oid && x.ljud; })[0], lf = o && DriveApp.getFolderById(appMapp()).getFilesByName(o.ljud);
      if (!lf || !lf.hasNext()) throw new Error('inspelningen finns inte');
      ut = {fil: o.ljud, b64: Utilities.base64Encode(lf.next().getBlob().getBytes())};
    } else if (d.action === 'forhandsvisning') {
      if (!/^[a-f0-9]{32}$/.test(d.md5)) throw new Error('md5 krävs');
      var m = DriveApp.getFolderById(appMapp()), namn = d.md5 + '.mp4', g = m.getFilesByName(namn);
      if (!g.hasNext()) m.createFile(Utilities.newBlob(Utilities.base64Decode(d.innehall), 'video/mp4', namn));
      ut = {};
    } else if (d.action === 'onskemal-status') {
      if (['väntar', 'byggs', 'klar'].indexOf(d.status) < 0) throw new Error('ogiltig status');
      ut = andraOnskan(d.oid, function (x) { x.status = d.status; x.statusTid = new Date().toISOString(); });
    } else throw new Error('okänd action');
    return json({ok: true, svar: ut});
  } catch (err) { return json({ok: false, fel: String(err && err.message || err)}); }
}

/* ---------- Hjälp ---------- */
function egenskaper() { return PropertiesService.getScriptProperties(); }
function ratt(k) { var n = egenskaper().getProperty('NYCKEL'); return !!n && k === n; }
function krav(k) { if (!ratt(k)) throw new Error('Länken stämmer inte'); }
function appMapp() { var m = egenskaper().getProperty('MAPP'); if (!m) throw new Error('Kör start() först'); return m; }
function json(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function anrop(url) { return {url: url, headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken()}, muteHttpExceptions: true}; }
function fraga(mapp) {
  return anrop(API + '?pageSize=300&orderBy=createdTime%20desc&supportsAllDrives=true&includeItemsFromAllDrives=true&fields=' +
    encodeURIComponent('files(id,name,size,mimeType,md5Checksum,createdTime,videoMediaMetadata(durationMillis))') +
    '&q=' + encodeURIComponent("'" + mapp + "' in parents and trashed = false and mimeType contains 'video/'"));
}
function las(fn) {
  var l = LockService.getScriptLock();
  if (!l.tryLock(20000)) throw new Error('Upptaget, försök igen');
  try { return fn(); } finally { l.releaseLock(); }
}
function har(fil, mapp) {
  var p = fil.getParents();
  while (p.hasNext()) if (p.next().getId() === mapp) return true;
  return false;
}
function iMapp(id, m) {
  var f = DriveApp.getFileById(id);
  if (f.isTrashed() || !har(f, MAPP[m])) throw new Error('Videon har redan flyttats');
  if (f.getMimeType().indexOf('video/') !== 0) throw new Error('Bara videor kan flyttas');
  return f;
}
// Bara filer i de fem mapparna (eller deras förhandsversioner) får läsas.
function synlig(id) {
  if (JSON.parse(CacheService.getScriptCache().get('ok') || '[]').indexOf(id) >= 0) return true;
  var p = DriveApp.getFileById(id).getParents();
  while (p.hasNext()) { var x = p.next().getId(); for (var m in MAPP) if (MAPP[m] === x) return true; }
  return false;
}
function tillat(id) {
  var c = CacheService.getScriptCache(), l = JSON.parse(c.get('ok') || '[]');
  l.push(id); c.put('ok', JSON.stringify(l), 21600);
}
function inteAktuell() {
  var v = DriveApp.getFolderById(VIDEO_MAPP), m = v.getFoldersByName('Inte aktuell');
  return m.hasNext() ? m.next() : v.createFolder('Inte aktuell');
}
function oppna() { return lasJson('onskemal.json', []).filter(function (x) { return x.status !== 'klar'; }); }
function lasJson(namn, annars) {
  var f = DriveApp.getFolderById(appMapp()).getFilesByName(namn);
  return f.hasNext() ? JSON.parse(f.next().getBlob().getDataAsString('UTF-8')) : annars;
}
function sparJson(namn, o) {
  var m = DriveApp.getFolderById(appMapp()), f = m.getFilesByName(namn), t = JSON.stringify(o);
  if (f.hasNext()) f.next().setContent(t); else m.createFile(namn, t, 'application/json');
}
