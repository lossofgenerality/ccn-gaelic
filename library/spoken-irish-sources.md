<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Spoken Irish: sources and archives for pronunciation

**Dara O Shayda**\
**Hikari Noor Hoshino (星野ヌール)**\
**AI System Programming Laboratory, Computational Classnotes**

*A guide to where the sound of Irish can be heard, studied and, with permission, used: speech technology, recorded dictionaries, open speech data, sound archives, and the books and papers on the sounds of the three dialects · updated 24 December 2026 · © 2026 Computational Classnotes · CC BY-NC-SA 4.0*

## 1. Why this guide

**1.1.** The app teaches reading and writing, but a learner who cannot hear a word cannot read it aloud. Irish spelling is regular once its rules are learnt, yet the same spelling is said differently in Munster, Connacht and Ulster, and general-purpose speech voices often say Irish words as if they were English. The app therefore needs recordings, or synthetic speech made for Irish, from sources that allow a non-profit educational use.

**1.2.** The sources are in five groups: speech technology (§2); recorded dictionaries (§3); open speech data (§4); sound archives of native speakers (§5); and the scholarship on the sounds of Irish (§6). Section 7 sets out what each source allows a non-profit project to do, and §8 gives the plan the app follows.

**1.3. Copies.** Under the laboratory's rules, recordings, books and papers by others are not copied into this public repository. Each source is listed with its address so that it can be heard or read where it is published.

## 2. Speech technology made for Irish

**2.1. ABAIR, Trinity College Dublin.** ABAIR is the Irish speech-technology project of the Phonetics and Speech Laboratory in the School of Linguistic, Speech and Communication Sciences, led by Prof. Ailbhe Ní Chasaide and Dr Neasa Ní Chiaráin. Its site, abair.ie, speaks typed Irish in Ulster, Connacht and Munster voices; it also offers speech recognition, and the Minister announced more than €2 million over five years for it (tcd.ie/slscs/news/2025/abair-project/).
   2.1.1. *The API.* abair.ie lists a Public API at api.abair.ie, documented at abair-docs.pages.dev, covering synthesis, recognition, the An Gramadóir grammar checker and a part-of-speech tagger. Access is by request (abair-docs.pages.dev/docs/api/access-requests).
   2.1.2. *The terms* (abair.ie/terms, in Irish). Output may be used for personal, educational or non-commercial purposes unless otherwise agreed in writing; any commercial use of the services needs prior written consent; and no part of the service may be copied or redistributed without express permission. A non-profit learning app is the use the terms already allow, but building the API into the app should still be agreed with ABAIR in writing. Contact through abair.ie/contact.
   2.1.3. *An Scéalaí.* ABAIR's learning platform for writing, listening, reading and speaking, with spoken feedback from the synthetic voices: Ní Chiaráin et al., "Celtic CALL: strengthening the vital role of education for language transmission", *Proceedings of the 4th Celtic Language Technology Workshop*, LREC 2022, pp. 71–76 (aclanthology.org/2022.cltw-1.10). It is open source, and it is the nearest relative of our own Seanchaí.

**2.2. Brian Ó Raghallaigh, *Multi-dialect phonetisation for Irish text-to-speech synthesis: a modular approach*** (PhD, Trinity College Dublin, 2010; edepositireland.ie/handle/2262/79279). How Irish spelling is turned into the sounds of each dialect: the rules on which any "say this word" feature rests.

**2.3. Other synthetic voices for Irish** (read on 24 December 2026).
   2.3.1. *Glór Nua* (William Lane, Laneguage; weights Apache-2.0, huggingface.co/Laneguage/glor-nua-irish-tts-0.6b; paper arxiv.org/abs/2610.38384, 28 October 2026). Qwen3-TTS adapted to Irish with 12.8 hours of Common Voice speech and corrected against Wiktionary's pronunciations. By its author's measure a recogniser mishears 16 letters in 100 of its speech on unseen text, against 40 for his best voice trained from nothing. It leans to Munster, belongs to no identifiable speaker, and has not been judged by native listeners. Its author offers it for research evaluation, asks that it not be deployed as a production voice, and asks to be consulted before anything is built upon it; the files, about 2.5 GB, are given to those who sign in and accept the conditions.
   2.3.2. *The Coqui Irish voice* (`ga/cv/vits`, NeonGecko, BSD 3-Clause; huggingface.co/neongeckocom/tts-vits-cv-ga; ONNX form huggingface.co/csukuangfj/vits-coqui-ga-cv, 71 MB). Trained on Common Voice Irish. Open, needs no key, and is small enough to run in a browser, but it blurs short phrases: a recogniser misheard about 38 letters in 100 of this app's reading sentences.
   2.3.3. *Microsoft's Irish voices, Orla and Colm* (ga-IE). Offered by the Azure speech service with a key; in Edge on a computer a page may use the browser's own voices without one, the sentence being sent to Microsoft to be spoken.

## 3. Recorded dictionaries

**3.1. Teanglann.ie (Foras na Gaeilge).** The Pronunciation Database (teanglann.ie/en/fuaim) has recordings of single words in the three major dialects, made by Macalla Teo for Foras na Gaeilge, beside Ó Dónaill's Irish–English and de Bhaldraithe's English–Irish dictionaries. The app's Words tab already links to it. Its about page gives no licence for reuse, so linking is right and copying the sound files needs Foras na Gaeilge's leave (feedback address aiseolas2@forasnagaeilge.ie; general eolas@forasnagaeilge.ie).

**3.2. Foclóir.ie, the New English–Irish Dictionary (Foras na Gaeilge).** Sound files for Irish headwords in the main dialects (focloir.ie). Same position as Teanglann: link freely, ask before reuse (aiseolas@focloir.ie).

**3.3. Logainm.ie, the Placenames Database of Ireland.** Recordings of the local pronunciation of place names, made by Fiontar, Dublin City University, with the State's Placenames Branch, mostly in 2008–14, with Down and Antrim added in 2019–20: baronies, parishes, towns, natural features and Gaeltacht townlands, by 29 speakers, native speakers in the Gaeltacht counties (logainm.ie/en/inf/proj-fuaim). Questions about reuse go to Gaois at DCU (gaois@dcu.ie).

**3.4. Forvo** (forvo.com, Forvo Media SL, San Sebastián). A crowd-sourced database where anyone may record or request a word, with many Irish entries. Its recordings were licensed CC BY-NC-SA 3.0 until the end of 2019; since then a restrictive licence of its own applies, and the API is paid. Useful for hearing a word, but not a source to build on.

## 4. Open speech data

**4.1. Mozilla Common Voice, Irish.** Sentences read aloud by volunteers, released as open datasets through the Mozilla Data Collective (mozilladatacollective.com, search "Irish"): *Scripted Speech* (release 25.0 is the latest seen) and *Spontaneous Speech* (release 3.0). Common Voice's scripted data has been released under CC0 (public domain); the licence of each release should be read on its page before use. Speakers are learners as well as native speakers, so the data is better for training speech systems than as a model of pronunciation.

**4.2. Wikimedia Commons and Wiktionary.** Single-word recordings in the Irish-language categories of Commons (commons.wikimedia.org/wiki/Category:Irish_language), many used on Wiktionary, under CC BY-SA. Reuse is allowed with attribution and share-alike. *Wikimedia-Speech-Irish* (huggingface.co/datasets/ymoslem/Wikimedia-Speech-Irish, about 15,000 items, CC BY-SA 4.0) is not made of these recordings: it is Wikimedia text spoken by Azure's synthetic voices, Orla and Colm, and is no model of native speech.

**4.3. The UCLA Phonetics Lab Archive** (archive.phonetics.ucla.edu/Language/GLE/gle.html): word lists recorded for phonetic study, a small but carefully made sample.

## 5. Sound archives of native speakers

**5.1. The Doegen Records Web Project, Royal Irish Academy** (doegen.ie). Recordings made in 1928–31 for the Academy's Survey of Irish Dialects under Wilhelm Doegen: 212 surviving shellac records, about 400 tracks, from speakers in many counties of Ulster, Connacht and Munster, among them dialects now extinct. Tales, songs, prayers, the numbers one to thirty and the days of the week, each with transcription, translation and notes; published online in 2013 and licensed CC BY-NC 3.0. The best free source for hearing how each county spoke. Royal Irish Academy, 19 Dawson Street, Dublin 2 (ria.ie).

**5.2. The National Folklore Collection, University College Dublin, and Dúchas.ie.** The Collection holds sound recordings on cylinder, disc and tape (ucd.ie/folklore/en/collections/audiovideo); Dúchas.ie, built with Gaois at DCU, publishes the Collection online under CC BY-NC 4.0, with permission to republish requested from eolas@duchas.ie. Tuairisc.ie has published Dúchas audio with transcripts.

**5.3. Corpas na Gaeilge Labhartha (GaLa), Trinity College Dublin.** A corpus of spoken Irish across seventy years: archive recordings and new recordings made in the laboratory and in the Gaeltacht, transcribed to published guidelines, funded by Foras na Gaeilge (tcd.ie/slscs/research/research-projects/gala/). For research and teaching; access through the project (uidhonne@tcd.ie).

**5.4. Broadcast Irish.** Raidió na Gaeltachta and RTÉ Archives (rte.ie/archives), and TG4, are the largest body of living spoken Irish in all three dialects. For listening and study only; any reuse needs RTÉ's or TG4's licence.

**5.5. Learning sites with sound.** Léigh Leat (primary-school phonics, sung in the three dialects); Breacadh's *An Córlán* (sounds and spellings, in Irish); the guide at peig.ie, which lists these and others (peig.ie/en/?p=73690).

## 6. The sounds of Irish: books and papers

**6.1. Ailbhe Ní Chasaide, "Irish",** in *Handbook of the International Phonetic Association* (Cambridge University Press, 1999), first published as an *Illustration of the IPA* in the *Journal of the International Phonetic Association*. The standard short description of the sounds of Irish in the phonetic alphabet.

**6.2. Brian Ó Raghallaigh, *Fuaimeanna na Gaeilge / The Sounds of Irish*** (2nd edn, Dublin: Cois Life, 2014, ISBN 9781907494543; reviewed in *JIPA*). A learner's guide to the sounds of the three dialects and how spelling shows them.

**6.3. Heinrich Wagner, *Linguistic Atlas and Survey of Irish Dialects*** (LASID, 4 vols, Dublin Institute for Advanced Studies, 1958–69). Phonetic answers to 1,175 questions at about 90 places in Ireland, with 7 in Scotland and 2 in Man; volume 1 has 300 maps. A search program for volume 1, from Eoghan Mac Éinrí's Queen's University Belfast thesis (1982), is kept by Ciarán Ó Duibhín (teanga.info/oduibhin/oideasra/lasid/doc/lasid.htm).

**6.4. The dialect monographs of the Dublin Institute for Advanced Studies,** each the full description of one parish's speech: Tomás de Bhaldraithe, *The Irish of Cois Fhairrge* (Connacht); Brian Ó Cuív, *The Irish of West Muskerry* (Munster); and, for Ulster, E. C. Quiggin, *A Dialect of Donegal* (Cambridge, 1906, in the public domain).

**6.5. Mícheál Ó Siadhail, *Modern Irish: grammatical structure and dialectal variation*** (Cambridge University Press, 1989). The three dialects side by side, sound by sound.

## 7. What a non-profit project may do

| Source | Listen and link | Reuse in the app |
|---|---|---|
| ABAIR synthesis and API | Yes | Non-commercial educational use allowed by its terms; agree API use in writing |
| Glór Nua | Its samples | Weights Apache-2.0, but offered for research evaluation, not production: ask the author first |
| Coqui Irish voice | Yes | BSD 3-Clause, with credit; fetched from its publisher, not copied here |
| Teanglann.ie, Foclóir.ie | Yes | No licence stated; ask Foras na Gaeilge |
| Logainm.ie | Yes | Ask Gaois, DCU |
| Common Voice (Irish) | Yes | Open data; check each release's licence |
| Wikimedia Commons | Yes | Yes, CC BY-SA, with attribution |
| Doegen Records | Yes | Yes, CC BY-NC 3.0, with attribution |
| Dúchas / National Folklore Collection | Yes | CC BY-NC 4.0; ask eolas@duchas.ie to republish |
| Forvo | Yes | No (own licence since 2020) |
| RTÉ, TG4, Raidió na Gaeltachta | Yes | Only under their licence |

## 8. The plan for the app

**8.1. Now:** every word in Learn, Read and Words keeps its phonetic guide and dialect note, and links to its Teanglann recording. Link, do not copy.

**8.2. Next:** a *Doegen* corner in the library and Read tab, playing the 1928–31 recordings from doegen.ie with their transcriptions, under CC BY-NC 3.0, so that learners hear the old voices of each province.

**8.3. Done, 24 December 2026: "Talking Irish" without a key.** The reading texts and the Irish in the Seanchaí's answers are spoken by the browser's own Irish voice, or else by the Coqui Irish voice on the reader's device (2.3.2, 2.3.3). ABAIR's API, asked for on 16 December 2026, is no longer waited for; the choice of dialect, which only ABAIR offers, waits with it.

**8.4. Next:** the fixed reading texts recorded beforehand with a clearer voice, of the laboratory's own making or used with its author's leave (2.3.1), and heard by a fluent speaker before they are published.

---

*The addresses were read on 7 December 2026, those of §2.3 on 24 December 2026. Licences can change: read each source's terms again before reusing anything.*

© 2026 Computational Classnotes · CC BY-NC-SA 4.0
