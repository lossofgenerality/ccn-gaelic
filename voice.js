/* Seanchaí Taighde · Research Seanchaí: spoken Irish. Two voices, no key and no account:
   1. the browser's own Irish voice, where it has one (ga-IE in the browser's list);
   2. otherwise an open Irish voice that runs on the reader's device (voice-worker.js), fetched once with his leave.
   An English voice is never used for Irish. © 2026 Computational Classnotes · CC BY-NC-SA 4.0 */
window.GaVoice = (function () {
'use strict';
const STORE = 'ga-voice-1';
/* ---------- what is said: from written Irish to plain letters ---------- */
const DOTTED = { 'ḃ': 'bh', 'ċ': 'ch', 'ḋ': 'dh', 'ḟ': 'fh', 'ġ': 'gh', 'ṁ': 'mh', 'ṗ': 'ph', 'ṡ': 'sh', 'ṫ': 'th', '⁊': 'agus', '&': ' agus ' };
const ONES = ['náid', 'haon', 'dó', 'trí', 'ceathair', 'cúig', 'sé', 'seacht', 'hocht', 'naoi', 'deich'];
const TENS = [, , 'fiche', 'tríocha', 'daichead', 'caoga', 'seasca', 'seachtó', 'ochtó', 'nócha'];
function number(s) {                         // counting: a haon, a dó dhéag, fiche a trí; longer figures one by one
  const n = +s, unit = (k) => k ? 'a ' + ONES[k] : ONES[0];
  if (s.length > 2) return [...s].map((d) => unit(+d)).join(', ');
  if (n <= 10) return unit(n);
  if (n < 20) return unit(n - 10) + (n === 12 ? ' dhéag' : ' déag');
  return TENS[Math.floor(n / 10)] + (n % 10 ? ' ' + unit(n % 10) : '');
}
const clean = (t) => t.normalize('NFC').toLowerCase().replace(/[ḃċḋḟġṁṗṡṫ⁊&]/g, (c) => DOTTED[c]).replace(/[’‘`´]/g, "'")
  .replace(/[–—]/g, ', ').replace(/…/g, '.').replace(/\d+/g, (d) => ' ' + number(d) + ' ').replace(/[^a-záéíóú'!,.:;? -]/g, ' ')
  .replace(/\s+/g, ' ').replace(/\s+([!,.:;?])/g, '$1').trim();
function pieces(t) {                         // a sentence at a time; very long ones at a comma or a space
  const out = [];
  for (let s of t.split(/(?<=[.!?…])\s+|\n+/)) {
    s = clean(s);
    while (s.length > 180) { let k = s.lastIndexOf(', ', 180) + 1; if (k < 60) k = s.lastIndexOf(' ', 180); if (k < 1) k = 180; out.push(s.slice(0, k).trim()); s = s.slice(k).trim(); }
    if (/[a-záéíóú]/.test(s)) out.push(s);
  }
  return out;
}

/* ---------- the two voices ---------- */
const synth = window.speechSynthesis || null;
const own = () => { try { return (synth ? synth.getVoices() : []).find((v) => /^ga(-|_|$)/i.test(v.lang)) || null; } catch (e) { return null; } };
if (synth) { try { synth.getVoices(); synth.addEventListener('voiceschanged', () => {}); } catch (e) {} }   // the list arrives late; asking begins it
const kept = async () => { try { return (await (await caches.open(STORE)).keys()).length > 0; } catch (e) { return false; } };
const able = () => !!(window.Worker && window.WebAssembly && window.caches && (window.AudioContext || window.webkitAudioContext));
let slow = false; try { slow = localStorage.getItem('ga-slow') === '1'; } catch (e) {}

let worker = null, seq = 0, onProgress = null, agreed = false; const waiting = new Map();
function ask(msg) {
  if (!worker) {
    worker = new Worker('voice-worker.js');
    worker.onmessage = ({ data }) => { if (data.progress !== undefined) { if (onProgress) onProgress(data.progress); return; }
      const w = waiting.get(data.id); waiting.delete(data.id); if (w) data.error ? w.no(new Error(data.error)) : w.yes(data); };
    worker.onerror = () => { waiting.forEach((w) => w.no(new Error('the voice could not be started'))); waiting.clear(); worker.terminate(); worker = null; };
  }
  return new Promise((yes, no) => { const id = ++seq; waiting.set(id, { yes, no }); worker.postMessage({ id, ...msg }); });
}

let ctx = null, turn = 0, src = null, ended = null;
function stop() { turn++; if (synth) synth.cancel(); if (src) { try { src.stop(); } catch (e) {} src = null; } if (ended) { const f = ended; ended = null; f(); } }
const play = (a, rate) => new Promise((done) => {
  const b = ctx.createBuffer(1, a.length, rate); b.copyToChannel(a, 0);
  src = ctx.createBufferSource(); src.buffer = b; src.connect(ctx.destination); ended = done; src.onended = () => { ended = null; done(); }; src.start();
});
const utter = (v, t) => new Promise((yes, no) => {
  const u = new SpeechSynthesisUtterance(t); u.voice = v; u.lang = v.lang; u.rate = slow ? 0.7 : 0.9; ended = yes;
  u.onend = () => { ended = null; yes(); }; u.onerror = (e) => { ended = null; /interrupted|canceled/.test(e.error) ? yes() : no(new Error(e.error)); };
  synth.speak(u);
});

/* speak(list, hooks): list of Irish texts. hooks: at(i) as each begins (-1 at the end), say(text) for the status line, leave() asks the reader
   before the first download and gives true or false. */
async function speak(list, { at = () => {}, say = () => {}, leave = async (failed) => false } = {}) {
  stop(); const me = turn, live = () => me === turn;
  if (able()) { ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); ctx.resume(); }   // inside the tap, as phones require
  const work = list.flatMap((t, i) => pieces(t).map((p) => [i, p])); let k = 0;
  try {
    const v = own(); let failed = false;
    if (v) {
      try { for (; k < work.length && live(); k++) { at(work[k][0]); await utter(v, work[k][1]); } return; }
      catch (e) { if (!live()) return; failed = true; }                    // it needs a connection, or it failed: the voice on the device goes on from here
    }
    if (!able()) return say('This browser cannot speak Irish. A newer one can.');
    if (!agreed && !(await kept())) { if (!(await leave(failed)) || !live()) return; agreed = true; }
    if (!live()) return;
    say('Getting the Irish voice ready…'); onProgress = (p) => say(p < 1 ? `Fetching the Irish voice: ${Math.floor(p * 100)}%` : 'Getting the Irish voice ready…');
    const make = (j) => { const p = ask({ text: work[j][1], pace: slow ? 1.7 : 1.25 }); p.catch(() => {}); return p; };
    let next = k < work.length ? make(k) : null;
    for (; k < work.length; k++) {
      const got = await next; if (!live()) return; say('');
      next = k + 1 < work.length ? make(k + 1) : null;
      at(work[k][0]); await play(got.audio, got.rate); if (!live()) return;
      await new Promise((r) => setTimeout(r, 220));
    }
  } catch (e) { if (live()) say(navigator.onLine === false ? 'The Irish voice has not been fetched yet, and there is no connection.' : 'The Irish voice did not answer: ' + e.message + '.'); }
  finally { onProgress = null; if (live()) at(-1); }
}

/* recorded(files, hooks): plays recordings kept with the app, in order. Gives false when they cannot be had, so that a voice may speak instead. */
async function recorded(files, { at = () => {} } = {}) {
  stop(); const me = turn, live = () => me === turn;
  if (!(window.AudioContext || window.webkitAudioContext)) return false;
  ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); ctx.resume();
  try {
    const sound = await Promise.all(files.map(async (f) => { const r = await fetch(f); if (!r.ok) throw new Error(f);
      const b = await r.arrayBuffer(); return new Promise((yes, no) => ctx.decodeAudioData(b, yes, no)); }));
    for (let i = 0; i < sound.length && live(); i++) {
      at(i); await play(sound[i].getChannelData(0), sound[i].sampleRate); if (live()) await new Promise((r) => setTimeout(r, 350)); }
    if (live()) at(-1); return true;
  } catch (e) { return !live(); }
}

/* ---------- which parts of an answer are Irish ---------- */
const EN = new Set('the of and to in it for on with are was were this that these those you your my his her their our we they he she not but or from by when before after because means meaning word words called say said use used using changes here there what why how which who has have had be been can will would if so also only more most one two irish english example examples sentence form singular plural hello thank thanks good please letter vowel consonant noun verb after comes reply full ghost ghosts i\'m don\'t'.split(' '));
const GA = new Set('agus tá níl bhí beidh is ní an na ar ag i le do mo ár bhur sé sí mé tú muid sibh siad é í iad go raibh maith agat dia duit dhuit conas cad cé cén cá seo sin sa san leis liom leat agam againn atá bhfuil nach nár gur ach nó chun ón den don faoi gan mar más bean fear teach cara lá'.split(' '));
/* Words that may stand in bold in an answer without being Irish: headings, mostly. */
const HEAD = new Set('change here now rough sound guide sounds note notes tip tips remember literally literal dialect dialects munster connacht ulster grammar spelling usage rule rules feminine masculine genitive nominative vocative dative broad slender corrected correction corrections translation answer original better forms useful other again more all sun moon house first second person past present future tense stem root standard pronunciation pronounce listen press below part parts breakdown about close near like'.split(' '));
const MUT = /^(bhf|mb|gc|nd|ng|bp|dt|n-|t-|bh|dh|fh|gh|mh|m'|b'|d')[a-záéíóú]/;
function irish(t, known) {
  const ws = t.toLowerCase().replace(/[’‘]/g, "'").match(/[a-záéíóúḃċḋḟġṁṗṡṫ⁊][a-záéíóúḃċḋḟġṁṗṡṫ'-]*/g) || []; if (!ws.length) return false;
  let g = 0, e = 0, sure = 0;
  for (const w of ws) { if (EN.has(w)) e++; else if (/[jkqvwxyz]/.test(w)) e++; else if (/[áéíóúḃċḋḟġṁṗṡṫ⁊]/.test(w) || GA.has(w) || MUT.test(w) || (known && known(w))) { g++; if (!/^(is|an|a|i|do|go|as|le|ag|ar|na|sin|mar|fear|bean|dia|den|don|san|sa|mo|ár|bhur)$/.test(w)) sure++; } }
  if (/(^|\s)(mo|do|a) [bcdfgmpst]h/i.test(t)) sure++, g++;   // mo chara, do theach
  return sure > 0 && !e && g * 2 >= ws.length;
}
/* From an answer's element: whole Irish sentences, and in English sentences the Irish set in bold, italics or quotation marks, in order. */
function irishIn(el, known) {
  const box = el.cloneNode(true), out = []; box.querySelectorAll('.voice').forEach((x) => x.remove());
  box.querySelectorAll('i').forEach((x) => { x.replaceWith('\u0003' + x.textContent + '\u0002'); });
  box.querySelectorAll('b').forEach((x) => { x.replaceWith('\u0001' + x.textContent + '\u0002'); });
  box.querySelectorAll('table').forEach((x) => x.prepend('\n'));
  box.querySelectorAll('td,th,tr,p,li,div').forEach((x) => x.append('\n'));
  const bare = (s) => s.replace(/[\u0001-\u0003“”"•*]/g, '').replace(/\s+/g, ' ').replace(/^[-–\s]+/, '').trim();
  /* A sound guide, such as GREE-un, is not Irish; a word in capitals for emphasis (Tá SÉ go maith) is. */
  const plain = (w) => { const x = w.toLowerCase().replace(/^[tnh]-/, '').replace(/-(sa|se|san|sean|na|ne)$/, ''); return GA.has(x) || /[áéíóú]/.test(x) || !!(known && known(x)) || /^(an|sean|droch|dea)-(bh|ch|dh|fh|gh|mh|ph|sh|th)[aeiou]/.test(x); };   // AN-mhaith
  const guide = (s) => {
    if (s === s.toUpperCase()) return false;
    const ws = s.match(/[a-záéíóú'’-]+/gi) || [], odd = ws.filter((w) => /[A-ZÁÉÍÓÚ]{2}/.test(w) && !plain(w));
    return odd.some((w) => /[a-z]-|-[a-z]/.test(w) && !/^[tnh]-[A-Z]+$|^[A-Z]+-(sa|se|SA|SE)$/.test(w)) || (odd.length > 0 && !irish(ws.filter((w) => !odd.includes(w)).join(' '), known));
  };
  /* Réaltín puts Irish in bold: a bold word counts as Irish unless it is plainly English. */
  const bold = (x) => { const ws = x.toLowerCase().match(/[a-záéíóú'’-]+/g) || []; return ws.length > 0 && x.length > 2 && x !== x.toUpperCase() && !ws.some((w) => EN.has(w) || HEAD.has(w) || /[jkqvwxyz]/.test(w)); };
  const add = (x, set, b) => { const w = x.toLowerCase();     // a word set apart may be one that is also English: bean, fear
    if (x && !guide(x) && (irish(x, known) || (b && bold(x)) || (set && w.length > 2 && !EN.has(w) && (GA.has(w) || (known && known(w)))))) out.push(x); };
  const SET = /([\u0001\u0003])([^\u0001-\u0003]+)\u0002|“([^”]+)”|"([^"]+)"/g;
  for (const s of box.textContent.split(/\n+|(?<=[.!?][\u0002”"]?)\s+/)) {
    const marked = [...s.matchAll(SET)].map((m) => [m[2] || m[3] || m[4], m[1] === '\u0001']);
    const rest = bare(s.replace(SET, ' ')), alone = !/[a-záéíóú]/i.test(rest);
    /* Irish set apart in a line that is otherwise not Irish: "grian (sun)", "Corrected: …". Only what is set apart is spoken. */
    const parts = marked.length && (alone ? marked.length === 1 : !irish(rest, known)) ? marked : [[s, false]];
    for (const [p, b] of parts) for (const x of p.split(/[()=:]|\s[–—-]\s/)) add(bare(x), parts === marked, b);     // and never a gloss or a label with it
  }
  const key = out.map((x) => clean(x).replace(/[.!?,]+$/, '')); return out.filter((x, i) => key.indexOf(key[i]) === i);
}
return { speak, recorded, stop, irishIn, irish, pieces, clean, kept, own, get slow() { return slow; }, set slow(v) { slow = !!v; try { localStorage.setItem('ga-slow', slow ? '1' : '0'); } catch (e) {} } };
})();
