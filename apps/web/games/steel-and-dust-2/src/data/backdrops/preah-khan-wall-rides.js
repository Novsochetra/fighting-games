import { STONES } from './preah-khan-wall-stones.js';

// the gate's roof: whole, then its slabs sagging under him one by one, then its two ends
const ROOF = {
  frames: [0, 1, 2, 3].map((i) => `wall/fall-roof-${i}`),
  ends: 'wall/fall-ends',
  lip: { name: 'wall/fall-lip', drop: 86 },
  sags: [0, 1, 2, 4],
  ...{ rise: 20, under: 34, joints: [31, 51, 15, 72] },
  birds: {
    frames: [0, 1, 2, 3, 'looks', 'picks'].map((i) => `gallery/sparrow-${i}`),
    flying: 4,
    // the first is at a seed, the second looks about
    sits: [
      [5, 5, 0, 5, 4, 0],
      [0, 0, 4, 4, 0],
    ],
    // on the top of the ruined tower before the hole: past it the screen ends. The one ahead leaves first, or the other
    // would fly into its tail
    at: [
      [-50, -84],
      [-69, -82],
    ],
  },
  burst: { name: 'wall/fall-dust', width: 176, rise: 26, period: 3 },
  // their dust stays off the hall's outer wall, `wall` wide
  stones: { name: 'wall/fall-stones', cell: 48, turns: 16, wall: 22, each: STONES },
};

// dust and small stones go with him through the hole in the hall's foot, behind him, so that he is never lost in it
const PUFFS = [0, 1, 2, 3, 4, 5, 6].map((i) => `wall/gap-puff-${i}`);
const THROUGH_THE_CEILING = {
  ...{ name: PUFFS[0], frames: PUFFS, join: true, x: 36, from: 646 },
  bursts: { at: 88, step: 15 },
};

// two whole stones of the hall over the broken foot of the courses above it, which would end on one level line
const OVER_THE_COURSES = { name: 'wall/fall-across', join: true, from: 47 };

export const WALL_RIDES = {
  pkFall: {
    carrier: { slabs: 0 },
    breaks: ROOF,
    cue: 'dust',
    holeLight: false,
    grains: true,
    // nothing is under him until he lands
    shadowless: true,
    // the frond and the thorn before the gate go up past him as fast as they pass him on the road
    carryFronts: { speed: 1.3, arriving: false },
    ambient: [
      { kind: 'motes', plane: 'front', count: 22, drift: 0.4, top: 20, bottom: 200 },
      {
        ...{ kind: 'bats', plane: 'front', look: 'broad', apart: 34 },
        ...{ period: 150, y: 70, during: [0.3, 0.7] },
      },
    ],
    shaft: {
      height: 684,
      // the galleries come up under an open sky
      seams: 'under',
      // whose sky goes on this far up, behind the hall's broken foot
      arrivalSky: 48,
      layers: [{ name: 'wall/fall-shaft' }, OVER_THE_COURSES, THROUGH_THE_CEILING],
    },
  },
};
