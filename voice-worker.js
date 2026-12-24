/* Seanchaí Taighde · Research Seanchaí: the Irish voice, run on the reader's own device, away from the page's thread.
   The model (VITS, trained on Mozilla Common Voice Irish by NeonGecko, BSD-3-Clause; ONNX form by the sherpa-onnx project)
   is not part of this repository: it is fetched once, at the reader's word, from its publisher's page, and kept in the browser.
   Nothing the reader types or hears leaves the device. © 2026 Computational Classnotes · CC BY-NC-SA 4.0 */
importScripts('vendor/ort/ort.wasm.min.js');
ort.env.wasm.wasmPaths = new URL('vendor/ort/', self.location.href).href;
ort.env.wasm.numThreads = 1;                              // GitHub Pages sends no cross-origin isolation headers

const MODEL = 'https://huggingface.co/csukuangfj/vits-coqui-ga-cv/resolve/main/model.onnx';
const SHA = '71892012cf9e7f15a6dd6ef304d199ec00c1200fb4cbda5cff2fb2e83652f4ea', SIZE = 71024118;
const STORE = 'ga-voice-1';                               // not "gaeilge-…": Update and new releases must leave it in place
const RATE = 22050, BLANK = 3;
/* The model reads letters: its table (tokens.txt), as far as Irish needs it. */
const TOKEN = {};
[...'abcdefghijklmnopqrstuvwxyz'].forEach((c, i) => { TOKEN[c] = 4 + i; });
Object.assign(TOKEN, { 'á': 34, 'é': 41, 'í': 45, 'ó': 50, 'ú': 55, '!': 118, "'": 119, '(': 120, ')': 121, ',': 122, '-': 123, '.': 124, ':': 125, ';': 126, '?': 127, ' ': 128 });

let session = null;
async function bytes() {
  const box = await caches.open(STORE), kept = await box.match(MODEL);
  if (kept) return new Uint8Array(await kept.arrayBuffer());
  const res = await fetch(MODEL);
  if (!res.ok || !res.body) throw new Error('the voice could not be fetched (' + res.status + ')');
  const buf = new Uint8Array(SIZE), rd = res.body.getReader(); let n = 0;
  for (;;) {
    const { done, value } = await rd.read(); if (done) break;
    if (n + value.length > SIZE) throw new Error('the voice file is not the one expected');
    buf.set(value, n); n += value.length; postMessage({ progress: n / SIZE });
  }
  const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', buf))].map((x) => x.toString(16).padStart(2, '0')).join('');
  if (n !== SIZE || sum !== SHA) throw new Error('the voice file is not the one expected');
  try { await box.put(MODEL, new Response(buf)); } catch (e) { /* no room to keep it: it still speaks now */ }
  return buf;
}
let ready = null;
const load = () => ready || (ready = (async () => { session = await ort.InferenceSession.create(await bytes(), { executionProviders: ['wasm'] }); })()
  .catch((e) => { ready = null; throw e; }));

async function speak(text, pace) {
  const ids = [BLANK]; for (const c of text) if (TOKEN[c] !== undefined) ids.push(TOKEN[c], BLANK);
  const i64 = (a, d) => new ort.Tensor('int64', BigInt64Array.from(a, BigInt), d);
  const out = await session.run({ input: i64(ids, [1, ids.length]), input_lengths: i64([ids.length], [1]),
    scales: new ort.Tensor('float32', Float32Array.from([0.4, pace, 0.4]), [3]), sid: i64([0], [1]), langid: i64([0], [1]) });
  const a = Float32Array.from(out.output.data); let top = 0;
  for (const x of a) top = Math.max(top, Math.abs(x));
  if (top > 0) for (let i = 0; i < a.length; i++) a[i] *= 0.7 / top;   // sentences come out at very different strengths
  return a;
}
let queue = Promise.resolve();
onmessage = ({ data }) => { queue = queue.then(async () => {
  try {
    await load();
    if (data.text === undefined) return postMessage({ id: data.id, ok: true });
    const audio = await speak(data.text, data.pace); postMessage({ id: data.id, audio, rate: RATE }, [audio.buffer]);
  } catch (e) { postMessage({ id: data.id, error: String(e && e.message || e) }); }
}); };
