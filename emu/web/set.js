"use strict";
// The screen of one set. It reports inputs and draws what the set model holds; the
// flash rhythms are made here from the static lamp value, as a real set makes them.
const $ = (id) => document.getElementById(id);
const station = parseInt(new URLSearchParams(location.search).get("station") || "10", 10);
let face = null;
let cur = null;                 // last message
const leds = {};                // lamp address (hex string) -> {red, green, badge}
const labelOf = {};             // lamp address (hex string) -> the button, for programmed labels
let lastStatus = null;

function post(path, body) {
  return fetch(path, {method: "POST", headers: {"Content-Type": "application/json"},
                      body: JSON.stringify(body)});
}
function el(tag, text, cls) {
  const e = document.createElement(tag);
  if (text !== undefined) e.textContent = text;
  if (cls) e.className = cls;
  return e;
}
const hex2 = (n) => n.toString(16).toUpperCase().padStart(2, "0");

// ------------------------------------------------------------------ lamp looks
// PROTOCOL.md 4.2. p = phase bit, t = ms. Returns [red, green]. Rates: slow flash in
// step with the phase bit [M]; rapid flash 100 ms period [V], 50/50 split [D]; wink
// 0.40 s with a short dark part [V] (350 on / 50 off [D]).
const rapid = (t) => (t % 100) < 50;
const wink = (t) => (t % 400) < 350;
const LOOK = {
  0x0: () => [false, false],
  0x1: () => [false, true],
  0x2: () => [true, false],
  0x3: () => [true, true],
  0x4: (p) => [false, p === 1],
  0x5: (p, t) => [false, wink(t)],
  0x6: (p) => [true, p === 1],
  0x7: (p, t) => [true, wink(t)],
  0x8: (p, t) => [false, rapid(t)],
  0xA: (p, t) => [true, rapid(t)],
  0xD: (p, t) => [wink(t), p === 1],
  0xF: (p) => [p === 0, p === 1],
};
// A badge on every look that is not [M] or [D] (EMULATOR-PLAN.md, "Honest marking").
const BADGE = {
  0x5: ["nf", "value 5: the wink is not filmed; drawn 350 ms on / 50 ms off from the patent [D] and Chris's 'solid with blinks'"],
  0x7: ["?", "value 7: look unknown [?]; drawn as red + green wink, a guess [I]"],
  0xA: ["M1", "value A: look measured once [M1]"],
  0xD: ["M1", "value D: look measured once [M1]"],
  0xF: ["M1", "value F: look measured once [M1]"],
  0x9: ["?", "value 9: never sent by the 410 [?]; nothing drawn"],
  0xB: ["?", "value B: never sent by the 410 [?]; nothing drawn"],
  0xC: ["?", "value C: never sent by the 410 [?]; nothing drawn"],
  0xE: ["?", "value E: never sent by the 410 [?]; nothing drawn"],
};

function lampButton(b) {
  const row = el("div", undefined, "lb");
  const red = el("span", undefined, "led red");
  const green = el("span", undefined, "led green");
  const badge = el("span", "", "badge");
  row.append(red, green);
  if (b.lamp !== null && b.lamp !== undefined) leds[hex2(b.lamp)] = {red, green, badge};
  else { red.style.visibility = "hidden"; green.style.visibility = "hidden"; }
  const btn = keyButton(b);
  if (b.lamp && b.fixed === false) labelOf[hex2(b.lamp)] = btn;
  row.append(btn, badge);
  return row;
}

function keyButton(b) {
  const btn = el("button", b.label || " ", "btn");
  btn.title = "key code " + hex2(b.key) + (b.lamp ? ", lamp address " + hex2(b.lamp) : "");
  let down = false;
  const press = (ev) => {
    ev.preventDefault();
    ensureAudio();
    if (down) return;
    down = true; btn.classList.add("down");
    post("/input", {station, what: "keydown", key: b.key});
  };
  const release = () => {
    if (!down) return;
    down = false; btn.classList.remove("down");
    post("/input", {station, what: "keyup", key: b.key});
  };
  btn.addEventListener("pointerdown", press);
  btn.addEventListener("pointerup", release);
  btn.addEventListener("pointerleave", release);
  btn.addEventListener("pointercancel", release);
  b.press = press; b.release = release;
  return btn;
}

const padKeys = {};
function build() {
  $("title").textContent = "Station " + station + ": " + face.label;
  $("subtitle").textContent = "idle code " + face.idle + (face.idle === "43" ? " (display fitted)" : "");
  document.title = "Station " + station + " " + face.label;
  $("dl").href = "/log?station=" + station;
  if (face.model === "bis34d") {
    $("display").hidden = false;
    $("display").textContent = "display: a clock kept in the set; the 410 never writes to it [M]";
  }
  face.columns.forEach((col, i) => {
    const c = el("div", undefined, "col");
    col.forEach((b) => c.append(lampButton(b)));
    $(i < 2 ? "cols" : "bigcols").append(c);
  });
  face.fixed.forEach((b) => $("fixed").append(keyButton(b)));
  face.pad.forEach((row) => row.forEach((b) => { padKeys[b.label] = b; $("pad").append(keyButton(b)); }));
  face.bottom.forEach((b) => $("bottom").append(lampButton(b)));
}

// keyboard: digits, * and # are the dial pad
const held = {};
window.addEventListener("keydown", (ev) => {
  const b = padKeys[ev.key];
  if (b && !held[ev.key] && !ev.repeat) { held[ev.key] = true; b.press(ev); }
});
window.addEventListener("keyup", (ev) => {
  const b = padKeys[ev.key];
  if (b && held[ev.key]) { held[ev.key] = false; b.release(); }
});

// hook and T/P
$("handset").addEventListener("click", () => {
  ensureAudio();
  if (cur && cur.set) post("/input", {station, what: "hook", value: !cur.set.offhook});
});
function tp(v) { post("/input", {station, what: "tp", value: v}); }
$("tpP").addEventListener("click", () => tp("P"));
$("tpC").addEventListener("click", () => tp(""));
$("tpT").addEventListener("pointerdown", () => tp("T"));       // spring-loaded [D]
["pointerup", "pointerleave", "pointercancel"].forEach((e) =>
  $("tpT").addEventListener(e, () => { if (cur && cur.set && cur.set.tp === "T") tp(""); }));

// ------------------------------------------------------------------ drawing
function draw() {
  requestAnimationFrame(draw);
  if (!cur || !cur.set) return;
  const t = performance.now();
  const s = cur.set;
  const test = s.plugged && s.tp === "T";
  for (const [addr, l] of Object.entries(leds)) {
    const v = s.plugged ? (s.lamps[addr] || 0) : 0;
    let look = LOOK[v] ? LOOK[v](s.phase, t) : [false, false];
    let badge = BADGE[v];
    if (test) {
      // [M] the test is the set's own; [?] its rhythm was never measured
      look = [(t % 500) < 250, (t % 500) < 250];
      badge = ["?", "self-test at T: local to the set; flash rhythm not measured [?]"];
    }
    l.red.classList.toggle("on", look[0]);
    l.green.classList.toggle("on", look[1]);
    const txt = badge ? badge[0] : "";
    if (l.badge.textContent !== txt) { l.badge.textContent = txt; l.badge.title = badge ? badge[1] : ""; }
  }
}

const SPEAKER = {5: "off", 4: "speakerphone: the call on pins 4-5", 1: "voice announce (pins 7-8)",
                 3: "group page (pins 7-8)"};
let ringerUntil = 0;
let ringerText = "";

function update(m) {
  cur = m;
  const s = m.set;
  $("set").classList.toggle("unplugged", !s || !s.plugged);
  if (!s) return;
  $("handset").classList.toggle("up", s.offhook);
  $("tpT").classList.toggle("on", s.tp === "T");
  $("tpC").classList.toggle("on", s.tp === "");
  $("tpP").classList.toggle("on", s.tp === "P");
  $("status").textContent = s.plugged ? (m.s || "").toUpperCase() + "  " + m.st : "unplugged: no reply";
  $("speaker").textContent = "18=" + s.speaker + "  " + (SPEAKER[s.speaker] || "never seen [?]");
  $("phase").textContent = String(s.phase);
  $("cumode").textContent = m.cu.link === "up" ? m.cu.mode + (m.cu.offhook ? ", off hook" : ", on hook") +
    (m.cu.speaker ? ", speaker" : "") : "port " + m.cu.link;
  $("cusel").textContent = m.cu.selected || "none";
  $("cuaudio").textContent = m.cu.audio;
  $("cuprog").textContent = "ring " + m.cu.ring_choice + "; " +
    Object.entries(m.cu.ring_opt).map(([k, v]) => k + ":" + v).join(" ") +
    "; announce " + (m.cu.announce_ok ? "allowed" : "disabled");
  const RESTR = {3: "none", 2: "no outside calls", 6: "toll restricted"};
  const feat = ["lines " + (m.cu.lines.join("") || "none"),
                "selection order " + (m.cu.order.join("") || "empty"),
                "restriction: " + RESTR[m.cu.restriction]];
  if (m.cu.dnd) feat.push("Do Not Disturb on");
  if (m.cu.privacy) feat.push("Privacy on");
  if (m.cu.autoanswer) feat.push("Auto Answer on");
  if (m.cu.message) feat.push("message waiting");
  if (m.cu.button_free) feat.push("button-free (" + m.cu.button_free + ")");
  Object.entries(m.cu.speed).forEach(([k, v]) => feat.push(k + " = " + v));
  $("cufeat").textContent = feat.join("; ");
  for (const [addr, btn] of Object.entries(labelOf)) {
    const txt = m.cu.buttons[addr] || " ";
    if (btn.textContent !== txt) btn.textContent = txt;
  }
  alerts(s, m.ct);
  earAndTest(m);
  const now = performance.now();
  const test = s.plugged && s.tp === "T";
  if (test) ringerText = "self-test: continuous ring, made by the set";
  const sounding = s.steady || now < ringerUntil || test;
  $("ringer").textContent = sounding ? ringerText : "silent";
  $("ringer").classList.toggle("sounding", sounding);
  logRow(m);
}

// ------------------------------------------------------------------ sound
let actx = null, gain = null, playing = null, lastSeq = null;
const buffers = {};
function ensureAudio() {
  if (!actx) {
    actx = new AudioContext();
    gain = actx.createGain();
    gain.connect(actx.destination);
    setVol();
  }
  if (actx.state === "suspended") actx.resume();
  $("sound").textContent = "Sound on";
  $("sound").disabled = true;
}
function setVol() { if (gain) gain.gain.value = Math.pow($("vol").value / 100, 2); }
$("vol").addEventListener("input", setVol);
$("sound").addEventListener("click", ensureAudio);

async function buffer(code, steady) {
  const k = code + (steady ? "s" : "");
  if (!buffers[k]) {
    buffers[k] = fetch("/sound/alert/" + hex2(code) + ".wav" + (steady ? "?steady=1" : ""))
      .then((r) => { if (!r.ok) throw new Error("no sound"); return r.arrayBuffer(); })
      .then((a) => actx.decodeAudioData(a))
      .catch(() => { $("soundnote").textContent =
        "Sound is off: the synthesiser needs the project's .venv (numpy)."; return null; });
  }
  return buffers[k];
}
function stopSound() {
  if (playing) { try { playing.stop(); } catch (e) { /* already ended */ } playing = null; }
}
async function alerts(s, text) {
  if (lastSeq === null) { lastSeq = s.alert_seq; return; }   // do not replay history on load
  if (s.alert_seq !== lastSeq) {
    lastSeq = s.alert_seq;
    const code = s.alert_code;
    const pred = (code === 0xD6 || code === 0xBE) ? "  [prediction, not a matched recording]" : "";
    ringerText = "alert " + hex2(code) + pred;
    ringerUntil = performance.now() + 1300;
    if (!actx) return;
    const steady = s.steady;
    const buf = await buffer(code, steady);
    stopSound();
    if (!buf) return;
    const src = actx.createBufferSource();
    src.buffer = buf;
    src.connect(gain);
    src.start();
    playing = src;
    playing.steady = steady;
  } else if (playing && playing.steady && !s.steady) {
    stopSound();              // [M] 05 / 01 sound until the next 0x0000
  }
}

// What the set makes or carries besides alert words: the continuous ring of the
// self-test at T (Chris, 2026-12-08: "continuous default ring"; drawn as the factory
// outside ring 8F repeated, which ring it is exactly is not recorded [?]), the
// control unit's tones in the handset, and the announce beep on the loudspeaker.
let testSrc = null, toneSrc = null, toneName = null, lastSpk = null;
async function loop(url, once) {
  if (!buffers[url]) {
    buffers[url] = fetch(url).then((r) => { if (!r.ok) throw new Error("no sound"); return r.arrayBuffer(); })
      .then((a) => actx.decodeAudioData(a)).catch(() => null);
  }
  const buf = await buffers[url];
  if (!buf) return null;
  const src = actx.createBufferSource();
  src.buffer = buf; src.loop = !once; src.connect(gain); src.start();
  return src;
}
const halt = (src) => { if (src) { try { src.stop(); } catch (e) { /* ended */ } } };
async function earAndTest(m) {
  if (!actx) return;
  const s = m.set;
  const test = s.plugged && s.tp === "T";
  if (test && !testSrc) { testSrc = "wait"; testSrc = await loop("/sound/alert/8F.wav", false); }
  else if (!test && testSrc && testSrc !== "wait") { halt(testSrc); testSrc = null; }
  const want = (s.plugged && m.cu.tone) || null;
  if (want !== toneName) {
    toneName = want;
    halt(toneSrc); toneSrc = null;
    if (want) {
      const src = await loop("/sound/tone/" + want + ".wav", want === "beep");
      if (toneName === want) toneSrc = src; else halt(src);
    }
  }
  if (lastSpk !== null && s.speaker === 1 && lastSpk !== 1) loop("/sound/tone/beep.wav", true);  // [M] Seq D.2
  lastSpk = s.speaker;
  document.body.dataset.tone = toneName || "";
  document.body.dataset.test = testSrc ? "1" : "";
}

// ------------------------------------------------------------------ word log
const MAXROWS = 600;
function logRow(m) {
  const schg = m.s !== lastStatus;
  lastStatus = m.s;
  if ($("pause").checked) return;
  const every = $("every").checked;
  if (!every && !schg && (m.kind === "filler" || m.kind === "scan")) return;
  const log = $("log");
  const stick = log.scrollTop + log.clientHeight >= log.scrollHeight - 30;
  const r = el("div", undefined, "r " + m.kind + (schg ? " schg" : ""));
  r.append(el("span", (m.n * 0.025).toFixed(3), "t"),
           el("span", m.c, "c"), el("span", m.ct, "ct"),
           el("span", m.s || "-", "s"), el("span", schg || every ? m.st : "", "stx"));
  log.append(r);
  while (log.childElementCount > MAXROWS) log.firstChild.remove();
  if (stick) log.scrollTop = log.scrollHeight;
}

fetch("/meta").then((r) => r.json()).then((meta) => {
  face = meta.sets[station];
  if (!face) {
    $("title").textContent = "Station " + station + ": no set plugged in";
    return;
  }
  build();
  requestAnimationFrame(draw);
  const es = new EventSource("/events?station=" + station);
  es.onmessage = (ev) => update(JSON.parse(ev.data));
});
