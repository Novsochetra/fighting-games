import { emitterSpots } from './emitters.js';
import { fillClipped, wrapX } from './motion.js';
import { drawSift } from './sift.js';

const GRAINS = 7;
const FALL_TICKS = 40;

// sand runs off a ledge in spells, so a stream thins out, stops and starts again
function flowOf(spot, tick) {
  const swell = Math.sin(tick * 0.006 + spot.index * 2.4) + Math.sin(tick * 0.017 + spot.index);

  return Math.max(0, Math.min(1, swell * 0.55 + 0.7));
}

// grains fall faster as they go, like real sand, and land in the same place every time
function grainAt(spot, { grain, tick, fall }) {
  const age = wrapX(tick + (grain * FALL_TICKS) / GRAINS + spot.index * 13, FALL_TICKS);
  const progress = age / FALL_TICKS;

  return {
    x: spot.x + (grain % 3 === 0 ? 1 : 0),
    y: spot.y + Math.round(progress * progress * fall),
    progress,
  };
}

// water drips (`drops`): one drop at a time, three pixels long, falling with no trail and
// splashing where it lands
function drawDrip(painter, spot, { tick, fall, colors }) {
  const [light, dark] = colors;
  const age = wrapX(tick + spot.index * 29, FALL_TICKS * 2);
  if (age < FALL_TICKS) {
    const progress = age / FALL_TICKS;
    painter.use(light).alpha(0.9);
    fillClipped(painter, {
      x: spot.x,
      y: spot.y + Math.round(progress * progress * fall),
      width: 1,
      height: 3,
    });
  } else if (age < FALL_TICKS + 6) {
    const splash = age - FALL_TICKS;
    painter.use(light).alpha(1 - splash / 6);
    fillClipped(painter, {
      x: spot.x - 1 - (splash >> 1),
      y: spot.y + fall - 1,
      width: 1,
      height: 1,
    });
    fillClipped(painter, {
      x: spot.x + 1 + (splash >> 1),
      y: spot.y + fall - 1,
      width: 1,
      height: 1,
    });

    painter.use(dark).alpha(0.4);
    fillClipped(painter, { x: spot.x - 1, y: spot.y + fall, width: 3, height: 1 });
  }

  painter.alpha(1);
}

function drawStream(painter, spot, { tick, fall, colors }) {
  const flow = flowOf(spot, tick);
  if (flow <= 0) {
    return;
  }

  const [light, dark] = colors;
  painter.use(light).alpha(0.3 * flow);
  fillClipped(painter, { x: spot.x, y: spot.y, width: 1, height: fall });
  for (let grain = 0; grain < Math.ceil(GRAINS * flow); grain++) {
    const { x, y, progress } = grainAt(spot, { grain, tick, fall });
    const landing = y + 1 >= spot.y + fall;
    painter.alpha(flow * (1 - progress * 0.4));
    fillClipped(painter, { x, y, width: 1, height: landing ? 1 : 2 });
  }

  painter.use(dark).alpha(0.35 * flow);
  fillClipped(painter, { x: spot.x - 1, y: spot.y + fall, width: 3, height: 1 });
}

function drawOf({ drops, sifts }) {
  if (sifts) {
    return drawSift;
  }

  return drops ? drawDrip : drawStream;
}

// sand off a ledge, or water in `drops`, or dry earth that `sifts` out of a crack in loose grains
export function drawTrickle(painter, { effect, tick, cameraX, colors }) {
  const draw = drawOf(effect);
  for (const spot of emitterSpots(effect, cameraX)) {
    const fall = effect.emitters[spot.index].fall;
    draw(painter, spot, { tick, fall, colors: colors.trickle });
  }

  painter.alpha(1);
}
