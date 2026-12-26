import { FX_COLORS } from '../../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../../config.js';
import { GALLOP_PACE, GALLOP_STRIDE } from '../../../data/gallop-run.js';
import { WAKE } from '../../../data/gallop-scenery.js';
import { trait } from '../ambient/motion.js';
import { drawLakeFrame } from '../lake-sprites.js';

const SALT = 8800;
const LANE = 520;
const COUNT = 7;
const FIRST = 199;
// under this pace the water only laps
const CALM = 1.2;

const shareOf = ({ speed }) => Math.min(1, speed / GALLOP_PACE.full);

export function streaksOf(run) {
  const share = Math.max(0, (run.speed - CALM) / (GALLOP_PACE.full - CALM));
  if (share <= 0) {
    return [];
  }

  return Array.from({ length: COUNT }, (_, i) => {
    const depth = i / COUNT;
    const passed = run.way * (0.95 + depth * 0.75);
    const x = (((trait(SALT, i) * LANE - passed) % LANE) + LANE) % LANE;

    return {
      x: x - 60,
      y: FIRST + Math.floor(depth * 17),
      width: Math.round((10 + depth * 34) * share * (0.6 + trait(SALT + 1, i) * 0.6)),
      alpha: (0.1 + 0.16 * depth) * share,
    };
  });
}

export function drawStreaks(painter, { run, cameraX }) {
  painter.use(FX_COLORS.jadeFoam);
  for (const { x, y, width, alpha } of streaksOf(run)) {
    if (width > 2 && x < VIEW_WIDTH) {
      painter.alpha(alpha).rect(cameraX + x, y, width, 1);
      painter.alpha(alpha * 0.5).rect(cameraX + x + width, y, width >> 1, 1);
    }
  }

  painter.alpha(1);
}

export const rollOf = ({ gait }) =>
  Math.floor(((gait % GALLOP_STRIDE.frames) / GALLOP_STRIDE.frames) * 6);

export function drawBowWave(painter, { raft, run, sheets, gallop }) {
  const share = shareOf(run);
  if (share < 0.15) {
    return;
  }

  const { context } = painter;
  context.globalAlpha = Math.min(1, share * 1.6);
  drawLakeFrame(context, sheets, {
    name: 'npBowWave',
    frame: rollOf(gallop.horse),
    x: raft.x + raft.width - 5,
    y: 200,
  });
  context.globalAlpha = 1;
}

// the foam it leaves astern lies still on the water, so it falls behind as fast as that goes by
const wakeFrame = ({ way }) => Math.floor(way / WAKE.step) % WAKE.frames;

export function drawWake(painter, { raft, run, sheets }) {
  const share = shareOf(run);
  if (share < 0.15) {
    return;
  }

  const { context } = painter;
  context.globalAlpha = Math.min(1, share * 1.2);
  const place = { x: raft.x + WAKE.inside, y: WAKE.y };
  drawLakeFrame(context, sheets, { name: 'npSternFoam', frame: wakeFrame(run), ...place });
  context.globalAlpha = 1;
}
