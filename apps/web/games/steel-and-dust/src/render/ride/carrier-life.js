import { TAU, trait } from '../scene/ambient/motion.js';

// a carrier that sheds dust (`dust`) drops a few specks from under its deck every so often, a
// few more while its zone's wind gusts; each falls a little way and is gone
const PUFF_EVERY = 20;
const FALL_TICKS = 40;
const FALL_SPEED = 0.6;
const SALT = 4300;

function drawPuff(painter, { puff, age, under, gusting }) {
  const count = 2 + (trait(SALT + puff, 0) < 0.5 ? 1 : 0) + (gusting ? 2 : 0);
  painter.alpha(1 - age / FALL_TICKS);
  for (let i = 0; i < count; i++) {
    const seed = SALT + puff * 7 + i;
    const x = under.left + Math.round(trait(seed, 1) * under.width);
    const y = under.bottom + Math.round(age * FALL_SPEED * (0.7 + trait(seed, 2) * 0.6));
    painter.rect(x + Math.round(Math.sin(age / 9 + i) * 1.5), y, 1, 1);
  }
}

export function drawCarrierDust(painter, { carrier, under, tick, gusting, colors }) {
  if (!carrier.dust || !colors.dust) {
    return;
  }

  painter.use(colors.dust);
  const latest = Math.floor(tick / PUFF_EVERY);
  for (let puff = latest; puff * PUFF_EVERY > tick - FALL_TICKS; puff--) {
    drawPuff(painter, { puff, age: tick - puff * PUFF_EVERY, under, gusting });
  }

  painter.alpha(1);
}

// a rope that sways (`ropeSway`, how far at its top) leans out of phase with the others over about
// a second, its foot staying on the carrier: laid as runs of rows that share one lean
const SWAY_PERIOD = 60;

export function drawSwayingRope(painter, { x, top, foot, lean, colors }) {
  const height = foot - top;
  let runTop = top;
  let runShift = Math.round(lean);
  for (let y = top + 1; y <= foot; y++) {
    const shift = Math.round(lean * (1 - (y - top) / height));
    if (shift !== runShift || y === foot) {
      painter.use(colors.ropeEdge).rect(x + runShift - 1, runTop, 3, y - runTop);
      painter.use(colors.rope).rect(x + runShift, runTop, 1, y - runTop);
      runTop = y;
      runShift = shift;
    }
  }
}

export const ropeLean = (carrier, { tick, index }) =>
  carrier.ropeSway * Math.sin((tick / SWAY_PERIOD) * TAU + index * 2.1);
