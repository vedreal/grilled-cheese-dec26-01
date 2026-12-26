# Tournament notes

## Scoring map (judge criteria, in order)
1. Complete one-line recipe, not slogan/title/list: must read as instructions for a whole sandwich.
2. Cookable exactly as written: quantities, order, heat and time leave nothing material to guess.
3. Concrete detail: named bread, named cheese/blend, butter or mayo on the outside, low heat + minutes per side.
4. One memorable, repeatable trick that changes the outcome (not garnish or wordplay).
5. One clean sentence: no title, list or explanation; vague slogans lose points. Plain cookable beats clever.

Technique bank considered: grated cheese melts faster and more evenly than slices; sharp cheddar gives flavour, Gruyère gives stretch and nutty depth; mayo outside browns evenly without burning milk solids; a Parmesan dusting on that mayo fries into a lacy, savoury crust; cheese taken edge-to-edge means no dry border bites; low heat for a full 3 minutes a side melts the centre before the crust scorches; a lid traps steam to melt but can soften crust; mustard inside cuts richness; a cheese skirt is fun but fiddly and greasy; resting on a rack keeps the underside crisp but costs characters better spent on quantities.

## 12 candidates, scored against every criterion (1-5 each, /25)
| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|---|
| 1 | Butter two white slices, add American cheese, and fry until golden and melted. | 4 | 2 | 2 | 1 | 4 | 13 |
| 2 | Spread mayo on sourdough, dust with Parmesan, add cheddar and Gruyère, and cook low until crisp and molten. | 5 | 3 | 4 | 5 | 5 | 22 |
| 3 | Butter brioche outside, fill with mozzarella and tomato, and fry on medium 2 minutes per side until gooey. | 5 | 3 | 4 | 2 | 4 | 18 |
| 4 | Spread Dijon inside rye, layer Swiss and cheddar, butter the outsides, and cook low 4 minutes per side. | 5 | 4 | 5 | 2 | 4 | 20 |
| 5 | Butter Pullman slices outside, fill with American and cheddar, lid on over low heat 3 minutes, then flip and cook 2 more. | 5 | 4 | 4 | 4 | 3 | 20 |
| 6 | Mayo sourdough outside, fill with grated cheddar and fontina, and press in cast iron on low 3 minutes per side. | 5 | 4 | 5 | 3 | 4 | 21 |
| 7 | Toast the insides first, butter the outsides, add sharp cheddar, and fry low 3 minutes per side until molten. | 5 | 3 | 4 | 3 | 4 | 19 |
| 8 | Butter sourdough outside, fill with cheddar, scatter extra cheddar in the pan, and fry low so a crisp cheese skirt forms. | 5 | 2 | 3 | 5 | 3 | 18 |
| 9 | Mayo white bread outside, fill with mozzarella and chopped kimchi, and fry low 3 minutes per side until crisp. | 5 | 3 | 4 | 3 | 4 | 19 |
| 10 | Spread garlic butter outside ciabatta, fill with provolone and mozzarella, and cook low 3 minutes per side. | 5 | 3 | 4 | 2 | 4 | 18 |
| 11 | Mayo potato bread outside, layer American cheese edge to edge, fry low 3 minutes per side, and rest on a rack 1 minute. | 5 | 4 | 4 | 3 | 4 | 20 |
| 12 | Butter wholemeal slices outside, add grated Red Leicester, and cook on the lowest heat 5 minutes per side. | 5 | 3 | 4 | 2 | 4 | 18 |

Killed as generic: 1 (no quantities, heat or trick), 3 and 10 (pleasant but ordinary, tomato/garlic are flavours not technique), 12 (slow but plain), 9 (kimchi divides a "perfect classic" judge and risks sogginess), 7 (pre-toasting helps but dries the crumb), 8 (skirt is memorable but messy, greasy and hard to time exactly).

## Top 3 rewrites (each rewritten twice: specificity, then surprise/rhythm)

### A. Candidate 2, mayo + Parmesan crust (22/25)
- Rewrite 1 (quantities + timing): "Spread 1 tsp mayo outside each of two sourdough slices, dust with Parmesan, fill with grated sharp cheddar and Gruyère, and cook low 3 minutes per side until crisp and molten." Cheese amount still guessed; ending flat.
- Rewrite 2 (gram weights, edge-to-edge, payoff word): "Spread 1 tsp mayo outside each of two sourdough slices, dust with Parmesan, fill edge-to-edge with 50g grated sharp cheddar and 30g Gruyère, and cook low 3 minutes a side until lacy-crisp and molten." 199 characters, verified with python len().

### B. Candidate 6, cast-iron press (21/25)
- Rewrite 1: "Spread 1 tsp mayo outside each of two sourdough slices, fill with 50g grated cheddar and 30g fontina, and press gently in cast iron on low 3 minutes per side until crisp." Pressing squeezes out cheese and the trick is equipment, not outcome.
- Rewrite 2: "Mayo two sourdough slices outside, fill edge-to-edge with 50g grated sharp cheddar and 30g fontina, and cook low in cast iron 3 minutes a side, pressing once, until deeply crisp." Cleaner, but fontina is blander than Gruyère and there is no memorable step. Final score 21/25.

### C. Candidate 5, lid-steam melt (20/25; chosen over the other 20s for its real trick)
- Rewrite 1: "Butter two Pullman slices outside, fill with two American slices and 40g grated cheddar, cover on low 3 minutes, then flip uncovered for 2 minutes until crisp." Exact, but American cheese reads low-rent for "perfect" and the lid softens the first crust.
- Rewrite 2: "Spread 1 tsp mayo outside two sourdough slices, fill with 60g grated sharp cheddar and Gruyère, lid on low 2 minutes, then flip and fry 2 more until molten." Better cheese, but two timings plus lid handling crowd the sentence and the crust suffers. Final score 22/25, the runner-up.

## Final quality gate: winner re-scored criterion by criterion
Winner: "Spread 1 tsp mayo outside each of two sourdough slices, dust with Parmesan, fill edge-to-edge with 50g grated sharp cheddar and 30g Gruyère, and cook low 3 minutes a side until lacy-crisp and molten." (199/200 characters)
1. Complete recipe, not slogan/list: 5/5. Bread, fat, filling, assembly order, heat, time and doneness cue in one instruction chain.
2. Cookable exactly: 4/5. Mayo measured per slice, cheeses weighed and grated, heat and minutes fixed; only the Parmesan "dust" is unweighed, and a dusting is self-limiting (more would fall off).
3. Concrete detail: 5/5. Sourdough; sharp cheddar + Gruyère blend; mayo explicitly outside; low heat, 3 minutes a side.
4. Memorable trick: 5/5. Parmesan dusted over the mayo fries into a lacy, savoury crust no plain butter/mayo entry has; real, repeatable, changes texture and flavour.
5. One clean sentence: 5/5. Single sentence, parallel verbs (spread, dust, fill, cook), no title/list/explanation, ends on the sensory payoff.
Total 24/25, ahead of runner-up C at 22/25 and B at 21/25. No other entrant plausibly submits the mayo-Parmesan crust with weighed grated blend and edge-to-edge fill in one sentence, yet anyone can cook it first try.
