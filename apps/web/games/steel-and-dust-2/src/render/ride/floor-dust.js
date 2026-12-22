import { tileHash } from '../tiles/tile-cells.js';
import { isDrawable } from './ride-art.js';

// a floor of pieces warns the heroes of its fall: dust comes out of the cracks between them, oftener
// the nearer it is to giving
const PUFF_TICKS = 30;
const BEATS = { still: 190, lit: 90, giving: 38 };
const CRUMB_TICKS = 26;
const CRUMB_FALL = 0.075;
const BURST = 26;
const BURST_TICKS = 24;

const beatOf = ({ ride, lit }) => (ride ? BEATS.giving : BEATS[lit ? 'lit' : 'still']);

function drawPuff(painter, { puffs, x, floor, age }) {
  const puff = puffs[Math.floor((age / PUFF_TICKS) * puffs.length)];
  if (isDrawable(puff)) {
    const { image } = puff;
    painter.context.drawImage(image, x - Math.round(image.width / 2), floor - image.height + 1);
  }
}

function drawCrumbs(painter, { x, floor, age, seed, colors }) {
  for (let grain = 0; grain < 1 + (seed % 3); grain++) {
    const since = age - grain * 5;
    if (since >= 0 && since < CRUMB_TICKS) {
      const size = 1 + ((seed + grain) % 2);
      const down = Math.round(9 + CRUMB_FALL * since * since);
      painter.use(grain % 2 ? colors.crumb : colors.dust);
      painter.rect(x + ((seed + grain * 3) % 5) - 2, floor + down, size, size);
    }
  }
}

function drawBurst(painter, { middle, floor, since, colors }) {
  for (let i = 0; i < BURST; i++) {
    const seed = tileHash(i, floor);
    const side = i % 2 ? 1 : -1;
    const out = (seed % 40) + since * (0.2 + (seed % 5) * 0.12);
    const rise = (1 + (seed % 7) * 0.22) * since - 0.11 * since * since;
    const size = 1 + (seed % 3 === 0) + (seed % 11 === 0);
    painter.use(i % 3 ? colors.crumb : colors.dust);
    painter.rect(Math.round(middle + side * out), Math.round(floor - rise), size, size);
  }
}

export function drawFloorDust(painter, { breaks, middle, floor, ride, lit, tick, colors }) {
  const since = ride ? ride.time - ride.brace : -1;
  if (since >= 0) {
    if (since < BURST_TICKS) {
      drawBurst(painter, { middle, floor, since, colors });
    }

    return;
  }

  const beat = beatOf({ ride, lit });
  breaks.pieces.forEach((piece, index) => {
    const at = tick + index * 71;
    const seed = tileHash(Math.floor(at / beat), index);
    const [x, age] = [middle + piece.x + 1, at % beat];
    if (age < PUFF_TICKS) {
      drawPuff(painter, { puffs: breaks.puffs, x, floor, age });
    }

    drawCrumbs(painter, { x, floor, age, seed, colors });
  });
}
