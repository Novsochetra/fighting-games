import { VIEW_WIDTH } from '../../../config.js';
import { LEAF_SHAPES } from '../../../data/leaf-shapes.js';
import { clamp } from '../../../lib/math.js';
import { drawLeaf, tonesOfLeaf } from './blown-leaves.js';
import { gustOf } from './gust-way.js';
import { TAU, trait } from './motion.js';
import { drawWindWisp } from './wind-wisp.js';
import { blownTo, pathAt, windPath } from './wind-path.js';

const SPEED = 3.4;
const LEAVES = 6;
const LEAF_REACH = 90;
const WISPS = 11;
const LONGEST = 84;
const SALT = 300;
const ROWS = [20, 190];
// the wisps die away over the end of a gust, not all at once
const LULL = 0.2;

function drawLeaves(painter, { since, tick, path, side, colors }) {
  for (let leaf = 0; leaf < LEAVES; leaf++) {
    const seed = leaf + 700;
    const far = since * (SPEED + 0.5) + 8 - trait(seed, 0) * LEAF_REACH;
    const x = Math.round(blownTo(far, side));
    const { row, share } = pathAt(path, x);
    const y = row - 9 - trait(seed, 1) * 24 + Math.sin(tick * 0.13 + leaf) * 5;
    const turns = LEAF_SHAPES[leaf % LEAF_SHAPES.length];
    const rows = turns[Math.floor(tick / 6 + leaf) % turns.length];
    const tones = tonesOfLeaf(colors.leaves[leaf % colors.leaves.length]);
    if (share > 0) {
      drawLeaf(painter, rows, { x, y: Math.round(y), tones, isMirrored: side < 0 });
    }
  }
}

function wispAt(i, { effect, tick, side, share }) {
  const [top, bottom] = effect.rows ?? ROWS;
  const seed = i + SALT;
  const isDeep = trait(seed, 4) > 0.5;
  const length = Math.round((36 + trait(seed, 2) * (LONGEST - 36)) * share);
  const way = VIEW_WIDTH + 2 * LONGEST;
  const speed = 5.5 + trait(seed, 1) * 3 + (isDeep ? 1.5 : 0);
  const far = ((trait(seed, 0) * way + tick * speed) % way) - LONGEST;

  return {
    x: Math.round(side > 0 ? far : VIEW_WIDTH - far - length),
    y: Math.round(top + ((i + trait(seed, 3)) / WISPS) * (bottom - top)),
    length,
    isDeep,
    bend: 2 + trait(seed, 5) * 2.5,
    phase: trait(seed, 6) * TAU + tick * 0.03,
  };
}

const strengthOf = ({ phase, share }) =>
  phase === 'warning' ? share : clamp((1 - share) / LULL, 0, 1);

// the dust along the ground is drawn by gust-bank.js
export function drawSandGust(painter, { effect, tick, colors, game }) {
  const wind = gustOf(game);
  if (!wind || wind.phase === 'over') {
    return;
  }

  const { side, since } = wind;
  painter.alpha(1);
  drawLeaves(painter, { since, tick, path: windPath(game, side), side, colors });

  const strength = strengthOf(wind);
  const [bright, middle] = colors.windWisps;
  for (let i = 0; i < WISPS; i++) {
    const share = clamp(strength * 1.6 - trait(i + SALT, 7) * 0.6, 0, 1);
    const wisp = wispAt(i, { effect, tick, side, share });
    if (share > 0.2) {
      drawWindWisp(painter, wisp, [bright, middle]);
    }
  }
}
