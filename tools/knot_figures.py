#!/usr/bin/env python3
"""Draws the figures of library/celtic-knots.md from the live viewer, library/celtic-knots-viewer.html,
so that the paper and the viewer always show the same knots.  Run before tools/make_paper.py:
    python3 tools/knot_figures.py && python3 tools/make_paper.py library/celtic-knots.md
Needs Node Playwright (headless Chromium with software WebGL).  Writes library/img/celtic-knots-*.png.
© 2026 Computational Classnotes · CC BY-NC-SA 4.0
"""
import functools, http.server, pathlib, subprocess, threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
handler = functools.partial(Quiet, directory=str(ROOT))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_address[1]}/library/celtic-knots-viewer.html"

# name, hash, preset or knot, what to capture ('2d', '3d' or 'both')
FIGS = [
    ("plait", "grid", "Plait 3 × 2 (one strand)", "both"),
    ("plait33", "grid", "Plait 3 × 3 (three strands)", "2d"),
    ("pinwheel", "grid", "Pinwheel 3 × 3 (one strand)", "2d"),
    ("rosette", "grid", "Rosette 5 × 5 (one strand)", "both"),
    ("triquetra", "named=triquetra", None, "both"),
    ("solomon", "named=solomon", None, "both"),
    ("borromean", "named=borromean", None, "2d"),
    ("braid", "braid", None, "both"),
]
JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [url, outdir, figs] = process.argv.slice(-3);
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await b.newPage({ viewport: { width: 1200, height: 1000 }, deviceScaleFactor: 2 });
  await pg.addInitScript(() => { try { localStorage.setItem('ga-fast', '0'); } catch (e) {} });
  for (const [name, hash, preset, what] of JSON.parse(figs)) {
    await pg.goto('about:blank'); await pg.goto(url + '#' + hash); await pg.waitForTimeout(900);
    await pg.addStyleTag({ content: '.pane .hint, .pane h3 { display: none !important }' }); await pg.uncheck('#spin');
    if (hash === 'grid') { if (name === 'pinwheel') await pg.check('#showGrid'); else await pg.uncheck('#showGrid'); }
    if (preset) await pg.selectOption('#preset', preset);
    if (name === 'braid') { await pg.fill('#bk', '4'); await pg.dispatchEvent('#bk', 'change'); }
    await pg.waitForTimeout(1200);
    const sel = what === '2d' ? '#svg' : what === '3d' ? '#three' : '.panes';
    await (await pg.$(sel)).screenshot({ path: `${outdir}/celtic-knots-${name}.png` });
  }
  await b.close();
})();
"""
out = ROOT / "library" / "img"; out.mkdir(exist_ok=True)
import json
subprocess.run(["node", "-e", JS, "--", URL, str(out), json.dumps(FIGS)], check=True)
srv.shutdown()
from PIL import Image                     # smaller files: at most 1400 px wide (800 for the square ones), 200 colours
for f in FIGS:
    p = out / f"celtic-knots-{f[0]}.png"; im = Image.open(p).convert("RGB"); w = 1400 if im.width > im.height * 1.5 else 800
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(p, optimize=True)
print("wrote", ", ".join(f"img/celtic-knots-{f[0]}.png" for f in FIGS))
