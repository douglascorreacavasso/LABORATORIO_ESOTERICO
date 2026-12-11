/* English curriculum. Stable lesson IDs, answer indexes and XP keys match the Portuguese catalog. */
'use strict';
window.LabEnglishCourses = [
['inicio','Getting started','Set up a block before revealing targets. The number m of selected numbers remains fixed throughout the block.',[
'Select the profile at the top. The guest profile does not save real results.',
'Choose local random generation or blind historical draws. The latter uses only draws preceding the target.',
'Set m (1–30 numbers) and the block size (5–100 draws). Defaults: 10 and 20.',
'Enter fatigue and optional stress; state a hypothesis before starting.',
'Read the chance baseline. Start the block to lock the parameters, or resume an open block.'],[
['When should you record a hypothesis?',['After seeing the result','Before starting','Only after a hit'],1,'A prior hypothesis avoids selecting explanations after seeing the data.'],
['Which parameter remains fixed within the block?',['Numbers selected per draw','Card color','Font size'],0,'The value m defines the chance comparison.']]],
['mesa','Marking board','The board contains 60 numbers. Its layout, order and colors do not change the sealed target.',[
'Click or drag across numbers to select them. Click again to remove a mark.',
'Marking changes the color of new marks; Line draws a line; the color control changes the line; Board changes the background. Clear removes marks and lines.',
'Choose a thumbnail or layout; Order rearranges numbers; S/M/L adjusts number size; Expand enlarges the board.',
'Set the speed (0.04–2 s) and use Play to display the ten preceding draws.',
'In Sealed training, mark exactly m numbers, enter confidence and notes, then seal. Pause does not reveal the target. In Technique, enter a name, dates and description before saving. Sealed guesses cannot be edited.'],[
['Which action reveals a training target?',['Expand','Seal and reveal','Change layout'],1,'The guess is sealed before the target is revealed.'],
['Does changing card color change the target?',['Yes','Only in natural order','No'],2,'Presentation does not change the target.']]],
['simples','Zener cards and die','Five Zener symbols give a marginal baseline of 1/5. A fair die has six faces.',[
'Choose Zener cards (25) or die (30).','Enter fatigue and a hypothesis. Finish any active number block first.',
'Select a symbol or number and confidence from 1 to 5.','Seal and reveal, then move to the next attempt. At the end, enter final fatigue and close. An incomplete block may also be closed.'],[
['What is the marginal Zener baseline?',['20%','50%','16.7%'],0,'There are five symbols.'],
['What is the expected number of hits in 30 fair die rolls, choosing one face per attempt?',['6','5','15'],1,'30 × 1/6 = 5.']]],
['precisao','Accuracy','Compare each series with its chance baseline. An observed difference does not establish paranormal ability.',[
'Open Accuracy after recording blocks.','Read the number of draws, mean and baseline.','Check the uncertainty range and distinguish series with different parameters.','Do not select only the best subsets; repeat hypotheses with new data.'],[
['What does the chance line represent?',['A guaranteed result','An expected baseline','Lesson points'],1,'It is a statistical reference.'],
['Does a short block above chance establish an ability?',['No','Yes','Whenever the chart rises'],0,'Random variation can also produce high scores.']]],
['condicoes','Conditions','Fatigue, time and layout are observed variables, not automatically established causes.',[
'Record conditions at the start and end of the block.','Open Conditions and compare subsets and sample sizes.','Small subsets require more observations; consider adjustment for multiple analyses.','Use the optional 20-second guided eye break.'],[
['Does an association between time and hits demonstrate causation?',['Yes','No','Only in the morning'],1,'Other variables must be controlled and results replicated.'],
['Which subset requires special caution?',['One with few draws','One with more data','One with a short title'],0,'Uncertainty tends to be greater with small samples.']]],
['contas','Calculation library and numerology','These calculations are symbolic procedures. A reproducible calculation is not a prediction.',[
'Enter text, date or draw according to the method; select Calculate to see the steps.','In Evaluate techniques, compare calculations with historical data and multiple-testing adjustment.','In My technique, select one to three calculations, an operation and a mapping, then evaluate.','For numerology, enter the registered name and birth date. MCR export and verification depend on the available integration.'],[
['Does a symbolic calculation guarantee a draw prediction?',['Yes','No','Only with a birth date'],1,'A calculation is not predictive evidence.'],
['What should you do when testing many techniques?',['Account for multiple comparisons','Keep only the best result','Ignore chance'],0,'More tests increase the chance of an apparently unusual result.']]],
['simbolos','Symbols, runes, Kabbalah and I Ching','Each tradition has its own context. This module presents symbolic and geometric constructions.',[
'Choose a subtab: Intention, Word sigil, Kabbalah, Runes, I Ching or Sacred geometry.','For intention, enter a phrase; for words, compare monograms. In Kabbalah, review transliteration, totals and reference cards.','In Runes, compare summary and sequence; consult the 24 reference cards.','In I Ching, make a guess and toss the coins six times; compare the lines. In Sacred geometry, choose a shape and generate the drawing.'],[
['How many lines are in a hexagram?',['Three','Six','Eight'],1,'Two three-line trigrams form a hexagram.'],
['Does visual similarity between two symbols establish a common origin?',['Yes','No','Whenever symmetry is present'],1,'Sources and context must be investigated.']]],
['sigilos','Sigils and ritual drawings','Compare composition methods without confusing visual quality with spiritual effectiveness.',[
'In Create, select a sample intention or enter a phrase.','Adjust complexity, recipe, template, planet and outline; configure vowel removal, fusion, auxiliary elements and monochrome.','Select Draw all four; examine methods, recipes, layers and animation.','Explore presets, comparisons, library and sources. Respect phrase privacy when saving.'],[
['What reproduces a deterministic design?',['Same phrase and parameters','Only the color','Only the date'],0,'The recipe and parameters define the generation.'],
['Does visual quality establish spiritual effectiveness?',['Yes','No','Only in monochrome'],1,'The visual metric evaluates composition, not spiritual effectiveness.']]],
['pendulo','Pendulum and charts','Dowsing is a traditional practice. A blind test compares responses with chance.',[
'In Charts, select a model, examine its positions and baseline; export SVG or print on a light background.','In Build my chart, enter a name, choose fan or rose, optionally add a central photo and labels, then preview before saving.','In Blind test, select a chart and instrument; set 5–100 attempts and a hypothesis.','Seal the choice before revealing; optionally enter confidence. Close as incomplete if interrupted. Review Results and About and sources.'],[
['For four equally likely positions, what is the baseline?',['25%','50%','4%'],0,'One of four positions has probability 1/4.'],
['Which button previews without saving?',['Save','Preview drawing','Start test'],1,'Preview does not save the chart.']]],
['blocos','Completed blocks','History preserves recorded work. An incomplete block is not equivalent to a complete one.',[
'Open Completed blocks after closing a session.','Select a row to view details.','Check type, score and chance baseline. Distinguish complete and incomplete records; do not omit unfavorable results.'],[
['Where can you consult closed blocks?',['Completed blocks','A+','Draw type'],0,'This is the block history area.'],
['Why identify interruptions?',['To inflate hits','To preserve data context','To hide the result'],1,'Interruptions affect interpretation.']]],
['experimentos','Controlled experiments','The protocol fixes modality, number of attempts and hypothesis before collection; no intermediate feedback is given.',[
'Choose colors, shapes, directions or numbers.','Set 10–1,000 attempts and state the hypothesis.','Select Lock plan and start. For each attempt select an option and confidence from 0–100%.','At the end, examine the control, baseline and seal; export the protocol and revealed targets. If stopped early, mark it incomplete.'],[
['When is the plan locked?',['After the score','Before the attempts','After export'],1,'A prior plan limits opportunistic decisions.'],
['Does the seal prevent direct editing by someone with access to the computer?',['Yes','No','Only in color mode'],1,'A seal enables verification, not absolute protection against local access.']]],
['aprendizado','Graph learning','The graph records observed relationships; an edge does not establish prediction or causality.',[
'Open Learning to see available graphs.','Review nodes, edges, episodes and integration errors.','Interpret links in light of sample size and chance baseline; do not equate edge weight with proof.'],[
['Is an edge weight conclusive evidence?',['No','Yes','Only with more nodes'],0,'Observed relationships require independent validation.'],
['What should you do if the graph is disabled?',['Invent episodes','Check the integration and continue with local modules','Delete the history'],1,'The laboratory has independent local functions.']]],
['historico-local','Local history and mobile access','The browser copy stores summaries by profile; complete data remains on the PC.',[
'On the PC, select Mobile in the header and enable PIN access.','On the same Wi-Fi, open the address or QR code and enter the PIN. Do not share it or use public networks.','Open Local history to sync summaries, export JSON or clear only this profile’s copy.','End mobile session to revoke access; clearing browser data may delete local lesson progress. The PC must remain running for real exercises.'],[
['Where is complete laboratory data stored?',['On the PC','Only in the mobile browser','In the QR code'],0,'The browser retains local summaries.'],
['What should you do before clearing a local copy you want to retain?',['Export JSON','Change theme','Turn off the screen'],0,'Export preserves a copy.']]]
].map(([id,titulo,teoria,passos,questoes])=>({id,titulo,teoria,passos,questoes}));
