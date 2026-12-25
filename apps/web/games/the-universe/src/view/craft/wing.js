import { GRAPHITE, NAVY, SCREEN_BLUE, SLATE } from '../../art/model-colors.js';
import { seam } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { between } from '../sculpt/vectors.js';
import { onWing, wing } from './hull-skins.js';

const LEADING = 0.25;
const TRAILING = 0.75;
const LEADING_PANEL = [
  [0.9, 3.3],
  [0.86, 6.75],
  [0.3, 6.6],
  [0.42, 4.7],
  [0.6, 4.4],
  [0.62, 3.3],
];
const TRIM_PANEL = [
  [-0.6, 5.1],
  [-0.58, 6.8],
  [-0.84, 6.8],
  [-0.84, 5.1],
];
const UNDERSIDE = [
  [0.75, 3],
  [0.7, 7],
  [-0.75, 7],
  [-0.8, 3],
];

function sculptEdges(clay, round) {
  const edge = (turn, [from, to], profile) =>
    band(
      clay,
      between(from, to, 9).map((span) => spotOn(round, turn, span)),
      profile,
    );

  clay.paint('paint', NAVY);
  edge(LEADING, [2.4, 7.2], strapProfile(0.14, 0.06, 0.04));
  edge(TRAILING, [2.6, 7.2], strapProfile(0.2, 0.06, 0.04));
  clay.paint('stripe');
  edge(TRAILING, [5, 6.9], strapProfile(0.28, 0.13, 0.06));
  clay.paint('lamp', SCREEN_BLUE);
  edge(TRAILING, [3.7, 4.85], strapProfile(0.18, 0.13, 0.05));
}

export function sculptWing(clay, side) {
  const { round, above, below } = wing(side);

  clay.paint('cloth');
  wrap(clay, round, { from: 1.6, to: 7.3, steps: 9, sides: 24 });
  sculptEdges(clay, round);

  clay.paint('paint', GRAPHITE);
  patch(clay, above, LEADING_PANEL.map(onWing), { rise: 0.03, bevel: 0.03 });
  clay.paint('paint', SLATE);
  patch(clay, below, UNDERSIDE.map(onWing), { rise: 0.03, bevel: 0.03, rings: 3 });
  clay.paint('stripe');
  patch(clay, above, TRIM_PANEL.map(onWing), { rise: 0.035, bevel: 0.025, rings: 1 });

  for (const [span, front] of [
    [3.9, 0.55],
    [4.9, 0.36],
    [6, 0.28],
  ]) {
    const chord = between(-0.82, front, 8).map((share) => spotOn(above, ...onWing([share, span])));
    seam(clay, chord, { width: 0.04 });
  }
}
