import { KING_COLORS } from '../../../art/king-colors.js';
import { KING_AT, kingSpots } from '../../../data/enemies/pressure-king-spots.js';
import { inLight } from '../../fx/fine-pixels.js';
import { fillBar } from '../../fx/whole-pixels.js';

const TIPS = { 'drill 0': KING_AT.drillReady, 'drill 1': KING_AT.drillRuns };
const THREADS = 5;
const TURNS = 0.07;
// how far to each side of its middle line the drill is at its root and at its point
const WIDE = { root: 13, point: 2 };

// light that runs along the drill's threads from root to point: the picture of it stands, and this is what turns
export function drawDrillSpin({ context }, { boss, at }) {
  const { pose, spins, time } = boss.duel;
  const tip = TIPS[pose.join(' ')];
  if (!tip || spins <= 0) {
    return;
  }

  const root = kingSpots(pose).lamp;
  context.fillStyle = spins > 0.6 ? KING_COLORS.glow : KING_COLORS.light;
  context.globalAlpha = 0.25 + 0.45 * spins;
  inLight(context, () => {
    for (let i = 0; i < THREADS; i++) {
      const share = (time * TURNS * (0.4 + spins) + i / THREADS) % 1;
      const ahead = root[0] + 12 + (tip[0] - root[0] - 16) * share;
      const up = root[1] + (tip[1] - root[1]) * share;
      drawThread(context, {
        ...{ x: at.x + boss.facing * ahead, y: at.y - up, way: boss.facing },
        half: Math.round(WIDE.root + (WIDE.point - WIDE.root) * share),
      });
    }
  });
  context.globalAlpha = 1;
}

function drawThread(context, { x, y, way, half }) {
  for (let row = -half; row <= half; row += 2) {
    fillBar(context, { x: x + way * row * 0.4, y: y + row, width: 2, height: 2 });
  }
}
