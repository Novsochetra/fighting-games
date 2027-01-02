# Painted ground: the prompt for the next mission

The short way to ask for it:

> Make the ground in Kulen mode. You pick the material for each zone.

"Kulen mode" is the way Phnom Kulen's ground is made: whole pictures, no tiles, an invisible block to
walk on. It is not its rock look. Claude picks the material that fits the place of each zone (temple
bricks, wood, sand, mud, metal, rock) and shows it before it paints the whole zone.

Copy the text in the box into a new session. Change only the two lines in `[ ]`.

```text
Build the ground of a new Steel & Dust 2 mission as WHOLE PAINTINGS, not as tiles.

Mission: [name, file number]
Zones: [names, and how many screens each]
Material of each zone's ground: you pick what fits the place, and show me first.

Read first: concepts/stages/painted-ground-prompt.md, concepts/stages/art-checklist.md.

The rule: never build a floor, a roof or a tunnel wall from rows of tiles. Ask ChatGPT for one whole
painting of the zone's own material for each screen. Put an invisible block on it, so the hero can walk.

Work one zone at a time, in this order:
1. Design the walk lines of the zone: each floor, step, roof and ledge, in columns and rows.
2. Order the ONE BIG THING of the zone first (a pillar, a statue, a tower). It sets the material, the light and
   the size of the shapes.
3. Draw a flat shape guide for each screen from the walk lines. Order the floor and the roof from ChatGPT with
   the guide and the big thing as pictures to look at.
4. Put all ground of the zone on one sheet and run Pixelize once, in the tones of the big thing.
5. Lay the zone in Pixelize Scenes, with the hero on every floor. Check it with the list in the file.
6. Show me every screen, before and after. Stop, and wait for my yes.
7. Only then put it in the game, and play it from end to end.

Do not commit or push before I say so.
```

## Why tiles looked wrong

- A row of equal blocks lay on flat dark earth, so one saw a line between the two.
- The blocks had another colour and another light than the big pillar beside them.
- Edge tiles of the roof stood alone, like crumbs.
- Roots and hanging stones had a flat, cut upper end in front of the roof.

## How to order a painting

- One picture is 1536 by 1024. It holds 416 columns of the game (3.69 picture pixels for one game pixel), so a
  screen has 32 columns to spare. The next picture begins 32 columns before the last one ends.
- The guide: dark grey is rock, a light grey band is a walked-on top, magenta is air. The rock's edge lies 4 rows
  over the walk line, so the hero stands inside the lit top and not on its edge.
- Write the height of each floor in picture pixels too. Without the numbers a floor came 30 rows too low.
- Order floor and roof in separate pictures. Together, one of them slips.
- A roof's guide is a soft wave. Boxes in the guide come back as boxes in the rock.
- Say what it must not be: "no row of bricks, no paving slabs side by side, no wall of equal blocks, no straight
  line of stones, never soft, never a wave" (the last two for a slab).
- Say "no white lichen stars": the painter repeats them on every stone.
- A thing that grows out of the rock (a seam, a carving, a spring) belongs in the rock's own painting. Laid over it,
  it looks like a stuck-on box.

## How to put it together

- Cut the magenta, tone floor and big thing the same, the roof darker (about 0.72 of it), then one Pixelize run.
- A thing with a colour of its own (an amber light) gets its own Pixelize run, or the shared colours turn it grey.
- Give each painting of one rock the same mean colour before the run: the painter's second order came out redder.
- Cut the dark band off the upper edge of a roof painting, or it shows as a line along the screen's top.
- Join two pictures inside their 32 shared columns, along the path where both look most alike. Never a straight cut.
- Hanging things (roots, dripstones) go BEHIND the roof, so its edge covers their upper end.
- Where the rock ends in the open (a cave's mouth), it needs an END PIECE, or one sees a straight cut. Give ChatGPT the
  finished rock with a flat grey shape beside it, and say "keep the finished rock and continue it into the grey shape". Painted so,
  it fits to the pixel. Lay it before the neighbour zone's ground.
- The guide that works best holds the finished stones of the zone (the bridge, the boulders) in the game's own colours, with the flat
  grey shape round them. ChatGPT paints over it, so the new rock fits them, and a new zone begins with the last 48 columns of
  the zone before it. Give a good piece of finished ground as the picture to take the rock from.
- Words alone fail: "hard blocks" gave stacked boxes, "pitted" gave moon craters. "The same rock as this picture" gave rock.
- Two finished zones meet in a border picture: both rocks in the guide, about 76 columns of flat grey between them.

## How to put it in the game

`14-phnom-kulen-cave.js` and `phnom-kulen-scene-cave.js` are the model:

- `hollows: painted([[first, last, -32, 648]])` takes every tile of the zone away. The `ground` stays: it is the invisible floor.
- `ceilings([...])` are the invisible roof blocks. Their foot lies a little inside the painted roof, not at its edge.
- The paintings are layers of the scene, `standing(ROCK, { order: 1.01 })`, after all that stands behind the fight.
- Hanging things move from `dress` to the layers, before the rock.
- `phnom-kulen-pictures.test.js` checks that rock is painted under every step.

The scripts that did this for Phnom Kulen zone 3, with its orders and guides, are in
`~/ComfyUI-Shared/painted-ground-sample/` (`scripts/`, `request-*.txt`, `guide-*.png`).

## Before the user sees it

- [ ] The hero's feet stand on the lit top on every floor: not in the air, not in the dark part.
- [ ] No straight line under the floor, and no flat underside of the roof.
- [ ] No seam to see where two pictures meet.
- [ ] Nothing stands on air, and nothing has a cut end.
- [ ] Floor, roof and the big thing look like one rock.
- [ ] The path is the lightest line, and the roof is darker than the floor.
- [ ] The same mark (a star, a hole, a moss spot) does not come back on every stone.
