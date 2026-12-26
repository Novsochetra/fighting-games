import { VIEW_WIDTH } from '../../../config.js';
import { BALAHA } from '../../../data/gallop-run.js';
import { strideFrame } from '../../../sim/gallop/gait.js';
import { trait } from '../ambient/motion.js';
import { drawLakeFrame } from '../lake-sprites.js';

const OUT = 40;
// so far out the rings he leaves are faint, and unevenly spaced
const RINGS = { count: 5, apart: 22, loose: 14, alpha: 0.42 };
const THINS = 70;

// where he is on the screen far out: from left to right, as he comes and as he goes. Coming, he turns
// back to the raft out of sight on the right, and runs in from there
export function farHorse({ mode, clock }) {
  const ticks = mode === 'far' ? BALAHA.far.ticks : BALAHA.gone;

  return {
    x: (clock / ticks) * (VIEW_WIDTH + OUT * 2) - OUT,
    facing: 1,
    alpha: mode === 'far' ? 1 : Math.min(1, (ticks - clock) / THINS),
  };
}

function drawRings(context, sheets, { x, facing, alpha }) {
  context.globalCompositeOperation = 'lighter';
  for (let i = 1; i <= RINGS.count; i++) {
    const age = i / (RINGS.count + 1);
    const ring = {
      name: 'npHoofRings',
      frame: Math.floor(age * 4),
      x: x - facing * (i * RINGS.apart + trait(i, 3) * RINGS.loose),
    };
    context.globalAlpha = alpha * RINGS.alpha * (1 - age * 0.7);
    drawLakeFrame(context, sheets, { ...ring, y: BALAHA.far.y + 1 });
  }

  context.globalAlpha = 1;
  context.globalCompositeOperation = 'source-over';
}

export function drawFarHorse(painter, { gallop, sheets }) {
  const { horse } = gallop;
  if (!['far', 'farewell'].includes(horse.mode)) {
    return;
  }

  const place = farHorse(horse);
  const { context } = painter;
  drawRings(context, sheets, place);
  context.globalAlpha = place.alpha;
  drawLakeFrame(context, sheets, {
    name: 'npHorseFar',
    frame: strideFrame(horse),
    x: place.x,
    y: BALAHA.far.y,
    facing: place.facing,
  });
  context.globalAlpha = 1;
}
