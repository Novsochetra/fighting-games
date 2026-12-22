import { DIG_LIVE_AIR } from './sambor-prei-kuk-dig-air.js';
import { landmark, plate, still } from './sambor-prei-kuk-layers.js';

// day through a hole in the roof: laid twice, or it would not read against dark brick
const day = (name, x, alpha) => {
  const beam = { name, x, y: 0, alpha, flicker: 0.06 };

  return [beam, { ...beam, alpha: alpha * 0.5, pulse: 520 }];
};

const DAY = {
  kind: 'lightSprites',
  plane: 'front',
  stirs: 1.6,
  lights: [
    ...day('dig-day-wide', 72, 0.52),
    ...day('dig-day', 340, 0.66),
    ...day('dig-day', 480, 0.5),
    ...day('dig-day-wide', 826, 0.6),
    // where it lies on the heap's crown
    { name: 'dig-day-heap', x: 50, y: 124, alpha: 0.3, flicker: 0.06 },
  ],
};

// the torch at the far end of the store, on its own layer's pace
const FAR_TORCH = { name: 'lamp-halo', x: 418, y: 86, parallax: 0.45, alpha: 0.8, flicker: 0.2 };

const LAMPS = { kind: 'lightSprites', plane: 'back', lights: [FAR_TORCH] };

const DIG_AIR = [
  LAMPS,
  DAY,
  {
    kind: 'coneMotes',
    plane: 'front',
    count: 10,
    cones: [
      { x: 84, top: 10, bottom: 158, width: 100 },
      { x: 344, top: 20, bottom: 190, width: 52 },
      { x: 836, top: 10, bottom: 164, width: 100 },
    ],
  },
  { kind: 'motes', plane: 'front', count: 14, drift: 1, top: 40, bottom: 190 },
  ...DIG_LIVE_AIR,
];

export const DIG_SCENE = {
  plate: plate('back-dig-deep'),
  // the far layers are painted down into the shade (sp_zone_dig_layers.py), so the grade stays light
  grade: { multiply: ['dig', 0.06] },
  enemyTint: ['digShade', 0.1],
  // he falls in at the left end, so every strip starts with the zone
  layers: [
    still('dig-far-deep', 0.2),
    // a shaft open to the day, through the old wall behind the store
    landmark('dig-far-shaft', 0.4, 195),
    still('dig-mid-deep', 0.45),
    still('dig-near', 0.8),
    // behind the near footings, which go up past it into the day
    still('dig-wells-deep', 1, { order: 0.4 }),
  ],
  fronts: [
    {
      name: 'dig-front',
      parallax: 1.2,
      anchor: 'zone',
      hang: { to: 130, amount: 4, period: 460 },
    },
    // the rubble nearest the eye, at the foot of the screen
    { name: 'dig-front-low', parallax: 1.3, anchor: 'zone', offsetY: 152 },
    // stones and a root in the seep pool at either end, before its water
    { name: 'dig-bank', parallax: 1, anchor: 'zone', once: true, shiftX: 244, offsetY: 172 },
    // the broken rim of the hole he fell in through, its torn roots over the heap
    { name: 'dig-hole', parallax: 1, anchor: 'zone', once: true, shiftX: -40 },
  ],
  ambient: DIG_AIR,
};
