# Banteay Srei at dawn: direction

What everyone who builds this mission follows. `../banteay-srei/plan.md` is the old draft; where this file differs, this
file wins. Read `../art-checklist.md` before any picture work.

**In one line:** a blue morning on a sugar-palm road, up an old causeway with the sun behind the hero, over a misty moat,
over the wall, down into the small red temple, and there a cold machine from the stars that wakes the stone.

## 1. The user's rules (word for word where quoted)

1. "BOSS: i want futuristic alien scientifiction boss, completely out of current culture."
2. "each assets using in mission ensure to pixelize it using our tools". "DO NOT blinldy use assets directly without turn it
   into real pixel art."
3. Real stone "has joints, holes, cracks, dirt and broken corners". "every stone a different size".
4. "Make each zone easy to read in one second: one big thing to look at, few small things, pale soft far side, bright clear
   path, dark quiet ground, and nothing busy behind the hero."
5. "multiple high complete terrian is highly recommend to ensure from zone to zone doesn't make user bore".
6. "gamplay smooth no lag."
7. "once you done each zone play it yourself identify any problem and fixing it."
8. Per zone: tiles, the user's yes, one decorated screen, the user's yes, the rest, checker, play, mend, show.

## 2. What makes this road its own

- **The dawn climbs with the hero.** The sun rises behind him, off the left edge. Each zone is one step later in the morning.
- **The red temple.** Red-orange carved stone, small and fine. No other mission has a warm red temple in a cold blue morning.
- **One cold light.** All light is warm but one: ice blue. It is the machine's own light. It shines from the eyes of a
  temple guardian that the machine has woken. When a guardian is beaten the blue goes out, he kneels, and he is whole stone.
- **Tight courts.** Low gates, walls behind and before.

## 3. Colour script

| Zone               | Air                                 | Ground                                         | Accent                          | The one big thing        |
| ------------------ | ----------------------------------- | ---------------------------------------------- | ------------------------------- | ------------------------ |
| 1 Sugar-Palm Road  | blue-teal night, one rose-gold band | worn rust slabs on dark clay, sage grass       | lamp amber, the pan's fire      | stilt house, sluice, pan |
| 2 The Causeway     | apricot and pale aqua, sun's edge   | laterite, pale sandstone kerb, dry straw grass | gold rim on posts and pillars   | the ruined gallery, gate |
| 3 The Moat         | clear early gold, pale far trees    | (water) olive-jade, grey bamboo and timber     | white lotus, sun glitter        | the temple over water    |
| hoist ride         | gold to clear morning               | wall of laterite, grey scaffold                | the bell                        | the towers rise          |
| 4 The Courts       | cream morning, soft blue above      | red-orange sandstone, rose-pale top slabs      | first ice blue; candles         | library, low gates       |
| 5 Under the Courts | deep teal-brown, day in thin shafts | dark wet laterite, pale worn slabs             | candles, ice blue cracks, water | the drowned drain hall   |
| 6 Central Platform | pale blue and cream, full light     | the finest red stone                           | ice blue only                   | three towers, the boss   |

Shade is deep umber or deep teal-brown. Never plum, never purple, never pure black, never bright emerald (the hero's own).
Many paintings have a very dark plum-red shade (`#2a0a14`): turn it to umber (`#2c1a14`) or teal-brown before Pixelize.

**Light** comes from the left and upper left, in every painting and every scene. Shadows fall to the right.

**Depth:** far = pale, flat, near the sky's colour. Middle = clear, half as strong. Path = the brightest line and the most
contrast. Ground under the path = dark and quiet. Front pieces = few, dark, soft, in the lower corners.

## 4. Names

- Mission file number **28** (27 is Banteay Chhmar). Files `28-banteay-srei-dawn*.js`, last in `MISSION_SPECS`.
- Theme, backdrop id and mission key `banteaySreiDawn`; constant `BANTEAY_SREI_DAWN`; shown name `Banteay Srei`.
- Mission 20 (`banteaySrei`, `bz-`, `bs-`) is another mission. Never touch its files.
- Pieces, kits and decks begin with `sd-`. Art: `assets/backdrops/banteay-srei-dawn/`.
- Find the mission by its theme, never by a number.

## 5. Zones

A screen is 24 blocks of 16 (384 wide, 216 high). The hero jumps 56, crosses a gap of 2 blocks with ease and 3 at most,
walks up steps of 8. Fight floors are 7 to 13 level blocks. No level run is longer than 13 blocks. No ladders.
Each screen has three ground heights or more, one hollow, arch or overhang, one big thing, and a calm place beside it.

1. **Sugar-Palm Road** (3 screens). An old raised road between flooded rice fields. Fights under a stilt house; the brick
   culvert under the road (a second, lower way, ankle-deep water, a lamp); the sluice; the sugar camp on a high bank; the
   raiders' stone yard; a palm-trunk bridge over the stream, or stepping stones under it.
2. **The Causeway** (3 screens). Paved way with boundary posts; a ruined gallery one fights in and on; a slumped stretch
   whose hollow leads under the paving; the gate terrace on three levels; the low passage under the east gate; landing steps.
3. **The Moat** (3 screens of water). Rafts and a rope ferry, raider boats, a drifting trunk, the temple across the water.
   Then the **stone hoist** up over the wall.
4. **The Courts** (3 screens). From the wall walk down the raiders' ramp; three small courts, two barricaded low gates, a
   library terrace, scaffold decks. The first guardian wakes. The floor of the last court breaks: a fall.
5. **Under the Courts** (2 screens). The old drain hall under the temple: wet stone, thin shafts of day, water on two
   heights, a broken arch bridge, roots. Cold blue light in the cracks. A stair of fallen blocks leads up to the platform.
   (New against the draft: it gives a dark, wet, two-level place between two bright ones.)
6. **Central Platform.** The boss. Stone slabs that tip under his weight.

**The boss is the Signal Tyrant** (`chatgpt/boss/design-d.png`), picked by the user on 2026-12-29. An alien warrior with a
split helmet, a coil cannon and a claw with threads of blue light. The threads are what wake the stone guardians. The
other three designs stay out.

## 6. The temple is loved

- Nothing holy is hit, broken or stood on: towers, libraries, gates, maiden walls, offerings. Only the raiders' things break.
- No god, no letters, no flags. Carving is leaves and lotus petals. No animal is hurt. No skulls, no blood.
- The guardians are door keepers. They are never shown broken.

## 7. Method

- Never draw art with code. Scripts cut, set together, turn, lay out and tone a painting before Pixelize. Pixelize makes the
  last pixels and colours. Light, glints, dust and smoke may be code. Never draw on an enemy or a boss.
- Pieces of one place go on one sheet through Pixelize, so they share one small set of colours. Tell the user the number.
- Tiles: at most 31 colours a set.
- A free-standing piece is painted free on flat magenta.
- Whole pixels only: one picture pixel is one world pixel in `assets/backdrops/`.
- At most 5 helpers at once: Sonnet 5.6, or Opus 5.6 for hard pieces. Each has its own `PIXELIZE_AGENT` name.
