import { NAVY, RUBBER, SCREEN_BLUE } from '../../art/model-colors.js';
import { box, moved } from '../sculpt/plates.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { between, loop } from '../sculpt/vectors.js';
import { canopy, hull } from './hull-skins.js';

const RIM = [
  [0, 5.12],
  [0.34, 4.86],
  [0.68, 4.25],
  [0.89, 3.3],
  [0.96, 2.3],
  [0.92, 1.2],
  [-0.92, 1.2],
  [-0.96, 2.3],
  [-0.89, 3.3],
  [-0.68, 4.25],
  [-0.34, 4.86],
];

const arch = (along, reach) =>
  between(-reach, reach, 16).map((turn) => spotOn(canopy.round, turn, along));

function sculptAntenna(clay, side) {
  clay.paint('paint', RUBBER);
  clay.tube(
    [
      [side * 1.35, 1, -0.3],
      [side * 1.42, 1.5, -0.4],
      [side * 1.46, 2.25, -0.55],
    ],
    [0.12, 0.05, 0.02],
    6,
  );
}

export function sculptCockpit(clay) {
  clay.paint('paint', NAVY);
  band(
    clay,
    loop(RIM, 36).map(([x, along]) => spotOn(hull.above, x, along)),
    strapProfile(0.3, 0.13, 0.07),
    { isClosed: true },
  );

  clay.paint('glass');
  wrap(clay, canopy.round, { from: 5.14, to: 0.92, steps: 18, sides: 28 });

  clay.paint('paint', NAVY);
  band(clay, arch(3.05, 0.22), strapProfile(0.1, 0.04, 0.02));
  band(clay, arch(1.5, 0.23), strapProfile(0.26, 0.07, 0.04));
  clay.paint('stripe');
  band(clay, arch(1.18, 0.23), strapProfile(0.36, 0.13, 0.07));

  clay.paint('paint', NAVY);
  patch(clay, hull.above, moved(box(0.5, 0.34, 0.08), 0, 5.62), {
    rise: 0.05,
    bevel: 0.03,
    rings: 1,
  });
  clay.paint('lamp', SCREEN_BLUE);
  patch(clay, hull.above, moved(box(0.24, 0.08, 0.02), 0, 5.62), {
    rise: 0.07,
    bevel: 0.01,
    rings: 1,
    pieces: 1,
  });

  sculptAntenna(clay, -1);
  sculptAntenna(clay, 1);
}
