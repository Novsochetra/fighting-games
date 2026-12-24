import { RING_BLUE } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { band, strapProfile } from '../sculpt/shapes.js';
import { between } from '../sculpt/vectors.js';

const RADIUS = 5;
const ALONG = -2.3;
// round from the top, in turns: it opens for the wings and for the two blocks
const ARCS = [
  [0.02, 0.225],
  [0.275, 0.48],
  [0.52, 0.725],
  [0.775, 0.98],
];

function spotAt(turn) {
  const angle = turn * Math.PI * 2;
  const out = [Math.sin(angle), Math.cos(angle), 0];

  return { at: [out[0] * RADIUS, out[1] * RADIUS, ALONG], out };
}

export function sculptLightRing(clay, part) {
  clay.hold(part);
  clay.paint('lamp', RING_BLUE);

  for (const [from, to] of ARCS) {
    band(clay, between(from, to, 16).map(spotAt), strapProfile(0.1, 0.09, 0.02));
  }

  for (const way of [-1, 1]) {
    const block = board({ at: [0, way * RADIUS, ALONG + 0.2], facing: [0, 0, -1] });
    plate(clay, block, box(0.5, 0.42, 0.03), { depth: 0.4, bevel: 0.03 });
  }
}
