# The Prism Hunter, the boss of Phnom Kulen

The user said "Yes, build it" to the first screen on 2027-01-02 and named no other letter, so design B goes ahead. He is
an alien hunter who has slept in his broken ship on the open crown of the mountain. Pure science fiction: nothing
cultural on him, no god, no demon. Plates like pale old stone, dark brown sinews, light lines of pale yellow, a long
lance that is his right arm, and three mirror plates that float beside him. He stands about 104 high (the hero is 26 by 37).

Paintings: `chatgpt/boss/hunter-1-stand.png` to `hunter-8-hurt-end.png` (two poses each) and `hunter-things.png`.
In all of them he looks to the left.

## Where

The Open Crown: one level floor, a ledge on each side a jump high (48), the sleeping ship behind, dusk.

## The fight: read the sign, find the gap, strike

His light always runs along a thin line that shows first. Closed, a blow counts 0.4; while he kneels, his core open, double.
Every sign lasts 30 ticks or more, every move has one clear way out and a pause after it.

| Move                                 | Sign, then the blow                                                                                                                                                                                                                 | Way out                                                                                                                                             |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lance Thrust                         | he crouches, the lance goes back, a mark along the floor as long as its reach (38); he lunges 56 and thrusts. At a hero on a ledge he thrusts high, along a thin line in the air                                                    | step out of the mark, jump over the lance, or run past him once he no longer turns; from the high one drop to the floor                             |
| Low Beam                             | he hops to the far side of the floor, the lance folds open, two mirrors send a thin line down to shin height (40); one beam along the whole floor                                                                                   | jump it, or stand on a ledge                                                                                                                        |
| Mirror Shot                          | he hops to the far side, the mirrors fly to three places, by turns low and high, thin lines join lance, mirrors and floor (38); the beam runs along them                                                                            | stand in a gap; **or strike a low mirror (splinters of light point at it) before he fires: it cracks, the beam comes back, he loses 30 and kneels** |
| Hunter's Leap                        | he crouches, a mark follows the hero and locks 26 before he lands (72 in all); he lands lance first, a low wave of dust runs both ways                                                                                              | leave the mark, jump the wave                                                                                                                       |
| Star Darts                           | the free arm goes up, six small darts hang in the air over marked places (46), they fall one after another from his side                                                                                                            | stand between two marks, or under a ledge; a dart struck in its fall is gone                                                                        |
| Prism Cage, his ultimate, under 35 % | the dusk goes dim, crystal opens behind his back (98); three times the floor cracks (62), crystals break out of it one after the other, outward from him, and then they burst; with a gap for each hero, in another place each time | go to the gap; then he kneels for long                                                                                                              |

- After every third move he kneels to cool down: core open.
- The first two of a fight are Lance Thrust and Low Beam. Each of the five comes once before any comes again.
- Under half strength his mirrors shake and one cracks; everything is 1.15 times as fast, and the Low Beam is two: low, then
  at the height of his lance (stay on the floor).
- He never pushes a hero off the screen, and no two blows come so close that both cannot be avoided.
- Two heroes: he looks at the nearer one, the leap goes to the other. He has 1.6 times the health.

What changed from the first plan, each for playing:

- He is too tall to be jumped over (104, a jump is 53), so the way past him is over the lance or through to his back.
- He hops to the side away from the hero before he shoots, so the whole floor lies before his lance. The hop hurts nobody.
- Out of the thrust's reach a ledge is no safe place for good: the high thrust, the leap, the second beam, the darts and the
  cage all reach it. The low beam does not.
- The dusk is dimmed by the game's own rule for a boss's ultimate.

## Coming and going

- He comes: he sits folded and asleep before the ship, moss on him, until a hero is within 236. The lights of the ship go on,
  light runs to him along the floor, he lifts his head with his eyes lit. He stands, dust and moss fall, the three mirrors rise
  out of the ground to his side. His name. (The eyes are lit all at once: three of them show in the paintings, and nothing is
  drawn on him.)
- He goes: the mirrors crack and fall one by one; he falls on both knees, three plates come off. The ship's lights go out for
  good, the first stars come out. The gate at the far side is the zone's.

## For the last zone

- `bossWaitsAt` in the zone's spec puts him before the ship, asleep, before the heroes get there (about 120 from the right end
  of the floor). Without it he comes to that place by himself.
- The scene reads `game.boss.duel?.shipLight` (0 dark, 1 all lamps lit) and `game.boss.duel?.stars` (0 none, 1 all out).
- The floor is level and at least 384 wide. The ledges are read from the terrain: any surface more than 24 over his floor.
- His Khmer name is អ្នកប្រមាញ់កែវ for now; the owner checks it.

## Rules

- His poses are plain cuts of ChatGPT's paintings on the game's pixels through Pixelize, all on one sheet, at most 32
  colours. Nobody draws on him. He is never scaled or turned in the game.
- His light and his crystal are painted by ChatGPT (`chatgpt/orders_3.py`), cut and put through Pixelize on one sheet of 30
  colours by `scripts/pk_hunter_crystal.py`. Code draws none of it: no lines, no rings, no stars. Two tries before it, lines
  drawn in code and light from the VFX studio, were not good enough for the user.
- Its colours are those of his evening (`scripts/pk_hunter_tones.py`): the slate blue of the ship and the mauve of the low
  sky in the glass, and pale gold only where his light is. Orange crystal looked as if it came from another game.
- Before every blow on the floor, the floor cracks there: one sign for the lance, the leap, the darts and the cage.
- A beam is torn, and runs on the way its light goes. It bursts at the lance, breaks in each mirror and splashes up from
  the floor. What is as large as he is stands behind him, so he is never hidden.
- A beam looks wider than it strikes, so a hero whom its edge touches is not hurt.
- The mirrors beside him are cut once from the first painting and hang where they are painted in each pose, so they can bob,
  shake, fly off and come back. Mirrors that fly are the upright ones of `hunter-things.png`.
