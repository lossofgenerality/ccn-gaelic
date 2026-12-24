"""The app's top frame (brand and menu) for the library and the papers, so every page leads back to the app.
Each menu item opens that tab of the app (index.html reads the #hash). © 2026 Computational Classnotes · CC BY-NC-SA 4.0"""
CSS = """
header.top{position:sticky;top:0;z-index:20;background:#1B5E3B;color:#fff;display:flex;align-items:center;gap:12px;padding:10px 16px;flex-wrap:wrap;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
@media (prefers-color-scheme: dark){ header.top{background:#123A25} }
header.top .brand{display:flex;align-items:center;gap:10px;font-weight:600;letter-spacing:.3px;color:#fff;text-decoration:none;font-size:15px;line-height:1.25}
header.top .brand svg{width:34px;height:34px;flex:none;display:block}
header.top .brand small{display:block;font-weight:400;opacity:.85;font-size:12px}
header.top nav{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap}
header.top nav a{border:1px solid rgba(255,255,255,.35);color:#fff;padding:6px 12px;border-radius:999px;font:500 14px/1.15 Inter,system-ui,sans-serif;text-decoration:none;text-align:center}
header.top nav a i{display:block;font-style:normal;font-size:10.5px;opacity:.8;font-weight:400}
header.top nav a.on{background:#fff;color:#1B5E3B}
@media (max-width:820px){ header.top{padding:8px 10px;gap:8px} header.top nav{margin-left:0;width:100%;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
  header.top nav::-webkit-scrollbar{display:none} header.top nav a{padding:5px 10px;font-size:13px;flex:none} header.top .brand small{display:none} }
@media print{ header.top{display:none} }
"""
TABS = [("home", "Home", "Baile"), ("learn", "Learn", "Foghlaim"), ("read", "Read", "Léigh"), ("write", "Write", "Scríobh"),
        ("words", "Words", "Focail"), ("abc", "Alphabets", "Aibítrí"), ("ask", "Seanchaí", "Ask"), ("about", "About", "Eolas")]

def html(root="", on="library", back=None):
    """root: path to the app's folder ('' or '../'); back: (href, label, irish) for an extra first item, e.g. back to the library."""
    items = ""
    if back:
        items += f'<a href="{back[0]}">← {back[1]}<i>{back[2]}</i></a>'
    items += "".join(f'<a href="{root}./#{v}">{en}<i>{ga}</i></a>' for v, en, ga in TABS)
    items += f'<a href="{root}library.html"{" class=on" if on == "library" else ""}>Library<i>Leabharlann</i></a>'
    return ('<header class="top">'
            f'<a class="brand" href="{root}./"><svg viewBox="0 0 120 120" role="img" aria-label="Computational Classnotes"><rect width="120" height="120" rx="26" fill="#fa8f2b"/>'
            '<text x="60" y="78" text-anchor="middle" font-family="Bricolage Grotesque, Inter, sans-serif" font-weight="700" font-size="50" letter-spacing="-2.5" fill="#17202b">CCN</text></svg>'
            '<span>Seanchaí Taighde · Research Seanchaí<small>Read and write Irish · a non-profit research app · Computational Classnotes</small></span></a>'
            f'<nav aria-label="The app">{items}</nav></header>')
