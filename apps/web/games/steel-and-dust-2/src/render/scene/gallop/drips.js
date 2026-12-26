import { FX_COLORS } from '../../../art/fx-colors.js';
import { trait } from '../ambient/motion.js';

const SALT = 9400;
// a man who came up out of the lake: how many drops run off him, how wide and high he is, and how long
// one falls
const MAN = { count: 9, wide: 18, high: 34, falls: 16 };
export const HORSE = { count: 16, wide: 46, high: 30, falls: 14 };

// `y` is the row the drops fall to; fewer are left the longer he has been out of the water
export function drawDrips(painter, { x, y, time, left, from = MAN }) {
  painter.use(FX_COLORS.jadeFoam);
  for (let i = 0; i < Math.round(from.count * left); i++) {
    const age = (time + i * 5) % from.falls;
    const begins = trait(SALT + i, 1) * from.high;
    const down = Math.min(begins, (age * age) / 6);
    painter.alpha(0.9 - (0.5 * age) / from.falls);
    painter.rect(
      x + Math.round((trait(SALT + i, 0) - 0.5) * from.wide),
      Math.round(y - begins + down),
      1,
      age > 5 ? 3 : 2,
    );
  }

  painter.alpha(1);
}
