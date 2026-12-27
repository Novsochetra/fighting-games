import { screenEdges } from '../../fighters/arena-bounds.js';
import { takeRow } from '../../fighters/hover.js';
import { runShadow } from '../../hazards/krut-shadow.js';
import { currentZone } from '../../stage/mission.js';
import { groundAt } from '../../stage/terrain.js';
import { callStorm, showEyes } from '../storm-front.js';
import { OUTSIDE } from './room.js';

const EYES = { up: 38, in: 30 };
const LOW = 3;

export const bringDust = (game, boss, { dust }) => callStorm(game, boss, { storm: dust });

// inside the storm nobody sees which way he goes: he is at one end of it or the other
export function hideInStorm(game, boss) {
  const { left, right } = screenEdges(game);
  const side = Math.random() < 0.5 ? -1 : 1;

  boss.x = side < 0 ? left - OUTSIDE : right + OUTSIDE;
  boss.facing = -side;
  boss.vx = 0;
  takeRow(boss, groundAt(game.terrain, side < 0 ? left : right) - LOW);
}

// a road with no dust to hide him has none for his eyes to show in, so his shadow runs ahead of him
function warnByShadow(game, boss, ticks) {
  const { left, right } = screenEdges(game);
  const [from, to] = boss.facing > 0 ? [left, right] : [right, left];

  runShadow(game, boss, { from, to, ticks });
}

export function kindleEyes(game, boss, { eyes }) {
  const { left, right } = screenEdges(game);
  const x = boss.facing > 0 ? left + EYES.in : right - EYES.in;
  // off the screen the ground may stand higher than where he comes out
  const y = groundAt(game.terrain, x) - LOW - EYES.up * boss.scale;

  showEyes(game, { x, y, ticks: eyes.ticks });
  if (!currentZone(game)?.storm) {
    warnByShadow(game, boss, eyes.ticks);
  }

  game.io.sfx('warn', false, { x });
}
