/**
 * RESET – uppladdning till Google Drive (Apps Script-webbapp)
 *
 * Claude anropar webbappen med filnamn, mapp och storlek. Skriptet kontrollerar att mappen
 * ligger under "Annonser" och öppnar en uppladdningssession i Drive. Claude skickar sedan
 * själva filen direkt till Drive (full kvalitet, ingen storleksgräns här).
 *
 * Byta namn: Claude skickar {action: 'rename', id, name}. Skriptet byter BARA namn, och bara på
 * video-, bild-, ljud- och PDF-filer under "Annonser". Filändelsen måste vara densamma som förut.
 *
 * Flytta: Claude skickar {action: 'move', id, folder}. Skriptet flyttar BARA video-, bild-, ljud- och
 * PDF-filer som ligger under "Annonser" till en annan mapp under "Annonser".
 *
 * Skriptet kan bara SKAPA, BYTA NAMN på och FLYTTA filer inom Annonser. Det kan inte läsa innehåll
 * eller ta bort något.
 * Stäng av: Distribuera → Hantera distributioner → Arkivera.
 */

// "Annonser" i Drive – bara den och dess undermappar tillåts.
var ROT_MAPP = '1xx1STqRtDNsNWIx0NFc8Hm7k_QJdHo0a';
var TILLATNA_TYPER = ['video/mp4', 'video/quicktime', 'image/jpeg', 'image/png', 'audio/mpeg', 'application/pdf'];
var MAX_STORLEK = 500 * 1024 * 1024; // 500 MB

function doPost(e) {
  try {
    var d = JSON.parse(e.postData.contents);
    if (d.action === 'rename') return bytNamn(d);
    if (d.action === 'move') return flytta(d);
    if (!d.name || !d.folder || !d.mimeType || !d.size) return svar({ok: false, fel: 'name, folder, mimeType och size krävs'});
    if (TILLATNA_TYPER.indexOf(d.mimeType) < 0) return svar({ok: false, fel: 'filtypen är inte tillåten: ' + d.mimeType});
    if (d.size > MAX_STORLEK) return svar({ok: false, fel: 'filen är för stor'});
    if (!underRot(d.folder)) return svar({ok: false, fel: 'mappen ligger inte under Annonser'});

    var res = UrlFetchApp.fetch(
      'https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&supportsAllDrives=true&fields=id,name,webViewLink',
      {
        method: 'post',
        contentType: 'application/json; charset=UTF-8',
        headers: {
          Authorization: 'Bearer ' + ScriptApp.getOAuthToken(),
          'X-Upload-Content-Type': d.mimeType,
          'X-Upload-Content-Length': String(d.size)
        },
        payload: JSON.stringify({name: d.name, parents: [d.folder]}),
        muteHttpExceptions: true
      }
    );
    var plats = res.getHeaders()['Location'] || res.getHeaders()['location'];
    if (!plats) return svar({ok: false, fel: 'Drive svarade ' + res.getResponseCode() + ': ' + res.getContentText()});
    return svar({ok: true, uploadUrl: plats});
  } catch (err) {
    return svar({ok: false, fel: String(err)});
  }
}

// Byter namn på en fil under Annonser. Inget annat ändras.
function bytNamn(d) {
  if (!d.id || !d.name) return svar({ok: false, fel: 'id och name krävs'});
  var namn = String(d.name).trim();
  if (!namn || namn.length > 200 || /[\/\\]/.test(namn)) return svar({ok: false, fel: 'ogiltigt namn'});
  var fil = DriveApp.getFileById(d.id);
  if (TILLATNA_TYPER.indexOf(fil.getMimeType()) < 0) return svar({ok: false, fel: 'filtypen får inte döpas om: ' + fil.getMimeType()});
  var gammalt = fil.getName();
  if (andelse(gammalt) !== andelse(namn)) return svar({ok: false, fel: 'filändelsen måste vara densamma (' + andelse(gammalt) + ')'});
  var foraldrar = [], p = fil.getParents();
  while (p.hasNext()) foraldrar.push(p.next().getId());
  if (!foraldrar.some(underRot)) return svar({ok: false, fel: 'filen ligger inte under Annonser'});
  fil.setName(namn);
  return svar({ok: true, id: d.id, gammalt: gammalt, nytt: namn});
}

// Flyttar en fil under Annonser till en annan mapp under Annonser. Inget annat ändras.
function flytta(d) {
  if (!d.id || !d.folder) return svar({ok: false, fel: 'id och folder krävs'});
  var fil = DriveApp.getFileById(d.id);
  if (TILLATNA_TYPER.indexOf(fil.getMimeType()) < 0) return svar({ok: false, fel: 'filtypen får inte flyttas: ' + fil.getMimeType()});
  var foraldrar = [], p = fil.getParents();
  while (p.hasNext()) foraldrar.push(p.next().getId());
  if (!foraldrar.some(underRot)) return svar({ok: false, fel: 'filen ligger inte under Annonser'});
  if (!underRot(d.folder)) return svar({ok: false, fel: 'målmappen ligger inte under Annonser'});
  var mapp = DriveApp.getFolderById(d.folder);
  fil.moveTo(mapp);
  return svar({ok: true, id: d.id, namn: fil.getName(), mapp: mapp.getName()});
}

function andelse(namn) {
  var i = namn.lastIndexOf('.');
  return i < 0 ? '' : namn.slice(i + 1).toLowerCase();
}

// Enkel kontroll att webbappen lever (öppna länken i webbläsaren).
function doGet() {
  return svar({ok: true, info: 'RESET uppladdning är igång'});
}

function underRot(mappId) {
  var ids = [mappId], steg = 0;
  while (ids.length && steg < 8) {
    if (ids.indexOf(ROT_MAPP) >= 0) return true;
    var nasta = [];
    ids.forEach(function (id) {
      var p = DriveApp.getFolderById(id).getParents();
      while (p.hasNext()) nasta.push(p.next().getId());
    });
    ids = nasta;
    steg++;
  }
  return false;
}

// Körs aldrig – gör bara att Google ber om behörighet att SKAPA filer (inte bara läsa).
// Kör den en gång i redigeraren (▶ Kör) för att godkänna den nya behörigheten.
function godkannBehorighet() {
  DriveApp.getRootFolder();
  if (false) DriveApp.createFile('x', 'x');
}

function svar(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
