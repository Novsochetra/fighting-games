import { DIG_DRESS } from './22-sambor-prei-kuk-dig-dress.js';
import { DIG_LIGHTS } from './22-sambor-prei-kuk-dig-lights.js';
import { colsFrom, deck, groundOf, masses, roof } from './22-sambor-prei-kuk-kit.js';
import { cover, hide, MOTH_TELL } from './22-sambor-prei-kuk-tells.js';

const col = colsFrom(8);

// a head jumping under it stops there
const HARD = { solid: true };

const GROUND = [
  // the heap he lands on, under the hole he fell through
  [0, 24],
  [5, 16],
  [6, 8],
  [7, 0],
  // spoil thrown up between the props
  [11, 8],
  [13, 0],
  // the seep pool, shelving to wading depth, and the lower drift under the lintel store, dug deeper
  // where its floor broke
  [16, -16],
  [17, -24],
  [23, -16],
  [24, -8],
  [30, -16],
  [33, -8],
  [37, 0],
  [38, 8],
  [39, 16],
  // the raiders' hearth, sunk a tread into the floor under the ledge
  [42, 8],
  [46, 16],
  // the spoil the hoist's diggers threw past it
  [56, 24],
];

// in the brick at the foot of the old footing, cut to its courses (sp_zone_dig_faces.py)
const LUMP = col(41.5);

export const THE_DIG = {
  label: 'The Dig',
  scene: 'dig',
  screens: 2.5,
  tiles: 'sp-dig',
  ground: groundOf(col, GROUND, { before: 216, end: 960 }),
  shallows: [[col(16), col(24)]],
  platforms: [
    deck(col, [10, 13], 56, { kind: 'spRopeWalk48', hung: 80 }),
    deck(col, [17, 20], 24, { kind: 'spTrestle48' }),
    deck(col, [21, 24], 24, { kind: 'spTrestleMended48' }),
    // the store's floor, broken through where it gave way over the drift
    roof(col, [24, 30], 48, { bare: true }),
    roof(col, [31, 38], 48, { bare: true }),
    // a slab the roots took hold of
    deck(col, [31, 34], 88, { kind: 'spDigSlab48', hung: 48 }),
    // a ledge of the old footing, grown on out over the way to the hoist
    roof(col, [43, 47], 64, { bare: true }),
    deck(col, [56, 59], 64, { kind: 'spRopeWalk48', hung: 64 }),
  ],
  // the temple's platform overhead, open where he falls in, over the store and up the hoist
  blocks: masses(col, [
    [6, 18, 216, 136, HARD],
    // a footing that sags and cracks, and under it the one its prop holds
    [7, 10, 136, 120, HARD],
    [10, 11, 136, 128, HARD],
    [7, 10, 120, 72, HARD],
    // one wrapped in the fig's roots
    [13, 17, 136, 112, HARD],
    [13, 16, 112, 72, HARD],
    [21, 28, 216, 136, HARD],
    // a broken arch with a niche in it
    [22, 27, 136, 128, HARD],
    [22, 23, 128, 112, HARD],
    [25, 27, 128, 104, HARD],
    [31, 44, 216, 136, HARD],
    // and one hanging in broken teeth
    [34, 37, 136, 128, HARD],
    [34, 35, 128, 112, HARD],
    [36, 37, 128, 104, HARD],
    // the old footing that comes down over the way to the hoist, and its ledge
    [39, 43, 136, 56, HARD],
    [43, 47, 64, 56],
    [44, 46, 56, 48, HARD],
    [56, 60, 216, 128, HARD],
    // the store's floor
    [24, 30, 48, 32],
    [31, 38, 48, 32],
    [29, 30, 32, 24, HARD],
    [31, 32, 32, 24, HARD],
  ]),
  // the drift dug on under the store
  backs: masses(col, [[24, 38, 40, -16]]),
  // knocked out, each leans a moment and then drops its block of footing on whoever is still under
  // it, and leaves it as a step
  timberProps: [
    { at: col(8.25), stays: true, size: [40, 32], crumbs: true, warns: true },
    { at: col(14.25), stays: true, size: [40, 32], crumbs: true, warns: true, look: 'b' },
  ],
  // the low footing sheds a lump behind a trickle of dust
  fallingBlocks: [{ at: LUMP, trigger: col(40), crumbs: true }],
  covers: [cover(col(12), 'baskets'), cover(col(35), 'lintels', 'top'), cover(col(48), 'barrel')],
  lights: DIG_LIGHTS,
  dress: DIG_DRESS,
  breakables: [
    [216, 'pot'],
    [420, 'basket'],
    [421, 'crate', 'top'],
    [580, 'sack'],
    [733, 'pot', 'top'],
    [942, 'basket'],
  ],
  waves: [
    { ...hide(['assassin', 'knife', 'grunt'], col(12), MOTH_TELL), at: col(6) },
    {
      ...hide(['knife', 'shield', 'hauler', 'bomber'], col(35), MOTH_TELL),
      at: col(24),
      standing: [['hodman', col(32.5)]],
    },
    { kinds: ['shorer', 'assassin', 'knife', 'hodman'], at: col(47) },
  ],
  exit: {
    kind: 'lift',
    at: col(50),
    width: 96,
    ride: 220,
    brace: 24,
    ease: [40, 40],
    arriveAt: 140,
    art: 'brickHoistLow',
    opening: 'ride',
    standAboard: true,
    carriesOn: true,
  },
};
