import { FX_COLORS } from '../../art/fx-colors.js';
import { hashInt } from '../../lib/math.js';

// what a spout throws over the road's back edge lands on the paving, runs out over it and off it
// down the wall
const LANDS = 6;
const LASTS = 44;
const WIDEST = 17;
const KERB = 14;
const PULL = 0.05;
const THREADS = [-13, -8, -3, 2, 9, 14];

function drawSheet(painter, { x, y, time }) {
  const [foam, thin] = FX_COLORS.floodSpout;
  const age = time - LANDS;
  const half = Math.min(WIDEST, 6 + age);
  for (let out = -half; out <= half; out++) {
    const seed = hashInt(out * 19 + (time >> 2) * 7) % 16;
    if (seed < 14 - (age / LASTS) * 14) {
      painter.use(seed % 3 ? foam : thin).rect(x + out, y - 1, 1, seed % 5 === 0 ? 2 : 1);
    }
  }
}

function drawThreads(painter, { x, y, time }) {
  const [foam, thin, body] = FX_COLORS.floodSpout;
  THREADS.forEach((out, i) => {
    const age = time - LANDS - 4 - i * 2;
    if (age < 0) {
      return;
    }

    const lead = Math.min(KERB, Math.round(PULL * age * age + 0.5 * age));
    const tail = Math.max(0, Math.round(PULL * (age - 14) ** 2 * Math.sign(age - 14)));
    if (lead > tail) {
      painter.use(i % 2 ? thin : body).rect(x + out, y + tail, 1, lead - tail);
      painter.use(foam).rect(x + out, y + lead - 1, 1, 1);
    }
  });
}

export function drawSpill(painter, spout) {
  const age = spout.time - LANDS;
  if (age < 0 || age > LASTS) {
    return;
  }

  drawSheet(painter, spout);
  drawThreads(painter, spout);
}
