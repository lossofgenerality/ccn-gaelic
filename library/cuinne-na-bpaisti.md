<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Cúinne na bPáistí: a proposal for a children's space in Gaeilge · Léigh agus Scríobh

**Dara O Shayda**\
**Hikari Noor Hoshino (星野ヌール)**\
**AI System Programming Laboratory, Computational Classnotes**

*The design of the children's corner: Mochi and Onigiri speaking Irish, Pyon played in Irish, and Pyon's text written with Irish words · approved by the owner, 7 December 2026; step 1 built the same day · © 2026 Computational Classnotes · CC BY-NC-SA 4.0*

## 1. What is proposed

**1.1.** A ninth tab in the app, **Páistí** ("children"), opening *Cúinne na bPáistí*, "the children's corner". It has three rooms:

| Room | Irish name | What a child does there |
|---|---|---|
| Mochi and Onigiri | *Mochi agus Onigiri* | meets the two creatures, who greet, name things and play in Irish |
| The game | *Pyon as Gaeilge* | moves the creatures with Pyon's picture keys, each key named and spoken in Irish |
| The words of Pyon | *Focail Pyon* | reads and types Pyon's text with Irish keywords: `faoi thrí deas;` |

**1.2.** The corner is the app's own first step for children who cannot yet read: pictures first, then a single word under each picture, then a line of words. It mirrors Pyon's own three views of one program (picture keys, free form, text), with Irish as the reader's language.

**1.3.** The owner approved this paper on 7 December 2026. Step 1 (section 7) is built: the Páistí tab, with Mochi and Onigiri and *Cad é seo?*. Section 8 lists the choices still open.

## 2. Who Mochi and Onigiri are (sources)

**2.1. Mochi** is a round, cream-coloured cat with pink-lined ears, a curling tail and tiny stub feet; the name is the Japanese rice cake. **Onigiri** is Mochi's friend: a rice ball with white cat ears, a nori wrap with an orange dot and closed, smiling eyes. They are CCN's two original kawaii creatures, first drawn for CCN Voices (`web/creatures.js`; contexts repository, `projects/cc-voices.md` and `records/ccn-voices`, A55), and since 3 December 2026 also VRM avatars built entirely from code (`apps/Pyon/art/vrm/`).

**2.2. Pyon (ぴょん, "pyohn")** is the picture programming language by which a child of six teaches them tricks. It has no conditionals and no loops in the usual sense: a line is multiplied by 0 or by a positive whole number, and a lamp such as *near* is 1 or 0, as Boole[ ] is in the Wolfram Language (`projects/ccn-pyon.md`; the paper *Pyon: A monoidal picture language*, DOI 10.13140/RG.2.2.22314.25287).

**2.3.** Their names stay as they are. They are proper names, and Irish keeps foreign proper names unchanged (as it keeps *Pikachu* or *Paddington*). What changes is the language they speak.

## 3. Room one: Mochi and Onigiri speak Irish

**3.1.** The creatures live on the corner's page as they live in CCN Voices: they hop, nap and chase a finger. A tap makes one of them say a short line in a speech bubble, in Irish, with the English beneath in small grey type that a grown-up can switch off.

**3.2. Their lines are written in advance, never generated.** A child never chats with a model; the Seanchaí stays in its own tab, for grown-ups and older learners. A first set:

| Situation | Mochi | Onigiri | English |
|---|---|---|---|
| greeting | *Dia duit! Is mise Mochi.* | *Dia duit! Is mise Onigiri.* | Hello! I am Mochi / Onigiri. |
| reply | *Dia is Muire duit!* | *Dia is Muire duit!* | (the answer to a greeting) |
| a tap | *Meamh!* | *Meamh, meamh!* | Miaow! |
| a jump | *Léim!* | *Hop!* | Jump! / Hop! |
| a good move | *Go hiontach!* | *Maith thú!* | Wonderful! / Well done! |
| a bump at the wall | *Úps!* | *Ó, an balla!* | Oops! / Oh, the wall! |
| tired | *Tá tuirse orm.* | *Codladh sámh!* | I'm tired. / Sleep well! |
| goodbye | *Slán abhaile!* | *Slán go fóill!* | Safe home! / Bye for now! |

**3.3. Naming things.** In a game of *Cad é seo?* ("What is this?"), a creature holds up a picture (*cat*, *madra*, *úll*, *teach*, *báisín*) and the child taps the matching word. This gives the first reading in the corner, one word at a time, and draws on the app's Words tab.

**3.4. Their voices.** For now the lines are text. Spoken Irish waits for ABAIR access (project context, section 4), which would give each creature a dialect of its own, for example Mochi in Connacht Irish and Onigiri in Munster Irish. General-purpose voices mispronounce Irish and are not to be used.

## 4. Room two: Pyon as Gaeilge

**4.1. The same game, an Irish keypad.** The three keypads of Pyon (tricks, the square, the lamps) are kept exactly as they are: the same pictures, the same code points, the same rule. Only the names change. A key held says its name aloud, and in the Irish keypad that name is Irish.

**4.2. The keys in Irish.** Each is an imperative or a short phrase that a child would hear at home or in school:

| Key | English · Japanese | Irish | Said |
|---|---|---|---|
| ⤴ | jump · ジャンプ | **léim** | "lame" |
| 🏃 | run · はしる | **rith** | "rih" |
| ↻ | flip · くるん | **iompaigh** | "um-pee" |
| 💤 | nap · おひるね | **néal** | "nail" |
| 💬 | nya · にゃ | **meamh** | "myow" |
| ♪ | sing · うた | **can** | "kon" |
| ❤ | heart · ハート | **croí** | "kree" |
| ❗ | surprise · びっくり | **ó!** | "oh" |
| ⏳ | wait · まって | **fan** | "fon" |
| ×2 | two times · にかい | **faoi dhó** | "fwee gho" |
| ×3 | three times · さんかい | **faoi thrí** | "fwee hree" |
| 🛑 | stop · ストップ | **stad** | "stod" |
| ↑ ↓ ← → | up, down, left, right | **suas, síos, clé, deas** | "soo-us, shee-us, klay, dyas" |
| Mochi, Onigiri, both | もち, おにぎり, ふたり | **Mochi, Onigiri, an bheirt** | "un vershch" |
| new line | つぎ | **líne nua** | "leena noo-a" |
| 💡near, 💡wall, 💡home | となり, かべ, おうち | **in aice, ag an mballa, sa bhaile** | |
| 🌑near, 🌑wall, 🌑home | とおい, まんなか, おでかけ | **i bhfad, sa lár, as baile** | |
| 🎲 | sometimes · ときどき | **uaireanta** | "oo-ar-anta" |
| 0 | never · ゼロ | **náid** | "naw-ij" |
| 🔁 | again · もういちど | **arís** | "a-reesh" |

The sounds given are rough guides only, in the style of the app's lessons; each dialect differs.

**4.3. Grammar the keys teach without saying so.** *Faoi dhó* and *faoi thrí* carry a séimhiú (*dó* → *dhó*, *trí* → *thrí*); *ag an mballa* carries an urú (*balla* → *mballa*); *sa bhaile* lenites again; *an bheirt* lenites after the article. A child who plays learns the shapes before the rules, and the Write tab later names them.

**4.4. The worlds.** The square and Kirakira Hop · Cubes come with Irish names for their places: Hidamari Meadow would become *Móinéar na Gréine* ("the meadow of the sun"), and the Shizuku flowers *bláthanna drúchta* ("dew flowers"). These are proposals for the owner, as the originals are his and Hikari's.

## 5. Room three: Focail Pyon, Pyon's text in Irish words

**5.1. What it is.** Pyon already has a short text form, such as `×3 →; 💡near nya;`. *Focail Pyon* ("Pyon's words") is that same text with the Irish names of section 4.2 as its keywords:

| Pyon text | Focail Pyon | What happens |
|---|---|---|
| `×3 →;` | `faoi thrí deas;` | three squares to the right |
| `💡near nya;` | `in aice meamh;` | says *meamh* only when the two are side by side |
| `Onigiri ↑ ⤴;` | `Onigiri suas léim;` | Onigiri goes up a square and jumps |
| `🔁 🌑home →;` | `arís as baile deas;` | goes right again and again while away from home (at most 9 rounds) |
| `0 💤;` | `náid néal;` | the nap is switched off |

**5.2. It is not a new language.** It is a new spelling of Pyon. Every Irish keyword maps to one Pyon code point, so a line in Focail Pyon becomes, word for word, the code points that PyonKernel and the page already read. The algebra, the guarded loop and the ceiling of 9 are Pyon's own, unchanged. This keeps one language across CCN's apps, as Pyon's rule of one language in many worlds asks (`docs/one-language-many-worlds`).

**5.3. Spelling help, not spelling punishment.** A child who types *faoi thri* without the fada is understood, and the screen shows *faoi thrí* with the fada lit for a moment. A word that is not a key is underlined, and Mochi asks, *Cad é sin?* ("What's that?"). This is the Write tab's lesson on the fada, met in play.

**5.4. Three views in step.** Tapping a key writes its word into the text line, and typing a word lights its key; the creatures act at once. This is Pyon's own design (design, sections 14 and 18), with Irish as the third language beside English and Japanese.

**5.5. A note on the language standard.** CCN's language-design standard (`common/language-design.md`) is for algebraic languages of mathematics and physics. Focail Pyon is a lexicon over Pyon's existing grammar, not a new algebra. The standard therefore applies only through Pyon itself, whose kernel already follows it.

## 6. Safety by design

**6.1. Nothing kept, nothing sent.** The corner asks for no name, age, school or place. It saves no programs (the program spaces stay hidden, as in Pyon), and it plays stories in the page itself, using Pyon's existing "who reads them: the page" setting, so nothing leaves the device. The creatures' lines are fixed text, and no model answers a child.

**6.2. Every Irish line is checked by a fluent speaker before release** (project context, section 2), above all the creatures' lines and the key names, which children will repeat.

**6.3.** Children's use and its legal side are the owner's to settle, and are not part of this proposal.

## 7. How it would be built, in steps

| Step | What | Depends on |
|---|---|---|
| 1 | The Páistí tab and room one: creatures, fixed lines, *Cad é seo?* | the owner's approval of this paper |
| 2 | Room two: Pyon's keypad with Irish names, read in the page | where the Irish keypad lives (8.2) |
| 3 | Room three: Focail Pyon, the text line and its mapping to code points | step 2 |
| 4 | Irish names for the worlds of Kirakira Hop · Cubes | the owner's names (4.4) |
| 5 | Voices, a dialect for each creature | ABAIR access |

Each step follows the house rules: GitHub Pages, installable, with the fast mode for phones; the build stamp and the service worker updated together; this library kept current; © 2026 Computational Classnotes · CC BY-NC-SA 4.0 on every page.

## 8. For the owner to decide

**8.1.** Whether to build the corner at all, and its name (*Cúinne na bPáistí*, or another, such as *Clós Súgartha*, "the playground").

**8.2.** Where the Irish keypad lives. Recommended: **Irish becomes Pyon's third language in ccn-pyon,** beside English and Japanese, and the Gaelic app's corner opens it. This keeps one Pyon, one kernel and one legend. The alternative is a copy inside ccn-gaelic, which would drift from Pyon over time.

**8.3.** Whether *Pyon* keeps its name in Irish, or is called ***Preab*** in the Irish app (*preab*, a hop or bounce, as ぴょん is). Recommended: keep *Pyon*, with *Preab!* as the creatures' cry when they hop.

**8.4.** The Irish names of the worlds (4.4), and whether Mochi and Onigiri each have a dialect (3.4).

---
© 2026 Computational Classnotes · CC BY-NC-SA 4.0
