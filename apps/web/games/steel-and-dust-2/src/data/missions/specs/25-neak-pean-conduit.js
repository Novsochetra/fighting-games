import { surfaceIn } from '../ambushes.js';
import { CONDUIT_DRESS, CONDUIT_WELL_DRESS } from './25-neak-pean-conduit-dress.js';
import { CONDUIT_HOLLOWS, CONDUIT_ROOF } from './25-neak-pean-conduit-stone.js';
import { CONDUIT_EXIT, CONDUIT_EXIT_DRESS } from './25-neak-pean-exits.js';
import { gridOf } from './25-neak-pean-grid.js';
import { cover, hide } from './25-neak-pean-tells.js';

const { at, floors } = gridOf(4);

const GROUND = [
  // off the rubble into the first vault
  [7, 32],
  // the sump, and the treads out of it
  [19, 16],
  [20, 0],
  [26, 16],
  // the squeeze, the root hall and the bed of its lotus basin
  [29, 32],
  [35, 48],
  [37, 40],
  // down the two small falls into the cistern, and up onto its landing
  [49, 24],
  [51, 0],
  [57, 16],
  [70, 200],
];

const back = (from, to, top) => [at(from), at(to), top, -32, 'np-drain-back'];

export const THE_CONDUIT = {
  label: 'The Conduit',
  scene: 'conduit',
  screens: 3,
  keepsIn: [60, 60],
  tiles: 'np-drain',
  ambience: {
    cave: 0.7,
    echo: 0.35,
    calls: { bats: 16 },
    water: [
      [300, 0.35],
      [640, 0.6],
      [900, 0.5],
    ],
  },
  ground: floors({ from: 48, to: 1152 }, GROUND),
  // the old drain runs low under the floors; over it stand the sump, the lotus basin that brims over
  // onto the step below, the cistern, and the deep of the old well under the raft
  flood: {
    levels: [-12, -12, -12, -12, -12],
    look: 'conduit',
    shade: 0.05,
    still: true,
    glints: 'glints-pale',
    basins: [
      // too shallow for the glitter, which would lie on the bricks under them
      ...[
        [at(20), at(26), 8],
        [at(37), at(49), 44],
        [at(49), at(51), 28],
        [at(51), at(57), 8],
      ].map((basin) => [...basin, { glints: null }]),
      [at(64), at(70), 8, { look: 'well', over: true }],
    ],
  },
  hollows: CONDUIT_HOLLOWS,
  blocks: CONDUIT_ROOF,
  backs: [back(-3, 3, 32), back(9, 16, 16), back(36, 41, 24), back(44, 48, 24)],
  platforms: [
    { at: at(14), width: 64, top: 80, kind: 'npDrainShelf64', roof: true },
    { at: at(20), width: 96, top: 64, kind: 'npDrainLintel96', roof: true },
    { at: at(52), width: 160, top: 64, kind: 'npDrainWalk160', roof: true },
  ],
  covers: [cover(at(45), 'kerbJars')],
  breakables: [
    [at(8), 'sack'],
    [at(16), 'jar', 'top'],
    [at(23), 'jar'],
    [at(32), 'sack'],
    [at(55), 'crate', 'top'],
  ],
  waves: [
    { kinds: ['poler', 'prow', 'sling'], at: at(12) },
    // one alone, up out of the sump beside the lintel
    { ...surfaceIn(['diver'], [at(25), at(22)]), at: at(20) },
    { ...hide(['diver', 'oarsman', 'poler', 'diver'], at(45)), at: at(42) },
    { ...surfaceIn(['diver', 'prow', 'diver', 'oarsman'], [at(53) - 6, at(54)]), at: at(61) },
  ],
  // the water curtain pours on its beat (CURTAIN_BEAT in neak-pean-air-conduit-falls.js) and pushes
  // whoever stands under it off the step, into the cistern
  wind: {
    period: 240,
    warn: 48,
    gust: 88,
    strength: 0.9,
    cover: [
      [-300, at(49) - 4],
      [at(51) - 8, 1452],
    ],
  },
  exit: CONDUIT_EXIT,
  dress: [...CONDUIT_DRESS, ...CONDUIT_EXIT_DRESS, ...CONDUIT_WELL_DRESS],
};
