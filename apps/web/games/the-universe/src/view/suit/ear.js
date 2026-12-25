import { BRASS, EAR_BLUE, GRAPHITE, NAVY, WARM_LAMP } from '../../art/model-colors.js';
import { MIDDLE } from './head-skins.js';
import { board, box, moved, plate, round } from '../sculpt/plates.js';
import { band, strapProfile } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';

export function sculptEar(clay, side) {
  const at = (x, y, depth) => [side * x, MIDDLE + 0.004 + y, depth - 0.008];
  const outward = (x) => board({ at: at(x, 0, 0), facing: [side, 0, 0] });

  clay.paint('paint', GRAPHITE);
  plate(clay, outward(0.213), round(0.096, 24), { depth: 0.095, bevel: 0.014 });
  clay.paint('cloth');
  plate(clay, outward(0.228), round(0.104, 24), { depth: 0.04, bevel: 0.01 });
  clay.paint('paint', NAVY);
  plate(clay, outward(0.303), round(0.074, 24), { depth: 0.014, bevel: 0.006 });
  clay.paint('paint', BRASS);
  const ring = round(0.047, 24).map(([x, y]) => spotOn(outward(0.313), x, y));
  band(clay, ring, strapProfile(0.017, 0.013, 0.005), { isClosed: true });
  clay.paint('lamp', EAR_BLUE);
  plate(clay, outward(0.313), round(0.032, 20), { depth: 0.008, bevel: 0.004, dome: 0.004 });

  sculptLamp(clay, board({ at: at(0.277, 0, 0.078) }));
}

function sculptLamp(clay, place) {
  clay.paint('paint', GRAPHITE);
  plate(clay, place, box(0.076, 0.142, 0.018), { depth: 0.026, bevel: 0.01 });
  clay.paint('paint', NAVY);
  plate(clay, place, box(0.058, 0.118, 0.01), { depth: 0.03, bevel: 0.003 });
  clay.paint('lamp', WARM_LAMP);

  for (const height of [-0.028, 0.028]) {
    plate(clay, place, moved(box(0.044, 0.045, 0.006), 0, height), { depth: 0.036, bevel: 0.003 });
  }
}
