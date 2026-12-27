import { fillClipped, trait, wrapX } from './motion.js';

const GRAINS = 11;
const FALL_TICKS = 46;
// how far to a side the last of its fall may carry a grain
const SPREAD = 3.4;
// what has run down so far: its rows from the ground up, each [from, width]
const HEAP = [
  [-3, 7],
  [-1, 4],
];
const HOP_TICKS = 9;

function drawGrain(painter, spot, { grain, tick, fall, colors }) {
  const seed = spot.index * 37 + grain;
  const age = wrapX(tick + trait(seed, 1) * FALL_TICKS, FALL_TICKS + HOP_TICKS);
  const aside = trait(seed, 2) - 0.5;
  const share = Math.min(1, age / FALL_TICKS);
  const x = Math.round(spot.x + aside * 2 + aside * 2 * SPREAD * share * share);
  const y = spot.y + Math.round(share * share * fall);

  painter.use(colors[grain % 3 === 1 ? 1 : 0]);
  if (age > FALL_TICKS) {
    const hop = Math.round(1 + (age - FALL_TICKS) / 4) * Math.sign(aside);
    fillClipped(painter, {
      x: x + hop,
      y: y - (age - FALL_TICKS < 5 ? 2 : 1),
      width: 1,
      height: 1,
    });
    return;
  }

  fillClipped(painter, { x, y, width: grain % 5 === 2 ? 2 : 1, height: grain % 4 === 0 ? 2 : 1 });
}

// sand running off a broken edge in whole grains, thicker and thinner by spells (`flow` 0 to 1), onto the little heap
// it has made
export function drawGrainFall(painter, spot, { tick, fall, flow, colors }) {
  const [light, dark] = colors;
  painter.alpha(1);
  HEAP.forEach(([from, width], row) => {
    const y = spot.y + fall - 1 - row;
    painter.use(dark);
    fillClipped(painter, { x: spot.x + from, y, width, height: 1 });
    painter.use(light);
    fillClipped(painter, { x: spot.x + 1, y, width: from + width - 1, height: 1 });
  });

  for (let grain = 0; grain < Math.ceil(GRAINS * flow); grain++) {
    drawGrain(painter, spot, { grain, tick, fall, colors });
  }
}
