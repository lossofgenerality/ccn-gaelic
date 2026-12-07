"""Nuacht: gather news about the Irish language for the app's News tab (news.json).

Narrow on purpose: an item is kept only when its headline or summary is about the language itself
(Gaeilge, the Gaeltacht, Irish-medium schools, the language bodies and laws, Irish-language media and
culture), whichever outlet it comes from. General news written in Irish is left out.
Standard library only. Run daily by .github/workflows/news.yml; by hand: python3 tools/update_news.py
© 2026 Computational Classnotes · CC BY-NC-SA 4.0"""
import json, re, sys, html, urllib.request, urllib.parse, email.utils, datetime as dt
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "news.json"
KEEP_DAYS, MAX_ITEMS = 120, 80
UA = "ccn-gaelic-news/1.0 (+https://lossofgenerality.github.io/ccn-gaelic/)"

GN = "https://news.google.com/rss/search?hl=en-IE&gl=IE&ceid=IE:en&q="
FEEDS = [  # (source name, feed url, language of the outlet)
    ("Tuairisc.ie", "https://tuairisc.ie/feed/", "ga"),
    ("Nós", "https://nos.ie/feed/", "ga"),
    ("Peig.ie", "https://peig.ie/feed/", "ga"),
    ("Google News", GN + urllib.parse.quote('"Irish language" OR Gaeltacht OR Gaelscoil OR "Foras na Gaeilge" OR "Conradh na Gaeilge" when:14d'), "en"),
    ("Google News", GN + urllib.parse.quote('"Irish language commissioner" OR "Údarás na Gaeltachta" OR "Irish-medium" OR "Coimisinéir Teanga" when:14d'), "en"),
]

# The language itself, in English and in Irish (lower case; Irish forms cover the common mutations).
KEYS = [r"irish[- ]language", r"\bgaeilge\b", r"ghaeilge", r"gaeltacht", r"gaelscoil", r"gaelcholáiste", r"irish[- ]medium",
        r"gaelscolaíocht", r"foras na gaeilge", r"conradh na gaeilge", r"údarás na gaeltachta", r"coimisinéir (teanga|gaeilge)",
        r"language commissioner", r"\bth?eanga\b", r"\bth?eangacha\b", r"cainteoir", r"lucht labhartha", r"seachtain na gaeilge",
        r"gael linn", r"glór na ngael", r"comhluadar", r"oireachtas na samhna", r"\bfáinne\b", r"logainm", r"place-?names? in irish",
        r"tg4", r"raidió na gaeltachta", r"\brnag\b", r"raidió fáilte", r"\bpeig\.ie", r"teanglann", r"\bfocal\.ie", r"an caighdeán",
        r"identity and language act", r"official languages act", r"acht na dteangacha oifigiúla", r"bilingual", r"dátheangach",
        r"gaeloiliúint", r"pleanáil teanga", r"language plan", r"irish speakers?"]
KEY_RE = re.compile("|".join(KEYS), re.I)
# Words that mark another language's story, not Irish (Scottish Gaelic, Welsh, sign language) unless Irish is named too.
OTHER = re.compile(r"scottish gaelic|gàidhlig|welsh language|cymraeg|sign language|th?eanga chomharthaíochta", re.I)
IRISH = re.compile(r"irish|gaeilge|ghaeilge|gaeltacht", re.I)

TOPICS = [  # first match wins
    ("north", r"tuaisceart|northern ireland|belfast|béal feirste|doire|derry|stormont|identity and language|ulster"),
    ("education", r"scoil|school|coláiste|college|ollscoil|universit|dalta|pupil|student|múinteoir|teacher|leaving cert|ardteist|oideachas|education|gaeloiliúint"),
    ("gaeltacht", r"gaeltacht|údarás|oileán|island|conamara|connemara|corca dhuibhne|gaoth dobhair|ráth chairn"),
    ("media", r"tg4|raidió|radio|rté|nós|tuairisc|leabhar|book|film|scannán|ceol|music|amhrán|song|féile|festival|oireachtas na samhna|drámaíocht|theatre|podcast|craoladh|broadcast"),
    ("policy", r"aire|minister|rialtas|government|dáil|seanad|acht|act\b|bill\b|polasaí|policy|straitéis|strategy|coimisinéir|commissioner|státseirbhís|civil service|public service|maoiniú|funding|scéim|scheme"),
]
TOPIC_RE = [(t, re.compile(p, re.I)) for t, p in TOPICS]

def topic_of(text):
    for t, r in TOPIC_RE:
        if r.search(text):
            return t
    return "community"

def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    return re.sub(r"\s+", " ", s).strip()

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def parse(name, url, lang):
    root = ET.fromstring(fetch(url))
    out = []
    for it in root.iter("item"):
        title = clean(it.findtext("title"))
        link = (it.findtext("link") or "").strip()
        desc = clean(it.findtext("description"))[:400]
        when = it.findtext("pubDate")
        src_el = it.find("source")
        source = clean(src_el.text) if src_el is not None and src_el.text else name
        if name == "Google News" and " - " in title:          # "Headline - Outlet"
            title = title.rsplit(" - ", 1)[0]
        try:
            d = email.utils.parsedate_to_datetime(when).astimezone(dt.timezone.utc).date().isoformat()
        except Exception:
            continue
        text = title + " " + desc
        if not title or not link or not KEY_RE.search(text):
            continue
        if OTHER.search(text) and not IRISH.search(text):
            continue
        out.append({"date": d, "title": title, "lang": lang, "source": source, "url": link, "topic": topic_of(text),
                    "summary": "" if name == "Google News" else desc[:280]})
    return out

def norm(t):
    return re.sub(r"[^a-z0-9áéíóú]+", " ", t.lower()).strip()

def main():
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"items": []}
    items, errors = list(old.get("items", [])), []
    for name, url, lang in FEEDS:
        try:
            items += parse(name, url, lang)
        except Exception as e:  # one outlet down must not stop the rest
            errors.append(f"{name}: {type(e).__name__}")
    cutoff = (dt.date.today() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    seen, kept = set(), []
    # pinned (chosen by an editor) first, so they win over a feed's copy of the same story
    ordered = sorted(items, key=lambda x: x["date"], reverse=True)
    ordered.sort(key=lambda x: not x.get("pinned"))
    for it in ordered:
        k1, k2 = it["url"], norm(it["title"])
        if k1 in seen or k2 in seen:
            continue
        if it["date"] < cutoff and not it.get("pinned"):
            continue
        seen.update((k1, k2))
        kept.append(it)
    kept.sort(key=lambda x: x["date"], reverse=True)
    kept = kept[:MAX_ITEMS]
    data = dict(old)
    data["items"] = kept
    if [i["url"] for i in kept] != [i["url"] for i in old.get("items", [])]:
        data["updated"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    data["errors"] = errors
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(kept)} items; errors: {errors or 'none'}")

if __name__ == "__main__":
    sys.exit(main())
