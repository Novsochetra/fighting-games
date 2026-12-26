# boss, round 5

Scores: {'motion': 6.5, 'drawing': 7.5, 'effects': 5.5, 'readability': 6, 'play': 6.5, 'setting': 6}

## Must not be lost

Her painted figure. In every strip she is the same noble woman: gold crown, crimson brocade, jade sash, matte scales, true Khmer dance hands, always dressed, never a monster. These pictures must not be lost:

- The tail slap, ticks 40 to 66 of the move: the great fin held in a bow over her, then the whip down with her hair flying past her face. This is Metal Slug class.
- The rest at the right pool, forearms on the lotus stone, eyes closing.
- The flight of the leap, with a new clear drawing in every phase.
- The dance poses in the darkened light.
- The laugh behind her hand, then the bow with joined palms.
- In the entrance, the gold shape gliding far down under both arches before she rises.
- The torn painted water of the balls (maidenBall), the smack (maidenSmack) and the columns (maidenColumn).
- The shape of the fight. In one 39-second fight by a bot whose health was held full, every move came at least once, with a real turn in the middle and a dance near the end.

## What is missing to reach 8

MOTION (6.5):

- The tail slap begins with a one-tick pop, and the fin then jumps from knee height to over her crown with no drawing between.
- The dive after the leap goes into dry stone.
- When she leaves she shows three different facings within 8 ticks.
- Needed: two in-between tail drawings, a landing in open water, and one clean turn.

DRAWING (7.5):

- The strips are good enough. What spoils them is how the game cuts her: a second hand under the arch, an orange stump of tail, a face and elbow cut off in the arch.
- Cure the cutting and this is an 8.

EFFECTS (5.5):

- w-swell-b.png for the hill of water, w-roll.png for the wave and w-veil.png for the shield must arrive and go in.
- The gold carp, the red aim marks and the pale ring need paintings. They are still the 22 December hand, or are coloured by code.

READABILITY (6):

- One painted tell of moving water instead of red bars.
- Her gold body must stay visible under water before the leap, which is her strongest blow.
- A rest that shouts "now".
- Nothing may cross her face.

PLAY (6.5):

- She can be struck through all her attacks, so the resting time hardly matters: two rests gave 74 of her 558 health.
- Make her guard outside the rests, and make the rest worth waiting for.

SETTING (6):

- A calmer lake behind her, with fewer white and gold dashes and less turquoise.
- One light over all planes in the dance.
- Real contact where tail, stones and water meet.

## What the owner would say

- Why does a cut-off hand hang under the bridge while she rests? And her tail is a piece of orange with a yellow ghost under it. She is cut in pieces.
- The gold fish and the red marks on the stone look plastic and drawn by code. They do not belong with her. Make them in ChatGPT like the maiden.
- She is beautiful, but the water behind her glitters everywhere, and under water I cannot see her before she jumps on me.

## Looks drawn by a script, plastic, cut or badly joined

- maidenAim.png with the red core the game paints on it: a flat red board with yellow points and dark stops, lying on the paving at y 270-279. It is a gauge from a menu, seen from above on stones seen from the side.
- The flat red band over the whole paving top before the tail slap (x 0-400, y 270-280): one even colour laid over the stone by code.
- maidenCarp.png (22 December): glossy metal-gold fish, plastic, another hand than hers, all copies of one fish. Four pasted side by side under a stone look like a crab with legs (x 350-425, y 250-275 in the turn; x 395-460, y 312-335 in the ending).
- maidenRing.png (22 December): a perfect pale-gold ellipse for the landing place and on the pool. A ruler shape, not water.
- maidenScale.png and maidenGlint.png (22 December): small geometric gold diamonds and stars, repeated.
- maidenSwell.png: two columns of w-column.png set side by side, with straight sides and a top cut level under her at y 243. It reads as a post of ice.
- maidenVeil.png: a splash mirrored top to bottom, so it is a symmetrical blue star floating in the air at her chest (x 280-300, y 195-245).
- maidenColumn.png frames 3 and 6: the same column mirrored. With three columns up you see the twins.
- The foot of maidenWave.png and maidenSmack.png on the paving: a flat dark teal slab ending on a ruler line at y 270.
- The thin white foam line across her tail and the stone at x 376-452, y 284 (maidenFoam.png in the cradle): it floats about 30 px above the water.
- Her body under water: the same sprite tinted lime-yellow and see-through, with a hard colour change on the straight water lines at y 315 and y 336.
- The light on her in the dance: stacked see-through upright rectangles with ruler edges at x 268, 277, 322 and 332, from y 50 down to 270.
- The black straight line under the lotus stone at x 343-400, y 271 and 282, where two paintings meet without contact.
- The slabs the fish bring back (x 395-560, y 290-316): cut straight at the foot, floating on the pool with no pier, no foam and no reflection.
- The frame 1 splash of jadeSplash.png and maidenPlop.png: an outlined green crown in an older hand that changes into the painted burst one drawing later.

## Faults, the most harmful first

1. **high**, Middle place (offset 150), resting while she faces left, seen in the rest after the dance (150 ticks). Hand at x 261-270, y 320-328; tail stump at x 290-314, y 322-336. The stump shows in most of her poses at the left and middle places.
   - Fault: Her hanging hand is drawn twice: once whole on the paving, and again as four loose fingers with red nails under the crown of the arch. Beside it her tail is a small orange stump with a piece of green cloth, then a yellow ghost. This is the moment the player looks at her longest, and she looks cut in pieces. The owner hates cut things most.
   - Fix: No new painting is needed. Leave the hand and arms out of the pass that draws her under the arch (src/render/fighters/maiden-under-arch.js) and draw only tail below the hip there. Leave out red or green bits narrower than about 6 px. Move her middle place so the tail falls in the open mouth of the arch (x 230-300), not at its shoulder, so one whole length of tail is seen.
2. **high**, Tail slap at the right pool (offset 218), first tick and ticks 12-16. Fin at x 367-400, y 317-336, then over her crown; foam line at x 376-452, y 284.
   - Fault: In one tick the tail goes from curled under water to stretched left over the dry pier wall in full colour, and the hill of water stands there whole. Then the fin jumps about 100 px, from knee height to above her crown, with nothing between. The best move of the fight starts with two pops, and a white line floats across her tail in the air.
   - Fix: Order a strip maiden-slap-d with two drawings: the tail leaving the water beside her with water running off it, and the fin at chest height on its way up. Keep the figure of m-slap-a.png. Until it comes, hold the tail under water for the first 6 ticks and let the splash hide the change. Remove the cradle foam (drawCradle in maiden-swell.js) whenever it is not on the water line.
3. **high**, The gold carp in all fish moves and in the turn. In flight at x 295-322, y 186-208 over her face; carrying stones at x 350-425, y 250-275 and at the left edge x 0-60, y 255-275.
   - Fault: maidenCarp.png is hard, shiny, plastic gold in another hand than hers, and every fish is the same fish. They cross her face and chest, so the noble figure is hidden by her own shot. Four pasted under a stone look like a crab with legs, and they lift a block of rock without effort. This is the turn of the fight and it looks cheap.
   - Fix: No order for the carp was found in the wanted folder, so write one, island-carp.md: one sheet of matte old-gold Khmer carp in her scale colours. It needs six leap drawings, a second fish of another size, and one painted group of four straining under a slab with water falling from it. In the game, fly them at knee to waist height, as separate bodies with a small splash at each skip, and draw them behind her.
4. **high**, Aim marks for the balls, the spouts and the dance on the paving: x 184-256 and 280-351, y 270-279. Red band before the slap: x 0-400, y 270-280.
   - Fault: The tells are red boards with yellow points and black stops, or a flat red strip over all the stone. They look like a menu gauge drawn by code on painted stone. In the dance five are lit at once, some under a column that still stands (x 237, y 273), so you cannot read which place is next or where the gap is.
   - Fix: Let the water be the tell: the first small frames of w-spouts.png and w-column.png as bubbles and wet stone between the slabs, growing for the 30 ticks before the blow, in cream and teal only. Before the slap, wet the stone and let gravel jump. Show only the next beat of the dance, never two, and leave the safe slab dry and lit.
5. **high**, Under water everywhere: before the leap (left and middle arches, y 336-432), in the glide, and in the entrance at x 320-470, y 315-420.
   - Fault: She becomes a flat lime-yellow see-through ghost. Stones and stairs show through her, and the colour changes on a ruler line. Before the leap, her strongest blow (14), she circles low behind the plate of the health bar for 70 to 100 ticks and you hardly see her. The player is hit by something he could not follow.
   - Fix: Use the painted swim strip m-swim.png in full, solid colour, darkened about 35 percent toward the lake's blue-green, with no transparency and soft broken light over it instead of a straight line. Swim her at y 345-385, above the bar's plate. Let the last pass rise toward the surface with a bulge of water over her, for which w-swell-b.png is coming.
6. **high**, End of the leap to the left (offset 100): x 140-190, y 200-270, ticks 510-532 of the film. Face in the left arch at x 115-145, y 318-338.
   - Fault: She dives with head and arms into roots and dry paving. A few ticks later her upright face and a red elbow show in the small gap under the arch, while her tail still stands cut on the paving's top line. The flight is lovely and the landing destroys it.
   - Fix: End the leap in open water: behind the paving, with a big painted burst (maidenBurst.png) wide enough to cover x 120-210 from the tick her hands touch y 255, or in the right pool. While the tail stands above the stones, draw nothing of her under the arch. Show her there again only when the whole body is below the water line.
7. **high**, Swell under her at the right pool, x 400-470, y 245-315. Wave and smack on the paving, foot at y 270, x 0-400.
   - Fault: The hill of water is a coarse white and teal post with straight sides, cut level under her body and on the edge of the pier. The wave stands on a flat dark slab that ends on a ruler line. In a fight that is all about water, the biggest water looks built from pieces.
   - Fix: Both are cured by water-swell.md: put in w-swell-b.png for the hill and the six-frame w-roll.png for the wave as soon as they come. Break the foot of the wave with foam that runs into the joints of the paving and leaves wet stone (maidenPuddle.png) behind. Do not repair the old sheets by code.
8. **middle**, The whole fight, and the rests after the slap (right pool, and middle at x 255-330, y 210-280).
   - Fault: In a full fight of 39 seconds the bot struck her during nearly every move, up to 19 hits in a row, even while the fin hung over her. The two rests gave only 74 of her 558 health. So the good idea, wait and then strike double, is not needed. The only sign of it is a few tiny gold stars.
   - Fix: Outside the rests let blows run off a shield of water (w-veil.png, coming) or count half, and make the rest longer (about 120 ticks) and worth three times. Show it clearly: she breathes hard, water stops falling, her crown catches one warm light, and the lake behind her goes quiet. Then let her answer.
9. **middle**, The lake behind the fight, x 0-640, y 185-315, strongest at x 100-280, y 210-270 after the sun patch comes.
   - Fault: Very strong turquoise with hard white and yellow dashes over the whole width, just where her hands, the foam, the ring and the hero are. Nothing is quiet, so she must fight the background. This glitter everywhere is what this owner has called slop before.
   - Fix: Keep the painting but calm it: darker, greyer jade, about a third of the white dashes, and the gold only in one narrow path under the temple, not behind the paving. Leave y 215-270 almost still. The softer sky in il-sky-b.png, when it comes, should set the colour of the water.
10. **middle**, The dance, middle place: light at x 268-332, y 50-270. Front stones and water at y 270-432.

- Fault: The scene goes dark, which is a good idea, but the light on her is a stack of upright see-through rectangles with ruler edges. The front paving and the water below stay bright as at noon. So there are two times of day in one picture, and her great moment is lit by code.
- Fix: Order one painted shaft of dusty light with soft broken edges that falls from the clouds at the same slant as the other rays. Take the paving and the near water down to the same dusk as the temple, and leave only her, the columns and a small patch of stone round her warm.

11. **middle**, Push: jet at x 290-370, y 205-215, hero below it. Shield at x 280-300, y 195-245.

- Fault: The jet leaves her palms at head height and passes over the hero's hood while he turns white and is thrown. The blow does not touch where it is drawn. The tell is hands on the hips, which looks like scolding, not like gathering water. The shield is a mirrored blue star hanging in the air beside her.
- Fix: Aim the jet down from her palms to his chest (y 235-250) by turning w-jet.png's painting to that slant in the order. Replace the hip pose by both hands drawing water up from the lake, one new drawing in the style of m-push.png. The shield is cured by w-veil.png from water-veil.md.

12. **middle**, The ending, middle place. Leaving at ticks 1000-1012 of the film, x 265-330, y 160-270. Chest at x 160-215, y 125-245. Returned stones at x 395-560, y 290-316.

- Fault: The laugh and the bow are lovely. Then she stands with her back to us, 4 ticks later faces left, and 4 ticks later faces right: a clear pop. After she is gone a big shiny chest falls from the empty sky onto the hero, so she gives nothing herself. The stones the fish bring back float on the pool like boats, with no pier and no foam.
- Fix: Go from the back view straight into the dive to the right and drop the left-facing drawing. Let the gold fish, or her own hands, lift the chest out of the water onto the paving beside the hero while she still looks at him. Order a small painted pier or broken column under each returned slab, with foam at its foot.

13. **middle**, Right pool (offset 218): x 426-470, y 274-300 during the balls and the slap; second and third ball at x 453-479, y 148-180; lotus leaf at x 425-460, y 285-312.

- Fault: A grey lake fish jumps through her thigh and sash. The second and third ball gather in empty air behind her while her arm is stretched forward. The lotus leaf stays stiff in front of her while she rises through it, and orange bits of fin show in the gap under it. Small things, but they show that nobody looked.
- Fix: Keep the lake's own fish out of her pool while she is there. Let every ball gather in the hand that throws it, returning to the first drawing of m-bolts.png for each. Push the leaf aside with a small painted sway when she rises, or move it to x 480, clear of her tail.

14. **low**, Foot of the right lotus stone on the paving, x 343-400, y 271 and y 282.

- Fault: A pure black straight line, one to two pixels high, runs under the lotus stone. The stone looks pasted on the paving instead of standing on it. She leans on this stone in the rest, so the eye goes there.
- Fix: Take the line away and set the stone in with a soft brown contact shadow, moss and two small chips over the joint. If il-kerb-b.png from island-kerb-b.md brings a new edge, use its own foot. After the turn, il-paving-broken.png from island-holes.md should show the torn bed where the stone stood.
