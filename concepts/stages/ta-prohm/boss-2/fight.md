# The Siege Brute: the fight

The user said yes to the poses and to this fight on 2027-01-02. Every move has a sign first, one clear way out, and a rest after it.
The times are in `src/data/enemies/siege-brute-beats.js`, the moves in `src/sim/bosses/siege-brute/`.

| Move       | Poses                   | Sign, then the blow                                                         | Way out                             |
| ---------- | ----------------------- | --------------------------------------------------------------------------- | ----------------------------------- |
| Hammer     | fist-up, fist-down      | fist high, a mark on the floor; it falls, one low wave runs along the floor | leave the mark, jump the wave       |
| Gun        | gun-aims, gun-fires     | the barrels wind up; two bursts of three low shots, three when he is angry  | jump each burst                     |
| Charge     | ready, charge, hot      | he crouches, the stacks smoke; he runs the whole floor                      | jump over him; he is tired after it |
| Tank bombs | tank                    | the tank tips up; three burning bombs fall on marked spots, five when angry | stand between the marks             |
| Crush      | ready, falls, fist-down | he leaps up, his mark follows the hero and stops; he falls, two waves run   | leave the mark, jump the wave       |
| Overheated | hot                     | after three moves he kneels, and his belly stands open                      | the time to strike, for more damage |

At half health he roars and is faster. Under 30 of 100 he does all of it at once, one time: roar, two crushes, five bombs, and then he
overheats. Beaten, he kneels, his lamps go out from the tank down, and he falls.

## Seen in the boss lab, 2027-01-02

The lab (`dev/boss-lab/`) shows every move, case and picture frame by frame. Mended: with two heroes his leap came down between
them; beaten high in the air he was on the floor one frame later. Open, for the user to say:

- A hero on the big pot is safe from the gun (`gun-pot`).
- After a charge he kneels over the hero he ran over (`charge-hits`, frame 100).
