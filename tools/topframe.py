"""The app's top frame (brand and menu) for the library and the papers, so every page leads back to the app.
Each menu item opens that tab of the app (index.html reads the #hash).
index.html carries the same CSS: change both together.
Each page also loads theme.js in its <head>: the dark and light button, and the arrows of a menu wider than the screen. © 2026 Computational Classnotes · CC BY-NC-SA 4.0"""
CSS = """
/* the top bar, in the format of the Free Form site: light, one row, the mark with the name beneath it, orange buttons at the right */
header.top{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:8px 12px;padding:8px 24px;flex-wrap:wrap;background:#fff;color:#18202b;border-bottom:3px solid #fa8f2b;font-family:"IBM Plex Sans",Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header.top .brand{display:flex;flex-direction:column;align-items:flex-start;gap:3px;color:inherit;text-decoration:none;font-weight:800;font-size:11px;letter-spacing:.2px;line-height:1.15;white-space:nowrap}
header.top .brand svg{width:42px;height:42px;flex:none;display:block}
header.top .brand em{font-style:normal;color:#a5530b}
header.top nav{display:flex;gap:2px;margin:0 6px}
header.top nav button,header.top nav a{background:none;border:0;border-bottom:3px solid transparent;border-radius:8px;color:inherit;padding:5px 9px 4px;font:600 14px/1.2 "IBM Plex Sans",Inter,system-ui,sans-serif;text-decoration:none;text-align:center;cursor:pointer;flex:none}
header.top nav button:hover,header.top nav a:hover{background:rgba(250,143,43,.14)}
header.top nav [aria-selected=true],header.top nav a.on{border-bottom-color:#fa8f2b}
header.top i{display:block;font-style:normal;font-size:11px;font-weight:400;color:#4a4a50}
header.top .hbtns{display:flex;gap:8px;margin-left:auto}
header.top .hbtns button{background:#fa8f2b;border:1px solid #e07610;border-radius:8px;color:#18202b;padding:4px 10px;font:700 13px/1.2 "IBM Plex Sans",Inter,system-ui,sans-serif;cursor:pointer}
header.top .hbtns button:hover{background:#ffa64f}
header.top .hbtns button i{color:#18202b}
header.top .hbtns .ink{background:#18202b;border-color:#18202b;color:#fff}
header.top .hbtns .ink i{color:#fff}
header.top .hbtns #themeBtn{width:36px;min-height:38px;padding:0;font-size:17px;line-height:1}
header.top .hbtns button[hidden]{display:none}
/* where the menu is wider than the screen it scrolls sideways, and an arrow at the edge says that there is more (theme.js) */
header.top nav .edge{position:sticky;z-index:1;width:40px;padding:0;border:0;border-radius:0;font-size:24px;line-height:1;color:#a5530b;visibility:hidden}
header.top nav .edge.on{visibility:visible}
header.top nav .edge.prev,header.top nav .edge.prev:hover{left:0;margin-right:-42px;padding-right:12px;background:linear-gradient(90deg,#fff 62%,#fff0)}
header.top nav .edge.next,header.top nav .edge.next:hover{right:0;margin-left:-42px;padding-left:12px;background:linear-gradient(270deg,#fff 62%,#fff0)}
@media screen{ html.dark header.top{background:#121417;color:#eceae6} html.dark header.top nav i{color:#c8c8d0} html.dark header.top nav .edge{color:#fa8f2b} html.dark header.top nav .prev{background:linear-gradient(90deg,#121417 62%,#12141700)} html.dark header.top nav .next{background:linear-gradient(270deg,#121417 62%,#12141700)} html.dark header.top .brand em{color:#f0a25a}
  html.dark header.top .hbtns .ink{background:#f3efe8;border-color:#f3efe8;color:#18202b} html.dark header.top .hbtns .ink i{color:#18202b} }
@media (max-width:1140px){ header.top{padding:8px 16px 4px} header.top nav{order:3;width:100%;margin:0;overflow-x:auto;scroll-padding:0 42px;scrollbar-width:none} header.top nav::-webkit-scrollbar{display:none} }
@media (max-width:480px){ header.top{padding:8px 10px 2px} header.top .brand .more{display:none} header.top .hbtns{gap:6px} }
@media (max-width:430px){ header.top{column-gap:6px} header.top .hbtns{gap:4px} header.top .hbtns button{padding:4px 6px} header.top .hbtns #themeBtn{width:32px} }
@media (max-width:359px){ header.top .brand{font-size:10px} header.top .hbtns i:not(#fastState){display:none} }
@media print{ header.top{display:none} }
"""
TABS = [("ask", "Réaltín", "Ask"), ("home", "Home", "Baile"), ("learn", "Learn", "Foghlaim"), ("read", "Read", "Léigh"), ("write", "Write", "Scríobh"),
        ("words", "Words", "Focail"), ("abc", "Alphabets", "Aibítrí"), ("about", "About", "Eolas")]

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
            '<span>Seanchaí <em>Taighde</em><span class="more"> · Research Seanchaí</span></span></a>'
            f'<nav aria-label="The app">{items}</nav>'
            '<div class="hbtns"><button class="ink" id="themeBtn" type="button" title="Dark or light mode" aria-label="Dark or light mode">🌙</button></div></header>')
