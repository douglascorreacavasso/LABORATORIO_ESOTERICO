# Esoteric Laboratory: quick manual

> Historical English translation of the original illustrated Portuguese manual (version 0.1, with additions dated 7 December 2026). The original Word file is preserved. The numbered captions below correspond to its 20 original screenshots; those screenshots remain in Portuguese. This is a translation of the historical content, not a claim that old paths, shortcuts, integrations or test results remain current. For current operation, see [the bilingual operational guide](MANUAL.md) and [validation status](HOMOLOGACAO.md).

Version 0.1, 1 December 2026. Written by Claude (infrastructure developed with Claude; not Nerael learning). This manual is deliberately short: to see each control highlighted, use the “Step by step” button at the top of the application.

## 1. What it is

A program for number perception training and symbolic calculations, focused on Mega-Sena. You mark numbers on a board; the program seals a draw beforehand, compares afterward and always shows the expected chance result. It also includes recorded techniques, sealed guesses for future draws, training conditions (fatigue, time), a library of numerical calculations, symbolic modules (I Ching, runes, Kabbalah, sigils, sacred geometry), and eye breaks.

## 2. Before anything else

Unless the data indicate otherwise, the expected result is chance. The program does not predict draws, recommend bets or make promises. This warning appears at the top of every screen, and every number is accompanied by its expected chance result. A score from a few draws proves nothing: the gray band of the charts contains 95% of results from guessing under the reference model.

## 3. Getting started

1. Open the application using the LAB.bat shortcut (it opens in its own window, without internet). The “graph learning” badge at the top indicates that it is recording what it learns.
2. Check the profile at the upper right. Doug saves everything; Guest only views.
3. On Home, under “New number block,” choose the draw type (program-generated or blind historical), number of selections per draw (default 10), draws (default 20), and how you feel.
4. If you have a hypothesis, enter it before starting. Select “Start block.”
5. On the marking board, click numbers or drag across several until you select exactly the agreed number. The counter shows how many remain.
6. Select “Seal and reveal.” You cannot change the response afterward. The program displays the sealed draw, highlights hits in green and shows the expected chance result.
7. Repeat until the block ends. Record how you feel and close the block: the result compares your hits with the chance range.
8. View Accuracy (each type's series and chance line), then Conditions after several blocks.

*Figure 1. Home: new block, chance reference and series so far (demonstration data).*

*Figure 2. Marking board: colors on the left, board in the center and side panel on the right.*

## 4. Each screen in a few lines

- Home: starts a training block and shows chance expectations, the sample needed to detect a real improvement, and series so far.
- Marking board: the original Mega screen, improved: 19 layouts, 11 orders, mark and line colors, recorded techniques, sealed guesses and the last ten actual draws. Sealed training takes place here.
- Zener and die: virtual Zener cards (1 in 5) and die (1 in 6), with the target sealed before your guess.
- Accuracy: one curve per training type, each against its own chance baseline, with the 95% range. Series with different m values are never combined.
- Conditions: examines whether fatigue, time, layout or order relate to hits, correcting for multiple subsets. Suggestions appear only after passing that correction and confirmation with new data. Also includes eye breaks and exercises.
- Calculation library: numerology calculator, 99 techniques evaluated against chance, “Create my technique” (every technique examined counts), full ASTRAL numerology and MCR integration.
- Symbols: I Ching, runes, Kabbalah (gematria and Tree of Life), sigils and sacred geometry. These are symbolic traditions: the program shows the calculation and does not recommend numbers.
- Completed blocks: each block's result and individual draws.
- Learning: graphs recording what your use showed, and the most strengthened or weakened links.
- Instructions (F1): this summary, guided tours with callouts and the button to open this manual.

*Figure 3. After sealing: green = hit; gold dashed = drawn but not selected; pink = selected but not drawn.*

*Figure 4. Accuracy: the dashed line is chance and the shaded area is the range containing 95% of guessing results.*

## 5. Step-by-step callouts

The “Step by step” button (at the top next to the badge) opens the introduction: a callout highlights each control in order and explains what to do. Instructions (F1) contains four tours: getting started, the board, Conditions and Calculation library, and Symbols.

Within a tour, Next and Back navigate; Escape exits; arrow keys and Enter also navigate. The background is locked while the callout is open to avoid accidental changes.

*Figure 5. A callout pointing to MARKING in the board tour.*

## 6. Shortcuts and tips

- F1 opens Instructions. A+ increases text size twice; the third press returns to normal.
- On the board: LINE enables straight-line drawing by dragging; MARKING and BOARD change colors; CLEAR removes everything.
- Play displays the last ten actual draws slowly (never faster than 0.4 seconds per change in this historical version).
- Sealed guess: select the draw, mark 6–30 numbers and seal. After sealing you cannot edit or erase it; when the result arrives (update source or paste result), the program only checks it.
- Guided 20-second break: Conditions tab, “Guided break.”

## 7. Important notices

- Nothing here predicts draws. Mega-Sena is designed to be random; the program compares your reading with chance.
- Looking at many subsets (layouts, orders, times, techniques) inevitably finds something. The program therefore adjusts for the number examined and records the techniques you create.
- The birth date entered in numerology is not stored anywhere, according to the original manual.
- I Ching and rune texts (phrase, question, caution and shadow) were written by Claude, not translated from a book.
- Eye breaks are for comfort, not treatment. If discomfort persists, consult an ophthalmologist.
- The program does not write to the Mega, MCR or Tarot folders, or to Nerael's brain.

## 8. Where things are stored

- Your data (blocks, guesses, techniques): `PROGRAMA_V1/DADOS`.
- Copy of Mega results (with origin and SHA-256): `PROGRAMA_V1/DADOS/mega_resultados.csv`.
- MCR delivery: `PROGRAMA_V1/SAIDA/para_o_MCR`.
- Learning graphs: `E:\NERAEL_GEP\laboratorio.gep.sqlite` and `motor_treino.gep.sqlite`.

## 9. If something does not appear

- “Graph disabled” badge: drive E: is unavailable. The program works but does not record learning in that graph.
- “Zener and die unavailable”: the Tarot training engine changed or was not found; number training still works.
- “ASTRAL numerology changed”: the program refuses to calculate instead of producing incorrect results; notify Claude.

## 10. On mobile (preferably landscape)

The program also opens in a mobile browser and was designed for landscape (portrait also works and the application suggests landscape). Data and calculations stay on the PC; the phone displays and receives touches. Keep the PC running and the phone on the same Wi-Fi.

1. On the PC, open INICIAR_CELULAR.bat instead of LAB.bat. This opens the application with mobile access enabled; the black window shows the address and six-digit PIN. Closing that window disables access.
2. The first time Windows asks about network access, select “Private networks.”
3. Under Instructions (F1), “Use on mobile” shows a QR code and address. Scan the code or type the address, then enter the displayed PIN. The PIN changes whenever the program opens; after entering it, the phone is remembered until the program closes.
4. Five incorrect PINs block that device for five minutes. Only devices on the home network may enter.
5. On mobile, tabs scroll horizontally at the top; the board uses the screen height. Touch selects a number and dragging selects several. Callout tours work in the same way.
6. PC-only functions are hidden or unavailable on the phone: opening this manual in Word, intensive MCR verification and mobile administration.

*Figure 6. Landscape mobile: tools left, board center, panel right.*

*Figure 7. PC: “Use on mobile” panel in Instructions, with QR, address and PIN.*

The address uses plain HTTP, for the home network only: do not forward this port on the router. Anyone on the network who knows the PIN can enter.

## 11. Sigils and ritual drawings (new tab)

A workspace for creating and studying sigils and pontos riscados. This studies composition and tradition: the program does not measure or promise real-world effects. It measures only observable drawing properties.

- Create: choose one of 16 intentions (calm, focus, memory, courage, protection, boundaries, sleep, work, money, relationships, communication, creativity, health, intuition, gratitude, new beginnings) or write your own phrase; choose a method and select Draw.
- Four methods: condensed letters (Spare/Carroll), letter wheel, planetary square (Agrippa's seven squares, checked mathematically), and study of a ritual drawing (forms cited in literature within a circle).
- The same phrase and variation always produce the same drawing. Letters and ritual drawings have variations; the wheel and square depend only on the phrase.
- Presets: 16 intentions drawn by four methods (64 drawings); select one to bring it to the workspace.
- Which is better?: measures uniqueness, sensitivity to changing one letter, segments, crossings, length, whether the phrase is revealed and how easily it can be reproduced by hand. It does not measure whether it “works.”
- My library: saves drawings by profile (Guest only views). The phrase can be hidden. Download dark SVG or a light-background print version.
- Sources: origin and confidence of each method, square, line and element. The ritual drawing here is a drawing study: in Umbanda, a ponto riscado is drawn by the entity, and practitioners follow their religious leader's instruction.

*Figure 8. Sigil workspace: create with condensed letters.*

*Figure 9. Ritual drawing study with each form's customary traditional meaning.*

*Figure 10. Presets: 16 intentions by four methods.*

*Figure 11. Which method is better: only measurable properties.*

## 12. Pendulum and dowsing charts (new tab)

Traditional practice treated as tradition. Controlled studies indicate that pendulum movement responds to small involuntary movements of the holder (ideomotor effect), and blind dowsing tests do not exceed chance. The workspace provides charts and optionally compares your performance with chance.

- Charts: 37 ready-made charts in nine groups (Body and Life added on 7 December, with a body-region chart and a 3×4 consultant photo frame), including questions, measures, time, place, symbols and vibration. Each includes purpose, instructions, source and source confidence. Shows positions, chance, bits, sector width and the attempts required for a fair test. Download SVG or print on a light background.
- Build my own: enter up to 120 words, one per line or comma-separated, or by regions (“Region: item, item”); choose half-circle or full circle, optionally with a photo frame. Preview does not save anything.
- Blind test: the program draws the correct position for each attempt and seals it; only a SHA-256 fingerprint appears until you seal the guess. The target then appears and the seal can be verified. The final score is compared with chance (exact binomial, 95% range).
- Which is better?: compares positions, information per response, sector width and required attempts. It does not compare which works, because no controlled test established an effect.
- Results: totals by chart and instrument and a list of completed tests.
- About and sources: chart construction logic (equal sectors, starting point, labels) and sources. Practitioner rules (minimum size, north-south alignment) are recorded as tradition, without proof.

*Figure 12. Charts: alphabet and measurable properties.*

*Figure 13. Blind test: only the attempt seal; the target is hidden.*

*Figure 14. Test result against the exact chance reference.*

*Figure 15. Landscape mobile.*

## 13. Sigils, engine 2.0 (7 December)

The Sigils and ritual drawings tab received a new engine based on the procedures and rules Douglas supplied. The old version remains available under “Legacy version.”

- The phrase is divided into concepts: core (desired state), action and qualifier. Connecting words are removed. Choose literal, concept-based or combined segmentation.
- Four side-by-side columns: 01 condensed letters (monogram with compatible strokes fused), 02 letter wheel (one path per word), 03 planetary square (seven mathematically checked matrices) and 04 integrated composition.
- Integrated composition assembles seven layers: outline (circle or smooth wave based on phrase frequency), axes, sacred geometry, core (the letter representing the phrase), word modules, connections and endpoints.
- Five complexity levels, 12 templates, 10 composition procedures and 5–10 candidates evaluated by score Q minus penalty P; the highest-scoring candidate is chosen, with no accidental crossings and nothing clipped by the circle, as described in the historical specification.
- Each column provides View procedure (written steps), View layers (toggle each layer), Animate construction, Download in color and Download for printing. Modules can also be exported as JSON with the origin of each stroke.
- Test: the original manual reports a 100,000-cycle bench with specification targets (matrices 100%, sequence 100%, origin 100%, repetition 100%, nothing clipped and no accidental crossings). See current validation evidence separately.

*Figure 16. Engine 2.0: four columns for Sleep and dreams, complex.*

## 14. Symbols, version 2 (7 December)

- Draw intention: enter what you want; the letter sum (A = 1 … Z = 26) becomes a symbolic frequency selecting the sacred geometry shape and outline waves. Each word becomes a ring; the center contains the letter representing the phrase.
- Word sigil: each main word becomes a monogram; two or three words share a center and are rotated by the phrase geometry. A curve connects the nearest endpoints.
- Kabbalah: enter Portuguese. The Lab converts it to Hebrew letters (translation if the word is in the small dictionary, otherwise by sound), calculates gematria, marks letters on Tree of Life paths and produces three drawings: the name path on the Tree, the 22-petal rose and the planetary square of the sefirah. Below are cards for each sefirah (in life, number, divine name, archangel, angels, planet, day, stone, plant, metal, color, shadow and paths) and the 22-path table.
- Runes: up to three words become runes drawn with strokes, with a letter below each. Summary: each rune appears once, larger when repeated more often, with the others arranged around it almost joined into a polygon. All: runes in sequence, connected by a regular star. Below are explanations of the 24 runes.
- I Ching: what it is and its purpose, in simple language. Before each toss guess whether the line will be solid or broken; the three coins appear with their calculation; the score is compared with chance (50%). At the end, the two figures: now and where things are heading.
- Sacred shapes: the Flower of Life and the previous shapes remain available.

*Figure 17. Draw intention by frequency.*

*Figure 18. Kabbalah from Portuguese, with the Tree marked.*

*Figure 19. Rune sigil and the 24 runes.*

*Figure 20. Step-by-step I Ching with guess training.*

---

Original illustrated source: [MANUAL_LABORATORIO_ESOTERICO.docx](../MANUAL_LABORATORIO_ESOTERICO.docx). Historical Portuguese screenshots are retained in that file. Project concept and development: Douglas Corrêa Cavasso.
