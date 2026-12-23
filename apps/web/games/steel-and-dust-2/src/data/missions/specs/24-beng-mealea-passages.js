import { PASSAGES_EXIT } from './24-beng-mealea-exits.js';
import { colsFrom, deck, roof, spans } from './24-beng-mealea-grid.js';
import { PASSAGES_LAMPS } from './24-beng-mealea-lamps.js';
import { PASSAGES_DRESS } from './24-beng-mealea-passages-dress.js';
import {
  PASSAGES_GROUND,
  PASSAGES_UNDERCUT,
  PASSAGES_VAULT,
} from './24-beng-mealea-passages-rock.js';
import { cover, hide } from './24-beng-mealea-tells.js';

const col = colsFrom(4);

// the hall's floor and the camp's, and how high over the cellar's own something stands on them
const FLOOR = 40;
const CELLAR = -8;
const overCellar = (rise) => rise - CELLAR;

export const THE_PASSAGES = {
  label: 'The Passages',
  scene: 'passages',
  screens: 3,
  tiles: 'bm-pass',
  ambience: {
    cave: 0.8,
    echo: 0.35,
    calls: { bats: 15 },
    water: [
      [180, 0],
      [240, 0.3],
      [360, 0.3],
      [440, 0],
    ],
  },
  ground: PASSAGES_GROUND,
  // in the raiders' store, where its floor is open: by the hoist it would stand across the post, and jump
  // behind that as the hoist sets off
  crateAt: col(50),
  // rain water in the sunken floor: slow to wade, and the planks over it are dry; and what is left of it in
  // the hole under the shoring and in the drain the stair has fallen into
  shallows: spans(col, [
    [15, 22, { wade: 0.67, rise: -4, water: 'flood' }],
    [40, 42, { wade: 0.85, rise: -9, water: 'flood' }],
    [60, 62, { wade: 0.8, rise: -12, water: 'flood' }],
  ]),
  // her light: to the loot in the water, behind the hall's pillars till two raiders have run from her, to
  // the squeeze where the stones come down, and out through the camp's wall
  lure: {
    from: col(14),
    stops: [
      { at: col(18.5), rise: 34, until: 'loot' },
      { at: col(32.6), rise: 82, until: 'fright', behind: true },
      { at: col(40.5), rise: 24, until: 'stones' },
    ],
    out: col(56),
  },
  lamps: PASSAGES_LAMPS.flames,
  throwsDown: 72,
  // the heap is the roof's own stones, at every angle
  materials: [[-150, col(6), 'bm-heap']],
  blocks: PASSAGES_VAULT,
  hollows: PASSAGES_UNDERCUT,
  platforms: [
    deck(col, [9, 14], 64, { kind: 'passCornice', roof: true }),
    deck(col, [15, 17], 8, { kind: 'bmPlankWalk32' }),
    deck(col, [19, 22], 8, { kind: 'bmPlankWalk48' }),
    // what is left of the hall's floor over its cellar, and of the walk on its pillars over that: the
    // roof came down through both, and the day falls where it did
    roof(col, [25, 29], FLOOR),
    roof(col, [31, 36], FLOOR),
    deck(col, [25, 26], 72, { kind: 'bmPillarStub32' }),
    deck(col, [34, 35], 64, { kind: 'bmPillarStub24' }),
    deck(col, [23, 27], 96, { kind: 'passWalkWest', roof: true }),
    deck(col, [29, 35], 96, { kind: 'passWalkEast', roof: true }),
    // the camp's floor over the raiders' store
    roof(col, [44, 50], FLOOR),
    // over the thorns, for whoever would sooner climb than cut
    deck(col, [55, 59], 88, { kind: 'passShelf' }),
  ],
  covers: [
    cover(col(11.5), 'fallenGable'),
    cover(col(27.6), 'crib', overCellar(FLOOR)),
    cover(col(54.4), 'crates'),
  ],
  // each on a sheet lit as the spot it stands in is
  breakables: [
    [col(12.5), 'jar', 'top', 0, 'bmPassStores'],
    [col(18), 'jar', 16, 0, 'bmPassFinds'],
    [col(24.3), 'basket', 'top', 0, 'bmPassStores'],
    [col(30), 'crate', 0, 0, 'bmPassFinds'],
    [col(48.3), 'sack', 0, 0, 'bmPassFinds'],
    [col(57.9), 'crate', 'top', 0, 'bmPassStores'],
  ],
  // it holds up the hall's floor from under it
  timberProps: [{ at: col(33) }],
  // where her light waits in the squeeze the stones come down; the one over the hole in the camp's
  // floor stays, as a step
  fallingBlocks: [
    { at: col(39.2), trigger: col(38), stone: 'pass-stone-long' },
    { at: col(41.7), trigger: col(40), stone: 'pass-stone-short' },
    { at: col(51.6), trigger: col(48.6), stays: true },
  ],
  // under the shelf, which leads over them
  fences: [[col(56.875), 0, { ownFloor: true }]],
  dress: [...PASSAGES_LAMPS.dress, ...PASSAGES_DRESS],
  waves: [
    {
      ...hide(['knife', 'scrapper', 'bomber'], col(11.5)),
      at: col(6.5),
      standing: [['assassin', col(10.5), 64]],
    },
    // two stand in the hall where her light comes up behind them
    {
      kinds: ['shield', 'sawyer'],
      at: col(26),
      standing: [
        ['scrapper', col(31.8), FLOOR],
        ['assassin', col(33.2), FLOOR],
      ],
    },
    { kinds: ['knife', 'bomber'], at: col(33), standing: [['sling', col(33.5), 96]] },
    // in through the squeeze, as the thorns still shut the way to the hoist
    {
      ...hide(['thornman', 'sawyer', 'knife', 'bomber'], col(54.4)),
      at: col(48),
      from: 'left',
      standing: [['thornman', col(55.5), FLOOR]],
    },
  ],
  exit: PASSAGES_EXIT,
};
