import { FX_COLORS } from '../../art/fx-colors.js';
import { hashInt } from '../../lib/math.js';

// the grit a thrown stone of this road loses as it flies: a grain every so many ticks, how many of them hang behind it,
// and how the air holds them back
const EVERY = 3;
const GRAINS = 6;
const LAGS = 0.86;
const SINKS = 0.03;
const WIDE = 4;
const TONES = [FX_COLORS.stoneGritLight, FX_COLORS.stoneGrit, FX_COLORS.stoneGrit];

const between = (key, reach) => (hashInt(key) % (reach * 2 + 1)) - reach;

// each lies where the stone was as it came off, a little on by now, and the oldest are the fewest
export function drawRockTrail(painter, { x, y, vy, time, speed, direction }) {
  const newest = Math.floor(time / EVERY);

  for (let i = 0; i < Math.min(GRAINS, newest); i++) {
    const shed = newest - i;
    const age = time - shed * EVERY + 4;
    if (i > 3 && shed % 2) {
      continue;
    }

    const left = x - direction * speed * age * LAGS + between(shed, WIDE);
    const top = y - vy * age * LAGS + SINKS * age * age + between(shed + 31, WIDE);
    painter.use(TONES[shed % TONES.length]).rect(Math.round(left), Math.round(top), 1, 1);
    if (i < 2) {
      painter.rect(Math.round(left) + 1, Math.round(top) + (shed % 2), 1, 1);
    }
  }
}
