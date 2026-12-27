import { flames } from './preah-khan-glow.js';
import { STEP_LAMPS, TOWER_FROM_MOAT } from './preah-khan-moat-lights.js';
import { blownLeaves } from './preah-khan-weather.js';

// a heron sits, then leaps, then beats its wings
const heronOf = (rests) => [...rests, 2, 3, 4, 3, 2].map((i) => `heron-dusk-${i}`);

// one on the quay, one on the head of the far winch's post: they are off over the water, low over the far wall, as the shadow comes
// after them. The first keeps time with the third heron, which stands while it feeds and feeds while it stands. The one on the post
// is at rest or cleans its feathers, which neither of them does, so that no two of the three ever sit alike
const FLOCK = {
  ...{ kind: 'perchedFlock', plane: 'back', withLayers: true, parallax: 1, shiftX: 0 },
  ...{ frames: heronOf([0, 0, 1, 0]), rests: 4, wings: 4, flight: { speed: 2.6, rise: 0.35 } },
  birds: [
    { x: 524, y: 176, flip: true },
    { x: 459, y: 120, flip: true, frames: heronOf([5, 6, 6, 5]) },
  ],
};

export const MOAT_AIR = [
  FLOCK,
  ...flames([...TOWER_FROM_MOAT, ...STEP_LAMPS]),
  // drops off the long stone over the drain's mouth
  {
    ...{ kind: 'trickle', plane: 'front', drops: true, color: 'hallDrips', drift: 1 },
    emitters: [
      { x: -112, y: 176, fall: 22 },
      { x: -83, y: 176, fall: 22 },
    ],
  },
  blownLeaves({ count: 5, speed: 0.9 }),
  // with every yard toward the court there is more of the storm's wind
  { ...blownLeaves({ count: 12, speed: 2.2, color: 'redLeaves' }), gathers: [260, 440] },
];
