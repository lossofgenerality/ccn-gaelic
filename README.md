<img src="brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Gaeilge · Léigh agus Scríobh — read and write Irish

*Updated 7 December 2026, 00:49 UTC.*

1. **How it is delivered.** One installable web app, on GitHub Pages at one fixed address: **https://lossofgenerality.github.io/ccn-gaelic/**. It installs on computers, phones and tablets with its own icon, works offline (all but the Seanchaí), has an **Update** button that fetches the newest release at any time, and a **Fast** mode for phones (on by default there). How to install it on each device: [`docs/mobile.md`](docs/mobile.md). The decision behind this is CCN's for every app (GitHub ccn-hoshino-and-colleagues, `common/app-delivery.md`).

2. **What it is for.** It helps Irish people, and anyone else, learn to **read and write Irish (Gaeilge)**. English is the language of the explanations; Irish is the language practised, in the standard spelling (An Caighdeán Oifigiúil), with Munster, Connacht and Ulster noted where they differ.

3. **What is in it.** Modelled on the Han Kitab reader (GitHub han-kitab: one page, tabs, a reading pane, an ask-the-guide tab):
   3.1. **Learn** (Foghlaim): seven lessons, each with a quiz: the letters and the fada; broad and slender (caol le caol); the sounds of bh, ch, dh …; séimhiú; urú; *a* for his, her and their; the old Gaelic type and Ogham.
   3.2. **Read** (Léigh): graded texts, from *Dia dhuit* to proverbs; tap a word for its meaning, the word it comes from and why it changed, with links to native speakers on teanglann.ie; English shown or hidden; any text in the old *cló Gaelach* (ḃ ċ ḋ … and ⁊).
   3.3. **Write** (Scríobh): drills, generated from the rules (fada; séimhiú after mo, do, a; urú after ár, bhur, i; his/her/their), checked at once and explained; and a checker for the reader's own sentences (missing séimhiú or urú, i before a vowel, ar an, missing fadas on common words, caol le caol).
   3.4. **Words** (Focail): a phrasebook by topic, with flashcards.
   3.5. **The Seanchaí** (the storyteller): answers questions about the language, corrects Irish, translates into Irish and explains words, through **GaeilgeKernel** in the CCN Cloud. Offline, it answers from the lessons and the word list.

4. **Files.**

| File | What |
|---|---|
| `index.html` | the app (one fixed file, updated in place) |
| `manifest.webmanifest`, `sw.js`, `icon-*.png`, `apple-touch-icon.png`, `favicon-32.png` | install and offline |
| `library.html` | the project's library page |
| `kernel/ff_gaeilgekernel.nb` | the Seanchaí's kernel: one Input cell in the front end's own boxes, released by the owner; the same notebook goes in the owner's `noor-work/ccn-gaelic/` |
| `_to_delete/` | for the owner to delete |
| `docs/mobile.md`, `docs/screens/` | installing on each device, with screenshots |
| `brand/` | the CCN mark |

5. **The Seanchaí's kernel: the release** (`common/ccn-cloud-kernels.md`; `common/cloud-accounts.md`, section 3). It lives in the **ccn** account, because a public page calls it; its cell deploys only there (the account guard).
   5.1. Claude builds and tests it with the cloud blocked, and leaves `ff_gaeilgekernel.nb` in the owner's `noor-work/ccn-gaelic/`.
   5.2. Claude sends the line `mode = ccn` alone and waits for the owner's confirmation.
   5.3. The owner, signed in to ccn: the keys once, in a new notebook closed without saving (`Gaeilge/passkey`, at least 20 characters, and `Gaeilge/apikey`, both `Permissions -> "Private"`); then opens `ff_gaeilgekernel.nb` fresh, evaluates its one cell, quits the kernel, and signs back in to ccn2.
   5.4. The check: `curl -s -X POST https://www.wolframcloud.com/obj/ccn/GaeilgeKernel -d mode=ping`, a stranger's call.
   5.5. **The keys follow the standard CCN Cloud kernel setup** (owner, 7 December 2026: "use the standard Wolfram kernel style for the keys"): `ping` needs no key; every other call, the Seanchaí's chat included, needs the **CCN Key** (the pass key in `Gaeilge/passkey`), typed in the app under **Connect** and remembered on the device only if the reader ticks the box. Page and kernel drop every space and every kind of quote mark from the key. The Seanchaí's instructions, the model and the limits (1,500 tokens, 12 messages, 60,000 characters) are fixed in the kernel.

6. **Pronunciation.** Phone and computer voices rarely speak Irish well, so the app does not read aloud with them; it links to teanglann.ie (native speakers, single words) and abair.ie (Trinity College Dublin, whole sentences). Speech through the ABAIR API is planned once access is granted.

7. **Caution.** Anything public or official made with the help of the app should be checked by a fluent speaker.

8. **Credits.** Principal Investigator Lucval · Editors Dara, Lucia · Software FreeFormer · Agent Kirari-chan (キラリちゃん) · Programming: Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory.

---
© 2026 Computational Classnotes · CC BY-NC-SA 4.0
