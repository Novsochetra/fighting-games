import { FX_COLORS } from '../../../art/fx-colors.js';
import { trait } from '../ambient/motion.js';

const SALT = 911;

// from this width on a foot is a bank: the lake only laps here and there along it
const BANK = 60;

// broken water round what stands in it, trailing off behind it as the lake runs by: clumps and
// gaps of their own lengths, as even dots read as stitching
export function drawFootFoam(painter, { x, width, y, tick, trail = 0 }) {
  painter.use(FX_COLORS.jadeFoam).alpha(width > BANK ? 0.34 : 0.5);

  const left = Math.round(x - width / 2);
  const loose = width > BANK ? 4 : 1;
  let from = -trail;
  for (let i = SALT + (tick >> 3); from < width; i++) {
    const long = 1 + Math.floor(trait(i, 0) * 4 * Math.sqrt(loose));
    const low = Math.floor(trait(i, 1) * (1 + loose));
    painter.rect(left + from, y + low, Math.min(long, width - from), 1);
    from += long + 1 + Math.floor(trait(i, 2) * (from < 0 ? 9 : 5) * loose);
  }

  painter.alpha(1);
}

// foam round each foot of what stands on more than one, `feet` as in gallop-fields.js
export function drawFeetFoam(painter, { x, feet, y, tick }) {
  feet.forEach(([along, width]) => {
    drawFootFoam(painter, { x: x + along, width: width + 2, y, tick, trail: 4 + (width >> 1) });
  });
}
