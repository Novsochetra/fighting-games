import { fillClipped, trait, wrapX } from './motion.js';

const GRAINS = 26;
const FALL_TICKS = 52;
const SPREAD = 3;

// it runs hard, thins and all but stops, each stream on a beat of its own
function flowOf({ index }, tick) {
  const swell = Math.sin(tick * 0.011 + index * 2.4) + 0.6 * Math.sin(tick * 0.027 + index * 1.1);

  return Math.max(0.12, Math.min(1, swell * 0.5 + 0.5));
}

function drawGrain(painter, spot, { grain, tick, fall }) {
  const pace = FALL_TICKS * (0.8 + 0.4 * trait(grain, 1));
  const share = wrapX(tick + trait(grain + spot.index * 40, 2) * pace, pace) / pace;
  const stray = (trait(grain, 3) - 0.5) * 2 * SPREAD * share;
  const height = share > 0.25 ? 1 + Math.floor(trait(grain, 4) * 3) : 1;
  const y = spot.y + Math.round(share * share * fall);

  painter.alpha((0.35 + 0.5 * trait(grain, 5)) * (1 - share * 0.35));
  fillClipped(painter, {
    x: spot.x + Math.round(stray),
    y,
    width: 1,
    height: Math.min(height, Math.max(1, spot.y + fall - y)),
  });
}

const HEAP = [
  [-1, 2],
  [-3, 5],
  [-5, 10],
];

function drawHeap(painter, spot, { foot, colors: [light, dark] }) {
  HEAP.forEach(([left, width], i) => {
    const y = foot - HEAP.length + 1 + i;
    painter.use(dark).alpha(0.9);
    fillClipped(painter, { x: spot.x + left, y, width, height: 1 });
    painter.use(light).alpha(0.6);
    fillClipped(painter, { x: spot.x + left, y, width: Math.ceil(width / 3), height: 1 });
  });
}

function drawPuff(painter, spot, { foot, flow, tick, color }) {
  const puff = (tick % 24) / 24;
  painter.use(color).alpha(0.4 * flow * (1 - puff));
  for (const side of [-1, 1]) {
    fillClipped(painter, {
      x: spot.x + Math.round(side * (2 + puff * 6)),
      y: foot - 3 - Math.round(puff * 3),
      width: 2,
      height: 1,
    });
  }
}

// dry earth comes out of a crack in loose grains and short runs of them, never an unbroken line
export function drawSift(painter, spot, { tick, fall, colors }) {
  const flow = flowOf(spot, tick);
  painter.use(colors[0]);
  for (let grain = 0; grain < Math.ceil(GRAINS * flow); grain++) {
    drawGrain(painter, spot, { grain, tick, fall: fall - 2 });
  }

  const foot = spot.y + fall;
  drawHeap(painter, spot, { foot, colors });
  drawPuff(painter, spot, { foot, flow, tick, color: colors[0] });
}
