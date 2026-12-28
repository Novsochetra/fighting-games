import { bakeRuns, drawCentred, toneRuns } from './pixel-runs.js';
import { bakedOnce } from './sun-pictures.js';

// how a pool falls off, in hard steps: [share of its reach, cover]. A lamp's are plain to see; those of the open
// air are many and small, so the sun's own light shows no rings
const STEPS = {
  lamp: [
    [0.36, 1],
    [0.58, 0.74],
    [0.8, 0.46],
    [1, 0.22],
  ],
  air: Array.from({ length: 12 }, (_, i) => [0.2 + (i * 0.8) / 11, ((12 - i) / 12) ** 1.6]),
};
// a lamp's edge is not a drawn circle: it goes in and out by a few parts in a hundred
const UNEVEN = { lamp: 0.05, air: 0.012 };

// how much of UNEVEN the two waves of `waveOf` make at the most
const MOST_WAVE = 1.02;

const waveOf = (turn) => (Math.sin(turn * 5 + 0.7) + Math.sin(turn * 8 + 2.1) * 0.7) * 0.6;

function ringAt(steps, far) {
  let ring = 0;
  while (ring < steps.length && far > steps[ring][0]) {
    ring++;
  }

  return ring < steps.length ? ring : null;
}

// `flat` presses a pool down onto a floor: its height as a share of its width. A pool is made in the middle of
// play, and its waves are slow to work out, so only the pixels near the edge of a ring ask for them
function poolTone(x, y, { radius, fall = 'lamp', flat = 1 }) {
  const steps = STEPS[fall];
  const far = Math.sqrt(x * x + (y / flat) ** 2) / radius;
  const sway = UNEVEN[fall] * MOST_WAVE;
  const ring = ringAt(steps, far / (1 + sway));
  if (ring === null || far / (1 - sway) <= steps[ring][0]) {
    return ring;
  }

  return ringAt(steps, far / (1 + UNEVEN[fall] * waveOf(Math.atan2(y, x))));
}

export function poolPicture(eclipse, { radius, color, fall = 'lamp', flat = 1 }) {
  const reach = Math.ceil(radius * (1 + UNEVEN[fall] * 1.1));
  const tones = STEPS[fall].map(([, cover]) => [color, cover]);
  const runs = () => toneRuns(reach, (x, y) => poolTone(x, y, { radius, fall, flat }));

  return bakedOnce(eclipse, `pool-${fall}-${radius}-${flat}-${color}`, {
    key: 0,
    make: () => bakeRuns(eclipse.createCanvas, runs(), { reach, tones }),
  });
}

export function drawPool(context, eclipse, { x, y, alpha, ...pool }) {
  if (alpha <= 0) {
    return;
  }

  context.globalAlpha = Math.min(1, alpha);
  drawCentred(context, poolPicture(eclipse, pool), { x, y });
}
