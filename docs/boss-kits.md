# Boss kits (plan)

A design for giving each of the twelve bosses its own movement, two skills and an ultimate. Each
boss is built one at a time, as its art comes in. This file tracks the plan; `architecture.md`
describes what is actually built.

## Where we are

- Every boss runs the same brain (`src/sim/brains/enemy/boss.js`): swipe or slam up close, a rare
  charge from far away, walk otherwise. Same three moves, same numbers (`raider-moves.js`). Only
  health, speed, reach and size differ, so all twelve fight the same way.
- Every boss towers over the hero, drawn at its `scale`: the Khan, Djinn and Pharaoh about twice
  the hero's height; the Furnace Knight, Ironhorn, Gnoll, Cobra and Naga about two and a half times;
  the Colossus, Queen and Ox about three times; the Bayon Guardian the biggest of all.
- Every boss sheet has the same strips: `idle 4, walk 8, attack 9, hurt 4, ko 9, slam 9, charge 8`.
- The Naga Raja is a recolor of the Cobra Matriarch. The Bayon Guardian, the last boss of the game,
  has his own sheet now (see 12 below).
- Several bosses come back as mid-bosses (Khan on road 6, Colossus on 8, Cobra on 9, Ironhorn and
  Queen on 10, Djinn on 11, Pharaoh and Ox on 12).

## Rules every kit follows

- **Movement personality.** Each boss moves its own way (duelist, bulldozer, bull, slitherer,
  burrower, pack hunter, floater, juggernaut, illusionist, warden, glider, colossus). This is what
  the player feels first.
- **Basic attack** stays (the `attack` strip, the boss's swipe).
- **Two skills** replace the shared slam and charge, each with its own wind-up the player can read.
- **One ultimate**, first at 40% health, then at most every 25 s. The world dims, the name is called
  out (as the Shades' techniques are), the danger is marked on the ground before it lands, and there
  is always a way out with what the hero has: jump, dash, walk away, or hit the boss first. The hero
  cannot crouch, so nothing asks for a duck.
- **Phase two at 50% health**: a little faster, shorter cooldowns, and one twist per boss.
- **A punish window** after the big moves (the boss is stuck, dazed or overheated), so learning the
  fight pays.
- **Mid-boss version** of a returning boss uses the movement and skills but no ultimate.
- Built as data plus small modules: a kit per boss in `src/data/enemies/boss-kits/`, the brain picks
  from the kit, and each skill reuses what exists where it can (shots, bombs, shockwaves, blink,
  reinforcements, the fissure, burn, danger zones, the technique call-out).

## The twelve

| #   | Boss            | Road              | Moves like                                   | Skill 1                                                                    | Skill 2                                                                   | Ultimate                                                                                                                                   | Phase 2 twist                               |
| --- | --------------- | ----------------- | -------------------------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------- |
| 1   | Gravel Khan     | Pine Ridge        | duelist: steps back, feints, dashes in       | **Crescent Dash**: a sword glint, then a slash dash across the screen      | **War Horn**: calls two raiders and guards while they come                | **Khan's Tempest**: three crescent waves skim the ground, one after another; jump each                                                     | the dash comes twice in a row               |
| 2   | Rust Colossus   | Old Grove         | bulldozer: slow, never steps back            | **Boulder Lob**: tears up a rock and lobs it; it breaks into shards        | **Spike Line**: stomps, stone spikes rise in a row toward the hero        | **Landslide**: leaps, lands, boulders fall on shadows marked on the ground for 4 s                                                         | the spike line runs both ways               |
| 3   | Ironhorn        | Bamboo Pass       | bull: paws the ground, long straight runs    | **Horn Rush**: runs to the screen edge; misses hit the wall, he's dazed    | **Mace Uppercut**: anti-air, launches a hero who jumps over him           | **Stampede**: three rushes back and forth, each faster, wall hits drop bamboo; dazed 2 s after                                             | two rushes chained without pause            |
| 4   | Cobra Matriarch | Raider Camp       | slitherer: keeps mid range, backs off        | **Venom Spit**: three globs in an arc, poison puddles for 4 s              | **Coil Lash**: long tail sweep along the floor; jump it                   | **Hypnotic Gaze**: the hood flares; face her when the flash fires and the hero is stunned, then she lunges. Walk away from her to break it | puddles last longer, spit fires 5           |
| 5   | Scorpion Queen  | Ember Woods       | burrower: scuttles sideways, digs under      | **Burrow Ambush**: dives, a mound tracks the hero, bursts up with a sting  | **Tail Sting**: long overhead stab that poisons                           | **Hive Swarm**: hive wasps fly across the screen in lanes, high and low, for 5 s                                                           | burrows twice before surfacing              |
| 6   | Gnoll Packlord  | Firefly Hollow    | pack hunter: fast, hops back and forth       | **Pack Call**: howls, two hounds come in from both sides                   | **Leaping Maul**: high pounce on a shadow under the hero, small shockwave | **Blood Frenzy**: eyes glow red, five lunges across the screen with afterimages; heals a little on each hit                                | calls three hounds                          |
| 7   | Storm Djinn     | Sandstorm Pass    | floater: hovers, blinks away when closed in  | **Thunder Fist**: punch fires a lightning bolt along the floor             | **Dust Devil**: a tornado drifts at the hero, pulls in and launches       | **Eye of the Storm**: rises, the storm whites out, lightning strikes marked spots in three waves, then one big strike                      | two dust devils at once                     |
| 8   | Furnace Knight  | Iron Works        | juggernaut: slow guard-up walk, vents steam  | **Fire Flail**: sweeping flail leaves burning ground                       | **Slag Pot**: lobs molten slag, leaves a lava pool                        | **Meltdown**: opens the chest furnace, a flame beam sweeps the arena (jump it); then overheats, armor off, takes double damage for 3 s     | burning ground lasts longer                 |
| 9   | Sand Pharaoh    | Mirage Temple     | illusionist: glides, blinks end to end       | **Mirage Clones**: two copies cast with him; a clone pops when hit         | **Scarab Carpet**: a wave of scarabs crawls along the floor; jump it      | **Curse of the Sun**: the hero is cursed; break three canopic jars around the arena in 6 s or the curse goes off                           | clones also fire                            |
| 10  | Warden Ox       | Warden's Fortress | warden: methodical, blocks                   | **Chain Hook**: chain pulls the hero in, then a hammer chop                | **Guard Counter**: a parry stance (glint); hit him and he counters        | **Executioner's Round**: spins across the screen twice, then a leaping cleave that splits the ground (the fissure, in red)                 | guards more often, chops twice              |
| 11  | Naga Raja       | Angkor Wat        | glider: rears up, glides on the stone        | **Tidal Coil**: a wave of moat water rolls along the floor; jump it        | **Seven Heads**: seven hoods strike in turn, low and high                 | **Rainbow Naga**: a spirit naga crosses the sky, sweeps the floor twice, then dives on a marked spot                                       | waves come in pairs                         |
| 12  | Bayon Guardian  | Bayon             | colossus: three phases, crumbles and reforms | **Stone Gaze**: one face turns, a gold beam; standing in it slows to stone | **Fig Roots**: roots burst up under the hero, then along the floor        | **Four Faces**: four giant stone faces at the screen edges fire gold beams in turn with gaps to stand in                                   | at 50% crumbles and reforms faster, glowing |

## Art each boss needs

### Body strips

Three new rows, appended under the seven rows the sheet already has, in the same frame size:

| Strip    | Frames | What it shows                                                     |
| -------- | ------ | ----------------------------------------------------------------- |
| `skill1` | 8-10   | frame 0 the stance, a clear wind-up, the action, the recovery     |
| `skill2` | 8-10   | same                                                              |
| `ult`    | 12     | a big wind-up pose (held while the world dims), release, recovery |

The Naga Raja and the Bayon Guardian should get their own full sheets (all ten rows), drawn new,
not recolored: a seven-headed naga king, and a four-faced Bayon stone guardian.

### Effect strips

Drawn apart from the body, one row each, in `assets/sprites/fx/boss/`. Sizes are in sheet pixels
(the hero sprites' resolution, twice the game's pixels).

| Boss     | Effects (frames, frame size)                                                                                                             |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Khan     | crescent wave (6, 96x64), sword glint (4, 32x32), dash dust trail (6, 64x32)                                                             |
| Colossus | boulder spin (4, 48x48), shard burst (6, 64x64), stone spike rising (8, 48x96)                                                           |
| Ironhorn | wall impact burst (6, 96x96), daze stars loop (4, 48x24), falling bamboo (4, 32x160)                                                     |
| Cobra    | venom glob (4, 24x24), poison puddle loop (6, 64x24), hypnotic flash (8, 128x128)                                                        |
| Queen    | burrow mound loop (4, 64x32), emerge burst (6, 96x96), hive wasp loop (4, 32x32)                                                         |
| Gnoll    | howl ring (6, 96x96), landing bone burst (6, 96x64), red eye trail (4, 32x16)                                                            |
| Djinn    | lightning bolt loop (4, 96x32), tornado loop (8, 96x160), lightning strike (6, 64x432)                                                   |
| Furnace  | burning ground loop (6, 64x48), lava pool loop (6, 96x32), flame beam segment loop (4, 64x48) and head (4, 64x64), steam vent (6, 48x96) |
| Pharaoh  | scarab crawl (4, 32x16), canopic jar (1, 48x64) and jar break (6, 64x64), curse mark loop (4, 32x32), mirage shimmer (6, 96x112)         |
| Ox       | done: `hook` (1), `chain` (1), `parry` (4), `axeWhirl` (6)                                                                               |
| Naga     | done: `tide` (8), `splash` (7), `serpentRise` (8), `spiritNaga` (7), `nagaBolt` (4)                                                      |
| Guardian | gold gaze beam segment loop (4, 64x48), fig root burst (8, 64x128), giant stone face (4, 256x256), rubble burst (6, 128x96)              |

## Prompt rules for generated art

Image models often get the size wrong. Every prompt for this game should carry these lines exactly:

```
STRICT OUTPUT RULES (do not break any):
1. One PNG, canvas exactly {W} x {H} pixels. Not larger, not smaller, not rescaled.
2. One horizontal row of exactly {N} frames. Each frame is exactly {FW} x {FH} pixels,
   frame i starts at x = i * {FW}. No gaps, borders, grid lines, labels, numbers or text.
3. Real transparent background (alpha = 0). Do NOT paint a checkerboard, white or colored background.
4. Pixel art: hard pixel edges, no anti-aliasing, no blur, no gradients, no glow halos,
   at most 32 colors, 1px dark outline, light from the top left.
5. Side view, the character faces RIGHT in every frame.
6. Same character, same size, same proportions and palette in every frame; match the reference image.
7. The feet stand on the same line in every frame: y = {FEET_Y}, centred at x = {FEET_X} inside the frame.
   (Feet that leave the ground in a jump frame are fine; the line is where the ground is.)
8. Nothing crosses outside its own frame. No ground shadow (the game draws its own).
9. Effects (projectiles, waves, beams) are NOT drawn in the body strip unless asked; they are separate files.
```

Body strips: `FW x FH = 192 x 112`, `FEET_X = 96`, `FEET_Y = 108`, `W = N x 192`, `H = 112`.
Effect strips: the frame size from the table above, `W = N x FW`, `H = FH`; for an effect, replace
rules 5 to 7 with "centred in every frame, the anchor at the bottom centre for things on the ground".

Whatever comes in is cleaned before it goes in the sheet: lifted off its background, cut into
frames, shrunk to the boss's size, stood on the feet line and folded into the sheet's palette. Small mistakes are fixed there; the rules keep them
small.

What came back for Khan, and what the cleaning had to fix (worth asking for in the next prompts):

- Every image was 2000x667, whatever size was asked for; the tool scales by the boss's idle height,
  so the size matters less than the figure being the same size in every frame.
- Three of five had a checkerboard painted in as the background. The tool keys out a light grey
  one, but a real transparent PNG is safer: grey is also the color of steel.
- Frames are not evenly spaced and long blades reach over the next frame's legs, so each strip
  needs its cut lines picked by eye. Asking for wide gaps between frames saves
  that step.
- The images came through chat as WebP, which leaves faint noise; the original PNG is better.

## Order

1. **Gravel Khan**: done. The first boss the player meets, and the one that built the shared parts
   (kit data, the brain picking skills, extra strips in a sheet, the ultimate with its dim and
   call-out, phase two, the mid-boss version). His War Horn plays only when no raider stands with
   him, and the dash's dust trail was left out: the gravel the waves throw up was enough. His
   knock-out, slam and Crescent Dash rows were cut off at the frame's edges and were redrawn; the
   new art fits his 192×112 frames, so his sheet kept its size.
2. **Rust Colossus**: done. His sheet has taller frames (192×160) so the boulder held overhead
   fits. The landing spot of every boulder is marked with the same blinking red bar as the lanes. His slam row
   had its raised fists cut off at the frame's top and was redrawn.

3. **Ironhorn**: done. Taller frames too (the mace swung overhead). The stars GPT drew into the
   Dazed strip were keyed out and are drawn from the stars effect instead, so they also circle him
   after the Stampede. Every wall hit, not only the Stampede's, knocks a bamboo stalk down.
4. **Cobra Matriarch**: done. Her sheet has wider frames (256×112) so the tail laid along the
   floor fits. GPT drew the Gaze strip on black, with a light green glow round her and frames
   touching, so the tool floods black in from the edges, peels the glow and takes per-row cut
   lines. The new colors are picked from spread-out seeds so her glowing eyes keep their own
   entries. Each glob's landing spot is marked as it leaves her mouth, and puddles are drawn under
   the fighters' feet. Her knock-out, slam
   and charge rows were cut off at the frame's edges and were redrawn.

5. **Scorpion Queen**: done. Her sheet has frames both wider and taller (256×160): the sting
   stabs far ahead and the tail stabs straight up as she bursts out. GPT gave real transparent
   PNGs this time; the travelling mound is its own loop, cut at her scale onto the end of her
   burrow row, so the mound is simply her while she is under. Out of reach while under, she
   surfaces in a separate move with a red mark under it; the phase-two second dive only shakes the
   mound and sprays sand, with no red, so the player learns which stop is real. The swarm's two
   waves (from behind her, then from behind the hero) never fly at the same time, so a low and a
   high wasp can never reach the hero together. The poison never takes the last of a life. Her first seven rows were later drawn again in the style of her skill rows (a light painted
   checker keyed out), each strip scaled to the same body size as her Tail Sting stance and stood on
   her feet line, every frame laid over the one before; the skill rows were slid to match, so
   nothing jumps when a move starts or ends.
6. **Gnoll Packlord**: done. Taller frames (192×160) for the club raised high in the leap. He
   leaps for real, through the air, onto a spot marked under the hero as he takes off (only that
   spot is marked, not the ground under him), and lands with the bone burst and a small
   shockwave. The Pack Call sends hounds rather than the road's raiders. His frenzy turns at the
   walls with a skid instead of Ironhorn's crash and bamboo, and ends with him staggering back into
   the arena to pant. The frenzy strip's third lunge (frame 8) was drawn tangled in the frame
   before it, so its timeline loops frames 4-7 and leaves frame 8 out. His swipe,
   knock-out and slam rows were cut off at the frame's edges and were redrawn (the swipe's raised
   club ran off the top of the new image and its spike was given back its point); the Leaping
   Maul's two airborne frames were lifted off the frame's bottom edge and its landing club rests
   on the feet line, and the unused frenzy frame was cleared.

7. **Storm Djinn**: done. Taller frames (192×160) for the storm over his raised hands. Crowded,
   he slips away in a small dust devil to the side of the hero with more room, at most every 4 s.
   The Thunder Fist's bolt leaves his fist and dives to run along the floor at shin height. A dust
   devil pulls slower than the hero walks, so walking away (or a dash through it) gets out, and it
   blows out after throwing someone. The storm's middle wave leaves the hero's own spot clear, so a
   hero who ran from the first wave is caught by it; every strike's spot crackles while it gathers. His knock-out and
   slam rows were cut off at the frame's edges and were redrawn.

8. **Furnace Knight**: done. His sheet has frames both wider and taller (256×160): the flail
   whirls overhead and sweeps far along the floor. The flail and pot strips came with a painted
   checkerboard, also shut inside the flail's fiery arcs, so the keying also clears closed pockets
   made of the two checker greys and peels the grey fringe off the arcs. The Meltdown image drew each
   beam frame's flame over the next frame's body, so only its first firing frame is used and the
   beam is drawn as lances, grown out of the flame in his chest, diving to a hero's waist and
   flying level there; he
   leans into each shot and stands blazing between them. In place of one sweeping beam (a beam the hero
   cannot crouch under would be unfair), it is three lances at a hero's waist, each a beat after the
   furnace roars, to jump. He overheats as soon as the last lance has gone, so no hit can knock
   him out of it, and while overheated each hit lands for double where he stands. Burning ground and
   lava only burn a hero on the ground and hop them out, so nobody is juggled in the flames. His
   swipe, knock-out and slam rows from his first sheet were cut off at its edges, so they were
   redrawn. The Slag Pot leaves his fist as the throwing frame
   thrusts it forward. No boss draws the raiders' white weapon trail any more: each boss sheet
   draws its own swing arc, and the trail ran along a weapon the sprite did not hold there.
9. **Sand Pharaoh**: done. His sheet has frames both wider and taller (256×160): the sun rises far
   over his staff and the staff thrusts far ahead. The first images came with a painted
   checkerboard, scarabs drawn over his feet and a beam drawn over the next frame's body, so the
   body strips were drawn again on real transparency, with no effects in them; the jar, the eye and
   the scarab came through the checker cleaning. Frames touch in the new images, so they are split
   by connected pieces rather than cut lines, shrunk so the stance matches his idle frame, stood on
   his idle feet line and held in place by the back heel (by the staff's orb while only sand is
   left). Where the scarabs leave, where the bolts leave, where the sun bursts and where the curse
   flashes are read from the art and locked by a test. Crowded, he dissolves and steps out at the
   far end (`mirageBlink`, out of reach while only sand is left). The Mirage Clones step him out at
   one of three spots across the arena, his copies at the others, none on the hero; the copies
   move as he moves, are a shade thinner and waver now and then, and pop at one blow. The Curse of
   the Sun counts down over the hero's head in the sun's eye; the scarabs bite only feet on the
   ground. In phase two his copies thrust their staffs and fire mirage bolts low along the floor.
   His first seven rows (idle, walk, swipe, flinch, knock-out, slam, run) were drawn again after his
   skill art, one image per strip with his skill frames and the old strip as the pose to follow:
   cut into frames, shrunk to his stance height, folded into the colors his skill rows use, and
   stood on his feet line by the middle of his feet (by his head in the walk and the run, so his
   body holds still). His old swing arc and slam burst were carried over onto the new swipe and
   slam frames, the burst kept off the orb; the knock-out's flying frames keep the heights of his
   old fall. Sun Broken reels on the two flinch frames thrown back, the daze stars round his head
   behind his feet (`stars.ahead`), as the frame hunched forward would jerk his head to and fro.
10. **Naga Raja**: done, ahead of the Warden Ox. Her sheet is new and her own, not the Cobra
    recolor. Her 384×240 frames are drawn half as fine again as the other sheets (`density` 1.5), and
    at scale 1.5, so she stands sharp at about two and a quarter times the hero's
    height; her reach, her effects and every point read from her art grow with her. She glides in smooth bursts over the stone and glides back from a hero who
    crowds her (`glider`). Her slash and her coil slam are her close moves; the slam bursts with moat
    water. The Tidal Coil crashes her coil down and rolls a wave from its front along the floor (jump
    it); in phase two two waves come, one after the other. The Seven Heads spit seven water nagas
    from her mouths in turn: low pairs a jump clears, then high pairs that fly over a standing hero,
    spaced so a hero who jumped has landed first. The Rainbow Naga gathers the rainbow in her
    raised hand, sends a spirit naga sweeping along the floor from behind her and then one from
    behind the hero (jump each), then bursts a serpent of water up on a spot marked under the hero
    (walk off it), and leaves her spent and open for a while. The images came on black or a painted
    dark checker, with water, glow and beams drawn over her body and frames touching: they were keyed,
    split along winding seams (a dagger tip that touched the next frame's tail stays with its own
    frame), and the water, rocks and glow were peeled off her. Her slash, slam and three skill strips
    were then drawn again body-only on white, and an orb of rainbow light gathers over her raised
    hand and follows it from frame to frame before the spirits come; the ultimate's name is called
    higher (`calloutUp`) so the orb does not cover it. Her idle was drawn apart from the stance
    her moves start and end in, so it is now four of those stances breathing; the grey matte the
    white backgrounds left round her redrawn strips was recoloured to her own outline greens and
    browns, and the rising serpent's first frame bursts out of the road instead of floating over it.
    Her walk, flinch, knock-out and run, still in her first design (a tall spire crown, a pale hood),
    were drawn again after her stance, the stance alone as the model to follow (shown her fanned
    Seven Heads, the image model fanned her hood in every pose). Each strip is shrunk so her head,
    shoulders and hood match her stance rather than her full height, as the model drew her coil
    shorter than hers, folded into her new strips' colors and stood on her ground line: the walk by
    her upper body, which holds still as the tail ripples, the flinch and the run by the front of
    her coil, the knock-out's flying frames at the heights of her old fall. Her Spent sag rocks on
    the two flinch frames that differ only in a sway, the daze stars over her drooping head
    (`stars.ahead`).
11. **Warden Ox**: done, after the Naga Raja and the Bayon Guardian. His sheet moved to the big frame (256×160): the hammer rises far over his head
    and the counter thrusts far ahead; his first seven rows were set into it with his feet where they
    stood. The chain and guard strips came on real transparency; the axe whirl and the parry burst
    on a painted checkerboard, keyed by their colors, and the axe at the whirl's middle keyed out
    with it, so the whirl is drawn behind him round his own hammer. The chain and hook drawn beyond his
    fist on the throwing and pulling frames were cut away: the game draws the chain from the fist of
    the frame he is drawn on to the hook, link by link from a strip cut out of his own chain, so it
    reaches wherever the hook is. The hook flies at the hero's waist (jump it) and drags a hero it catches to
    where his chop lands; a missed hook reels back. The Guard Counter glints gold on his hammer
    (it does not blink red: he is not striking); a blow on it bursts in gold, the striker reels,
    and his counter lands. The Executioner's Round spins him to the arena's wall and back, a red
    whirl round him, then he leaps at the hero and cleaves the road: a red crack runs off both ways
    at a steady pace, and a hero standing where it passes is thrown up (jump it). Where the chain
    leaves his fist, where the glint shines, where the whirl spins and where the hammer splits the
    road are read from the art and locked by a test. In phase two he guards more often and his
    hook ends in two chops, the first only staggering. The image model drew his weapon as a hammer,
    a bearded axe or a double axe from frame to frame, and in a few not at all; every head was
    redrawn as the block hammer of his first rows, so he holds one weapon throughout, and a hero
    dragged in close is held with the hook's ring ahead of his fist, never behind it.
12. **Bayon Guardian** (12): done, ahead of the Warden Ox, as his art came first. His own sheet, a
    mossy four-faced temple golem with gold veins, has frames both wider and taller (256×160) for
    his arms raised in the ritual and the roots round him. The images came on a painted checker
    (the punch on white); white-hot eyes, cracks and the beam's core are as light as the checker, so
    the light patches enclosed by gold glow were put back after keying. Frames touch in the punch
    and ritual strips, so each frame was grown out from its feet through its own body, with a cut
    line drawn by hand where two hands overlap. Every strip is shrunk so his head is drawn as big as in his idle frame (matched picture
    to picture at many sizes: a strip that starts in a crouch, sized by its height, drew him up to
    13% bigger), stood two sheet pixels under the feet line and held by the back heel (by both feet in
    the idle loop, by the front foot once he lies in the knock-out). At his size his straight punch
    passes over a standing hero, so it is his anti-air (`swipe`, only at a hero in the air) and the
    slam is his blow up close. The Stone Gaze draws a ray from his eyes down to the marked spot and
    a gold pillar bursts there; it leaves the hero `stoned`, walking at under half pace. The Fig
    Roots run along the floor, then burst under where the hero stood, its spot cracking first. The
    Four Faces rise at the screen's edges, left, right, left, right, while he glows gold; each
    glares, its reach marked
    red on the floor, then breathes a beam at a hero's waist for 24 ticks, short enough to clear in
    one jump, across 60% of the arena, so the far side is safe. The beam is drawn in code a
    screen pixel at a time (`face-beam.js`, `beam-flares.js`): a waving gold body with a white-hot
    core, pulses of light running out along it, forks of lightning crackling round it, a turning
    flare in the mouth, a star at the tip and its light on the road; it shoots out over its first
    ticks, and the hit grows with it. A tiled strip cut from the image and a PixelLab beam were both
    tried and looked flat beside it. At half health
    he crumbles to rubble (out of reach) and plays the strip back to stand again with a gold rim,
    sparks at each footfall; his gaze then raises three pillars and his roots run both ways. The
    first stone face and rock burst images had frames drawn over each other, so both were drawn
    again with wide gaps (the prompts asked for 20 px clear round every frame): the face looks
    across the arena in profile, opens its mouth with no beam drawn, then cracks and crumbles where
    it stands, its rubble sunk deep enough into the road that its mouth breathes at a hero's waist.
    The ritual strip's frame 2 drew its raised hand hidden behind the next frame's, so frame 1 holds
    in its place; its frames 4-6 were drawn bigger than the rest and are shrunk one by one, and
    its frames 7-8, drawn smaller and turned to the viewer, are left out (frame 6's prayer holds); a redrawn ritual came out about a fifth slimmer than his walk, so the first one
    stays, matching his bulk.
13. **Kulen Tiger** (ខ្លា, Phnom Kulen, mission 14): done, after the twelve, a beast the raiders caged
    on the holy mountain, loose with its broken iron collar and a length of chain. A `stalker`, it
    paces to and fro at the edge of its pounce and stops to watch, and springs back from a hero who
    closes on it. Up close it strikes out a paw (`clawSwipe`) or rears and crashes both front paws
    down (`pawSlam`, a shockwave). Its skills: a **Pounce** onto the spot the hero stands on, marked
    as it leaves the ground (the Gnoll's `leapAt`), and a **Roar** that holds a hero standing on the
    ground near it stunned, with a "Jump!" a beat before (jump it, or keep away). Its ultimate, the
    **Ledge Ambush**: it roars, springs straight up out of sight onto a ledge, and drops on the hero
    three times from above, each spot marked first, then lies crouched and spent. In
    phase two it pounces twice in a row. Its sheet is its own, 320×192 frames drawn half as fine
    again (`density` 1.5, at scale 1.5, so a sheet pixel is a screen pixel), made in PixelLab: a
    side-view tiger converted from the RunPod concept (`image_to_pixelart`), then each strip a
    PixMiniMax animation of it on a 256×192 canvas, cut by script: the slash arcs, hit sparks, blood
    and dust the model painted over its body were peeled off, every frame stood on its feet line and
    every frame off the ground (the pounce, the dive) kept where its body stood, as the leap itself
    carries it. Its `charge` strip, which only the shared brain would play, is its walk.
14. **Yeak Phnom Da** (យក្សភ្នំដា, Phnom Da, mission 21): done, after the twelve, the giant who
    guards the tower's door, woken by the flood. He wades beside the causeway the hero fights on
    (`wades`: he stands on the hero's own floor line in the simulation and is drawn behind the road,
    cut off by it or by the water, so every blow lands on what is seen), and nothing throws him about.
    He rises out of the flood streaming water, roars once (the kit's `greeting`), keeps his club's
    length away (`slither`) and takes a moment to come round (`turns`). Up close a **Club Sweep** at
    chest height (`sheltered`: a stone between them stops it and ends its red lane; or jump it, dash
    under it, stand out of its reach), a **Club Slam**, a ring of water running out both ways from
    the club's head, or a **Flood Stamp**, which he uses from further off too: three spouts burst up
    where rings boil, one after another. From further off a **Flood Wave** down the causeway (jump
    it; a stone breaks it, and so do the tower's steps, which no ring climbs either) and a **Block
    Throw**: a laterite block comes down where its shadow gathers and stands for 15 seconds as a step
    and a shelter. At half health **High Water**: he strikes the flood, it rises to the ankles (the
    zone's `flood.turned`) and drift crosses the causeway; his waves come in pairs. His ultimate, the
    **Churning of the Flood**, is three slams with a wave each way from every one and room for a jump
    between, and leaves him spent. Beaten he is not killed (`yields`): he lets the club's head sink,
    bows, wades off under the flood, climbs his empty pedestal beside the door (the zone's
    `pedestal`) in gold light, which hides that he is smaller there, is himself on it for a moment,
    and gold runs over him and leaves him stone. His sheet is twenty ChatGPT poses cut to
    game pixels by `concepts/stages/phnom-da/scripts/pd_yeak.py`, the frames between them whole-pixel
    shifts; his water, light and block strips are drawn by `pd_yeak_fx.py` in the flood's colours.
15. **Lion Pair** (Singha, Sambor Prei Kuk, mission 22): done, after the twelve, the two stone
    lions of the terrace, two bodies with one health (`twin`, `src/sim/bosses/pair.js`). Above half
    health one is stone, and blows ring off it, while the other fights; below half both are awake,
    and never wind up at one hero at once but in what they do together (`pair-director.js`). Each has
    a **Stone Paw**, a **Temple Slam** and a **Stone Pounce** from afar. The Roarer walks at the hero
    and never steps back, and sends a **Lion Roar** along the floor (jump it, or stand behind a
    pier). The Watcher paces at the edge of its pounce and leaps to the gateway's lintel
    (**Watcher**), to come down on the hero in a **Lintel Drop**, its shadow on the floor first.
    Below half health the Roarer opens with a **Waking Roar** and its slam becomes a **Root Slam**,
    which wakes the fig tree's roots under the flags. Below 40% comes the ultimate, the **Trial of
    the Stair**: both roar and leap three times over. Two piers on shores can be brought down on
    them. Beaten they are not broken (`rests`): both walk home, leap onto their plinths and turn to
    stone (`pair-home.js`). Their sheets are made by
    `concepts/stages/sambor-prei-kuk/scripts/sp_lions.py`.
16. **The Ap** (អាប, Beng Mealea): done. A ghost's head and hair afloat in a pale
    light, her own sheet hung by the middle of her face
    (`concepts/stages/beng-mealea/notes/ap-sheet.md`). She `floats`: no ground, wall or step holds her
    (`sim/bosses/ap-flight.js`), nothing throws her down, and a heavy blow only sends her swinging
    back like a lantern. She `fightsAlone` (calls nobody), is `hushed` (glass and breath in place of a
    voice) and `comesLate` (her name and her health show once she has come down out of the trees).
    Her brain is her own (`sim/brains/enemy/ap.js`): a rest adrift, a glide to where the next move
    starts, the move, in an order that can be learnt and never by chance. Her marks are her own light
    and never red (`ownTells`). The **Swoop** marks its way and goes along the ground at head height;
    thorns anywhere between her and the hero catch her, and she hangs on them for three seconds, every
    blow double, till they have cost her 7% of her health. She looks for the side the hero is
    open on, so he has to jump a thicket (trodden low in her court) to have it between them. The
    **Hair Lash** sweeps the court at a hero's waist, as far as the first pillar; the **Wisps** burst
    where they land; **Lights Out** closes a ring on the spot she kindles at; the **Stone Fall** lifts
    three stones and drops them on their shadows. Below 40% come the **False Lights**: five circle the
    hero and four are false; hers has a ribbon, and the fireflies keep away from it. From the ground a
    blow finds only her hair while she is high, and counts half. Beaten, she is not knocked out: her
    light shrinks to a warm bead and goes home to the lamp over the gate (`sim/bosses/ap-end.js`).
17. **False Naga** (Neak Pean, mission 24): done, a machine from another world that sank into the deepest pool,
    took the shape of the island's two stone serpents and holds back its healing water. It is never
    on the paving: it stands in the pools behind it (`inPools`, `sim/bosses/false-naga-*.js`), at its
    left, its right or its middle, and goes from one to the next as a long dark shape with one
    burning eye, rings over it, the tell of everything it does. Up close its neck winds back, holds
    and bites (`falseNagaBite`). Its three tail blades stand up in a bow over its hood, come down on
    the stones and send a low wave their whole length, both ways from the middle (`bladeTail`: jump
    it, or stand on a pedestal's slab); then it has overheated (`overheats`) and lays its neck on the
    kerb with its vents open, where every blow counts double, and struck down there it blows the
    vents (`ventsBlow`: step back as they hiss). At any other time its plates turn part of a blow
    aside (`shedsBlows`). It spits three hot shots with room to stand between them (`hotShots`),
    signals for a pair of drones that skim across at knee height (`droneCall`), and after the dark
    shape has gone round once leaps the paving from pool to pool, its shadow running ahead of it and
    only the ends of the arc striking (`leapCall`). At 60% its drones carry off the two slabs
    (`slabsGo`), drones come from both ends and it leaps there and back. At 30% it overloads
    (`overload`): it stands up to its full height in the middle and water rises in four rounds of
    columns, two of every six slots dry and the dry ones moving on by one; then it is burnt out. It
    breaks (`yields`, `false-naga-end.js`): it jolts, its lights go out one by one, its neck falls
    over the kerb and lies there, it slides under, and the water it held back rises clear and brings
    up the two slabs as a way to the door, and the chest. Its sheet has 560×500 frames at `density`
    1.5, packed in bands, cut by `np_false_naga.py` from ChatGPT's paintings into one palette;
    the part of the coil under the paving's row is drawn too, as the pools' clear water shows it.
18. **Krut** (គ្រុឌ, Preah Khan of Kampong Svay, mission 25): done, after the twelve, the guardian
    of the temple's walls, pried out by the raiders and awake; he fights from the air, and is
    calmed, not killed. A `soar`er, he holds a row of his own over the hero's reach (`hover`: no
    gravity, and his armor still holds), drifts from spot to spot round them and never stands. A
    blow of 13 or more, or one that launches, brings him down on a knee (`kneels`), open for three
    quarters of a second; then he takes wing, armored, to well away from the hero, so nobody can
    hold him on the floor. Up close he dips and beats a wing across the hero (**Wing Blow**),
    armored too: get out from under it. His skills: a **Swoop**, his shadow running the whole floor
    half a second before him in place of the red lane (jump it, or stand behind a stone: he lifts
    over it); a **Stoop**, up out of sight, a shadow that draws in under the hero from wide to small
    and lies still for half a second, the drop with a ring of dust and a short shockwave, then two
    seconds on the ground with his wings spread, `exposed`: the opening; **Feather Blades**, a fan
    of three that stand upright in the paving for some seconds, in a walker's way, and that a blow
    sends back at him from the air or the floor, hard enough to bring him down from anywhere; a
    **Wing Storm**, rearing back at the far end and then a gale away from him for three seconds with
    two dust devils in it; and a rest on a **Perch**, a low one a jumping blow reaches or a high one
    where nothing does but his own feather, thrown from up there. Phase two: the dust takes both
    ends of the screen; he goes **into the storm**, two gold glints kindle at the end he will come
    out of (on a road without the dust his shadow runs ahead of him instead), and he swoops out of
    it twice. His ultimate, the **Storm of Feathers**: from the middle of the screen he shakes his
    feathers over the whole floor in five ranks, each marked first and about half a step from the
    last, no spot missed by all of them, then comes down spent, `exposed`. Beaten, he glides to the
    middle of the court, folds his wings, looks at the hero, bows, walks to his empty niche, steps
    up into it, raises his arms to the cornice and is stone. His perches, niche and the stones to
    stand behind are the zone's (`perches`, `niche`, `shelters`); a road with none gives him places
    on the screen instead.
19. **Hive Titan** (Banteay Chhmar): done, a machine from beyond the sky that has bitten the sun: a
    head behind the terrace and two claws over it on thrusters (`apart`). It never walks and is
    always in a move of its own (`sim/bosses/hive-titan/`), each kind once before any comes again:
    a claw comes down where its shadow lies and sends low waves, a claw rakes the floor, both close
    on the middle, the head pulls everything into its jaw and bites, it spits black suns. A claw
    that has struck lies open and takes double; otherwise a blow counts half. A gong that glints,
    struck, stuns it. At half strength it roars and joins two moves; below 35% rings of gold close
    on the terrace, each open on one side. Beaten, it gives the sun back and bursts.
20. **Gravity Warden** (Phnom Banan): done, a floating machine from beyond the sky with two hammer arms
    and a ball of amber force. A blow counts half while its chest is closed and double while it is
    open (`sim/bosses/gravity-warden/`). A hammer falls on a marked place and sends one low wave; both
    fall and four stones come down on marked spots; an arm sweeps the court at waist height; the ball
    flies slowly to the hero, and struck, flies back and burns its owner out; the open chest pulls
    everyone in before a ring bursts. After every third move it is burnt out and soft. At half
    strength it is faster; below 35% it takes the weight from everyone, and the weight comes back
    three times with marked columns of stone.
21. **Signal Tyrant** (Banteay Srei at dawn): done, an armoured warrior from another star whose ship
    lies under the temple (`sim/bosses/signal-tyrant/`). A blow counts 0.4 while his helmet is shut
    and double while it is open. He shoots a bolt along the floor, rakes with his claw, leaps onto
    a mark that follows the hero, calls columns of light onto marked spots, and sends blue threads
    to a stone keeper, from whose foot low waves run: the bright knot in the threads, struck, snaps
    them and lays him open. The slab over the dig tips under his leap, and he falls open. The dig
    is a shelter that fills with light when a hero stays in it. After every third move he is burnt
    out and soft. At half strength he is faster and shoots twice; below 35% comes the **Full
    Signal**, three rows of columns with the gap in another place each time. No stone of the temple
    is struck or broken. Beaten, his lamps go dark, and then his ship's. Over the dig every hero's
    ultimate runs on the slab (`terrain.paved`).
22. **Pressure King** (the Tonle Sap): done, a diving machine from another world with a small pilot behind
    its round window. A blow counts half while the window is shut and double while it is open
    (`sim/bosses/pressure-king/`). It walks between three places and strikes from them, each kind once
    before any comes again: a harpoon flies low on its cable, the claw falls on a mark and sends a wave
    each way, it runs the whole floor and sticks fast with its window open, three depth bombs fall on
    marks and one struck flies back into the window, the joints of the floor blow steam one after
    another. Under half strength it is faster and throws two harpoons; below 35% the lake comes over
    the floor and lightning strikes it three times, which only the two ledges are out of, and where
    there is no ledge it never does so. Beaten, it sits down dark and the pilot flies off in a bubble.
