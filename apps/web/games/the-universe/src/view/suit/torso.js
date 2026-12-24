import { PARTS } from './joints.js';
import { GRAPHITE, NAVY } from '../../art/model-colors.js';
import { sculptChestBox } from './chest-box.js';
import { sculptHarness } from './harness.js';
import { board, box, moved, plate } from '../sculpt/plates.js';
import { along, around, seam } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { torso } from './torso-skin.js';
import { between, curve } from '../sculpt/vectors.js';

function sculptCloth(clay) {
  clay.paint('cloth');
  wrap(clay, torso, { from: 0.765, to: 1.424, steps: 22, sides: 30 });

  seam(
    clay,
    along(
      torso,
      between(0.79, 0.93, 6).map((height) => [0, height]),
    ),
  );
  seam(
    clay,
    along(
      torso,
      between(0.8, 0.93, 6).map((height) => [0.5, height]),
    ),
  );
  seam(clay, around(torso, 1.08, 32), { isClosed: true });

  for (const side of [-1, 1]) {
    const groin = curve(
      [
        [0.02, 0.8],
        [0.1, 0.845],
        [0.21, 0.9],
      ],
      8,
    );
    seam(
      clay,
      along(
        torso,
        groin.map(([turn, height]) => [turn * side, height]),
      ),
    );
  }
}

function sculptBelt(clay) {
  clay.paint('paint', NAVY);
  band(clay, around(torso, 0.965, 32), strapProfile(0.078, 0.022), { isClosed: true });

  clay.paint('paint', GRAPHITE);
  patch(clay, torso, moved(box(0.07, 0.056, 0.014), 0, 0.965), { rise: 0.032, rings: 1 });

  for (const turn of [-0.355, -0.145, 0.145, 0.355]) {
    const { at, out } = spotOn(torso, turn, 0.962);
    const pouch = board({ at, facing: out });
    clay.paint('paint', NAVY);
    plate(clay, pouch, box(0.094, 0.126, 0.014), { depth: 0.056, bevel: 0.01 });
    plate(clay, pouch, moved(box(0.1, 0.048, 0.01), 0, 0.045), { depth: 0.064, bevel: 0.008 });
    clay.paint('stripe');
    plate(clay, pouch, moved(box(0.02, 0.012, 0.003), 0, 0.022), { depth: 0.074, bevel: 0.003 });
  }
}

export function sculptTorso(clay) {
  clay.hold(PARTS.body);
  sculptCloth(clay);
  sculptBelt(clay);
  sculptHarness(clay, -1);
  sculptHarness(clay, 1);
  sculptChestBox(clay);
}
