"use strict";
const $ = (id) => document.getElementById(id);
let meta = null;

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
function uiButton(text, fn) {
  const b = el("button", text, "ui");
  b.addEventListener("click", fn);
  return b;
}

async function build() {
  meta = await (await fetch("/meta")).json();
  const lt = $("lines");
  lt.replaceChildren();
  const hr = el("tr");
  ["Line", "State", ""].forEach((h) => hr.append(el("th", h)));
  lt.append(hr);
  meta.lines.forEach((name, i) => {
    const tr = el("tr");
    tr.append(el("td", "Line " + name));
    const st = el("td", "", "mono"); st.id = "line" + i; tr.append(st);
    const td = el("td");
    td.append(uiButton("Call arrives", () => post("/world", {action: "ring", line: i})), " ",
              uiButton("Caller gives up", () => post("/world", {action: "gone", line: i})), " ",
              uiButton("Far end hangs up", () => post("/world", {action: "disconnect", line: i})));
    tr.append(td);
    lt.append(tr);
  });
  const stt = $("stations");
  stt.replaceChildren();
  const h2 = el("tr");
  ["Station", "Set", "Link", "State", "Last change sent", ""].forEach((h) => h2.append(el("th", h)));
  stt.append(h2);
  meta.stations.forEach((num) => {
    const tr = el("tr");
    tr.append(el("td", String(num)));
    const set = el("td"); set.id = "set" + num; tr.append(set);
    const link = el("td", "", "mono"); link.id = "link" + num; tr.append(link);
    const state = el("td"); state.id = "state" + num; tr.append(state);
    const word = el("td", "", "mono"); word.id = "word" + num; tr.append(word);
    const td = el("td");
    const sel = el("select");
    Object.entries(meta.models).forEach(([k, v]) => { const o = el("option", v); o.value = k; sel.append(o); });
    sel.id = "model" + num;
    td.append(sel, " ",
      uiButton("Plug in", async () => { await post("/world", {action: "plug", station: num, model: sel.value}); }), " ",
      uiButton("Unplug", () => post("/world", {action: "unplug", station: num})));
    tr.append(td);
    stt.append(tr);
  });
}

function update(m) {
  $("clock").textContent = "poll " + m.n + "  " + (m.n * 0.025).toFixed(1) + " s" +
    (m.polling ? "" : "  (no polls: power-on pause)");
  m.lines.forEach((ln, i) => { const e = $("line" + i); if (e) e.textContent = ln.state; });
  for (const [num, s] of Object.entries(m.stations)) {
    const set = $("set" + num);
    if (!set) continue;
    if (s.set && s.set.plugged) {
      if (!set.dataset.model || set.dataset.model !== s.set.model) {
        set.dataset.model = s.set.model;
        set.replaceChildren();
        const a = el("a", s.set.label + " (open)");
        a.href = "set.html?station=" + num; a.target = "_blank";
        set.append(a);
      }
    } else if (set.dataset.model !== "none") {
      set.dataset.model = "none";
      set.textContent = "empty jack";
    }
    $("link" + num).textContent = s.cu.link;
    const bits = [];
    if (s.cu.link === "up") {
      bits.push(s.cu.mode !== "normal" ? (s.cu.mode === "admin" ? "administration" : "program mode")
                                       : (s.cu.offhook ? "off hook" : "on hook"));
      if (s.cu.speaker) bits.push("speaker");
      if (s.cu.selected) bits.push("selected: " + s.cu.selected);
    }
    $("state" + num).textContent = bits.join(", ");
    $("word" + num).textContent = s.c || "";
  }
  system(m);
  if (m.notes.length) {
    const ul = $("notes");
    if (ul.firstChild && ul.firstChild.className === "muted") ul.replaceChildren();
    m.notes.forEach((nt) => {
      ul.prepend(el("li", (nt.n * 0.025).toFixed(2) + " s  " +
                           (nt.station ? "station " + nt.station + ": " : "") + nt.text));
    });
  }
}

let sysKey = "";
function system(m) {
  const sy = m.system;
  const RESTR = {3: "", 2: "no outside calls", 6: "toll restricted"};
  const rows = Object.entries(m.stations).filter(([, s]) => s.cu.link === "up").map(([num, s]) => {
    const c = s.cu;
    const bits = [];
    if (c.dnd) bits.push("Do Not Disturb");
    if (c.privacy) bits.push("Privacy");
    if (c.autoanswer) bits.push("Auto Answer");
    if (c.message) bits.push("message waiting");
    if (c.button_free) bits.push("button-free (" + c.button_free + ")");
    if (RESTR[c.restriction]) bits.push(RESTR[c.restriction]);
    if (!c.announce_ok) bits.push("announcements disabled");
    return [num, c.lines.join(""), c.order.join("") || "empty",
            Object.entries(c.ring_opt).map(([k, v]) => k + ":" + v).join(" "), String(c.ring_choice),
            bits.join(", ")];
  });
  const key = JSON.stringify([sy, rows]);
  if (key === sysKey) return;
  sysKey = key;
  $("sw1").checked = sy.admin_allowed;
  $("sw6").checked = sy.toll_area_code;
  const dl = $("system");
  dl.replaceChildren();
  const kv = (k, v) => { dl.append(el("dt", k), el("dd", v)); };
  kv("Transfer Return", sy.transfer_return ? sy.transfer_return + " rings" : "off");
  kv("Paging groups", Object.entries(sy.groups).map(([g, mm]) => g + ": " + mm.join(", ")).join("; ") || "none");
  kv("System Speed Dial", Object.entries(sy.speed).map(([k, v]) => k + " = " + v).join("; ") || "none");
  const t = $("prog");
  t.replaceChildren();
  const hr = el("tr");
  ["Station", "Lines", "Selection order", "Ring options", "Ring", "Settings"].forEach((h) => hr.append(el("th", h)));
  t.append(hr);
  rows.forEach((r) => { const tr = el("tr"); r.forEach((c) => tr.append(el("td", c))); t.append(tr); });
}
$("sw1").addEventListener("change", (e) => post("/world", {action: "switch", name: "admin_allowed", value: e.target.checked}));
$("sw6").addEventListener("change", (e) => post("/world", {action: "switch", name: "toll_area_code", value: e.target.checked}));
$("factory").addEventListener("click", () => post("/world", {action: "factory"}));
$("power").addEventListener("click", async () => { await post("/world", {action: "power"}); });
build().then(() => {
  const es = new EventSource("/events?station=all");
  es.onmessage = (ev) => update(JSON.parse(ev.data));
});
