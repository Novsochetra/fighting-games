motion 6.5 drawing 7 effects 7.5 readability 7 play 7.5 setting 7.5
BEST The figure itself: it is the snake of alien-b.png, a plain cut of the paintings, bone plates over dark metal with orange seams. It reads as old bone and metal, not plastic, and it frightens. Keep the wake (hood shut, the eye lights, the hood snaps open). Keep the temple losing its gold as the machine comes and getting it back when it dies; that also lifts the bone head off the background. Keep the signal hood with burning spirals, the tail bowed over the hood with its painted wave, the light climbing the throat before each hot shot, the overheated rest with open orange vents and a plume of steam, the night-blue overload with the orange fan and the dry stones lit, and the coil standing in clear water behind the lily. The fight has a shape and feels like a machine: it signals, strikes, overheats, shuts and sinks, wakes again, breaks the slabs at about 60% life and overloads at about 30%.

Limits of this judgement: filmed from the running game at port 9085, one natural fight by a bot that was kept alive, plus single moves that I set off by script. Sound was muted, two players were not tried, and nobody played it by hand, so the fairness of the damage is judged by eye only.
TOEIGHT MOTION (6.5): a leap that leaves one pool and enters one pool (new painting x-leap-f, with the open orders snake-x-leap-d and snake-x-leap-e); no mirror flip in the middle of the death; the skipped tail drawing put back; the held poses of the death broken up. The in-between drawings of the bite are already ordered (snake-x-between.md) and cost no marks.

DRAWING (7): measured on the frames, one pixel of the snake is a whole 2x2 block of the 768x432 picture. That is the same as most of the scenery, but the hero and the other bosses' sheets (density 1.5) are twice as fine. The hood spirals, the round eye, the teeth and the plate signs of the painting are lost in that shrinking. Recut from the same paintings at density 1.5. Also no orange line round the drones and no grey recolour of the dead body.

EFFECTS (7.5): the end needs a real breaking and a real sinking: plates, cables and sparks from a painting, a big swell and bubbles. Now it is a few single-pixel sparks and a little foam. The steam after the first plume must keep its body.

READABILITY (7): the shape swimming before the leap must stay above the life bar; the head at rest must never lie behind the carved slab; the dead head must not be grey on grey stone.

PLAY (7.5): the opening at rest must be visible at every place, the leap's warning must be seen, and the bite must land with the jaw also when the hero stands close. Then have a person play it by hand, since a bot cannot tell whether it is fair.

SETTING (7.5): the snake must never grow out of the stone walk and the gate's steps, and its coil under the arch needs the lake's own shades and a broken water line.
OWNER: This boss is so cool bro, it really look like a alien machine, I love when the temple lose the gold.
OWNER: But why the pixel is so big and the sign on the body and the eye is gone, make it sharp same like the picture and same like the other boss.
OWNER: When it jump it come out from the door not from the water and the tail is cut off, fix it.
CODE: assets/sprites/enemies/falseNaga.png: a real cut of the paintings, but too coarse beside the fighters. Each of its pixels is a 2x2 block of the picture (density 0.75), while the hero and the other bosses are twice as fine. Spirals, eye, teeth and plate signs are lost in the shrinking.
CODE: assets/sprites/enemies/falseNaga.png, strip leap, at the right pool: the rear grows out of the walk and the gate's steps (x 540-630, y 272-308), and the tail ends on a straight upright edge at the gate's pillar (x about 650, y 190-255).
CODE: assets/sprites/enemies/falseNaga.png, strip leap, the landing: the painted bow sinks flat like a plank through paving, slab and lily (drawings already ordered in snake-x-leap-d.md and snake-x-leap-e.md).
CODE: assets/sprites/lake/np-false-naga.png with src/render/fx/false-naga-drone.js: an orange line is drawn round each drone by code while it crosses the boss.
CODE: assets/sprites/enemies/falseNaga.png with src/render/fighters/false-naga-under-water.js and false-naga-under-arch.js: the coil under the arch is a flat pale grey-blue bowl with a ruler-straight turquoise line at y about 335 (x 215-327).
CODE: assets/sprites/enemies/falseNaga.png with src/render/fighters/false-naga-cold.js: the dead body is recoloured grey by code.
CODE: The sparks of the end: 4 to 6 single pixels, no painting behind them.
CODE: The steam after the first plume at the rest: thin S-shaped worms instead of a cloud.
CODE: The blue dragonfly that stands still before the tail's hub (x 480-512, y 280-292): it looks like stray pixels on the boss.
1 [high] Zone 5, whole fight, for example the standing snake at x 400-540, y 80-310
FAULT The snake is cut at half the fineness of the hero and of the other bosses. Measured on the frames: every pixel of it is a whole 2x2 block of the 768x432 picture, while the hero has single pixels. The idle figure in the painting is about 127x182 of its own pixels, in the game 86x122. The hood spirals became grey blobs, the round eye a notched red square, teeth and pincers are lumps, and the signs on the plates are crumbs that change from drawing to drawing (one plate at x 455, y 230 reads as a smiley). This owner hates lost pixels and compares with the picture he chose.
FIX Recut every strip from the same x-_.png paintings at density 1.5, like HUGE_BOSS, TIGER_BOSS and LONG_BOSS: the idle figure about 172x244 sheet px, same size and same points in world px, whole colours, nothing redrawn. Cut x-idle.png first and look at it beside the hero before the rest is done. Check eye ring, spirals and plate signs on every frame. It is four times the pixels, so trim the frames and watch the sheet's memory limit.
2 [high] Zone 5, leap out of the right pool (leap set off by script, t482-496): x 540-650, y 190-308
FAULT The rear half of the snake grows out of the stone walk and the gate's steps, not out of the pool, which is only x 400-540. A moment later its tail ends on a straight upright edge at the gate's pillar. It looks as if it comes out of the door and is cut off. The open orders leap-d and leap-e do not cure this. He hates cut things most of all.
FIX New painting x-leap-f.png, portrait 1024x1536, two whole figures side by side, both facing right, each at most 430 px wide (70 game px) and about 1380 px long, 6.2 px to a game px, light from the upper left, flat #FF00FF behind, no water. It must match the upper figure of x-leap-a.png and alien-b.png. Figure 1: body almost straight upright like a post, head and folded hood pointing steeply to the upper right, arms folded, tail blades lowest, straight below. Figure 2: head and neck tip over to the right at the top like a walking stick, the body still upright below. Until it is there, start this leap only from the middle or left place, where the paving hides the body.
3 [middle] Zone 5, warning of the leap (t361-462): the shape at y 345-415, life bar at x 75-695, y 385-424
FAULT For about 100 ticks nothing stands over the water. The only warning is the dark shape with the orange eye, and it swims low, for much of the way half under the boss's own life bar. The player loses the boss and does not see where it will come out.
FIX Raise its swimming line by 10-12 game px so that back and eye stay above y 380 all the way, and let the life bar fade to about a third while the boss is under water.
4 [middle] Zone 5, rest at the right place while the slabs still stand (natural fight, t636-756): slab at x 345-400, y 240-272
FAULT The head lies behind the carved slab and only the snout shows at about x 327, y 258. This is the moment that says strike here, and the target is hidden. The hero, black and green, is also hard to find before the dark neck and open vents at t720-756.
FIX While the slabs stand, let it overheat only at the middle or the left place. The right place becomes a rest place after the slabs are gone, at about 60% life.
5 [middle] Zone 5, landing of the leap (t514-528): x 100-560, y 230-330
FAULT The painted bow sinks flat like a plank through paving, slab and lily, with its head in the left pool and its tail in the right pool at once. The missing drawings are already ordered in snake-x-leap-d.md and snake-x-leap-e.md, so no marks are taken off for them.
FIX When those paintings are cut in, make the path follow the head: the whole body goes down one after another into one pool mouth, at the place where the head went in, with w-gush.png there and nothing sinking through the paving or the slab.
6 [middle] Zone 5, the death (staged t346-349, natural fight t3264-3288): the whole figure
FAULT The snake mirrors from one side to the other in a single tick in the middle of its last throes. It looks like a mistake, not like a dying machine.
FIX Choose its facing at the last blow and keep it to the end. If it must turn, turn through the bowed head with the shut hood (x-call.png figure 1 or x-rise.png figure 2) for 4 ticks.
7 [middle] Zone 5, the end (staged t358-592): figure at x 170-330, y 100-280
FAULT The death of the biggest machine in the mission is quiet and stiff. One broken drawing stands for about 78 ticks, then come holds of about 36 and 75 ticks with 4 to 6 single-pixel sparks, and it sinks in about 18 ticks with a little foam.
FIX Shorten the holds and jolt between the two figures of x-end-a.png. As it goes under, use w-swell-b.png, w-gush.png and w-column.png. New painting x-burst.png: six frames in one row of an electric break, white-orange sparks, torn dark cables and bone plates flying outward, each about 60x60 game px, hard-edged pixels, light from the upper left, flat #FF00FF behind, colours of x-shot.png and plates like those of alien-b.png.
8 [middle] Zone 5, the dead snake (staged t451-505): head at x 300-325, y 160-240
FAULT The body is recoloured grey by code. Its head then has the same grey as the stone naga and the stairs behind it and is lost, just when the player looks at what he has beaten. Plates and hood that grow back as it falls are cured by the taken order snake-x-end-c.md, so no marks are taken off for that.
FIX Leave the bone exactly as painted and let only the lights go out, by using the drawings with dark eyes and seams (x-end-a.png, x-end-b.png and the coming x-end-c). Take the grey tint of false-naga-cold.js away.
9 [middle] Zone 5, bite with the hero close (B films and D/b55, D/b70, t365-379): hero at x 325-370, y 210-275
FAULT When the hero stands 55 to 70 game px from the snake, he is hit while the open jaw is already past him. He stands under the throat, and the jaw then snaps shut on the far side of him. At 80 game px the bite looks right. A hit that does not come from the teeth feels unfair.
FIX Let the blow fall on the tick of the snap, with x-bite.png figure 3, the skull down at chest height. When the hero is closer than about 75 game px, let the snake draw its place back before it strikes, so that the jaw closes on him.
10 [low] Zone 5, the bite's wind-up and its way back (t335-339 and t395-397)
FAULT The head drops about 110 px in one drawing at the start of the wind-up, and on the way back the hood flares bright orange for 4 ticks because a drawing of the overload is used as an in-between. Cured by the open order snake-x-between.md, so no marks are taken off.
FIX When snake-x-between is painted, use its figure 3 in the wind-up as well, played backwards, and take the overload drawing (strip over, frame 2) out of the way back.
11 [middle] Zone 5, the drones crossing the boss (B/dronesR t471-507): x 380-520, y 235-330
FAULT While they cross before the snake, an orange line is drawn round each drone by code. It breaks the rule that nothing is drawn on what the boss throws, and it makes painted things look like stickers.
FIX Take the outline out of false-naga-drone.js. Let the drones pass behind the body, or let their last hop dive into the water before they reach it.
12 [low] Zone 5, the coil under the arch and under water: x 215-327, y 300-340
FAULT The coil is a flat pale grey-blue bowl with one ruler-straight turquoise line at y about 335, a patch of one single colour at about x 260, y 320, and yellow water dashes over it. It looks like a dish set under the bridge, not a machine lying in the dark lake.
FIX Keep the painted shades of the coil and lay a darker, deep jade over them instead of one flat tint. Break the straight line with the lake's own ripple pieces, and keep the yellow glitter away from it.
13 [low] Zone 5, the tail going back after the blow (t409-411)
FAULT The tail jumps from the high bow to the low pose in one step. The drawing between them, strip slap frame 1, is on the sheet and is skipped.
FIX In the bladeTail timeline show slap frame 1 at tick 79 and frame 0 at tick 82.
14 [low] Zone 5, small things: dragonfly at x 480-512, y 280-292; foam at x 345-400, y 236; steam over the resting neck
FAULT A blue dragonfly stands still before the tail's hub through the fight and looks like stray pixels on the boss. White foam marks lie on top of the carved slab. After the first plume the steam is only thin S-shaped worms.
FIX Let the dragonfly (air-dragonfly-blue-_.png) fly off with the egrets when the machine wakes. Keep foam to water and to the paving's edge, never on the slab. Hold the full plume longer and let it end in its widest painted frame instead of the thin ones.
