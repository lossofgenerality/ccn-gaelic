<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Celtic knots: the art, the meanings and the mathematics

**Dara O Shayda**\
**Hikari Noor Hoshino (星野ヌール)**\
**AI System Programming Laboratory, Computational Classnotes**

*A study of the interlaced knots of Irish and Insular art: where they come from, the named knots and what is said of them, how they are drawn in two dimensions and built in three, and what knot theory and braid theory have proved about them, with a guide to the papers · companion to the viewer [Celtic knots in 2D and 3D](celtic-knots-viewer.html) · updated 7 December 2026 · © 2026 Computational Classnotes · CC BY-NC-SA 4.0*

## 1. What a Celtic knot is

**1.1.** A Celtic knot is a band, or several bands, woven over and under itself so that it closes on itself with no loose ends. In Irish a knot is *snaidhm* (plural *snaidhmeanna*), and interwoven work is *fite fuaite*, "woven and sewn together". The English name "Celtic knot" is modern; the scholars of the art say "interlace" or "knotwork".

**1.2.** Two properties hold in almost all of it and are the starting point of the mathematics. The bands **alternate**: following any band, it goes over, then under, then over at each crossing it meets. And the bands are **closed**: every band returns to where it began. In the language of knot theory (§6) each design is therefore an *alternating diagram* of a *knot* (one band) or a *link* (several).

**1.3.** The viewer that goes with this paper, [Celtic knots in 2D and 3D](celtic-knots-viewer.html), draws every figure below. It has three parts: a **Designer** on the scribes' grid, where breaks can be set by tapping; the **Named knots**; and **Plaits and braids**. Each knot is shown flat, as the scribes drew it, and as a cord in three dimensions (Three.js), which can be turned and zoomed.

## 2. Where the knots come from

**2.1. Not from the earliest Celtic art.** The art of the Iron Age Celts, the La Tène style (from about the fifth century BC), is an art of spirals, trumpet curves, triskeles and plant scrolls. It has no knotwork. The triple spiral at Newgrange, often printed beside Celtic knots, is older still: it is Neolithic, cut about 3200 BC, some three thousand years before any Celt.

**2.2. From the late Roman world.** Plain plaits and simple interlace are common in Roman floor mosaics, among them the Great Pavement at Woodchester in Gloucestershire (about AD 325), and in the art of the eastern Mediterranean. Broken-and-rejoined plaitwork, the method of §4, appears in northern Italy and southern Gaul and reached Ireland and Britain by the seventh century.

**2.3. Insular art, seventh to tenth centuries.** In Irish and Northumbrian monasteries the knot became a leading ornament, combined with the old spirals and with animal interlace:
   2.3.1. **The Durham Gospel fragment** (Durham Cathedral Library, MS A.II.10), seventh century, has what is usually taken to be the earliest true Celtic knotwork.
   2.3.2. **The Book of Durrow** (Trinity College Dublin, MS 57), second half of the seventh century, has a whole carpet page of interlace.
   2.3.3. **The Lindisfarne Gospels** (British Library, Cotton MS Nero D IV), about 715–720.
   2.3.4. **The Book of Kells** (Trinity College Dublin, MS 58), about 800, the summit of the style: initials, carpet pages and borders full of knots, triquetras and interlaced beasts.
   2.3.5. **Metalwork and stone:** the Tara Brooch (about 700) and the Ardagh Chalice (eighth century), both in the National Museum of Ireland; the high crosses, such as Muiredach's Cross at Monasterboice (tenth century); and the Pictish cross-slabs of Scotland.

**2.4. Recovering the method.** No medieval treatise on drawing knots survives. **J. Romilly Allen** classified the surviving designs and found "eight elementary knots which form the basis of nearly all the interlaced patterns in Celtic decorative art" (*The Early Christian Monuments of Scotland*, 1903; *Celtic Art in Pagan and Christian Times*, 1904, now in the public domain at Project Gutenberg, ebook 76733). **George Bain** worked out a practical grid construction, *Celtic Art: The Methods of Construction* (Glasgow: William MacLellan, 1951; Dover reprint 1973), which made the art teachable again; his son Iain Bain (*Celtic Knotwork*, 1986) and Aidan Meehan (*Celtic Design: Knotwork, the Secret Method of the Scribes*, Thames and Hudson, 1991) followed. Much of what is called "Celtic knotwork" today is drawn by their methods.

## 3. The named knots and what is said of them

**3.1. A caution first.** No early Irish text says what a knot meant to the scribe or the smith who made it. The meanings printed on cards, rings and tattoos today come from the Celtic Revival of the nineteenth century and from the jewellery and tattoo trade of the twentieth. They are part of the living tradition and may be used as such, but they should not be presented as the meanings of the monks of Kells. Each entry below says what the evidence supports.

| Knot | In Irish | Form, and what it is mathematically | Meaning given today | What the evidence supports |
|---|---|---|---|---|
| Triquetra, "Trinity knot" | *snaidhm na Tríonóide* | three pointed loops in one band; the **trefoil knot** 3₁ | the Holy Trinity; in neopagan use a triple goddess, or past, present and future | common in Insular art from the 7th century (Book of Kells among others); the Trinity reading is printed by George Petrie in 1845; Romilly Allen doubted it in 1905 |
| Triquetra with a circle | | the trefoil interlaced with a ring: a **link** of two components | eternity, unbroken love or faith | a modern favourite in jewellery; uncommon in the medieval sources |
| Solomon's knot | | two closed loops, each over and under the other twice: the **link L4a1**, linking number 2 | wisdom, the union of two, eternity | ancient and worldwide (Roman mosaics, Africa, the Near East), long before Insular art; the meanings are modern |
| Shield knot, "quaternary knot" | | a four-fold square knot | protection; the four directions or seasons | four-fold knots are common in the manuscripts and on stones; the name and meaning are modern |
| Dara knot | *snaidhm Dara* | an interlace said to show the roots of an oak | strength and endurance, from *dair* "oak" (genitive *darach*; *doire* "oak wood") | a modern design and name; the oak and its name are old, as the ogham letter *dair* shows (see the Ogham paper in this library) |
| Endless or eternity knot | | any design of a single band | eternity, the unbroken line of life | single-band designs are the majority in the manuscripts; the word "endless" is literally true of them (§4.4) |
| Celtic love knot | | two bands interlaced | two lives joined | modern |
| Borromean rings, "triple rings" | | three rings, no two linked, all three inseparable: the **link L6a4** | strength in unity; a trinity | occurs in Insular and Norse ornament and in many other cultures |
| Triskele (spiral) | | three spirals, **not a knot** | motion, the three realms, the three ages | genuinely Celtic (La Tène), and older at Newgrange (§2.1) |
| High cross, "Celtic cross" | *cros ard* | a cross with a ring, its faces covered with knots | faith; in the Revival, Irish identity | the high crosses of the eighth to tenth centuries are well studied |

**3.2. The triquetra is a true knot.** Of all the named knots the triquetra is the one whose mathematics is exact and simple: its band is the trefoil, the simplest knot that cannot be untied, with three crossings, none of which can be removed (§6.2). Solomon's knot, likewise, cannot be pulled apart, though neither of its loops is knotted: the two are *linked*, twice.

![The triquetra, flat and as a cord in 3D: the trefoil knot 3₁. Drawn by the viewer.](img/celtic-knots-triquetra.png)

![Solomon's knot: two loops, each over and under the other twice; the link L4a1.](img/celtic-knots-solomon.png)

![The Borromean rings: each ring over one neighbour and under the other; no two are linked, yet the three hold together.](img/celtic-knots-borromean.png){width=55%}

## 4. Drawing a knot in two dimensions: the grid method

**4.1. The plait.** The method of Bain, described mathematically by Peter Cromwell (1993) and by Christian Mercat (entrelacs.net), starts from a **plait**: a rectangle of *p* × *q* cells in which bands run at 45 degrees and turn back at the border, crossing alternately over and under. Antonsen and Taalman (2021) put it in the form the viewer uses: a doubled grid of points (*c*, *r*) with 0 ≤ *c* ≤ 2*p* and 0 ≤ *r* ≤ 2*q*; the bands pass through the points with *c* + *r* odd, the **pivots**; at an inner pivot two bands cross, and on the border a band turns.

![A plait of 3 × 2 cells: seven crossings and a single band, flat and in 3D.](img/celtic-knots-plait.png)

**4.2. Breaks.** The knots of the manuscripts are made by **breaking** some crossings of the plait: at a break the two bands do not cross but turn back, either up and down (a horizontal break) or left and right (a vertical break). Each break removes one crossing and reconnects the four ends the other way. Most designs of the manuscripts can be described as a plait with a set of breaks. In the viewer's Designer a tap on a pivot sets a horizontal break, a second tap a vertical one, a third removes it.

![A 3 × 3 plait with four breaks (red bars) arranged in a pinwheel: a single band, unchanged by a quarter turn.](img/celtic-knots-pinwheel.png){width=55%}

**4.3. Alternation survives every break.** A crossing is over or under according to a checkerboard rule (in the viewer: over exactly when *c* is even and the band runs on one diagonal, or *c* is odd and it runs on the other), so the over-and-under order along every band alternates, whatever breaks are made. This is why the scribes could draw the bands first and decide the crossings afterwards.

**4.4. How many bands?** The number of separate bands (the **components**) is the first question a designer asks, since a design meant as "endless" must have one. For a plain *p* × *q* plait the answer is the greatest common divisor gcd(*p*, *q*) (Fisher and Mellor, 2004, Theorem 1; also Wackrill, 2006). So 3 × 2 and 5 × 3 plaits are single bands, a 4 × 2 plait has two and a 3 × 3 plait three. Fisher and Mellor give the counts for circular borders (gcd(2*p*, *q*)), rectangular frames and L-shaped half-frames as well; Wackrill shows how to predict the effect of a single break: where two different bands meet at the crossing, the break joins them into one; where a band meets itself, the break either splits it in two or leaves it one, according to the direction of the break.

![The 3 × 3 plait: gcd(3, 3) = 3 bands, one colour each.](img/celtic-knots-plait33.png){width=55%}

**4.5. How many designs?** Antonsen and Taalman (2021) counted them. With three choices at each pivot (no break, horizontal, vertical), a 3 × 2 grid already gives 3⁷ = 2187 designs, which fall into 648 classes under the symmetries of the rectangle (293 of them connected); a 4 × 3 grid gives 3¹⁷ = 129,140,163 designs. They then filtered for designs a scribe would accept: one band, no loose "tails", no "ladders", symmetric. Of the 3 × 2 designs only nineteen reduced single-band designs remain.

## 5. Building a knot in three dimensions

**5.1. From the drawing to the cord.** A drawing records only which band is on top at each crossing. To build the cord, the viewer lifts each band a little above the page where it passes over and lowers it where it passes under, so that the height along a band rises and falls in step with its crossings, and then sweeps a tube along the resulting space curve (Three.js `TubeGeometry` along a closed Catmull–Rom curve). The cord can be turned in any direction; it is a model of the knot in space, and any model obtained from it by moving the cord without cutting it is the same knot.

**5.2. Closed forms for the named knots.** The triquetra is built directly from the standard space curve of the trefoil, *x* = sin *t* + 2 sin 2*t*, *y* = cos *t* − 2 cos 2*t*, *z* = −sin 3*t*, which seen from above is the triquetra. Solomon's knot and the Borromean rings are drawn as plane curves and lifted at their crossings, Solomon's alternately and the Borromean rings cyclically (each ring over the next).

![A rosette on a 5 × 5 plait with twelve breaks, still a single band, flat and as a cord.](img/celtic-knots-rosette.png)

**5.3. Others who have built them.** Andrew Glassner's three columns in *IEEE Computer Graphics and Applications* (1999–2000) give a full drawing program; Matthew Kaplan and Elaine Cohen (2003) render knotwork from any planar graph as smooth, shaded cords; Douglas Dunham (2000) draws Celtic patterns in the hyperbolic plane; and Eades and colleagues (2023) draw any planar graph as a Celtic knot with smooth Bézier bands of limited curvature.

## 6. What knot theory says

**6.1. Knots, links and diagrams.** A knot is a closed curve in space, up to moving it without cutting; a link is several. A drawing with over and under marked is a **diagram**; two diagrams show the same knot exactly when one can be turned into the other by Reidemeister's three moves (1927). A Celtic design is such a diagram, and an alternating one.

**6.2. Alternating diagrams are honest.** The three Tait conjectures of the 1880s, proved in 1987 by Kauffman, Murasugi and Thistlethwaite using the Jones polynomial, say that a **reduced** alternating diagram (one with no crossing that can be undone by a half-turn of part of the drawing) has the **fewest crossings possible** for its knot, and that any two reduced alternating diagrams of the same knot have the same number of crossings and the same writhe. For Celtic knots this means: in a reduced design, the number of crossings the scribe drew is the true crossing number of the knot, and no cleverer drawing could use fewer. The triquetra's three crossings, and Solomon's four, are therefore necessary.

**6.3. Every alternating knot is Celtic.** Every Celtic design is an alternating diagram. Jonathan Gross and Thomas Tucker (2011) proved the converse: **every alternating diagram of a knot or link is equivalent to some Celtic design.** Their proof uses the *medial graph*: the Celtic bands of a design run along the medial graph of a planar graph whose edges are the crossings and whose breaks are edges removed, an idea already in Mercat's construction. Dropping alternation, they define a wider "Celtistic" framework in which every knot and link can be drawn, with new invariants and families of links whose polynomials can be computed recursively. Franck Ramaharo (2025) computes the Kauffman bracket of one such family, the Celtic links *CK*₄²ⁿ, by two methods, one of them through the Temperley–Lieb (Kauffman) monoid on four strands.

**6.4. Counting by colours.** M. T. Sinnema (2023) extends the grid method to designs with forks, where three bands meet (knotted trivalent graphs), and counts their colourings by the dihedral group (tricolourings, a knot invariant) for designs taken from the Book of Kells.

**6.5. Related traditions.** The same mathematics describes the *lusona* sand drawings of the Chokwe of Angola, studied by Paulus Gerdes as "mirror curves", and Islamic interlace (Grünbaum and Shephard, 1992). Slavik Jablan and colleagues survey knots across the world's art (*Symmetry*, 2012), and Katherine Seaton (2026) classifies Celtic borders, read as two-sided friezes, by their symmetry groups and compares them with Japanese *hitomezashi* stitching.

## 7. What braid theory says

**7.1. Plaits are braids.** A **braid** on *n* strands is *n* strings running side by side from top to bottom, crossing their neighbours as they go. Emil Artin founded their theory in 1925 under the title *Theorie der Zöpfe*, "theory of plaits", and showed that braids form a group, generated by σ₁, …, σ<sub>*n*−1</sub>, where σ<sub>*i*</sub> crosses strand *i* over strand *i* + 1 and σ<sub>*i*</sub>⁻¹ crosses it under. A plaited border of *n* cords is a braid. With three cords its word is (σ₁ σ₂⁻¹)<sup>*k*</sup>, which is also the plait of hair; with *n* cords it is (σ₁ σ₃ σ₅ … · σ₂⁻¹ σ₄⁻¹ …)<sup>*k*</sup>, the odd crossings over and the even ones under, which is again alternating.

![A border of three cords and its closure: the braid (σ₁ σ₂⁻¹)⁴ closes into the weaving knot W(3, 4), a single band.](img/celtic-knots-braid.png)

**7.2. Closing a braid.** Joining the top of a braid to its bottom gives a knot or link, its **closure**. J. W. Alexander proved in 1923 that every knot and link is the closure of some braid, and A. A. Markov (1935) gave the moves that relate two braids with the same closure. A Celtic border closed into a ring, as on the rim of a brooch or round a cross-head, is exactly such a closure.

**7.3. The weaving knots.** The closures of these alternating plaits are the **weaving knots and links** W(*p*, *q*): *p* strands, *q* repeats, *q*(*p* − 1) crossings, with the shadow of the torus link T(*p*, *q*). Their components therefore number gcd(*p*, *q*), so W(3, 4) is one band and W(3, 6) three. Champanerkar, Kofman and Purcell (2016) proved that, as *p* and *q* grow, the shape of space around W(*p*, *q*) approaches that around the infinite square weave, and gave sharp bounds for its hyperbolic volume. The Celtic border is thus a finite piece of a weave whose geometry is now understood. The determinants of the closely related spiral knots are studied by Kim, Stees and Taalman (2016).

**7.4. In the viewer.** "Plaits and braids" builds the border for any number of strands and repeats, gives its braid word, and closes it on a ring, counting the components; the Designer's plain plaits and borders are the same objects drawn on the grid.

## 8. The papers

**8.1. On Celtic knotwork itself**
   8.1.1. Peter R. Cromwell, "Celtic knotwork: mathematical art", *The Mathematical Intelligencer* 15(1) (1993), 36–47, doi:10.1007/BF03025256; reprinted in *Mathematical Conversations* (Springer, 2001), 302–314. The founding mathematical paper: the grid, the breaks, the symmetry.
   8.1.2. Peter R. Cromwell, "The distribution of knot types in Celtic interlaced ornament", *Journal of Mathematics and the Arts* 2(2) (2008), 61–68. Which knots and links the surviving ornament actually contains.
   8.1.3. Gwen Fisher and Blake Mellor, "On the topology of Celtic knot designs", *Bridges* 2004, 37–44 (archive.bridgesmathart.org/2004/bridges2004-37.html); also *Visual Mathematics* 7(1) (2005). The number of bands in panels, borders and frames.
   8.1.4. Patricia Wackrill, "Celtic knotwork and knot theory", *Bridges London* 2006, 521–524. How breaks change the number of bands.
   8.1.5. Jonathan L. Gross and Thomas W. Tucker, "A Celtic framework for knots and links", *Discrete & Computational Geometry* 46 (2011), 86–99, doi:10.1007/s00454-010-9257-0 (author's copy at cs.columbia.edu/~gross/research/CeltFrameGT-DCG.pdf). Every alternating knot is Celtic.
   8.1.6. Roger Antonsen and Laura Taalman, "Categorizing Celtic knot designs", *Bridges* 2021, 87–94 (archive.bridgesmathart.org/2021/bridges2021-87.html). Counting and classifying the designs on a grid.
   8.1.7. Franck Ramaharo, "The bracket polynomial of the Celtic link shadow *CK*₄²ⁿ", arXiv:2508.10410 (2025).
   8.1.8. Katherine A. Seaton, "Interleaved friezes: Celtic knotwork and hitomezashi", arXiv:2602.00178 (2026).
   8.1.9. M. T. Sinnema, *Colouring Celtic knotted trivalent graphs*, bachelor's thesis in mathematics, University of Groningen (2023).
   8.1.10. B. Doran, "Mathematical sophistication of the Insular Celts", *Proceedings of the Harvard Celtic Colloquium* 15 (1995), 258–289. The geometry the scribes knew.

**8.2. Drawing and rendering**
   8.2.1. Andrew Glassner, "Celtic knotwork", parts 1–3, *IEEE Computer Graphics and Applications* (September 1999, November 1999, January 2000); author's copies at glassner.com.
   8.2.2. Matthew Kaplan and Elaine Cohen, "Computer generated Celtic design", *Eurographics Symposium on Rendering* 2003, 9–19.
   8.2.3. Douglas Dunham, "Hyperbolic Celtic knot patterns", *Bridges* 2000, 13–22.
   8.2.4. Peter Eades, Niklas Gröne, Karsten Klein, Patrick Eades, Leo Schreiber, Ulf Hailer and Falk Schreiber, "CelticGraph: drawing graphs as Celtic knots and links", arXiv:2309.02852 (2023).
   8.2.5. Christian Mercat, *Celtic knotwork: the ultimate tutorial*, entrelacs.net. The construction from planar graphs, with exercises.

**8.3. Braids and weaving**
   8.3.1. Emil Artin, "Theorie der Zöpfe", *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 4 (1925), 47–72; and "Theory of braids", *Annals of Mathematics* 48 (1947), 101–126.
   8.3.2. J. W. Alexander, "A lemma on systems of knotted curves", *Proceedings of the National Academy of Sciences* 9 (1923), 93–95. Every link is a closed braid.
   8.3.3. Abhijit Champanerkar, Ilya Kofman and Jessica S. Purcell, "Volume bounds for weaving knots", *Algebraic & Geometric Topology* 16 (2016), 3301–3323 (arXiv:1506.04139).
   8.3.4. S. J. Kim, R. Stees and L. Taalman, "Sequences of spiral knot determinants", *Journal of Integer Sequences* 19 (2016).

**8.4. Wider context**
   8.4.1. S. Jablan, L. Radović, R. Sazdanović and A. Zeković, "Knots in art", *Symmetry* 4(2) (2012), 302–328 (open access).
   8.4.2. Branko Grünbaum and G. C. Shephard, "Interlace patterns in Islamic and Moorish art", *Leonardo* 25(3/4) (1992), 331–339.
   8.4.3. Paulus Gerdes, *Lunda Geometry: Mirror Curves, Designs, Knots, Polyominoes, Patterns, Symmetries* (Maputo, 1996).
   8.4.4. Frank Farris and Nils Kristian Rossing, "Woven rope friezes", *Mathematics Magazine* 72(1) (1999), 32–38.

**8.5. The art and its history**
   8.5.1. J. Romilly Allen, *Celtic Art in Pagan and Christian Times* (London: Methuen, 1904); public domain, Project Gutenberg ebook 76733 and archive.org.
   8.5.2. J. Romilly Allen and Joseph Anderson, *The Early Christian Monuments of Scotland* (Edinburgh, 1903), with Allen's analysis of the knots and plaits.
   8.5.3. George Bain, *Celtic Art: The Methods of Construction* (Glasgow: William MacLellan, 1951; Dover, 1973). Still in copyright.
   8.5.4. Françoise Henry, *Irish Art in the Early Christian Period, to 800 A.D.* (London: Methuen, 1965), and the two volumes that follow it. The standard history of the Irish art.
   8.5.5. Aidan Meehan, *Celtic Design: Knotwork, the Secret Method of the Scribes* (Thames and Hudson, 1991); Iain Bain, *Celtic Knotwork* (Constable, 1986).

## 9. For the app

**9.1.** The viewer is a page of the library, in the app's top frame, and works offline like the rest of the app: Three.js is kept in the repository (`library/vendor/three/`, MIT licence) rather than loaded from elsewhere. In Fast mode it draws fewer tube segments and no anti-aliasing.

**9.2.** The Irish names in §3 are given where an Irish name is in use; the others are left blank rather than invented. A fluent speaker should check them before they are used in a lesson.

**9.3.** Natural next steps: a gallery of knots from the Book of Kells and the high crosses, each drawn on the grid with its folio or cross named, so that a learner can rebuild a real design; and a short lesson linking the Dara knot to the ogham letter *dair* and the Irish words for the oak.

---

*The addresses were read on 7 December 2026.*

© 2026 Computational Classnotes · CC BY-NC-SA 4.0
