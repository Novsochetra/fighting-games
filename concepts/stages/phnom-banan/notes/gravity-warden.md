# The Gravity Warden, the boss of Phnom Banan

The user picked him on 2026-12-28 (design C). A machine from beyond the sky, pure science fiction: no Khmer
sign, no temple shape, no animal on him. He came down on the hill for its weight: he pulls stone out of the
ground with a ball of amber force. The bats fled from him; that is the stream the hero saw all day.

He floats. One body with two great hammer arms and two small arms that hold the ball. Broken metal rings
turn round his waist all the time, some behind him and some before, and the light in them tells his mood:
slow when he rests, fast before a blow, falling to the floor when he is burnt out.

## Art

| Strip      | Frames from `chatgpt/boss/` | Use                                   |
| ---------- | --------------------------- | ------------------------------------- |
| `idle` 2   | 1 left, 1 right             | rest; he also bobs 2 px, whole pixels |
| `walk` 2   | the same                    | he glides, leaning by his bob         |
| `hammer` 5 | 1L, 9L, 2L, 9R, 2R          | Hammer Fall                           |
| `twin` 5   | 1L, 10L, 3L, 10R, 3R        | Twin Fall                             |
| `sweep` 3  | 4L, 11L, 4R                 | Long Sweep                            |
| `throw` 3  | 11R, 5L, 5R                 | Falling Sun                           |
| `pull` 2   | 12L, 6L                     | Pull, and Zero Weight                 |
| `rest` 2   | 6R, 12R                     | burnt out, then rising                |
| `hurt` 1   | 7L                          | struck                                |
| `ko` 3     | 7L, 6R, 7R                  | the end                               |

The script is `scripts/pb_warden_sheet.py`. Effects are in `assets/sprites/fx/warden*.png`.

## The fight: read the sign, find the gap, strike

One screen, a sunken court with a landing at each end, fire bowls. He is hard to hurt (a blow counts half)
while his chest is closed and soft (a blow counts double) while it is open. Every move has a clear sign of at
least 30 ticks, one clear way out, and a pause after it in which he can be struck.

| Move                                                    | Sign, then the blow                                                                                                                                                                                                           | Way out                                                                                                                            |
| ------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Hammer Fall                                             | the back arm rises, its lamp burns, a ring of light marks the floor (40); it falls on the hero's place as it was 12 ticks before; one shock wave runs from it, low, the way he faces                                          | step off the mark, jump the wave                                                                                                   |
| Twin Fall                                               | both arms over his head (46); both strike before him; a wave each way, and four stones jump out of the floor and fall again on marked spots                                                                                   | jump the wave, stand between the marks                                                                                             |
| Long Sweep                                              | the arm goes far behind him (30), a thin line of light at waist height shows how far it reaches; he glides forward as he sweeps                                                                                               | jump over it, or stand behind him                                                                                                  |
| Falling Sun                                             | the ball grows over his head (44), then flies slowly in a high arc to where the hero stands and bursts in a ring                                                                                                              | step away; **or strike the ball: it flies back into his chest and burns him out at once**                                          |
| Pull                                                    | his chest opens and all loose things, coins and heroes too, are drawn to him for 130 ticks; at the end a ring bursts round him                                                                                                | he is soft now: run in and strike, but be out of reach before the ring (his eyes blink three times first), or run against the pull |
| Zero Weight, his ultimate, under 35 %, every 1700 ticks | rings spin to a blur, the screen's light goes amber (80); everyone weighs a third for 300 ticks: jumps are high and slow, stones hang in the air; then weight comes back three times, each time marked columns of stones fall | in the air you see the marks on the floor: come down on a clear one                                                                |

- After every third move he is **Burnt Out** (110 ticks): he sinks, lamps dull orange, rings on the floor. Soft.
- Each of the five comes once before any comes again; the first two of a fight are Hammer Fall and Long Sweep.
- Under half strength: one roar of light, then everything is 1.15 times as fast, Hammer Fall comes twice in a
  row, and the ball leaves two small ones where it bursts.
- He never pushes a hero off the screen, and no two blows come so close that both cannot be avoided.
- Two heroes: he looks at the nearer one, the ball goes to the other.
- The bats' dark wind does not blow in this fight, one danger at a time. The bats stay far off in the sky.

## Coming and going

- He comes: the fire bowls bend toward the middle; the ring pieces fly up from behind the wall and circle an
  empty place; he comes down through them from the sky; his eyes light one after another; his name.
- He goes: struck, rings fall one by one, lamps go out from the hammers to the eyes, he drops on his chest and
  the floor shakes; the last light, the ball, rolls free, rises and goes out like a star. The fires burn
  upright again, the bats come home over the towers, the gate's lamp is lit (that light is already made).

## Rules

- Pixel art only: no smooth glow, no gradient made by code, no scaling of his sheet, whole-pixel places.
- Colours: his own set (`palettes/warden.txt`) and `src/art/warden-colors.js` for what code paints.
- Nothing of the temple breaks. His blows strike paving; stones that rise are loose rubble.
