// conf42.com/record (Marek 2026-10-22): the recorder's engine, in a Web Worker so it keeps going at full speed when the
// speaker switches to another window for a demo (a hidden tab's own timers and animation frames are throttled).
// Every 1/60 s it draws the frame - the slide or the shared screen in the window, the camera(s) in the circle(s), the
// event's overlay on top - shows it on the page and, while recording, encodes it: WebCodecs H.264 1080p60 (VBR
// ~2.5 Mbit/s) + AAC 128k mono, muxed by mp4-muxer into a fragmented MP4 (every 2 s keyframe is a fragment, so a
// recording cut short by a crash still plays up to that point). The MP4 goes to two places at once: the file the
// speaker picked (written as it records, committed when it ends) and a copy in the browser's private storage (OPFS,
// written in place), which the page offers back as a download if the first one didn't make it.
// The picture follows the audio clock (samples counted), so the voice and the face never drift apart, even over 2 hours.
importScripts('vendor/mp4-muxer-5.1.3.min.js');

var W = 1920, H = 1080, FPS = 60, KEY_EVERY = 2 * FPS, VBITRATE = 2500000, MAX_US = 2 * 3600 * 1e6;
// the sound is what matters most (Marek 2026-10-22): the highest AAC bitrate the browser takes, mono
var ABITRATES = [320000, 256000, 192000, 128000];
var OPFS_MP4 = 'c42-recording.mp4', OPFS_META = 'c42-recording.json';

var cv = new OffscreenCanvas(W, H), x = cv.getContext('2d', { alpha: false });
var light = new OffscreenCanvas(32, 18), lx = light.getContext('2d', { willReadFrequently: true });
var geo = null, overlay = null, slide = null, source = 'slides', bg = '#111';
var frameNo = 0, previewEvery = 2, dx = null, visible = true;
// only what changed is drawn again (Marek 2026-10-23: "optimize the hell out of it"): the canvas keeps the last frame,
// a new camera or screen picture repaints just its own box, anything else (layout, overlay, slide, source) the whole
// frame. A frame with nothing new isn't drawn at all - the encoder gets the same canvas again
var dirty = true, wasRec = false, pvStale = true, wasHeld = false, dim = false;
// the preview gets only what changed too (Marek 2026-10-24, "run on a potato"): the boxes painted since its last copy -
// a camera frame is its circle, ~6 % of the picture - unless the whole frame changed, it was resized, shown again or blurred
var pvFull = true, pvBoxes = [];
// a frame with nothing new isn't copied again either (Marek 2026-10-24: "deck-only could be 15 fps"): with a video chip
// the encoder gets the last picture once more, stamped for its slot (next to free there), so the file is a true 60 fps.
// Without one, or once saver mode is on, it's lean (Marek 2026-10-26, "the most potato hardware in the galaxy"): an
// unchanged slot isn't encoded at all, the last frame in the file just lasts until the next change (MP4 frames each
// carry their own length). Every change still lands in its own 1/60 s slot, at full size and sharpness; a still slide
// costs a keyframe every 2 s, a 30 fps camera 30 frames a second. Without a video chip: 87 % -> 63 % CPU. The one catch:
// tools guess such a file's frame rate from its frames, so one with a 30 fps camera reads as 30 fps
var cvChanged = true, noCam = false;   // "Only my voice" picked: the empty Me side says where to turn the camera on
var rec = null;

function post(m, t) { self.postMessage(m, t || []); }

// a MediaStreamTrackProcessor's frames (sent over from the page): keep the newest, close the rest
function feed(readable, put) {
  var reader = readable.getReader(), live = { stop: function () { try { reader.cancel(); } catch (e) {} } };
  (function pump() {
    reader.read().then(function (r) {
      if (r.done) { put(null); return; }
      put(r.value); pump();
    }).catch(function () { put(null); });
  })();
  return live;
}
var cams = [{ feed: null, frame: null, zoom: 1 }, { feed: null, frame: null, zoom: 1 }], scr = { feed: null, frame: null };
function setFrame(slot) { return function (f) { if (slot.frame) slot.frame.close(); slot.frame = f; slot.fresh = true; }; }

function cover(src, sw, sh, dx, dy, dw, dh, up, zoom, pan) {
  // src scaled to fill dx,dy,dw,dh, cropped centred (up: a little nearer the top, where the face usually is); zoom > 1 crops in,
  // and then the speaker may drag the crop around (pan, -1..1 each way; Marek 2026-10-24) - only when zoomed
  var s = Math.max(dw / sw, dh / sh) * (zoom || 1), cw = dw / s, ch = dh / s, fx = .5, fy = up ? .4 : .5;
  if (pan && zoom > 1) { fx = Math.max(0, Math.min(1, fx + pan[0] / 2)); fy = Math.max(0, Math.min(1, fy + pan[1] / 2)); }
  x.drawImage(src, (sw - cw) * fx, (sh - ch) * fy, cw, ch, dx, dy, dw, dh);
}
function contain(src, sw, sh, r) {
  var s = Math.min(r[2] / sw, r[3] / sh), w = sw * s, h = sh * s;
  x.drawImage(src, r[0] + (r[2] - w) / 2, r[1] + (r[3] - h) / 2, w, h);
}

// the empty window before anything is added (Marek 2026-10-23): a transparency grid and what goes there
var checker = null, checkerBg = '';
function tint(hex, w) {   // the conference colour, w of the way to white
  var m = /^#?([0-9a-f]{2})([0-9a-f]{2})([0-9a-f]{2})/i.exec(hex) || [0, '88', '99', 'bb'];
  return 'rgb(' + [1, 2, 3].map(function (i) { var v = parseInt(m[i], 16); return Math.round(v + (255 - v) * w); }).join(',') + ')';
}
function checkers() {
  if (!checker || checkerBg !== bg) {   // tinted with the conference's colour (Marek 2026-10-23)
    var c = new OffscreenCanvas(80, 80), g = c.getContext('2d');
    g.fillStyle = tint(bg, .82); g.fillRect(0, 0, 80, 80); g.fillStyle = tint(bg, .68); g.fillRect(0, 0, 40, 40); g.fillRect(40, 40, 40, 40);
    checker = x.createPattern(c, 'repeat'); checkerBg = bg;
  }
  return checker;
}
function empty(r) {
  x.fillStyle = checkers(); x.fillRect(r[0], r[1], r[2], r[3]);
  // what's missing, by the side picked (Marek 2026-10-24)
  var t = source === 'screen' ? 'Your shared screen will appear here' : source === 'none' ? (noCam ? 'Allow camera in step 2 to see yourself here' : 'Your camera will appear here') : 'Your slides will appear here', fs = Math.round(r[2] / 30);
  x.font = '700 ' + fs + 'px system-ui, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  var tw = x.measureText(t).width + fs * 1.6, th = fs * 2.2, cx = r[0] + r[2] / 2, cy = r[1] + r[3] / 2;
  x.fillStyle = 'rgba(15,23,51,.82)'; x.beginPath(); x.roundRect(cx - tw / 2, cy - th / 2, tw, th, th / 2); x.fill();
  x.fillStyle = '#ffffff'; x.fillText(t, cx, cy);
}

function draw() {
  x.fillStyle = bg; x.fillRect(0, 0, W, H);
  if (!geo) return;
  var r = geo.rect, f = scr.frame;
  x.save(); x.beginPath(); x.rect(r[0], r[1], r[2], r[3]); x.clip();
  if (source === 'screen' && f) contain(f, f.displayWidth, f.displayHeight, r);
  // on whole pixels: the page is rendered at exactly this size, and a half-pixel offset would resample (blur) it
  else if (source === 'slides' && slide) x.drawImage(slide, Math.round(r[0] + (r[2] - slide.width) / 2), Math.round(r[1] + (r[3] - slide.height) / 2));
  else if (source === 'none' && cams[0].frame) { var c = cams[0].frame; cover(c, c.displayWidth, c.displayHeight, r[0], r[1], r[2], r[3], true, cams[0].zoom, cams[0].pan); }   // no slides: the camera alone in the big window
  else if (!rec) empty(r);   // nothing in the window yet: the placeholder, in the preview only
  x.restore();
  geo.cams.forEach(function (g, i) {
    var c = cams[i].frame, d = 2 * g[2] + 6;
    if (!c) {   // no camera picture yet (first visit, still opening): the same grid as the empty window, in the preview only
      if (!rec) { x.save(); x.beginPath(); x.arc(g[0], g[1], d / 2, 0, 2 * Math.PI); x.clip(); x.fillStyle = checkers(); x.fillRect(g[0] - d / 2, g[1] - d / 2, d, d); x.restore(); }
      return;
    }
    // clipped to the circle: the square around it reaches into the slides' window in co-talk (Marek 2026-10-23)
    x.save(); x.beginPath(); x.arc(g[0], g[1], d / 2, 0, 2 * Math.PI); x.clip();
    cover(c, c.displayWidth, c.displayHeight, g[0] - d / 2, g[1] - d / 2, d, d, true, cams[i].zoom, cams[i].pan);
    x.restore();
  });
  if (overlay) x.drawImage(overlay, 0, 0);
}
function paint(b) {
  if (pvBoxes.length > 24) { pvBoxes = []; pvFull = true; }   // a long time without a preview copy: the next one is a full one   // the whole frame, within box b only (a rectangle clip: the GPU touches just those pixels)
  x.save(); x.beginPath(); x.rect(b[0], b[1], b[2], b[3]); x.clip(); draw(); x.restore();
}
function box(l, t, w, h) { var a = Math.floor(l) - 2, b = Math.floor(t) - 2; return [a, b, Math.ceil(l + w) + 2 - a, Math.ceil(t + h) + 2 - b]; }
// ── a team recording (conf42.com/record/team, 2026-12-30): each speaker's page records its own file, in one of two
// scenes, 'show' (their slides or screen in the window, them in the circle) or 'big' (their camera, full frame). Both
// overlays wait here, so a switch is one message and one frame, noted at the frame it lands on: the factory cuts by it.
// The preview is not the file but the finished talk: the team's layout, with this file's own picture cut in the same
// way the factory cuts it (tm.views, record_team.html)
var scenes = null, scene = '', tm = null, SHOW = [373.1, 203.75, 1532.9, 862.25], FACE = [188, 188, 157], BIG = [84.87, 47.74, 1750.26, 984.52];
function crop(s, w, h) {   // the middle of box s, in the shape of w x h
  var k = Math.min(s[2] / w, s[3] / h); return [s[0] + (s[2] - w * k) / 2, s[1] + (s[3] - h * k) / 2, w * k, h * k];
}
function drawTeam() {
  var V = tm.views[tm.view], g = dx, k = g.canvas.width / W, m = V.mine, r = V.rect, s;
  g.save(); g.setTransform(k, 0, 0, k, 0, 0); g.imageSmoothingQuality = k < 1 ? 'high' : 'low';
  g.fillStyle = '#10162c'; g.fillRect(0, 0, W, H);
  if (r && tm.own) g.drawImage(cv, SHOW[0], SHOW[1], SHOW[2], SHOW[3], r[0], r[1], r[2], r[3]);
  else if (r && tm.slide) { var z = Math.min(r[2] / tm.slide.width, r[3] / tm.slide.height), w = tm.slide.width * z, h = tm.slide.height * z; g.fillStyle = bg; g.fillRect(r[0], r[1], r[2], r[3]); g.drawImage(tm.slide, r[0] + (r[2] - w) / 2, r[1] + (r[3] - h) / 2, w, h); }
  else if (r) { g.fillStyle = '#dfe5fb'; g.font = '700 44px system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(tm.note || '', r[0] + r[2] / 2, r[1] + r[3] / 2, r[2] - 80); }
  if (m) {
    g.save(); g.beginPath(); if (m.length === 3) g.arc(m[0], m[1], m[2] + 2, 0, 2 * Math.PI); else g.rect(m[0], m[1], m[2], m[3]); g.clip();
    var to = m.length === 3 ? [m[0] - m[2] - 2, m[1] - m[2] - 2, 2 * m[2] + 4, 2 * m[2] + 4] : m;
    s = scene === 'show' ? [FACE[0] - FACE[2], FACE[1] - FACE[2], 2 * FACE[2], 2 * FACE[2]] : BIG;
    s = crop(s, to[2], to[3]); g.drawImage(cv, s[0], s[1], s[2], s[3], to[0], to[1], to[2], to[3]); g.restore();
  }
  g.drawImage(V.overlay, 0, 0); g.restore();
}
// the file's clock against the computer's, every 5 s: with the room's offset (record-room.js) the factory knows which
// moment of this file is which moment of everybody else's
function clockNote() { if (rec && rec.w0 && rec.team) post({ type: 'clock', us: Math.round(now()), at: performance.timeOrigin + performance.now() }); }
function render() {
  if (dirty || !geo) { draw(); dirty = false; pvStale = cvChanged = pvFull = true; }
  else {
    var r = geo.rect;
    if ((source === 'screen' && scr.fresh) || (source === 'none' && cams[0].fresh)) { var b0 = box(r[0], r[1], r[2], r[3]); paint(b0); pvBoxes.push(b0); pvStale = cvChanged = true; }
    geo.cams.forEach(function (g, i) {
      if (!cams[i].fresh) return;
      var d = 2 * g[2] + 6;
      var b1 = box(g[0] - d / 2, g[1] - d / 2, d, d); paint(b1); pvBoxes.push(b1); pvStale = cvChanged = true;
    });
  }
  scr.fresh = cams[0].fresh = cams[1].fresh = false;
}

function brightness() {
  var sigs = [];
  cams.forEach(function (s, i) {
    if (!s.frame) return;
    lx.drawImage(s.frame, 0, 0, 32, 18);
    var p = lx.getImageData(0, 0, 32, 18).data, sum = 0, g = [];
    for (var k = 0; k < p.length; k += 4) { var l = .2126 * p[k] + .7152 * p[k + 1] + .0722 * p[k + 2]; g.push(l); sum += l; }
    sigs[i] = g;
    post({ type: 'light', slot: i, luma: sum / (p.length / 4) });
  });
  // the two cameras alike? (the page suggests removing the 2nd when it's one person twice): the correlation of the
  // two 32 x 18 grey pictures, 1 = the same picture
  if (sigs[0] && sigs[1]) post({ type: 'alike', r: corr(sigs[0], sigs[1]) });
}
// a shaky camera (Marek 2026-10-24: "put the laptop on a more stable surface"): the whole picture moving back and forth,
// not just the speaker. 4 times a second a 64 x 36 grey copy is matched against the last one for the shift (up to 3 px
// each way) that lines them up best; a shaky camera keeps finding small shifts that flip direction, while a person
// moving in front of a still background lines up best at no shift
var SW = 64, SH = 36, shk = new OffscreenCanvas(SW, SH), sx = shk.getContext('2d', { willReadFrequently: true }), shkPrev = null, shkLog = [], shkOn = false;
function shake() {
  var f = cams[0].frame;
  if (!f) { shkPrev = null; shkLog = []; return; }
  sx.drawImage(f, 0, 0, SW, SH);
  var p = sx.getImageData(0, 0, SW, SH).data, g = new Float32Array(SW * SH);
  for (var i = 0; i < g.length; i++) g[i] = .3 * p[i * 4] + .59 * p[i * 4 + 1] + .11 * p[i * 4 + 2];
  if (shkPrev) {
    var best = 1e9, bx = 0, by = 0, zero = 0;
    for (var dy = -3; dy <= 3; dy++) for (var dx = -3; dx <= 3; dx++) {
      var e = 0, n = 0;
      for (var y = 4; y < SH - 4; y++) for (var x = 4; x < SW - 4; x++) { e += Math.abs(g[y * SW + x] - shkPrev[(y + dy) * SW + x + dx]); n++; }
      e /= n; if (!dx && !dy) zero = e;
      if (e < best) { best = e; bx = dx; by = dy; }
    }
    var moved = (bx || by) && best < zero * .8 && zero > 2;   // clearly better lined up somewhere else: the whole picture moved
    shkLog.push(moved ? [bx, by] : null); if (shkLog.length > 12) shkLog.shift();
    var hits = shkLog.filter(Boolean), flips = 0;
    for (var k = 1; k < hits.length; k++) if (hits[k][0] * hits[k - 1][0] < 0 || hits[k][1] * hits[k - 1][1] < 0) flips++;
    var on = hits.length >= 5 && flips >= 2;   // over the last 3 s: moving often, and back and forth
    if (on !== shkOn) { shkOn = on; post({ type: 'shaky', on: on }); }
  }
  shkPrev = g;
}
function corr(a, b) {
  var n = a.length, ma = 0, mb = 0, sab = 0, saa = 0, sbb = 0, i;
  for (i = 0; i < n; i++) { ma += a[i]; mb += b[i]; }
  ma /= n; mb /= n;
  for (i = 0; i < n; i++) { var da = a[i] - ma, db = b[i] - mb; sab += da * db; saa += da * da; sbb += db * db; }
  return saa && sbb ? sab / Math.sqrt(saa * sbb) : 0;   // a flat picture (a camera still starting) proves nothing
}

// the clock: the wall clock, gently pulled onto the audio clock (samples counted). Audio arrives in bursts, so the
// offset between the two is smoothed over a few seconds: the picture runs evenly and still never drifts from the voice
function now() { return rec && rec.w0 ? ((rec.paused || performance.now()) - rec.w0) * 1000 + rec.off : 0; }   // stands still while paused
function heard(us) {
  var w = performance.now();
  if (!rec.w0) { rec.w0 = w; rec.off = us; return; }
  var err = us - ((w - rec.w0) * 1000 + rec.off);
  rec.off += Math.max(-2000, Math.min(2000, err * .005));
}

function tick() {
  if (!!rec !== wasRec) { wasRec = !!rec; dirty = true; }   // the empty window's placeholder is the preview's only
  var held = !!(rec && rec.paused), encoding = !!(rec && rec.muxer && !rec.stopping && !held);
  // a card over the page (the welcome card, Marek 2026-10-23): the preview soft and dark, at 10 fps. Paused stays sharp
  // and live (Marek 2026-10-25): the speaker may be changing the setup and wants to see it
  var soft = dim, showing = dx && visible && frameNo % (soft ? 6 : rec && rec.half ? 4 : previewEvery) === 0;   // saver: preview at 15 fps
  // on the 60 fps grid: frame n at n/60 s of the clock. Each tick fills the next slot (the timer's jitter is absorbed);
  // only when the loop is more than 3 frames behind (a stalled machine) are the slots in between left out. A laptop
  // that can't keep up gets saver mode (the page decides, Marek 2026-10-23): the file stays 60 fps at full size and
  // sharpness, but only every other frame is drawn - the one in between is the same picture again (no copy), which
  // the encoder turns into a few bytes
  var at = encoding ? now() * FPS / 1e6 : 0, n = encoding ? rec.lastN + 1 : 0;
  if (encoding && at > n + 3) n = Math.round(at);
  var due = encoding && at >= n - .5, fresh = due && (!rec.half || n % 2 === 0 || !rec.lastVf);
  if (fresh || showing) render();
  if (fresh && rec.team && rec.shown !== scene + '|' + source) { rec.shown = scene + '|' + source; post({ type: 'shown', us: Math.round(n * 1e6 / FPS), scene: scene, source: source }); }
  if (rec && rec.team && frameNo % (5 * FPS) === 0) clockNote();   // not recording: drawn only for the preview, at its 30 fps
  if (encoding) {
    if (due) {
      var key = n - rec.lastKey >= KEY_EVERY || rec.lastKey < 0, changed = fresh && (cvChanged || !rec.lastVf);
      if (rec.lean && !changed && !key) rec.frames++;   // lean: nothing new, the frame before covers this slot too
      else if (rec.venc.state === 'configured' && rec.venc.encodeQueueSize < 10) {   // a failed encoder: its rebuild is on the way
        var ts = { timestamp: Math.round(n * 1e6 / FPS), duration: Math.round(1e6 / FPS) }, vf;
        if (changed) {
          vf = new VideoFrame(cv, ts); cvChanged = false;
          if (rec.lastVf) rec.lastVf.close(); rec.lastVf = vf.clone();
          rec.copies = (rec.copies || 0) + 1;
        } else vf = new VideoFrame(rec.lastVf, ts);   // unchanged (or saver mode's in-between slot): the last picture again
        rec.venc.encode(vf, { keyFrame: key });
        if (key) rec.lastKey = n;
        vf.close(); rec.frames++; rec.lastEnc = n;
      } else rec.dropped++;
      rec.dropped += Math.max(0, n - rec.lastN - 1);
      rec.lastN = n;
    }
    if (now() >= MAX_US) stop('limit');
  }
  // the page's preview: its canvas was handed over to this worker, so the page itself does nothing per frame (posting
  // frames to the page to draw froze Chrome next to a painted backdrop, 2026-10-22)
  // not drawn while the page is hidden (a demo in another window) or when nothing changed since the last one
  if (soft !== wasHeld) { wasHeld = soft; pvStale = pvFull = true; }
  if (showing && pvStale) {
    pvStale = false;
    var pw = dx.canvas.width, ph = dx.canvas.height, o = soft ? 24 : 0;   // blurred: drawn a little larger, or its edges fade
    if (tm && !soft) { drawTeam(); pvFull = true; } else {
    dx.filter = soft ? 'blur(10px)' : 'none';
    dx.imageSmoothingQuality = pw < W ? 'high' : 'low';   // shrunk (a small or non-Retina screen): the slides' text stays clean
    if (soft || pvFull || !pvBoxes.length) dx.drawImage(cv, -o, -o * ph / pw, pw + 2 * o, ph + 2 * o * ph / pw);
    else pvBoxes.forEach(function (b) {   // each changed box, 8 px wider all round so its resampled edge lands on unchanged picture
      var k = pw / W, x0 = Math.max(0, b[0] - 8), y0 = Math.max(0, b[1] - 8), x1 = Math.min(W, b[0] + b[2] + 8), y1 = Math.min(H, b[1] + b[3] + 8);
      dx.drawImage(cv, x0, y0, x1 - x0, y1 - y0, x0 * k, y0 * k, (x1 - x0) * k, (y1 - y0) * k);
    });
    }
    pvFull = false; pvBoxes = [];
    if (soft) { dx.filter = 'none'; dx.fillStyle = 'rgba(0,0,0,' + (dim ? .5 : .3) + ')'; dx.fillRect(0, 0, pw, ph); }   // and 30 % darker
  }
  if (rec && frameNo % FPS === 30) { try { stills(); } catch (e) { stillsOff('error'); } }   // the highlights' stills never touch the recording
  if (frameNo % FPS === 0 && !rec) brightness();
  if (frameNo % 15 === 0 && !rec) shake();   // setup only, like the darkness check   // the dark / same-person hints are setup's; a recording skips the read-back
  // with what the page's health dials need (Marek 2026-10-23): frames made and dropped, the encoder's queue, the disk's backlog
  if (rec && frameNo % 15 === 0) post({ type: 'tick', us: now(), bytes: rec.bytes, dropped: rec.dropped, frames: rec.frames,
                                         queue: rec.venc ? rec.venc.encodeQueueSize : 0, backlog: rec.backlog || 0, copies: rec.copies || 0 });
  frameNo++;
}
// Talk Highlights stills (Marek 2026-11-16): while a screen is shared, a still of the RAW shared screen (before it is
// scaled into the overlay's window, so sharper than the video and with no overlay or speaker) each time the screen has
// settled - changed, then stayed put for 3 s. A PNG, lossless: about 13 ms for a full-HD screen of code, and measured
// not to hold up the 60 fps loop. The factory picks the interesting ones for the talk's highlights (highlights.py).
// Never at the recording's expense (Marek: "cut the additional recording if the machine is being overburdened"):
// none in saver mode; none while the machine is busy (over 2 % of frames dropped in the last 10 s); a strike when a
// still is followed by dropped frames or took over 250 ms, and after 3 strikes no more stills for this recording.
// At most 80, 150 MB; a screen seen before is not taken again.
var STW = 480, STH = 270, stl = { on: false }, stc = new OffscreenCanvas(STW, STH), stx = stc.getContext('2d', { willReadFrequently: true });
function stillsReset(on, debug) { stl = { on: !!on, debug: !!debug, sig: null, changed: 0, pending: false, busy: false, count: 0, bytes: 0, strikes: 0, hist: [], after: null, seen: [] }; }
function stillsOff(why) { if (!stl.on) return; stl.on = false; post({ type: 'stills-off', why: why, count: stl.count }); }
// has the screen changed? A 480 x 270 grey copy, compared pixel by pixel: the share of pixels that differ clearly.
// Small enough to cost about a millisecond a second, large enough that text still shows: two tries with smaller
// copies (64 x 36 averaged, then 160 x 90) could not tell two slides of one template apart - new words on the same
// background wash out when a screen is shrunk twelve times. A moving mouse pointer or a blinking cursor is a few
// pixels (0.01 %); a new slide, a scrolled editor or new terminal output is far more than the 0.3 % that counts.
function stillSig(f) {
  stx.drawImage(f, 0, 0, STW, STH);
  var p = stx.getImageData(0, 0, STW, STH).data, g = new Uint8Array(STW * STH);
  for (var i = 0; i < g.length; i++) g[i] = (p[i * 4] * 77 + p[i * 4 + 1] * 151 + p[i * 4 + 2] * 28) >> 8;
  return g;
}
function stillDiff(a, b) {   // 0-1: the share of pixels whose brightness moved by more than 12 (of 255)
  var n = 0;
  for (var i = 0; i < a.length; i++) if (Math.abs(a[i] - b[i]) > 12) n++;
  return n / a.length;
}
function stills() {   // once a second while recording
  if (!stl.on || !rec || rec.paused || !rec.w0 || stl.busy) return;
  if (source !== 'screen' || !scr.frame) { stl.sig = null; stl.pending = false; return; }
  if (rec.half) return stillsOff('saver mode');   // the page already decided this laptop can't keep up
  var t = performance.now();
  // busy right now? more than 12 frames (2 %) dropped over the last 10 s: no still this second, tried again the next
  // (the encoder drops a few frames while it warms up at the start of every recording - that is not a reason to give up)
  stl.hist.push([t, rec.dropped]); while (stl.hist.length > 11) stl.hist.shift();
  var busyNow = rec.dropped - stl.hist[0][1] > 12;
  // did the last still cost frames? more than 3 dropped in the 2 s after it is a strike; 3 strikes and stills are off
  if (stl.after && t - stl.after[0] >= 2000) { if (rec.dropped - stl.after[1] > 3 && ++stl.strikes >= 3) return stillsOff('frames dropped'); stl.after = null; }
  var f = scr.frame, g = stillSig(f);
  if (stl.debug) post({ type: 'stills-debug', t: Math.round(now() / 1e5) / 10, d: stl.sig ? stillDiff(g, stl.sig) : -1, pending: stl.pending, busy: busyNow, after: !!stl.after,
                        seen: stl.seen.map(function (k) { return Math.round(stillDiff(g, k) * 1e4) / 1e4; }) });   // the test page's trace (?stills=debug)
  if (!stl.sig || stillDiff(g, stl.sig) > .003) { stl.sig = g; stl.changed = t; stl.pending = true; return; }   // still changing
  if (!stl.pending || t - stl.changed < 3000 || busyNow || stl.after) return;   // not settled yet, this screen is done, or the machine is busy
  stl.pending = false;
  for (var k = 0; k < stl.seen.length; k++) if (stillDiff(g, stl.seen[k]) < .003) return;   // seen before
  if (stl.count >= 80 || stl.bytes > 150e6) return stillsOff('enough');
  var w = f.displayWidth, h = f.displayHeight, z = Math.min(1, 1920 / w, 1080 / h), at = now() / 1e6, t0 = performance.now(), c;
  try { c = new OffscreenCanvas(Math.round(w * z), Math.round(h * z)); c.getContext('2d', { alpha: false }).drawImage(f, 0, 0, c.width, c.height); } catch (e) { return; }
  stl.busy = true; stl.seen.push(g); stl.after = [t, rec.dropped];
  c.convertToBlob({ type: 'image/png' }).then(function (b) {
    var ms = performance.now() - t0;
    if (rec) { stl.count++; stl.bytes += b.size; post({ type: 'still', blob: b, t: Math.round(at * 10) / 10, w: c.width, h: c.height, ms: Math.round(ms) }); }
    if (ms > 250 && ++stl.strikes >= 3) stillsOff('slow');
  }).catch(function () {}).then(function () { stl.busy = false; });
}
var next = performance.now(), stat = { n: 0, busy: 0, at: performance.now() };
(function loop() {
  var t = performance.now();
  try { tick(); } catch (e) { var et = Date.now(); if (et - (loop.errAt || 0) > 10000) { loop.errAt = et; post({ type: 'error', message: 'frame: ' + e.message }); } }   // once in 10 s, not 60 a second
  stat.n++; stat.busy += performance.now() - t;
  if (t - stat.at > 2000) { post({ type: 'stats', fps: stat.n * 1000 / (t - stat.at), busy: stat.busy / stat.n }); stat = { n: 0, busy: 0, at: t }; }
  next += 1000 / FPS;
  var wait = next - performance.now();
  if (wait < -50) { next = performance.now(); wait = 0; }   // fell far behind (a busy machine): skip ahead, don't burst
  setTimeout(loop, Math.max(0, wait));
})();

// ── recording ──
function pickVideo(bitrate) {
  var tries = [];
  ['avc1.640033', 'avc1.64002A', 'avc1.4D402A', 'avc1.42E02A'].forEach(function (codec) {   // High 5.1, High 4.2, Main 4.2, Baseline 4.2
    ['prefer-hardware', 'no-preference'].forEach(function (hw) {
      tries.push({ codec: codec, width: W, height: H, bitrate: bitrate || VBITRATE, framerate: FPS, bitrateMode: 'variable',
                   latencyMode: 'quality', hardwareAcceleration: hw, avc: { format: 'avc' } });
    });
  });
  return tries.reduce(function (p, c) {
    return p.then(function (found) { return found || VideoEncoder.isConfigSupported(c).then(function (s) { return s.supported ? c : null; }, function () { return null; }); });
  }, Promise.resolve(null));
}
function pickAudio(rate) {
  var tries = [];
  ['aac', 'opus'].forEach(function (k) {
    ABITRATES.forEach(function (b) { tries.push([{ codec: k === 'aac' ? 'mp4a.40.2' : 'opus', sampleRate: rate, numberOfChannels: 1, bitrate: b, bitrateMode: 'constant' }, k]); });
  });
  return tries.reduce(function (p, t) {
    return p.then(function (found) { return found || AudioEncoder.isConfigSupported(t[0]).then(function (s) { return s.supported ? t : null; }, function () { return null; }); });
  }, Promise.resolve(null));
}

// neither the disk nor the browser takes the recording any more: ended and said, never an hour into nothing (2026-12-30)
function nowhere(r) {
  if (rec !== r || r.stopping || (r.desk && !r.deskErr) || (r.sync && !r.syncErr)) return;
  post({ type: 'error', message: 'there is no room left to save the recording', finishing: true });
  setTimeout(function () { if (rec === r) stop('nowhere'); }, 0);
}
function write(data, pos) {
  rec.bytes = Math.max(rec.bytes, pos + data.byteLength);
  if (rec.sync) { try { rec.sync.write(data, { at: pos }); } catch (e) { if (!rec.syncErr) { rec.syncErr = e.message; nowhere(rec); } } }
  if (rec.desk && !rec.deskErr) {
    var copy = data.slice(), r = rec;
    r.backlog = (r.backlog || 0) + copy.byteLength;   // bytes handed to the file, not written yet
    r.deskChain = r.deskChain.then(function () { return r.desk.write({ type: 'write', position: pos, data: copy }); })
      .then(function () { r.backlog -= copy.byteLength; }, function (e) { r.backlog -= copy.byteLength; throw e; })
      .catch(function (e) { if (!rec.deskErr) { rec.deskErr = e.message || String(e); post({ type: 'warn', what: 'disk', message: rec.deskErr }); nowhere(r); } });
  }
  if (rec.split) split(rec.split, data);
  if (rec.handle && !rec.deskErr && Date.now() - rec.commitAt > Math.max(60000, rec.bytes / 15e6 * 1000, (rec.commitMs || 0) * 20)) commit(rec);
}
// the file on the speaker's disk, made real every minute (Marek 2026-10-24, after the Desktop-folder dead end): Chrome
// only puts a file in place when it's closed, so it's closed and reopened (keeping what's there) - a dead laptop or a
// closed tab still leaves a playable fragmented MP4 up to the last minute. Reopening copies the file once, so with a big
// file it's done less often (every size / 15 MB/s seconds: 1 GB -> about a minute)
function commit(r) {
  r.commitAt = Date.now();
  var t0;
  r.deskChain = r.deskChain.then(function () { t0 = performance.now(); return r.desk.close(); })
    .then(function () { return r.handle.createWritable({ keepExistingData: true }); })
    .then(function (w) { r.desk = w; r.commits = (r.commits || 0) + 1; r.commitMs = performance.now() - t0; })   // a slow disk: saves spaced out (20x their time)
    .catch(function (e) { if (!r.deskErr) { r.deskErr = e.message || String(e); post({ type: 'warn', what: 'disk', message: r.deskErr }); nowhere(r); } });
}

// ── the safety copy in the speaker's folder (Marek 2026-10-24, like OBS's fragmented MP4): Chrome only puts the main file
// in place when it's closed at Stop, so a dead laptop or a closed tab would leave nothing in the folder. Next to it, a
// "<Name> - safety copy" folder gets a part every minute, each one closed (= on disk for good) and playable on its own:
// the MP4's header (ftyp + moov) and then that minute's fragments (moof + mdat). The stream is fragmented MP4 written
// front to back, so its top-level boxes are read as they go past. A clean Stop deletes the folder
var PART_MS = 60000;
var README = 'If your recording was interrupted, this folder holds it in 1-minute parts - each one plays on its own.\n' +
  'Send all of them to the Conf42 team, or open the speaker studio again in the same browser: it offers the full recording back.\n' +
  'If the main folder also has a file ending in .crswap (left by Chrome after a crash), rename it to .mp4: it may hold the whole recording.\n' +
  'When a recording ends normally (Stop), this folder is deleted by itself.\n';
function split(s, data) {
  var i = 0;
  while (i < data.length) {
    if (s.left === 0) {   // a box header, possibly across two chunks
      var take = Math.min(8 - s.hdrN, data.length - i);
      s.hdr.set(data.subarray(i, i + take), s.hdrN); s.hdrN += take; i += take;
      if (s.hdrN < 8) break;
      s.hdrN = 0;
      var size = new DataView(s.hdr.buffer).getUint32(0), type = String.fromCharCode(s.hdr[4], s.hdr[5], s.hdr[6], s.hdr[7]);
      s.left = size - 8;
      if (type === 'moof') { s.header = false; if (!s.part || Date.now() - s.partAt >= PART_MS) nextPart(s); }
      if (type === 'mfra') s.done = true;   // the closing index: the main file's, not the parts'
      emit(s, s.hdr.slice());
    } else {
      var n = Math.min(s.left, data.length - i);
      emit(s, data.slice(i, i + n)); s.left -= n; i += n;
    }
  }
}
function emit(s, bytes) {
  if (s.done) return;
  if (s.header) { s.init.push(bytes); return; }
  s.chain = s.chain.then(function () { return s.part && s.part.write(bytes); }).catch(function () {});
}
function nextPart(s) {
  var old = s.part, name = 'part ' + String(++s.n).padStart(3, '0') + '.mp4';
  s.partAt = Date.now();
  s.chain = s.chain.then(function () { return old && old.close(); })   // the minute just finished is now on disk for good
    .then(function () { return s.dir.getFileHandle(name, { create: true }); })
    .then(function (h) { return h.createWritable(); })
    .then(function (w) { s.part = w; return s.init.reduce(function (p, b) { return p.then(function () { return w.write(b); }); }, Promise.resolve()); })
    .catch(function () {});
  s.part = s.part || true;   // (a placeholder until the file is open: the next moof doesn't start another part)
}
function finishParts(s, keep, folder, name) {
  if (!s) return Promise.resolve();
  return s.chain.then(function () { return s.part && s.part.close && s.part.close(); }).catch(function () {})
    .then(function () { return keep ? null : folder.removeEntry(name, { recursive: true }); }).catch(function () {});
}
function freeName(folder, base) {   // never over an earlier recording: "Name.mp4", "Name (2).mp4"...
  var n = 1;
  return (function next() {
    var f = base + (n > 1 ? ' (' + n + ')' : '');
    return folder.getFileHandle(f + '.mp4').then(function () { n++; return next(); }, function () { return f; });
  })();
}
function meta(extra) {
  if (!rec.metaH) return;
  var m = JSON.stringify(Object.assign({ name: rec.name, started: rec.started, seconds: Math.round(now() / 1e6), bytes: rec.bytes }, extra || {}));
  try { var b = new TextEncoder().encode(m); rec.metaH.truncate(0); rec.metaH.write(b, { at: 0 }); rec.metaH.flush(); } catch (e) {}
}

// sound the browser skipped (a busy moment, Bluetooth): silence in its place, or everything after it would sit too
// early next to the others' voices
function fillGap(d) {
  var ts = d.timestamp, gap = rec.nextTs ? ts - rec.nextTs : 0, rate = d.sampleRate;
  rec.nextTs = ts + d.numberOfFrames * 1e6 / rate;
  if (gap < 40000 || gap > 120e6) return;
  var n = Math.round(gap * rate / 1e6);
  post({ type: 'gap', us: Math.round(rec.samples * 1e6 / rate), len: Math.round(gap) });
  while (n > 0) {
    var k = Math.min(n, 4800), a = new AudioData({ format: 'f32-planar', sampleRate: rate, numberOfFrames: k, numberOfChannels: 1, timestamp: Math.round(rec.samples * 1e6 / rate), data: new Float32Array(k) });
    rec.samples += k; n -= k;
    if (rec.aenc.state === 'configured') rec.aenc.encode(a);
    a.close();
  }
}
function mono(d) {
  // the AudioData again, mono, on our own timeline (samples counted from the start)
  var n = d.numberOfFrames, ch = d.numberOfChannels, out = new Float32Array(n), tmp = new Float32Array(n);
  for (var c = 0; c < ch; c++) {
    d.copyTo(tmp, { planeIndex: c, format: 'f32-planar' });
    for (var i = 0; i < n; i++) out[i] += tmp[i] / ch;
  }
  var a = new AudioData({ format: 'f32-planar', sampleRate: d.sampleRate, numberOfFrames: n, numberOfChannels: 1,
                          timestamp: Math.round(rec.samples * 1e6 / d.sampleRate), data: out });
  rec.samples += n;
  return a;
}

function start(m) {
  if (rec) return;
  rec = { name: m.name, started: new Date().toISOString(), frames: 0, dropped: 0, bytes: 0, lastN: -1, lastKey: -1, lastEnc: -1, samples: 0,
          team: !!m.team, w0: 0, off: 0, deskChain: Promise.resolve(), desk: null, sync: null, metaH: null, muxer: null };
  var r = rec;
  var opfs = navigator.storage.getDirectory().then(function (dir) {
    r.dir = dir;
    return Promise.all([dir.getFileHandle(OPFS_MP4, { create: true }), dir.getFileHandle(OPFS_META, { create: true })]);
  }).then(function (h) { return Promise.all([h[0].createSyncAccessHandle(), h[1].createSyncAccessHandle()]); })
    .then(function (s) { r.sync = s[0]; r.sync.truncate(0); r.metaH = s[1]; }, function (e) { post({ type: 'warn', what: 'opfs', message: e.message }); });
  var deskErr = function (e) { r.deskErr = e.message; post({ type: 'warn', what: 'disk', message: e.message }); };
  var desk = m.folder ? freeName(m.folder, m.name).then(function (base) {   // a folder: the file + its safety copy
    r.folder = m.folder; r.fileName = base + '.mp4'; r.partsName = base + ' - safety copy';
    return Promise.all([m.folder.getFileHandle(r.fileName, { create: true }).then(function (h) { return h.createWritable(); }),
                        m.folder.getDirectoryHandle(r.partsName, { create: true })]);
  }).then(function (x) {
    r.desk = x[0];
    r.split = { dir: x[1], init: [], header: true, hdr: new Uint8Array(8), hdrN: 0, left: 0, n: 0, part: null, partAt: 0, chain: Promise.resolve(), done: false };
    return x[1].getFileHandle('READ ME.txt', { create: true }).then(function (h) { return h.createWritable(); })
      .then(function (w) { return w.write(README).then(function () { return w.close(); }); }).catch(function () {});
  }, deskErr)
    : m.handle ? m.handle.createWritable().then(function (w) { r.desk = w; r.handle = m.handle; r.commitAt = Date.now(); }, deskErr) : Promise.resolve();
  Promise.all([opfs, desk, pickVideo(m.vbitrate)]).then(function (res) {
    var vcfg = res[2];
    if (!vcfg) throw new Error('This browser cannot encode H.264 video.');
    if (!r.sync && (!r.desk || r.deskErr)) throw new Error('there is nowhere to save the recording. Free some disk space, or pick another place for the file.');
    r.lean = vcfg.hardwareAcceleration !== 'prefer-hardware';   // no video chip: unchanged slots aren't encoded
    r.vRebuild = function () {
      r.venc = new VideoEncoder({ output: function (chunk, md) { r.muxer.addVideoChunk(chunk, md); }, error: function (e) { trouble(r, 'video', e, r.vRebuild); } });
      r.venc.configure(vcfg); r.lastKey = -1;   // a new encoder starts on a keyframe
    };
    r.vRebuild();
    r.vcodec = vcfg.codec;
    var first = true;
    r.audio = feed(m.audio, function (d) {
      if (!d) return;
      if (r.stopping) { d.close(); return; }
      if (first) {
        first = false;
        var rate = d.sampleRate;
        pickAudio(rate).then(function (ac) {
          if (!ac) throw new Error('This browser cannot encode the sound (AAC or Opus).');
          r.aRebuild = function (again) {
            // failing again within the minute: one step down in bitrate (320k -> 256k ...), the AAC encoder's top rates
            // being the likeliest to trip
            var i = ABITRATES.indexOf(ac[0].bitrate);
            if (again && ac[1] === 'aac' && i >= 0 && i < ABITRATES.length - 1) ac[0] = Object.assign({}, ac[0], { bitrate: ABITRATES[i + 1] });
            // (2026-11-29) never a sound packet stamped before the end of the one already written: after an encoder
            // restart a new encoder's first packets can start a fraction of a second back, and a file with sound
            // going back in time is rejected down the line as corrupt (a 26-minute talk, for 0.25 s at 0:02). The
            // overlap is sound the file already has, so those packets are simply left out
            r.aenc = new AudioEncoder({ output: function (chunk, md) {
              if (r.aEnd && chunk.timestamp < r.aEnd - 1000) { r.aBack = (r.aBack || 0) + 1; return; }
              r.aEnd = chunk.timestamp + (chunk.duration || 0);
              r.muxer.addAudioChunk(chunk, md);
            }, error: function (e) { trouble(r, 'audio', e, r.aRebuild); } });
            r.aenc.configure(ac[0]);
          };
          r.aRebuild();
          r.muxer = new Mp4Muxer.Muxer({
            target: new Mp4Muxer.StreamTarget({ onData: write }),
            video: { codec: 'avc', width: W, height: H, frameRate: FPS },
            audio: { codec: ac[1], sampleRate: rate, numberOfChannels: 1 },
            fastStart: 'fragmented', firstTimestampBehavior: 'cross-track-offset'
          });
          r.acodec = ac[1];
          r.metaTimer = setInterval(function () { meta(); if (r.sync) try { r.sync.flush(); } catch (e) {} }, 5000);
          meta();
          post({ type: 'started', file: r.fileName || '', parts: r.partsName || '', video: r.vcodec, hw: vcfg.hardwareAcceleration === 'prefer-hardware', audio: ac[1] + ' ' + Math.round(ac[0].bitrate / 1000) + 'k' });
        }).catch(function (e) { post({ type: 'error', message: e.message }); abort(r); });
        d.close(); return;
      }
      if (!r.muxer || r.paused) { d.close(); return; }   // paused: the sound isn't counted, so the timeline just continues
      if (r.team) fillGap(d);
      var a = mono(d), rate2 = d.sampleRate;
      d.close();
      heard(r.samples * 1e6 / rate2);
      if (r.aenc.state === 'configured') r.aenc.encode(a);   // a failed encoder: a moment of silence until its rebuild
      a.close();
    });
  }).catch(function (e) { post({ type: 'error', message: e.message }); abort(r); });
}

// an encoder that fails mid-talk (Marek 2026-10-25: a 25-minute test lost the whole file to one AAC "Encoding error"):
// a new one takes over and the recording carries on - a blip of silence, or a few frames. Only an encoder that keeps
// failing ends the recording, and then properly: the file is finished with everything so far
function trouble(r, what, e, rebuild) {
  if (rec !== r || r.stopping) return;
  // up to 5 restarts in any minute, not 5 per recording (a 2-hour talk with a hiccup now and then keeps going), spaced
  // out - 0, 0.25, 1, 2, 4 s - so a moment of a busy machine (2026-10-26: the audio encoder failing 5 times in 20 ms
  // at the start, under load) doesn't use them all up at once. Meanwhile the slots go by: a moment of silence, or of
  // the same picture
  var t = Date.now(), k = what === 'audio' ? 'aFails' : 'vFails';
  r[k] = (r[k] || []).filter(function (x) { return t - x < 60000; }); r[k].push(t);
  var n = r[k].length;
  if (n <= 5) {
    setTimeout(function () {
      if (rec !== r || r.stopping) return;
      try { rebuild(n > 1); } catch (x) { trouble(r, what, x, rebuild); }
    }, [0, 250, 1000, 2000, 4000][n - 1]);
    post({ type: 'warn', what: what }); return;
  }
  post({ type: 'error', message: what + ': ' + e.message, finishing: true });
  stop('error');
}
// it never got going: nothing to save, the page goes back to Record
function abort(r) {
  if (rec !== r) return;
  rec = null;
  if (r.audio) try { r.audio.stop(); } catch (e) {}
  [r.venc, r.aenc].forEach(function (x) { if (x && x.state !== 'closed') try { x.close(); } catch (e) {} });
  clearInterval(r.metaTimer);
  [r.sync, r.metaH].forEach(function (h) { if (h) try { h.close(); } catch (e) {} });   // left open, the next Record can't have them
  if (r.desk) Promise.resolve(r.desk.abort()).catch(function () {});
  post({ type: 'aborted' });
}

function stop(why) {
  var r = rec;
  if (!r || r.stopping) return;
  clockNote();
  r.stopping = true;
  // the last picture once more, in the last slot: a recording that ends on a still slide (nothing new for a while)
  // would otherwise end at its last change
  if (r.lastVf && r.lastN > r.lastEnc && r.venc && r.venc.state === 'configured') try {
    var end = new VideoFrame(r.lastVf, { timestamp: Math.round(r.lastN * 1e6 / FPS), duration: Math.round(1e6 / FPS) });
    r.venc.encode(end, { keyFrame: false }); end.close();
  } catch (e) {}
  if (r.lastVf) { r.lastVf.close(); r.lastVf = null; }
  if (r.audio) r.audio.stop();
  clearInterval(r.metaTimer);
  post({ type: 'finishing' });
  var seconds = now() / 1e6;
  Promise.resolve().then(function () { return r.venc && r.venc.state === 'configured' ? r.venc.flush() : null; })
    .then(function () { return r.aenc && r.aenc.state === 'configured' ? r.aenc.flush() : null; })
    .then(function () { if (r.muxer) r.muxer.finalize(); return r.deskChain; })
    .then(function () { return r.desk && !r.deskErr ? r.desk.close().catch(function (e) { r.deskErr = e.message; }) : null; })
    .then(function () {
      var onDisk = !!r.desk && !r.deskErr;
      meta({ finished: true, seconds: Math.round(seconds), onDisk: onDisk });
      return finishParts(r.split, !onDisk, r.folder, r.partsName).then(function () { return onDisk; });
    })
    .then(function (onDisk) {
      try { if (r.sync) { r.sync.flush(); r.sync.close(); } } catch (e) {}
      try { if (r.metaH) r.metaH.close(); } catch (e) {}
      var clean = onDisk && r.dir ? Promise.all([r.dir.removeEntry(OPFS_MP4), r.dir.removeEntry(OPFS_META)]).catch(function () {}) : Promise.resolve();
      return clean.then(function () {
        post({ type: 'done', why: why || 'stop', seconds: seconds, bytes: r.bytes, onDisk: onDisk, diskError: r.deskErr || '', file: r.fileName || '', partsKept: !onDisk && !!r.split ? r.partsName : '',
               inBrowser: !onDisk && !!r.sync && !r.syncErr, dropped: r.dropped, frames: r.frames, video: r.vcodec, audio: r.acodec });
      });
    })
    .catch(function (e) { post({ type: 'error', message: 'finishing: ' + e.message }); })
    .then(function () { rec = null; });
}

self.onmessage = function (e) {
  var m = e.data;
  // desynchronized: the preview goes to the screen without waiting on the page's compositor frame (like OBS, the preview
  // is a side output that never holds up the recording)
  if (m.type === 'display') dx = m.canvas.getContext('2d', { alpha: false, desynchronized: true });
  // the preview at its real size on screen (Retina included, never above the recording's 1920x1080): 1:1 is sharp
  else if (m.type === 'display-size') { if (dx && (dx.canvas.width !== m.w || dx.canvas.height !== m.h)) { dx.canvas.width = m.w; dx.canvas.height = m.h; pvFull = true; pvStale = true; } }
  else if (m.type === 'dim') dim = m.on;
  else if (m.type === 'stills') stillsReset(m.on, m.debug);
  else if (m.type === 'nocam') { if (noCam !== m.on) dirty = true; noCam = m.on; }
  // saver mode for the rest of the recording (new pictures 30 times a second, lean: unchanged slots not encoded), from a keyframe
  else if (m.type === 'saver' && rec) { rec.half = rec.lean = true; rec.lastKey = -KEY_EVERY; }
  else if (m.type === 'visible') { visible = m.on; pvStale = pvFull = true; }
  else if (m.type === 'scenes') {   // both overlays for a conference, at once
    if (scenes) [scenes.show, scenes.big].forEach(function (s) { s.overlay.close(); });
    scenes = m.list; bg = m.bg || bg; if (scene) { geo = scenes[scene].geo; overlay = scenes[scene].overlay; } dirty = true;
  } else if (m.type === 'scene') {
    source = m.source; scene = m.name; if (scenes) { geo = scenes[scene].geo; overlay = scenes[scene].overlay; } dirty = true;
  } else if (m.type === 'team') {   // the finished layout for the preview; null = this file's own picture
    if (tm) [tm.views.show, tm.views.big].forEach(function (v) { v.overlay.close(); });
    tm = m.views ? { views: m.views, view: 'big', own: false, slide: tm && tm.slide, note: '' } : null; pvStale = pvFull = true;
  } else if (m.type === 'teamview') { if (tm) { tm.view = m.view; tm.own = m.own; tm.note = m.note || ''; if (m.slide !== undefined) { if (tm.slide) tm.slide.close(); tm.slide = m.slide; } pvStale = true; } }
  else if (m.type === 'layout') { geo = m.geo; bg = m.bg || bg; dirty = true; }
  else if (m.type === 'overlay' && scenes) m.bitmap.close();   // drawn before the team's two scenes came: not needed
  else if (m.type === 'overlay') { if (overlay) overlay.close(); overlay = m.bitmap; dirty = true; }
  else if (m.type === 'slide') { if (slide) slide.close(); slide = m.bitmap; dirty = true; }
  else if (m.type === 'source') { if (source !== m.source) dirty = true; source = m.source; }
  else if (m.type === 'zoom') { cams[m.slot].zoom = m.zoom; cams[m.slot].fresh = true; }
  else if (m.type === 'pan') { cams[m.slot].pan = [m.x, m.y]; cams[m.slot].fresh = true; }
  else if (m.type === 'cam') {
    var s = cams[m.slot];
    if (s.feed) s.feed.stop();
    setFrame(s)(null);
    s.feed = m.readable ? feed(m.readable, setFrame(s)) : null;
  } else if (m.type === 'screen') {
    if (scr.feed) scr.feed.stop();
    setFrame(scr)(null);
    scr.feed = m.readable ? feed(m.readable, setFrame(scr)) : null;
  } else if (m.type === 'start') start(m);
  else if (m.type === 'stop') stop('stop');
  // pause / resume (Marek 2026-10-23): nothing is written while paused; on resume the clock is moved on by the pause, so
  // the file plays straight through, and the first picture after it is a keyframe (a clean cut for the editors)
  else if (m.type === 'pause' && rec && !rec.paused && rec.w0) rec.paused = performance.now();
  else if (m.type === 'resume' && rec && rec.paused) { rec.w0 += performance.now() - rec.paused; rec.paused = 0; rec.lastKey = -KEY_EVERY; }
};
