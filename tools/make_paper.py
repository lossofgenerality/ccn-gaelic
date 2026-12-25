#!/usr/bin/env python3
"""Builds a CCN Gaelic library paper: Markdown -> HTML (pandoc) -> PDF (headless Chromium, Node Playwright).
Usage: python3 tools/make_paper.py library/seanchai.md
Writes the .html and .pdf beside the .md. Edit the .md, not the outputs.
© 2026 Computational Classnotes · CC BY-NC-SA 4.0
"""
import pathlib, re, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import topframe

src = pathlib.Path(sys.argv[1])
md = src.read_text(encoding="utf-8")
RT = ""
md = md.replace("{RT}", RT)
body = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers", "-t", "html5", "--wrap=none"],
                      input=md, capture_output=True, text=True, check=True).stdout
title = re.search(r"^# (.*)$", src.read_text(encoding="utf-8"), re.M).group(1)
CSS = """
@page { size: A4; margin: 18mm 17mm 18mm 17mm; }
body { margin: 0; background: #fff; color: #17202B; font: 10.4pt/1.5 "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif; }
main { max-width: 820px; margin: 0 auto; padding: 18px; }
h1 { font: 700 21pt/1.2 "Bricolage Grotesque", "Helvetica Neue", Arial, sans-serif; margin: 14px 0 8px; }
h2 { font: 700 13.5pt/1.3 "Bricolage Grotesque", "Helvetica Neue", Arial, sans-serif; margin: 22px 0 6px;
     padding-bottom: 3px; border-bottom: 2px solid #1B5E3B; break-after: avoid; }
p { margin: 6px 0; text-align: justify; hyphens: auto; }
img.ph { height: 1em; vertical-align: -0.15em; margin: 0 2px; }
p.key { font-size: 9pt; color: #3b4450; background: #E3F5F4; border-radius: 6px; padding: 5px 9px; }
figure { margin: 12px 0; break-inside: avoid; }
figure > img { width: 100%; border: 1px solid #e4dccb; }
figcaption { font-size: 9pt; color: #3b4450; margin-top: 4px; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; margin: 6px 0 10px; break-inside: avoid; }
th, td { border-bottom: 1px solid #d9d2c3; padding: 3px 6px; text-align: left; }
th { background: #f6f1e6; }
code { font-size: 9pt; background: #f6f1e6; padding: 0 3px; border-radius: 3px; }
ol { margin: 4px 0 6px; padding-left: 26px; } li { margin: 2px 0; }
a { color: #1B5E3B; }
sup { font-size: 0.68em; line-height: 0; }
sup a { text-decoration: none; font-weight: 600; }
blockquote { margin: 8px 0; padding: 6px 12px; border-left: 3px solid #1B5E3B; background: #F3F1E8; font-size: 9.6pt; }
hr { border: 0; border-top: 1px solid #d9d2c3; margin: 18px 0 6px; }
@media screen {
main { overflow-wrap: anywhere; }  /* long addresses and wide tables stay within a telephone’s width */
@media (max-width: 480px) { table { font-size: 8pt; } th, td { padding: 3px; overflow-wrap: break-word; hyphens: auto; } }
html.dark { color-scheme: dark; }
html.dark body { background: #0E1712; color: #E6ECE8; }
html.dark main a { color: #74C99A; } html.dark h2 { border-bottom-color: #74C99A; }
html.dark figcaption { color: #B4C0B8; } html.dark p.key { color: #E6ECE8; background: #1B2A21; }
html.dark figure > img { background: #fff; border-color: #29382F; }
html.dark img[src*="ccn-brand"] { content: url(../brand/ccn-brand-stacked-on-dark.png); }
html.dark th, html.dark td { border-bottom-color: #29382F; } html.dark hr { border-top-color: #29382F; }
html.dark th, html.dark code { background: #1B2A21; } html.dark blockquote { background: #15201A; border-left-color: #74C99A; }
}
"""
page = f"""<!DOCTYPE html>
<!-- © 2026 Computational Classnotes · CC BY-NC-SA 4.0 · built from {src.name} by tools/make_paper.py: edit the .md, not this file. -->
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><script src="../theme.js"></script><style>{CSS}{topframe.CSS}</style></head><body>{topframe.html("../", "paper")}<main>
{body}
</main></body></html>
"""
html_path = src.with_suffix(".html"); html_path.write_text(page, encoding="utf-8")
JS = r"""
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(-2);
  const b = await chromium.launch(); const pg = await b.newPage();
  await pg.goto('file://' + src); await pg.waitForLoadState('networkidle');
  await pg.pdf({ path: out, format: 'A4', printBackground: true,
    margin: { top: '16mm', bottom: '16mm', left: '15mm', right: '15mm' }, displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#777">© 2026 Computational Classnotes · CC BY-NC-SA 4.0 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  await b.close();
})();
"""
subprocess.run(["node", "-e", JS, "--", str(html_path.resolve()), str(src.with_suffix(".pdf").resolve())], check=True)
print("wrote", html_path, src.with_suffix(".pdf"))
