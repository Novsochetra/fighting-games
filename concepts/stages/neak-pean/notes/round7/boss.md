# Judge, round 7: boss

{'motion': 6.5, 'drawing': 7.5, 'effects': 6.5, 'readability': 8.5, 'play': 8, 'setting': 8.5}

## best

The entrance: the dark shape with one orange eye passes under the arches, the egrets fly up, the gold island turns grey, then the swell, the dark post, the eye, the hood that opens. The painted snake itself in idle, bite, tail, call, overload and death: matte bone plates with scratches and runes, dark blue metal, orange only in the seams. It is a plain cut with nothing drawn over it, and it is the hottest and clearest thing on the grey island. Keep the blade tail that stands over its own head and falls in 2 ticks, and the overload, where noon turns blue and the open hood burns orange between the white columns. Keep the shape of the fight: move, overheated rest with double hits, slabs carried off, overload, burst plates, gold light coming back. Keep the coil seen through the arches and the whole coil with its blade when it stands in the right pool.

## toEight

Motion (6.5): the leap needs 3 or 4 new drawings between, so that the tail leg travels over instead of jumping about 100 px in one step. The dead snake must not snap upright from lying in one tick before it sinks. Drawing (7.5): the leap must be the same snake as in x-idle.png (same scratched bone, curly runes, hood blades with spiral keys), not the smooth cream sausage with orange rings; and the straight cut at the rim of the folded hood in the rest must go. Effects (6.5): the steam must be hot steam that comes out of the vents and thins out, in pixels as fine as the snake's, not white toy clouds with flat tones; the tail blow must leave water and stone dust, not three clouds over the hero's head; the plate bursts must be fire and smoke, not one comic star used again and again.

## ownerSays

1. The snake is great, it looks like a real alien machine, and I love how it comes out of the water and how the tail stands over it.
2. But what are these white clouds on it? They look like toy clouds, not steam, take them out or make real steam.
3. When it jumps it is not the same snake, it looks like plastic rings and it jumps from one picture to the next, fix that.

## drawnByCode

1. assets/sprites/fx/falseNagaBlow.png and falseNagaSteam.png (from chatgpt/rework/x-steam.png): blocks of 2 px beside a snake of 1 px, four flat tones, no fine edge; they look like cartoon clouds pasted on
2. assets/sprites/enemies/falseNaga.png, strip 'leap', frames 0 to 5 (from x-leap-f-3, x-leap-g-3, x-leap-h-3): smooth, clean, plastic; brighter bone (mean 211 to 223 against 201 in idle), less texture (0.24 to 0.25 against 0.34 in the hoop frames), orange rings and three-dot marks that no other strip has
3. The folded hood in 'rest' frames 2, 3 and 5 at the middle place while the right pedestal stands: cut on a vertical ruler line by the BLADE clip in src/render/fighters/false-naga-over-lake.js
4. assets/sprites/fx/falseNagaBurst.png, frames 0 and 1: a flat comic star with straight points, the same one for every plate
5. assets/sprites/fx/falseNagaShot.png: the heart of the shot is a flat red disc with a yellow square
6. assets/sprites/fx/falseNagaDrone.png: a little blockier and with a heavier outline than the boss (small)

## faults

1. place: Zone 5, every overheated rest, the burnt-out rest, the vents answer and the dead body. Middle place: x 205 to 310, y 60 to 210. Left place: x 60 to 180, y 60 to 190, over the tree. Right place: over the temple door
   fault: The steam is white toy clouds. It jumps out of one point on the back, breaks into three or four closed little clouds with flat undersides, and these hang over the stone horse, the tree and the temple for seconds. They are the brightest thing on the screen, drawn in 2 px blocks and four flat tones beside a snake of 1 px. This is the moment when the player looks longest at the boss, and it turns a frightening machine into a cartoon.
   fix: Take assets/sprites/fx/steam.png, which is on disk (480 x 128, 6 frames, fine pixels, a real column of steam): a plain cut above its glowing rock base, toned a little to the grey-green of the haze. Put it on two or three of the painted vents one after another. If it does not fit, order a new painting: 'hot steam from a machine's vent, side view, 8 steps in a row on flat magenta, each 50 to 60 px wide and up to 110 px high in the game at 1 px per pixel: a thin hard jet, a narrow rising column with torn edges, then it thins into loose wisps with holes and fades to nothing, no closed cloud shapes, no flat undersides, grey-white with cool grey-green shadow, light from the upper left, pixel size and finish as x-idle.png'. Never let a closed cloud drift alone.
   weight: high
2. place: Zone 5, the leap (poolLeap, also leapOut and leapBack), whole arc, x 100 to 520, y 90 to 290; worst in the hoop at x 210 to 350, y 120 to 260
   fault: It is another snake. All other strips have scratched, stained bone plates, curly runes and hood blades with spiral keys. The leap has smooth cream segments, orange rings round the body, three-dot marks and small square eyes on the hood. The hoop is the most plastic piece of the fight, and the leap is its biggest move. This owner sees plastic and a changed figure at once.
   fix: Order a new sheet: 'the same machine snake as in x-idle.png and alien-b.png, plate for plate: matte bone plates with scratches, stains and the same curly runes, dark blue ribbed metal between, orange only as a thin seam along the belly, hood blades with spiral keys, small claw arms, three-bladed tail. Side view, leaping from right to left, body as thick as the neck in x-idle.png, light from the upper left, flat magenta ground. Ten poses in one arc: 1 head and neck burst up, 2 head over the top and hood folded back, 3 half the body in the air, 4 full bow from pool to pool, 5 head enters the water, 6 the tail leaves the first pool with its blades hanging free, 7 the tail over the top of the bow, 8 a narrow hoop with the tail coming down, 9 only the last segments and the blades, 10 the blades alone going under'. Then a plain cut as for the other strips.
   weight: high
3. place: Zone 5, the leap to the left pool: the head step at x 290 to 420, y 100 to 200; the change from bow to hoop at x 210 to 510, y 120 to 290
   fault: Six drawings carry 60 ticks, each one stands for 7 to 9 ticks, and the changes are pops. The head jumps about 95 px sideways in one step. Then the wide bow becomes a narrow hoop in one step: the tail leg stands in the right pool and is suddenly about 100 px further left behind the pedestal, while its splash stays in the pool. The hoop then sinks straight down with both legs like a croquet hoop, and turns into a post with blades. The biggest animal of the mission moves like a slide show.
   fix: Use the ten poses of the order above, 5 to 6 ticks each. Until they are there, hold the full bow for a shorter time and move the hoop forward to the side of the head by 3 to 4 px a tick while it sinks, so that the body runs through the arc and does not go down like a gate.
   weight: high
4. place: Zone 5, overheated rest at the middle place in the first half of the fight, while the right pedestal stands, snake facing left: x about 332, y 235 to 270
   fault: The right rim of the folded hood ends on a straight vertical line about 24 px high, without its black outline and orange edge. The player stands right there and hits it for almost two seconds. This owner looks for cut things first.
   fix: The clip that hides the lying tail blade begins 29 world px behind the snake, but the folded hood reaches 30 to 31. In false-naga-over-lake.js start BLADE at 31 (the nearest blade pixel is at 32), or do not clip in 'rest' and 'end'. The same line crosses 'end' frames 2, 4 and 5 (17 to 19 px high). No painting is needed.
   weight: high
5. place: Zone 5, the end, the change from lying to sliding under. Middle place: x 135 to 330, y 140 to 270. The same at the right place
   fault: The dead machine lies flat over the stones with its lights out, a very good picture. Then in one tick it stands upright again with a hooked neck, and in two more hard steps it lifts its head and opens its jaws to the sky. Nothing pulls it, there is no drawing between, so it looks as if it wakes up. The best moment of the fight loses its weight.
   fix: Let the lying drawing ('end' 5) go down and back first: 12 to 16 ticks, 1 px a tick, with the splash in front and the coil going first. Then show the pose with the jaws up. Best is an order for two between poses that match x-end-c.png and x-sink.png: 'the same broken snake, lights out, no orange, 1 the head dragged back along the ground, neck still low, chin scraping, cables trailing; 2 the neck half up, limp, head hanging to the side as the coil sinks; side view facing right as in x-sink.png, same size and coil, light from the upper left, flat magenta'.
   weight: middle
6. place: Zone 5, the blade tail, from the hit until about 25 ticks later. Left place: x 190 to 285, y 195 to 230, at the hero's head. Middle place: x 115 to 190, y 195 to 225
   fault: Three of the steam sprites stand where the blades hit. They join into one flat white cloud at the height of the hero's head, cover his face and the snake's jaw, and hang there after the water has fallen. The strongest blow of the boss ends with a cotton ball.
   fix: Take the three steamAt calls out of slapWater. The painted falseNagaSmack.png is already a very good hit. If something should stay, let the last frame of the smack and some stone chips fall, or use one thin cut of steam.png low on the stones and behind the hero.
   weight: middle
7. place: Zone 5, the plates that burst when it dies. Middle place: x 220 to 340, y 90 to 230
   fault: Every burst is the same flat comic star with straight red points and white lightning, also when two stand on the screen at once. The flying plates and cables after it are very good, but the star looks like a sticker from a comic book beside the fine snake. The best death scenes of Metal Slug 3 have fire that turns into dark smoke.
   fix: Keep frames 2 to 5 of falseNagaBurst.png (plates, cables, wisps). In place of the star in frames 0 and 1 use the painted fireball on disk, assets/sprites/fx/blast.png (8 frames, fire to brown smoke), small for the first plates and large for the last two, mirrored in turn so that no two look alike.
   weight: middle
8. place: Zone 5, the vents answer (ventsBlow) at the middle place: x 165 to 390, y 170 to 270
   fault: The tell is clear (it wakes, bends, the hood flares), but the blow is two water splashes with two big white clouds over them. The clouds then drift away to both sides of the snake for more than 40 ticks. It reads as foam and clouds, not as hot steam under pressure, so the player does not learn why he was hurt.
   fix: With the new steam: two hard flat jets close over the stones to the left and right for the hurting ticks, then thin wisps for 15 ticks at most. Keep the splash small and under the jets.
   weight: middle
9. place: Zone 5, the overheated rest at the left and middle places: x 170 to 335, y 180 to 270
   fault: As its coil is behind the paving and its tail blade is hidden while the pedestal stands, only a low striped hump with a nose is left. For a moment it looks like an armadillo and not like a snake. In the right pool the same rest with coil and blade is excellent.
   fix: Once the clip is moved, let the blade lie to the right of the pedestal or stand up behind it, so that a piece of the tail is always seen. Or let it rest more often in the right pool, where the whole figure is seen.
   weight: low
10. place: Zone 5, the bite at close range: hero at the foot of the neck, jaws 20 to 30 px past him
    fault: The jaws snap shut behind the hero, and he is hurt all the same while he stands in front of the neck. The blow and its place do not meet.
    fix: When the hero is closer than the jaws can reach, choose the short peck, which lands on him exactly, or let the neck knock him back without the bite's damage.
    weight: low
11. place: Zone 5, the bite's tell (ticks 8 to 34) and the tail's tell (ticks 24 to 50)
    fault: The snake holds one drawing for about 26 ticks and only the ripples move. The stop reads as a threat, but at this size it is a little stiff.
    fix: Let it breathe 1 px down and back in the hold, or tremble 1 px in the last 8 ticks, and light the seam with the plain cut that has the bright eye. Nothing is to be drawn on it.
    weight: low
12. place: Zone 5, the hot shots in flight
    fault: The heart of the shot is a flat red disc with a yellow square, brighter and simpler than everything round it.
    fix: Cut the shot from chatgpt/rework/x-shot-b.png if its heart is finer. Else order: 'a ball of boiling water with an orange-hot core, 30 px wide, core in 4 tones from dark red to pale yellow with an uneven edge, water torn back behind it, flying to the left, 4 steps, pixel size as x-idle.png, light from the upper left, flat magenta'.
    weight: low
13. place: Zone 5, the entrance, at the right stone block: x about 523, y 290 to 310, ticks 183 to 198
    fault: The foam of the big splash ends on a vertical line at the side of the stone block. It lasts a quarter of a second, but it is a ruler line.
    fix: Move the splash 8 to 10 px to the left, or draw it in front of the block, so that its own painted edge is seen.
    weight: low
14. place: Zone 5, the slabs: the drones under the pedestal at x 330 to 520, y 225 to 330
    fault: Two drones overlap nose to tail under the slab and become one jumble of plates; at normal size the player sees a clump and not two machines that carry a stone. The idea is very good and deserves to be read.
    fix: Move the two apart, one under each end of the slab with a gap of about 15 px, and let the slab hang 2 px lower at the end that is behind. Plain cuts of falseNagaDrone.png are enough.
    weight: low
