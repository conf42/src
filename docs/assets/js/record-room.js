// conf42.com/record/team (2026-12-30): this page's line to the room (Badger, together/together.go), in a Web Worker of
// its own so it keeps asking once a second while the speaker is in another window, and never touches the recording.
// One message, "sync": what happened here since, and the room as it is now. Nothing recorded depends on the answer: when
// the room can't be reached the page carries on, and what was pressed is sent again until it arrives.
// Each answer also sets the clock: the server says when the question came and when the answer left, so the quickest
// answers tell how far this computer's clock is from the room's, to a few thousandths of a second.
var API = '', room = '', key = '', n = 0, queue = [], reads = [], timer = 0, busy = false, again = false, synced = false, lastOk = 0, down = false, best = null, slow = false, offAt = 0, watching = 0;
function clock() { return performance.timeOrigin + performance.now(); }
// the four rooms' cards (A to D), every 3 seconds while somebody is choosing one
function look() {
  clearTimeout(watching); watching = 0;
  if (room) return;
  var ctl = new AbortController(), t = setTimeout(function () { ctl.abort(); }, 8000);
  fetch(API + '/rooms', { signal: ctl.signal }).then(function (r) { return r.json(); }).then(function (j) { if (!room && j.rooms) postMessage({ type: 'rooms', rooms: j.rooms }); }, function () { if (!room) postMessage({ type: 'rooms', rooms: null }); })
    .then(function () { clearTimeout(t); if (!room) watching = setTimeout(look, 3000); });
}
function call(path, body) {
  var c0 = clock(), ctl = new AbortController(), t = setTimeout(function () { ctl.abort(); }, 8000);
  return fetch(API + path, { method: 'POST', body: JSON.stringify(body), signal: ctl.signal }).then(function (r) {
    return r.json().then(function (j) { return { status: r.status, j: j, c0: c0, c1: clock() }; });
  }).finally(function () { clearTimeout(t); });
}
function measure(r) {
  if (!r.j.t0) return;
  var rtt = (r.c1 - r.c0) - (r.j.t1 - r.j.t0);
  if (rtt < 0) return;
  reads.push({ at: r.c1, off: ((r.j.t0 - r.c0) + (r.j.t1 - r.c1)) / 2, rtt: rtt });
  while (reads.length > 60 || (reads.length > 5 && r.c1 - reads[0].at > 60000)) reads.shift();
  best = reads.reduce(function (a, b) { return b.rtt < a.rtt ? b : a; });
  if (r.c1 - offAt > 10000) { offAt = r.c1; postMessage({ type: 'offset', at: Math.round(best.at), off: Math.round(best.off * 10) / 10, rtt: Math.round(best.rtt) }); }
  if (!synced && reads.length >= 5 && best.rtt < 700) { synced = true; add('synced', 1); }
}
function add(type, val, text, rev) { n = Math.max(n + 1, Date.now()); queue.push({ n: n, type: type, val: val || 0, text: text || '', rev: rev || 0 }); }
function later(ms) { clearTimeout(timer); if (room) timer = setTimeout(sync, ms); }
function sync() {
  if (!room) return;
  if (busy) { again = true; return; }
  busy = true; again = false;
  var sent = queue.slice(0, 50), mine = key;
  call('/sync', { room: room, key: key, events: sent }).then(function (r) {
    if (mine !== key) return;
    if (r.status === 410) { room = ''; postMessage({ type: 'gone' }); look(); return; }
    if (!r.j.ok) throw new Error(r.j.error || r.status);
    if (r.j.in) queue.splice(0, sent.length);   // not in yet: kept for later
    lastOk = Date.now(); if (down) { down = false; postMessage({ type: 'link', ok: true }); }
    measure(r);
    postMessage({ type: 'state', room: r.j.room || null, seat: r.j.seat, in: r.j.in, off: best ? best.off : 0, at: r.c1 });
  }).catch(function () {
    if (!down && Date.now() - lastOk > 5000) { down = true; postMessage({ type: 'link', ok: false }); }
  }).then(function () { busy = false; later(again || (queue.length && !down) ? 60 : reads.length < 6 ? 300 : slow ? 4000 : 1000); });
}
function enter(path, body) {
  call(path, body).then(function (r) {
    if (!r.j.ok) { postMessage({ type: 'refused', why: r.j.error || String(r.status) }); return; }
    room = r.j.room; key = r.j.key; queue = []; reads = []; synced = false; best = null; lastOk = Date.now();
    postMessage({ type: 'joined', room: room, key: key, seat: r.j.seat });
    sync();
  }, function () { postMessage({ type: 'refused', why: 'network' }); });
}
onmessage = function (e) {
  var m = e.data;
  if (m.type === 'api') API = m.url;
  else if (m.type === 'look') look();
  else if (m.type === 'enter') enter('/enter', { door: m.door, event: m.event, talk: m.talk, name: m.name, want: m.want });
  else if (m.type === 'back') { room = m.room; key = m.key; queue = []; reads = []; synced = false; best = null; lastOk = Date.now(); sync(); }
  else if (m.type === 'ev') { add(m.what, m.val, m.text, m.rev); if (room) { if (busy) again = true; else { clearTimeout(timer); sync(); } } }
  else if (m.type === 'slow') slow = m.on;
  else if (m.type === 'leave') { add('leave'); var r = room, k = key; call('/sync', { room: r, key: k, events: queue }).catch(function () {}); room = ''; clearTimeout(timer); look(); }
};
