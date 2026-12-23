import { numbered } from './beng-mealea-frames.js';

// the raiders' lamps, each flame as large as its light on the wall is: while hers is near it burns down
// to a bead and then to the wick's ember, whose smoke goes up in one thread (bm_scene_pass_flames.py)
const ROAD = 184;
const UNDER_WICK = 2;

const FLAME = numbered('flame-lamp', 8);
const [EMBER, LOW, MID] = ['ember', 'low', 'mid'].map((size) => numbered(`pass-flame-${size}`, 4));

// up to which share of its light a lamp has each of its smaller sizes, the smallest first
const SHARES = [0.09, 0.26, 0.5, 0.78];

export const shrinking = (...sizes) => SHARES.map((most, i) => [most, sizes[i]]);

export const flames = (lamps) => ({
  kind: 'loops',
  plane: 'road',
  loops: lamps.map(([x, rise], lamp) => ({
    frames: FLAME,
    x,
    foot: ROAD - rise + UNDER_WICK,
    period: 5,
    phase: lamp * 3,
    blend: 'lighter',
    lamp,
    dim: shrinking(EMBER, LOW, MID, MID),
  })),
});

export const FLAME_PICTURES = [...EMBER, ...LOW, ...MID];
