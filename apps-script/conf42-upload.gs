/**
 * "Conf42 upload" - Google Apps Script web app (Marek 2026-11-13): the door between conf42.com/record and Drive.
 *
 * At Stop the recorder (_templates/record.html) sends the recording + the slides PDF straight to the
 * "Auto upload" folder inside the Conf42 Speaker Workspace, one folder per upload (speakers who upload by hand keep
 * using the Workspace itself):
 *     Conf42 Speaker Workspace/Auto upload/<event slug>/<Speaker> (<yyyy-mm-dd hh-mm>)/
 *         <Speaker> - Conf42 <Event> <Year>.mp4
 *         <Speaker> - Conf42 <Event> <Year>.pdf      (when the speaker loaded slides)
 *         talk.json                                    (who, which talk, how the recording went, upload status)
 * The cloud factory (factory/factory/intake.py, GitHub Actions) reads the folder, tidies junk away and runs the rest.
 *
 *   POST {action:"start", event, talk, typed, video?, slides?, meta, folder_id?}
 *        checks the request, makes the folder (or reuses folder_id for "add slides later"), writes talk.json
 *        (status "uploading") and opens one Drive resumable session per file. The browser PUTs the bytes straight to
 *        Google in 8 MB chunks, so size is not limited by Apps Script.
 *        + `part` {room, take, seat, of} and `timeline` (v13, Marek 2026-12-30: conf42.com/record/team, 2 to 4 speakers
 *        each recording themselves at home): goes to Auto upload/_parts/<event slug>/<room>/take-<n>/seat-<n> (<time>)/
 *        with a timeline.json next to talk.json; the factory (together.py) joins the parts into one ordinary upload.
 *   POST {action:"finish", folder_id, md5:{video, slides}}
 *        compares sizes + MD5 with what Drive got, sets talk.json status "complete" (or "damaged").
 *   POST {action:"recorded", event, talk, typed, seconds}   the recorder at Stop (before Share / Abort): "recorded,
 *        not uploaded" on the event's status page. Kept in <event slug>/_recorded.json.
 *   POST {action:"aborted", ...the same}   "Abort and start over": that take shows as "Attempted, not finished".
 *   GET  ?status=<event slug>            the event's uploads + recorded pings + the videos in "Manual upload" (by hand,
 *                                        any event: the page matches them to its speakers by name) for
 *                                        conf42.com/<event>/factory (cached 60 s)
 *   POST {action:"probe", origin}        the recorder's upload check: a Drive session for a 512 KB file in
 *        Auto upload/_probe that the page tests with 256 KB and never finishes - nothing is stored. Max 1000 a day.
 *   GET  ?ping=1                         {ok, service, version} - the factory's doctor calls this daily
 *   GET  ?list=1&token=<UPLOAD_TOKEN>    {access_token, workspace_id, tabs}: a short-lived Drive token for the factory
 *        (+ v9: Excels_for_WWW's {tab title: gid}, for its sheet -> CSV)
 *   POST {action:"dispatch", token, event, ...}         "Run now" on conf42.com/factory -> GitHub workflow_dispatch
 *   POST {action:"credits", token, event, talk, top_up}  the factory's ONE email (Marek 2026-11-13): "Need more Descript
 *        credits" to NOTIFY_TO (default: this account), at most once every 12 hours
 *   POST {action:"restore", token, tab, max, rows:[{key, name1, name2, title, url, featured, tracks, row}]}   v12 (Marek
 *        2026-12-04): a speaker cut from the lineup whose video came late gets the row back, at the end of the first of
 *        `tracks` with fewer than `max` talks. Copied from the tab's backup copy ("Kopia arkusza <tab>", with its
 *        formulas, colours and email), else written from `row`. Adds rows only, never changes or removes one.
 *   POST {action:"titles", token, tab, rows:[{key, name1, name2, was, title}]}   v11 (Marek 2026-12-03): the title on
 *        the deck's first slide into the Title cell - only when the cell still holds `was`. Old title kept in a cell note.
 *   POST {action:"sheet", token, tab, rows:[{key, name1, name2, title, url, was}]}   v7 (Marek 2026-11-13): the
 *        factory writes each uploaded talk's https://youtu.be/<id> into the YouTube column of the event's tab in
 *        Excels_for_WWW (SHEET_ID). Row = Name1 (+ Name2 / Title when a speaker has two talks), columns found by
 *        their header. Only an empty cell is filled (or one still holding `was`, the link the factory wrote before):
 *        a link somebody typed is never overwritten. Needs the spreadsheets scope: after pasting v7 run selftest
 *        once (it asks for the new permission), then Deploy -> Manage deployments -> edit -> New version.
 *
 * Abuse guards (speakers have no login): honeypot, per-day caps on sessions AND bytes, per-talk cap, strict patterns,
 * sizes. Unmatched uploads are still stored (the factory holds them, it never processes a stranger's file).
 *
 * Deploy (one-time, as the SREday workspace account - the owner of the Speaker Workspace):
 *   1. https://script.google.com -> New project "Conf42 upload" -> paste this file; Project settings -> Show
 *      "appsscript.json" -> paste apps-script/conf42-upload.appsscript.json.
 *   2. Project settings -> Script properties: UPLOAD_TOKEN = a long random string (the factory's key),
 *      optional GITHUB_PAT (fine-grained, actions:write on conf42/src only) for "Run now".
 *   3. Run selftest once from the editor (authorises Drive + external requests, checks the folder).
 *   4. Deploy -> New deployment -> Web app -> Execute as: Me -> Who has access: Anyone. Copy the .../exec URL into
 *      metadata.yml -> record_upload_url, and set the GitHub secret UPLOAD_FEED = "<exec URL>?list=1&token=<UPLOAD_TOKEN>".
 *   Re-deploy after editing: Deploy -> Manage deployments -> edit -> New version (the URL stays the same).
 */

var VERSION = 13;   // v13: a part of a talk recorded together (conf42.com/record/team);v12: action "restore" (a speaker cut from the lineup whose video came late gets the row back);v11: action "titles" (a talk's Title cell in Excels_for_WWW follows the title on the deck's first slide - only when the cell still holds the title the factory read);v10: action "feedback" (the recorder's Feedback form: a note, screenshots and its log, mailed to the script's owner - NOTIFY_TO if set);v9: ?list also answers `tabs` {tab title: gid} of Excels_for_WWW (the factory's sheet -> CSV; its token's project has no Sheets API); v8: a talk's "screen stills.zip" for its Talk Highlights (start with only `stills` + folder_id; never part of "complete"); v7: action "sheet" (YouTube links into Excels_for_WWW); v2: finish returns Drive's own size + MD5 per file; v3: recorded pings + ?status (no mails)
var WORKSPACE_ID = '1BBrIvD-vIxdPoDj9jUG5cjPnlD3YWNib';   // "Conf42 Speaker Workspace/Auto upload" (owner the SREday workspace account)
var MANUAL_ID = '1vM_-_JZ8lgWUUyTmWxgOPxExw-FESPRG';    // "Conf42 Speaker Workspace/Manual upload": speakers drop files by hand
var ORIGINS = ['https://www.conf42.com', 'https://conf42.com'];
var TZ = 'Europe/London';
var MAX_VIDEO = 4.5 * 1024 * 1024 * 1024;   // 2 h at the recorder's bitrate is ~1.3 GB; 4K screen captures more
var MAX_SLIDES = 200 * 1024 * 1024;
var MAX_STILLS = 200 * 1024 * 1024;         // the recorder stops at 150 MB of stills
var DAILY_SESSIONS = 80;                      // uploads started per day, all speakers together
var DAILY_BYTES = 200 * 1024 * 1024 * 1024;   // 200 GB a day
var PER_TALK = 6;                             // uploads per talk per day (re-takes are fine, floods aren't)
var REPO = 'conf42/src', WORKFLOW = 'factory-cloud.yml';
var SHEET_ID = '1_-90A9g5_ACqeZl9bQuIHwfox2_-2gGh3cJMNjBrsHs';   // Excels_for_WWW: one tab per event (MLOPS_2026 ...)

function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.list) {
    if (!tokenOk(p.token)) return respond({ ok: false, error: 'forbidden' });
    return respond({ ok: true, access_token: ScriptApp.getOAuthToken(), workspace_id: workspace().getId(), version: VERSION,
                     tabs: sheetTabs() });
  }
  if (p.status) return respond(status(String(p.status)));
  return respond({ ok: true, service: 'conf42-upload', version: VERSION });
}

// v9: {tab title: gid} of Excels_for_WWW - the factory downloads a tab as CSV by gid (sheetcsv.py); {} when the sheet
// cannot be opened, so the token never fails because of it
function sheetTabs() {
  try {
    var out = {};
    SpreadsheetApp.openById(SHEET_ID).getSheets().forEach(function (sh) { out[sh.getName()] = sh.getSheetId(); });
    return out;
  } catch (err) { return {}; }
}

function doPost(e) {
  var data;
  try { data = JSON.parse(e.postData.contents); } catch (err) { return respond({ ok: false, error: 'bad json' }); }
  if (data.website) return respond({ ok: true, honeypot: true });   // honeypot -> pretend success
  try {
    if (data.action === 'start') return respond(start(data));
    if (data.action === 'finish') return respond(finish(data));
    if (data.action === 'probe') return respond(probe(data));
    if (data.action === 'recorded') return respond(recorded(data));
    if (data.action === 'aborted') return respond(recorded(data, true));
    if (data.action === 'dispatch') return respond(dispatch(data));
    if (data.action === 'credits') return respond(credits(data));
    if (data.action === 'sheet') return respond(sheet(data));
    if (data.action === 'titles') return respond(titles(data));
    if (data.action === 'restore') return respond(restore(data));
    if (data.action === 'feedback') return respond(feedback(data));
  } catch (err) {
    Logger.log(data.action + ': ' + err + '\n' + (err.stack || ''));
    return respond({ ok: false, error: String(err.message || err).slice(0, 200) });
  }
  return respond({ ok: false, error: 'bad action' });
}

// ---- start --------------------------------------------------------------------------

// Talk Highlights stills (v8): the recorder's PNG stills of the shared screen, one zip, added to a talk's upload folder
// after its video. An extra: it never changes the upload's status, and finish() never counts it towards "complete".
function stillsStart(data) {
  var slug = String((data.event || {}).slug || ''), errors = [];
  if (!/^[a-z][a-z0-9-]{2,40}$/.test(slug)) errors.push('event');
  var f = fileSpec('stills', data.stills, /\.zip$/i, MAX_STILLS, 'application/zip', errors);
  if (errors.length) return { ok: false, error: 'invalid', fields: errors };
  var folder = ownFolder(String(data.folder_id || ''), slug);
  if (!folder) return { ok: false, error: 'not found' };
  var info = readInfo(folder);
  if (!info || !info.files || !info.files.video) return { ok: false, error: 'not found' };
  var budget = spend(f.size, slug + '|stills|' + folder.getId());
  if (budget) return { ok: false, error: budget };
  var origin = ORIGINS.indexOf(String(data.origin || '')) >= 0 ? String(data.origin) : ORIGINS[0];
  var name = String(info.files.video.name || 'talk.mp4').replace(/\.mp4$/i, '') + ' - screen stills.zip';
  var url = session(folder, name, f, origin);
  info.files.stills = { name: name, size: f.size, original_name: f.original, id: '', md5_browser: '', md5_drive: '', status: 'uploading' };
  writeInfo(folder, info);
  return { ok: true, folder_id: folder.getId(), uploads: { stills: { upload_url: url, name: name } } };
}

function start(data) {
  if (data.stills && !data.video && !data.slides) return stillsStart(data);
  var ev = data.event || {}, talk = data.talk || {}, errors = [];
  var slug = String(ev.slug || '');
  if (!/^[a-z][a-z0-9-]{2,40}$/.test(slug)) errors.push('event');
  var label = clean(ev.label, 100) || slug;
  var key = String(talk.k || '');
  if (!/^[A-Za-z0-9_]{0,100}$/.test(key)) errors.push('talk');
  var names = (talk.names || []).map(function (n) { return clean(n, 80); }).filter(String).slice(0, 4);
  var typed = clean(data.typed, 80);
  var speaker = names.join(' & ') || typed;
  if (!speaker) errors.push('name');
  var files = [];
  if (data.video) files.push(fileSpec('video', data.video, /\.mp4$/i, MAX_VIDEO, 'video/mp4', errors));
  if (data.slides) files.push(fileSpec('slides', data.slides, /\.pdf$/i, MAX_SLIDES, 'application/pdf', errors));
  if (!files.length) errors.push('files');
  var part = data.part ? partSpec(data.part, data.timeline, errors) : null;
  if (errors.length) return { ok: false, error: 'invalid', fields: errors };

  var total = files.reduce(function (a, f) { return a + f.size; }, 0);
  var budget = spend(total, slug + '|' + (part ? part.room + '-' + part.seat : key || speaker.toLowerCase()));
  if (budget) return { ok: false, error: budget };

  var base = (part ? typed || speaker : speaker).replace(/[\\\/:*?"<>|]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 120) + ' - ' + label;
  var folder, info;
  if (data.folder_id) {                        // "add slides later": the same upload folder, if it really is one of ours
    folder = ownFolder(String(data.folder_id), slug);
    if (!folder) return { ok: false, error: 'not found' };
    info = readInfo(folder) || {};
  } else {
    var stamp = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd HH-mm');
    folder = part ? child(child(child(child(child(workspace(), '_parts'), slug), part.room), 'take-' + part.take), 'seat-' + part.seat + ' (' + Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd HH-mm-ss') + ')')
      : child(child(workspace(), slug), speaker.replace(/[\\\/:*?"<>|]+/g, ' ').slice(0, 120) + ' (' + stamp + ')');
    info = { conf42_upload: VERSION, created_at: new Date().toISOString(), files: {} };
  }
  info.event = { slug: slug, label: label };
  info.talk = { k: key, names: names, title: clean(talk.title, 300), slot_min: Number(talk.min) || 0 };
  info.typed = typed;
  info.matched = !!key;
  info.meta = sanitize(data.meta || {});
  if (part) {
    info.part = part;
    var tl = folder.getFilesByName('timeline.json');
    if (tl.hasNext()) tl.next().setContent(data.timeline); else folder.createFile('timeline.json', data.timeline, 'application/json');
  }
  info.status = 'uploading';
  info.updated_at = new Date().toISOString();
  var origin = ORIGINS.indexOf(String(data.origin || '')) >= 0 ? String(data.origin) : ORIGINS[0];
  var out = { ok: true, folder_id: folder.getId(), uploads: {} };
  files.forEach(function (f) {
    var name = base + (f.role === 'video' ? '.mp4' : '.pdf');
    var url = session(folder, name, f, origin);
    info.files[f.role] = { name: name, size: f.size, original_name: f.original, id: '', md5_browser: '', md5_drive: '', status: 'uploading' };
    out.uploads[f.role] = { upload_url: url, name: name };
  });
  writeInfo(folder, info);
  return out;
}

// one speaker's part of a talk recorded together, and the page's notes for lining it up
function partSpec(p, timeline, errors) {
  var out = { room: String(p.room || ''), take: Math.floor(Number(p.take)), seat: Math.floor(Number(p.seat)), of: Math.floor(Number(p.of)) || 0 };
  if (!/^[a-f0-9]{8,40}$/.test(out.room) || !(out.take >= 1 && out.take <= 99) || !(out.seat >= 1 && out.seat <= 40)) errors.push('part');
  try { if (typeof timeline !== 'string' || timeline.length > 3e6 || JSON.parse(timeline).room !== out.room) errors.push('timeline'); } catch (err) { errors.push('timeline'); }
  return out;
}

function fileSpec(role, f, pattern, max, type, errors) {
  var name = clean(f.name, 200), size = Number(f.size) || 0;
  if (!pattern.test(name)) errors.push(role + ' type');
  if (size <= 0 || size > max) errors.push(role + ' size');
  return { role: role, original: name, size: size, type: type };
}

// one per day for everyone + one per talk; null = fine, else the error the page shows
function spend(bytes, talkKey) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var day = Utilities.formatDate(new Date(), TZ, 'yyyyMMdd'), p = props();
    var raw = p.getProperty('budget');
    var b = raw ? JSON.parse(raw) : {};
    if (b.day !== day) b = { day: day, n: 0, bytes: 0, talks: {} };
    var t = b.talks[talkKey] || 0;
    if (b.n + 1 > DAILY_SESSIONS || b.bytes + bytes > DAILY_BYTES) return 'too many today';
    if (t + 1 > PER_TALK) return 'too many for this talk';
    b.n += 1; b.bytes += bytes; b.talks[talkKey] = t + 1;
    p.setProperty('budget', JSON.stringify(b));
    return null;
  } finally { lock.releaseLock(); }
}

// Drive API v3 resumable session opened with this script's token; Drive answers CORS for the given origin only
function session(folder, name, f, origin) {
  var res = UrlFetchApp.fetch('https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&supportsAllDrives=true&fields=id,name,size,md5Checksum', {
    method: 'post',
    contentType: 'application/json; charset=UTF-8',
    headers: {
      Authorization: 'Bearer ' + ScriptApp.getOAuthToken(),
      'X-Upload-Content-Type': f.type,
      'X-Upload-Content-Length': String(f.size),
      Origin: origin
    },
    payload: JSON.stringify({ name: name, parents: [folder.getId()], mimeType: f.type }),
    muteHttpExceptions: true
  });
  var h = lower(res.getAllHeaders());
  if (res.getResponseCode() !== 200 || !h.location) throw new Error('drive session: HTTP ' + res.getResponseCode() + ' ' + res.getContentText().slice(0, 200));
  return h.location;
}

// ---- finish -------------------------------------------------------------------------

function finish(data) {
  var folder = ownFolder(String(data.folder_id || ''), '');
  if (!folder) return { ok: false, error: 'not found' };
  var info = readInfo(folder);
  if (!info) return { ok: false, error: 'not found' };
  var md5 = data.md5 || {}, ok = true, report = {}, details = {};
  Object.keys(info.files || {}).forEach(function (role) {
    var f = info.files[role];
    if (f.status === 'complete') { report[role] = 'complete'; return; }
    if (data.roles && data.roles.indexOf(role) < 0) { if (role !== 'stills') ok = ok && f.status === 'complete'; report[role] = f.status; return; }
    var got = newest(folder, f.name);
    if (role === 'stills') {                   // an extra (v8): noted, never part of "complete"
      f.status = !got ? 'missing' : Number(got.size) === f.size ? 'complete' : 'incomplete';
      if (got) { f.id = got.id; f.md5_drive = got.md5Checksum || ''; f.drive_size = Number(got.size) || 0; }
      report[role] = f.status; return;
    }
    if (!got) { f.status = 'missing'; ok = false; report[role] = 'missing'; return; }
    f.id = got.id; f.md5_drive = got.md5Checksum || ''; f.drive_size = Number(got.size) || 0;
    f.md5_browser = /^[0-9a-f]{32}$/.test(String(md5[role] || '')) ? String(md5[role]) : '';
    if (f.drive_size !== f.size) f.status = 'incomplete';
    else if (f.md5_browser && f.md5_drive && f.md5_browser !== f.md5_drive) f.status = 'damaged';
    else f.status = 'complete';
    if (f.status !== 'complete') ok = false;
    report[role] = f.status;
  });
  Object.keys(info.files || {}).forEach(function (role) {   // what Drive itself holds: the page shows the comparison
    var f = info.files[role];
    details[role] = { status: f.status, size: f.drive_size || 0, md5: f.md5_drive || '', expected_size: f.size, browser_md5: f.md5_browser || '' };
  });
  info.status = ok ? 'complete' : 'problem';
  info.finished_at = new Date().toISOString();
  writeInfo(folder, info);
  return { ok: true, complete: ok, files: report, details: details };
}

// the newest file with this name in the folder (Drive allows twins: a retried upload makes one)
function newest(folder, name) {
  var q = "'" + folder.getId() + "' in parents and name = '" + name.replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "' and trashed = false";
  var r = UrlFetchApp.fetch('https://www.googleapis.com/drive/v3/files?supportsAllDrives=true&includeItemsFromAllDrives=true&orderBy=createdTime desc&pageSize=5' +
    '&fields=files(id,name,size,md5Checksum,createdTime)&q=' + encodeURIComponent(q), { headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() }, muteHttpExceptions: true });
  if (r.getResponseCode() !== 200) throw new Error('drive list: HTTP ' + r.getResponseCode());
  var files = JSON.parse(r.getContentText()).files || [];
  return files[0] || null;
}

// ---- factory helpers (token) ---------------------------------------------------------------

// the recorder's upload check (company networks): the real path, a session that is never completed
function probe(data) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var day = Utilities.formatDate(new Date(), TZ, 'yyyyMMdd'), p = props(), raw = p.getProperty('probes');
    var b = raw ? JSON.parse(raw) : {};
    if (b.day !== day) b = { day: day, n: 0 };
    if (++b.n > 1000) return { ok: false, error: 'too many today' };
    p.setProperty('probes', JSON.stringify(b));
  } finally { lock.releaseLock(); }
  var origin = ORIGINS.indexOf(String(data.origin || '')) >= 0 ? String(data.origin) : ORIGINS[0];
  var url = session(child(workspace(), '_probe'), 'upload check.bin', { size: 524288, type: 'application/octet-stream' }, origin);
  return { ok: true, upload_url: url };
}

// ---- the status page (conf42.com/<event>/factory, Marek 2026-11-13: a page per conference instead of emails) ------

// the recorder at Stop: who recorded what, before they choose Share or Abort
function recorded(data, aborted) {
  var ev = data.event || {}, talk = data.talk || {};
  var slug = String(ev.slug || '');
  if (!/^[a-z][a-z0-9-]{2,40}$/.test(slug)) return { ok: false, error: 'invalid' };
  var key = String(talk.k || '').replace(/[^A-Za-z0-9_]/g, '').slice(0, 100);
  var names = (talk.names || []).map(function (n) { return clean(n, 80); }).filter(String).slice(0, 4);
  var typed = clean(data.typed, 80);
  if (!key && !typed && !names.length) return { ok: false, error: 'invalid' };
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var folder = child(workspace(), slug), it = folder.getFilesByName('_recorded.json'), file = it.hasNext() ? it.next() : null;
    var log = {};
    try { log = file ? JSON.parse(file.getBlob().getDataAsString()) : {}; } catch (err) { log = {}; }
    var id = key || ('typed:' + (names.join(' & ') || typed).toLowerCase());
    var prev = log[id] || { count: 0 };
    if (aborted) {   // "Abort and start over": the last take of this talk was attempted, not finished
      log[id] = prev.at ? prev : { k: key, names: names, typed: typed, seconds: Math.round(Number(data.seconds) || 0), at: new Date().toISOString(), count: 1 };
      log[id].aborted = true; log[id].aborted_at = new Date().toISOString();
    } else {
      log[id] = { k: key, names: names, typed: typed, seconds: Math.round(Number(data.seconds) || 0), at: new Date().toISOString(), count: (prev.count || 0) + 1, aborted: false };
    }
    var ids = Object.keys(log);
    if (ids.length > 300) ids.sort(function (a, b) { return log[a].at < log[b].at ? -1 : 1; }).slice(0, ids.length - 300).forEach(function (x) { delete log[x]; });
    var text = JSON.stringify(log);
    if (file) file.setContent(text); else folder.createFile('_recorded.json', text, 'application/json');
    CacheService.getScriptCache().remove('status:' + slug);
  } finally { lock.releaseLock(); }
  return { ok: true };
}

// the event's uploads (talk.json of every upload folder still in the event folder) + the recorded pings
function status(slug) {
  if (!/^[a-z][a-z0-9-]{2,40}$/.test(slug)) return { ok: false, error: 'invalid' };
  var cache = CacheService.getScriptCache(), hit = cache.get('status:' + slug);
  if (hit) return JSON.parse(hit);
  var out = { ok: true, event: slug, at: new Date().toISOString(), uploads: [], recorded: {} };
  var evs = workspace().getFoldersByName(slug);
  if (evs.hasNext()) {
    var ev = evs.next(), ups = ev.getFolders();
    while (ups.hasNext()) {
      var f = ups.next(), info = readInfo(f);
      if (!info) continue;
      var v = (info.files || {}).video || {}, sl = (info.files || {}).slides || {};
      out.uploads.push({ folder: f.getName(), id: f.getId(), k: (info.talk || {}).k || '', names: (info.talk || {}).names || [], typed: info.typed || '',
                         status: info.status || '', created: info.created_at || '', finished: info.finished_at || '',
                         seconds: (info.meta || {}).seconds || 0, video: v.status || '', slides: sl.status || '', size: v.size || 0 });
    }
    var it = ev.getFilesByName('_recorded.json');
    if (it.hasNext()) { try { out.recorded = JSON.parse(it.next().getBlob().getDataAsString()); } catch (err) {} }
  }
  out.teams = teamParts(slug);
  out.manual = manualVideos();
  try { cache.put('status:' + slug, JSON.stringify(out), 60); } catch (err) {}
  return out;
}

// talks recorded together (v13): the newest take of every room, one line per part
function teamParts(slug) {
  var out = [];
  try {
    var ps = workspace().getFoldersByName('_parts'), ev = ps.hasNext() ? ps.next().getFoldersByName(slug) : null;
    var rooms = ev && ev.hasNext() ? ev.next().getFolders() : null;
    while (rooms && rooms.hasNext() && out.length < 40) {
      var room = rooms.next(), takes = room.getFolders(), best = null, n = 0;
      while (takes.hasNext()) { var t = takes.next(), k = Number(t.getName().replace(/\D/g, '')); if (k > n) { n = k; best = t; } }
      if (!best) continue;
      var row = { k: '', names: [], take: n, of: 0, created: '', parts: [] }, seats = best.getFolders();
      while (seats.hasNext()) {
        var i = readInfo(seats.next());
        if (!i || !i.part) continue;
        row.k = row.k || (i.talk || {}).k || ''; row.of = Math.max(row.of, i.part.of || 0);
        if (i.talk && i.talk.names.length > row.names.length) row.names = i.talk.names;
        if (i.created_at > row.created) row.created = i.created_at;
        row.parts.push({ seat: i.part.seat, name: i.typed || '', status: i.status || '' });
      }
      if (row.parts.length) out.push(row);
    }
  } catch (err) { Logger.log('teams: ' + err); }
  return out;
}

// every video in "Manual upload" (two folder levels deep): name, size, when, the folder it sits in
var VIDEO_EXT = /\.(mp4|mov|m4v|mkv|webm|avi|wmv)$/i;
function manualVideos() {
  var cache = CacheService.getScriptCache(), hit = cache.get('manual');
  if (hit) return JSON.parse(hit);
  var out = [];
  function walk(folder, path, depth) {
    var files = folder.getFiles();
    while (files.hasNext() && out.length < 500) {
      var f = files.next();
      if (VIDEO_EXT.test(f.getName())) out.push({ name: f.getName(), size: f.getSize(), created: f.getDateCreated().toISOString(), path: path });
    }
    if (depth < 2) { var subs = folder.getFolders(); while (subs.hasNext()) { var d = subs.next(); walk(d, path ? path + '/' + d.getName() : d.getName(), depth + 1); } }
  }
  try { walk(DriveApp.getFolderById(props().getProperty('MANUAL_ID') || MANUAL_ID), '', 0); } catch (err) { return []; }
  try { cache.put('manual', JSON.stringify(out), 60); } catch (err) {}
  return out;
}

// Descript said 402: out of AI credits / media minutes. One email, at most every 12 hours
function credits(data) {
  if (!tokenOk(data.token)) return { ok: false, error: 'forbidden' };
  var p = props(), last = Number(p.getProperty('credits_mail_at') || 0);
  if (Date.now() - last < 12 * 3600 * 1000) return { ok: true, skipped: 'sent less than 12 h ago' };
  var to = p.getProperty('NOTIFY_TO') || Session.getEffectiveUser().getEmail();
  var link = /^https:\/\/[\w.-]*descript\.com\//.test(String(data.top_up || '')) ? String(data.top_up) : 'https://web.descript.com/';
  var NL = String.fromCharCode(10);
  MailApp.sendEmail({ to: to, name: 'Conf42 factory', subject: 'Need more Descript credits',
    body: 'Descript is out of AI credits or media minutes, so the factory stopped editing' +
          (data.event ? ' (' + clean(data.event, 100) + (data.talk ? ', ' + clean(data.talk, 100) : '') + ')' : '') + '.' + NL + NL +
          'Top up: ' + link + NL + '(profile photo, top right > Settings > Usage > Top up)' + NL + NL +
          'Then start the factory again (GitHub Actions > factory cloud > Run workflow) - it carries on where it stopped.' });
  p.setProperty('credits_mail_at', String(Date.now()));
  snapLog('conf42-credits', 'sent', { source: 'conf42-upload', brand: 'conf42', event: clean(data.event, 100), recipients: 1,
                                      subject: 'Need more Descript credits' });
  return { ok: true };
}

// The recorder's Feedback form (v10): a speaker's note, up to 4 screenshots (JPEG) and the recorder's own log, as one
// email to the script's owner (script property NOTIFY_TO, else the account that deployed this). No address is in the
// page or in this file. Guards: honeypot (doPost), sizes, 40 a day.
var DAILY_FEEDBACK = 40, MAX_SHOT = 3 * 1024 * 1024;
function feedback(data) {
  var NL = String.fromCharCode(10);
  var text = String(data.text == null ? '' : data.text).replace(/\r/g, '').replace(/[\u0000-\u0008\u000b-\u001f]+/g, ' ').trim().slice(0, 5000);
  var images = (data.images instanceof Array ? data.images : []).slice(0, 4);
  if (!text && !images.length) return { ok: false, error: 'empty' };
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var day = Utilities.formatDate(new Date(), TZ, 'yyyyMMdd'), p = props();
    var b = JSON.parse(p.getProperty('feedback') || '{}');
    if (b.day !== day) b = { day: day, n: 0 };
    if (b.n + 1 > DAILY_FEEDBACK) return { ok: false, error: 'too many today' };
    b.n += 1;
    p.setProperty('feedback', JSON.stringify(b));
  } finally { lock.releaseLock(); }
  var name = clean(data.name, 120), ev = data.event || {}, reply = clean(data.reply, 200);
  if (!/^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+$/.test(reply)) reply = '';
  var files = [];
  images.forEach(function (im, i) {
    try {
      var bytes = Utilities.base64Decode(String((im || {}).data || ''));
      if (bytes.length && bytes.length <= MAX_SHOT) files.push(Utilities.newBlob(bytes, 'image/jpeg', 'screenshot ' + (i + 1) + '.jpg'));
    } catch (err) {}
  });
  var log = String(data.log == null ? '' : data.log).replace(/\r/g, '').slice(0, 200000);
  if (log) files.push(Utilities.newBlob(log, 'text/plain', 'recorder log.txt'));
  var mail = {
    to: props().getProperty('NOTIFY_TO') || Session.getEffectiveUser().getEmail(), name: 'Conf42 recorder',
    subject: 'Recorder feedback' + (name ? ' - ' + name : '') + (ev.label ? ' (' + clean(ev.label, 100) + ')' : ''),
    body: (text || '(no text, see the screenshots)') + NL + NL + '--' + NL +
          'From: ' + (name || 'not said') + NL + 'Event: ' + (clean(ev.label, 100) || '-') + NL +
          'Reply to: ' + (reply || 'no email left') + NL + 'Recorder: ' + clean(data.recorder, 40) + NL +
          'Attached: ' + (files.length ? files.map(function (f) { return f.getName(); }).join(', ') : 'nothing'),
    attachments: files
  };
  if (reply) mail.replyTo = reply;
  MailApp.sendEmail(mail);
  snapLog('conf42-feedback', 'sent', { source: 'conf42-upload', brand: 'conf42', event: clean(ev.label, 100), recipients: 1,
                                       subject: mail.subject, note: files.length + ' attachment(s)' });
  return { ok: true };
}

// YouTube links into the event's tab of Excels_for_WWW (see the header). Answers {ok, results: {key: what happened}}
function sheet(data) {
  if (!tokenOk(data.token)) return { ok: false, error: 'forbidden' };
  var tab = String(data.tab || '');
  if (!/^[A-Za-z0-9_]{3,40}$/.test(tab)) return { ok: false, error: 'bad tab' };
  var rows = (data.rows || []).slice(0, 300), results = {};
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(tab);
    if (!sh) return { ok: false, error: 'no tab ' + tab };
    var values = sh.getDataRange().getValues(), head = values[0].map(function (h) { return String(h).trim(); });
    var cN1 = head.indexOf('Name1'), cN2 = head.indexOf('Name2'), cT = head.indexOf('Title'), cY = head.indexOf('YouTube');
    if (cN1 < 0 || cY < 0) return { ok: false, error: 'no Name1 / YouTube column in ' + tab };
    var norm = function (s) { return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
    rows.forEach(function (r) {
      var key = clean(r.key || r.name1, 200), url = String(r.url || '');
      if (!/^https:\/\/youtu\.be\/[\w-]{11}$/.test(url)) { results[key] = 'bad link'; return; }
      var hits = [];
      for (var i = 1; i < values.length; i++) if (norm(values[i][cN1]) && norm(values[i][cN1]) === norm(r.name1)) hits.push(i);
      if (hits.length > 1 && cN2 >= 0) {
        var h2 = hits.filter(function (i) { return norm(values[i][cN2]) === norm(r.name2); });
        if (h2.length) hits = h2;
      }
      if (hits.length > 1 && cT >= 0) hits = hits.filter(function (i) { return norm(values[i][cT]) === norm(r.title); });
      if (hits.length !== 1) { results[key] = hits.length ? 'several rows match' : 'no row'; return; }
      var cell = sh.getRange(hits[0] + 1, cY + 1), have = String(values[hits[0]][cY]).trim();
      if (have === url) { results[key] = 'same'; return; }
      if (have && have !== String(r.was || '')) { results[key] = 'kept: ' + have.slice(0, 80); return; }
      cell.setValue(url);
      values[hits[0]][cY] = url;
      results[key] = 'written';
    });
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
  return { ok: true, tab: tab, results: results };
}

// v12: a speaker cut from the lineup whose video came late gets the row back (see the header)
function restore(data) {
  if (!tokenOk(data.token)) return { ok: false, error: 'forbidden' };
  var tab = String(data.tab || '');
  if (!/^[A-Za-z0-9_]{3,40}$/.test(tab)) return { ok: false, error: 'bad tab' };
  var rows = (data.rows || []).slice(0, 20), results = {}, max = Math.min(Number(data.max) || 6, 12);
  var norm = function (s) { return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var book = SpreadsheetApp.openById(SHEET_ID), sh = book.getSheetByName(tab);
    if (!sh) return { ok: false, error: 'no tab ' + tab };
    var backup = book.getSheetByName('Kopia arkusza ' + tab) || book.getSheetByName('Copy of ' + tab);
    rows.forEach(function (r) {
      var key = clean(r.key || r.name1, 200), url = String(r.url || '');
      if (!/^https:\/\/youtu\.be\/[\w-]{11}$/.test(url)) { results[key] = 'bad link'; return; }
      var values = sh.getDataRange().getValues(), head = values[0].map(function (h) { return String(h).trim(); });
      var cF = head.indexOf('Featured'), cTr = head.indexOf('Track'), cN1 = head.indexOf('Name1'), cY = head.indexOf('YouTube');
      if (cF < 0 || cTr < 0 || cN1 < 0 || cY < 0) { results[key] = 'no Featured / Track / Name1 / YouTube column'; return; }
      var cN2 = head.indexOf('Name2'), count = {}, last = {}, keynote = 0;
      for (var i = 1; i < values.length; i++) {
        if (!norm(values[i][cN1])) continue;
        if (norm(values[i][cN1]) === norm(r.name1) && (cN2 < 0 || norm(values[i][cN2]) === norm(r.name2))) { results[key] = 'there'; return; }
        if (norm(values[i][cF]) === 'yes') { keynote = i; continue; }
        var t = String(values[i][cTr]).trim();
        count[t] = (count[t] || 0) + 1;
        last[t] = i;
      }
      var track = '', after = keynote;                   // 0-based row the new one goes under
      if (!r.featured && !Object.keys(count).some(function (t) { return t; })) {
        after = last[''] || keynote;                     // a lineup without tracks yet: at the end
      } else if (!r.featured) {
        var room = (r.tracks || []).filter(function (t) { return t && count[t] && count[t] < max; });
        if (!room.length) { results[key] = 'every track is full (' + max + ' talks)'; return; }
        track = String(room[0]);
        after = last[track];
      }
      var from = 0;                                      // 1-based row in the backup tab, same columns only
      if (backup) {
        var old = backup.getDataRange().getValues();
        if (old[0].map(function (h) { return String(h).trim(); }).join('|') === head.join('|')) {
          for (var j = 1; j < old.length; j++) if (norm(old[j][cN1]) === norm(r.name1) && (cN2 < 0 || norm(old[j][cN2]) === norm(r.name2))) from = j + 1;
        }
      }
      if (!from && !(r.row && r.row.Name1)) { results[key] = 'no old row found'; return; }
      sh.insertRowAfter(after + 1);
      var dest = sh.getRange(after + 2, 1, 1, head.length);
      if (from) {
        backup.getRange(from, 1, 1, head.length).copyTo(dest);
      } else {
        dest.setValues([head.map(function (h) {
          var v = h && r.row[h] != null ? String(r.row[h]) : '';
          return /^[=+]/.test(v) ? "'" + v : v;          // a speaker's text is never a formula
        })]);
      }
      sh.getRange(after + 2, cTr + 1).setValue(track);
      sh.getRange(after + 2, cY + 1).setValue(url);
      SpreadsheetApp.flush();
      results[key] = 'restored' + (track ? ', track ' + track + ' now has ' + (count[track] + 1) : ', keynotes');
    });
  } finally {
    lock.releaseLock();
  }
  return { ok: true, tab: tab, results: results };
}

// "Run now" on conf42.com/factory: the page knows no GitHub token, this script holds a narrow one
// v11: a talk's Title cell follows the deck's first slide. Only the one row that matches the speaker(s), and only while
// the cell still holds the title the factory read (`was`) - a title somebody typed meanwhile is kept. The old title
// goes into the cell's note, so it can be put back by hand.
function titles(data) {
  if (!tokenOk(data.token)) return { ok: false, error: 'forbidden' };
  var tab = String(data.tab || '');
  if (!/^[A-Za-z0-9_]{3,40}$/.test(tab)) return { ok: false, error: 'bad tab' };
  var rows = (data.rows || []).slice(0, 100), results = {};
  var lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(tab);
    if (!sh) return { ok: false, error: 'no tab ' + tab };
    var values = sh.getDataRange().getValues(), head = values[0].map(function (h) { return String(h).trim(); });
    var cN1 = head.indexOf('Name1'), cN2 = head.indexOf('Name2'), cT = head.indexOf('Title');
    if (cN1 < 0 || cT < 0) return { ok: false, error: 'no Name1 / Title column in ' + tab };
    var norm = function (s) { return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
    rows.forEach(function (r) {
      var key = clean(r.key || r.name1, 200), title = clean(r.title, 200);
      if (title.length < 8) { results[key] = 'bad title'; return; }
      var hits = [];
      for (var i = 1; i < values.length; i++) if (norm(values[i][cN1]) && norm(values[i][cN1]) === norm(r.name1)) hits.push(i);
      if (hits.length > 1 && cN2 >= 0) {
        var h2 = hits.filter(function (i) { return norm(values[i][cN2]) === norm(r.name2); });
        if (h2.length) hits = h2;
      }
      if (hits.length > 1) hits = hits.filter(function (i) { return norm(values[i][cT]) === norm(r.was); });
      if (hits.length !== 1) { results[key] = hits.length ? 'several rows match' : 'no row'; return; }
      var have = String(values[hits[0]][cT]).trim();
      if (have === title) { results[key] = 'same'; return; }
      if (norm(have) !== norm(r.was)) { results[key] = 'kept: ' + have.slice(0, 80); return; }
      var cell = sh.getRange(hits[0] + 1, cT + 1);
      cell.setValue(title);
      cell.setNote('Title before the deck: ' + have + ' (factory, ' + new Date().toISOString().slice(0, 10) + ')');
      values[hits[0]][cT] = title;
      results[key] = 'written';
    });
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
  return { ok: true, tab: tab, results: results };
}

function dispatch(data) {
  if (!tokenOk(data.token)) return { ok: false, error: 'forbidden' };
  var pat = props().getProperty('GITHUB_PAT');
  if (!pat) return { ok: false, error: 'no GITHUB_PAT' };
  var inputs = { event: String(data.event || 'all').replace(/[^a-z0-9-]/g, '').slice(0, 40) || 'all' };
  if (data.dry_run) inputs.dry_run = 'true';
  var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO + '/actions/workflows/' + WORKFLOW + '/dispatches', {
    method: 'post', contentType: 'application/json', muteHttpExceptions: true,
    headers: { Authorization: 'Bearer ' + pat, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28' },
    payload: JSON.stringify({ ref: 'main', inputs: inputs })
  });
  return r.getResponseCode() === 204 ? { ok: true } : { ok: false, error: 'github ' + r.getResponseCode() };
}

// ---- Drive bits ----------------------------------------------------------------------------

function workspace() {
  var id = props().getProperty('WORKSPACE_ID') || WORKSPACE_ID;
  try { return DriveApp.getFolderById(id); }
  catch (err) { throw new Error('No access to the Speaker Workspace ' + id + ' (' + err + ')'); }
}

function child(parent, name) {
  var it = parent.getFoldersByName(name);
  return it.hasNext() ? it.next() : parent.createFolder(name);
}

// an upload folder this script made: it has talk.json and sits in Workspace/<slug>/, or it is one speaker's part in
// Workspace/_parts/<slug>/<room>/<take>/ (v13)
function ownFolder(id, slug) {
  if (!/^[\w-]{10,}$/.test(id)) return null;
  try {
    var f = DriveApp.getFolderById(id), ps = f.getParents();
    if (!ps.hasNext()) return null;
    var up = [ps.next()], root = workspace().getId();
    while (up.length < 6 && up[up.length - 1].getId() !== root) {
      var next = up[up.length - 1].getParents();
      if (!next.hasNext()) return null;
      up.push(next.next());
    }
    if (up[up.length - 1].getId() !== root) return null;
    var ev = up.length === 2 ? up[0] : up.length === 5 && up[3].getName() === '_parts' ? up[2] : null;
    if (!ev || (slug && ev.getName() !== slug)) return null;
    return f.getFilesByName('talk.json').hasNext() ? f : null;
  } catch (err) { return null; }
}

function readInfo(folder) {
  var it = folder.getFilesByName('talk.json');
  if (!it.hasNext()) return null;
  try { return JSON.parse(it.next().getBlob().getDataAsString()); } catch (err) { return null; }
}

function writeInfo(folder, info) {
  var text = JSON.stringify(info, null, 2), it = folder.getFilesByName('talk.json');
  if (it.hasNext()) it.next().setContent(text);
  else folder.createFile('talk.json', text, 'application/json');
}

// ---- small things --------------------------------------------------------------------------

function sanitize(m) {   // the recorder's numbers and words about the recording; nothing else is kept
  var out = {};
  Object.keys(m).slice(0, 40).forEach(function (k) {
    if (!/^[a-z_]{1,30}$/.test(k)) return;
    var v = m[k];
    if (typeof v === 'number' && isFinite(v)) out[k] = v;
    else if (typeof v === 'boolean') out[k] = v;
    else if (typeof v === 'string') out[k] = v.slice(0, /^deck_marks/.test(k) ? 6000 : 300);   // v8: deck_marks (where the deck turns, for the factory)
  });
  return out;
}
function clean(s, n) { return String(s == null ? '' : s).replace(/[\u0000-\u001f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n); }
function lower(h) { var o = {}; Object.keys(h).forEach(function (k) { o[k.toLowerCase()] = String(h[k]); }); return o; }
function props() { return PropertiesService.getScriptProperties(); }
function tokenOk(t) { var want = props().getProperty('UPLOAD_TOKEN'); return !!want && String(t || '') === want; }
function respond(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

// run once in the editor: authorises the scopes and proves the folder is reachable + writable
function selftest() {
  var w = workspace();
  var f = w.createFolder('_selftest ' + new Date().toISOString());
  writeInfo(f, { selftest: true });
  Logger.log('ok: %s can write to %s (%s)', Session.getEffectiveUser().getEmail(), w.getName(), w.getId());
  f.setTrashed(true);
  if (!props().getProperty('UPLOAD_TOKEN')) Logger.log('WARNING: set the UPLOAD_TOKEN script property');
  var ss = SpreadsheetApp.openById(SHEET_ID);   // v7: asks for the spreadsheet permission, proves the sheet opens
  Logger.log('ok: %s opens with %s tabs', ss.getName(), ss.getSheets().length);
}

// ---- Snap's mail log (Marek 2026-12-05) -----------------------------------------------------------
// "tie all automated emails to the Snap tool, so it appears in its logs and is debuggable": every send (and every
// failed one) is reported to scan.sreday.com/snap (Log menu, "Automated mail"). Script Property SNAP_MAIL_KEY =
// Snap's DATA_DIR/snap/mailkey (never in this file: the repo is public); without it nothing is reported. The report
// never stops or slows a send by more than a moment, and never throws. Same helper in every form script.
function snapLog(flow, outcome, f) {
  try {
    var key = PropertiesService.getScriptProperties().getProperty('SNAP_MAIL_KEY');
    if (!key) return;
    f = f || {};
    var body = { flow: flow, outcome: outcome, source: f.source || 'apps-script', brand: f.brand || '', event: f.event || '',
                 recipients: f.recipients || 0, subject: f.subject || '', reason: f.reason ? String(f.reason) : '',
                 note: f.note || '', thread: f.thread || '', every: f.every || 0 };
    UrlFetchApp.fetch('https://scan.sreday.com/snap/api/mail', { method: 'post', contentType: 'application/json',
      headers: { Authorization: 'Bearer ' + key }, payload: JSON.stringify(body), muteHttpExceptions: true });
  } catch (err) {
    Logger.log('Snap mail log: report not taken: ' + err);
  }
}
function threadOf(message) {
  try { return message.getThread().getId(); } catch (err) { return ''; }
}
// Editor test: run once after pasting SNAP_MAIL_KEY (it also grants "connect to an external service"). Sends no
// email; Snap's Log menu then lists this flow as "last heard from" just now.
function testSnapLog() {
  snapLog('conf42-feedback', 'checked', { source: 'conf42-upload' });
}
