<img src="brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Seanchaí Taighde · Research Seanchaí — read and write Irish

*Updated 25 December 2026, 01:25 UTC.*

1. **How it is delivered.** One installable web app, on GitHub Pages at one fixed address: **https://lossofgenerality.github.io/ccn-gaelic/**. It installs on computers, phones and tablets with its own icon, works offline (all but the Seanchaí), has an **Update** button that fetches the newest release at any time, and a **Fast** mode for phones (on by default there). How to install it on each device: [`docs/mobile.md`](docs/mobile.md). The decision behind this is CCN's for every app (GitHub ccn-hoshino-and-colleagues, `common/app-delivery.md`).

2. **What it is for.** It helps Irish people, and anyone else, learn to **read and write Irish (Gaeilge)**. English is the language of the explanations; Irish is the language practised, in the standard spelling (An Caighdeán Oifigiúil), with Munster, Connacht and Ulster noted where they differ.

3. **What is in it.** Modelled on the Han Kitab reader (GitHub han-kitab: one page, tabs, a reading pane, an ask-the-guide tab):
   3.1. **Learn** (Foghlaim): seven lessons, each with a quiz: the letters and the fada; broad and slender (caol le caol); the sounds of bh, ch, dh …; séimhiú; urú; *a* for his, her and their; the old Gaelic type and Ogham.
   3.2. **Read** (Léigh): graded texts, from *Dia dhuit* to proverbs; tap a word for its meaning, the word it comes from and why it changed, with links to native speakers’ recordings; 🔊 speaks a sentence or the whole text, at two speeds; English shown or hidden; any text in the old *cló Gaelach* (ḃ ċ ḋ … and ⁊).
   3.3. **Write** (Scríobh): drills, generated from the rules (fada; séimhiú after mo, do, a; urú after ár, bhur, i; his/her/their), checked at once and explained; and a checker for the reader's own sentences (missing séimhiú or urú, i before a vowel, ar an, missing fadas on common words, caol le caol).
   3.4. **Words** (Focail): a phrasebook by topic, with flashcards; 🔊 speaks every word and phrase, as it does the underlined Irish in Learn.
   3.5. **Alphabets** (Aibítrí): **Ogham**, the “stick writing” (all twenty letters in their four groups and the five forfeda, with names, meanings and Unicode; a converter that writes any name on a standing stone, read from the bottom upwards, and along a line, with copyable Ogham text; an Ogham keyboard; practice reading letters and words), and the **cló Gaelach** (the eighteen letters and their names, the dot for séimhiú, ⁊ for agus; a converter; practice reading). The Ogham is drawn as SVG, so it needs no font and works offline and in Fast mode.
   3.6. **Réaltín, an Seanchaí** (the storyteller, an AI agent, named so by the page in every conversation): answers questions about the language, corrects Irish, translates into Irish and explains words (🔊 speaks the Irish in an answer, and only the Irish), through **GaeilgeKernel** in the CCN Cloud. Offline, it answers from the lessons and the word list.
   3.7. **Library** (Leabharlann): a link in the top menu to `library.html`, everything made for the project, the research papers included.

4. **Files.**

| File | What |
|---|---|
| `index.html` | the app (one fixed file, updated in place) |
| `theme.js` | the dark and light button of every page (as the device is set, until the reader chooses), and the arrows of a menu wider than the screen |
| `voice.js`, `voice-worker.js` | spoken Irish: the browser’s own Irish voice, or the open one on the reader’s device |
| `vendor/ort/` | the program that runs the open voice (MIT; its notice is in `LICENSE`); unaltered but for the source-map line |
| `manifest.webmanifest`, `sw.js`, `icon-*.png`, `apple-touch-icon.png`, `favicon-32.png` | install and offline |
| `library.html` | the project's library page |
| `library/seanchai.md`, `.html`, `.pdf` | *The Seanchaí: keeper of lore and teller of tales in Irish tradition*, a study from Irish sources |
| `library/seanchai-sources.md`, `.html`, `.pdf` | *The Seanchaí: sources and archives*, its companion guide |
| `library/spoken-irish-sources.md`, `.html`, `.pdf` | *Spoken Irish: sources and archives for pronunciation* |
| `library/ogham.md`, `.html`, `.pdf` | *Ogham: the stick writing of the Irish* |
| `tools/make_paper.py` | builds a paper's `.html` and `.pdf` from its `.md` (pandoc, headless Chromium): edit the `.md` only |
| `art/ogham-stone.webp`, `art/stone-band.jpg` | the front page’s standing stone (GAEILGE in Ogham) and the stone behind the tiles’ Ogham: original renders, no photograph |
| `tools/render_ogham_stone.py`, `tools/stone_band.py` | make the two pictures (Python) |
| `kernel/ff_gaeilgekernel.nb` | the Seanchaí's kernel, a notebook deployed to the CCN Cloud |
| `docs/mobile.md`, `docs/screens/` | installing on each device, with screenshots |
| `brand/` | the CCN mark |

5. **The Seanchaí's kernel.** The Seanchaí answers through **GaeilgeKernel**, a web service in the CCN Cloud, built from `kernel/ff_gaeilgekernel.nb`. Anyone may ask, with no key and no sign-in; the kernel caps each answer (1,500 tokens, 12 messages, 60,000 characters) and fixes the Seanchaí's instructions and the model. The service's own key stays private in the CCN Cloud and never reaches the page or this repository.
   5.1. *The notebook here is newer than the kernel in service until it is released.* It permits answers of up to 4,000 tokens, and limits the questions of all readers together to 40 in an hour and 200 in a day (`maxPerHour`, `maxPerDay`, by UTC), since every answer has a cost. When the limit is reached the app says so and answers from the lessons and the word list. The count is a private object, `Gaeilge/count`: the hour, the day and two numbers, never who asked or what.

6. **Spoken Irish.** The app speaks with no key and no account. An English voice is never used for Irish.
   6.1. *First, the browser's own Irish voice*, where it has one (ga-IE). Some such voices send the sentence to the browser's maker to be spoken.
   6.2. *Otherwise, an open Irish voice on the reader's device,* by NeonGecko (BSD 3-Clause). It is not in this repository: at the reader's word the app fetches it once (71 MB) from its publisher (the address is in `voice-worker.js`), checks it against a fixed SHA-256 and keeps it in the browser, where it outlives an Update. Nothing read or typed is sent anywhere.
   6.3. *How good it is.* A speech recogniser that knows Irish misheard about 38 letters in 100 of the app's thirty reading sentences spoken by the open voice; short phrases came out worst. That is a rough measure, for the recogniser errs too, and no fluent speaker has yet judged the voice. It serves for following a text, not as a model of pronunciation, and the app says so.
   6.4. *For the true sound of a word* the app links to native speakers' recordings, in each dialect.

7. **Caution.** Anything public or official made with the help of the app should be checked by a fluent speaker.

8. **Credits.** Principal Investigator Lucval · Editors Dara, Lucia · Software FreeFormer · Agent Kirari-chan (キラリちゃん) · Programming: Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory.

---
© 2026 Computational Classnotes · CC BY-NC-SA 4.0
