import { screenEdges } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';

// it gathers itself before it runs, so who has just stepped off the mark can still jump it
const SLOWEST = 0.5;
const SPEED = 2.3;
const GATHERS = 26;
const DAMAGE = 8;
const AHEAD = 6;
const CLIMBS = 20;
const LASTS = 86;
export const DUST = { rises: 10, settles: 14 };

export function releaseDust(game, { x, y, direction }) {
  game.projectiles.push({
    ...{ kind: 'hunterDust', side: 'enemy', x, y, direction, speed: SLOWEST },
    ...{ time: 0, settlesAt: LASTS, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isRunning = ({ time, settlesAt }) => time >= DUST.rises && time < settlesAt;

function isAtEnd(game, { x, y, direction }) {
  const { left, right } = screenEdges(game);
  const ahead = x + direction * AHEAD;

  return ahead < left || ahead > right || groundAt(game.terrain, ahead) < y - CLIMBS;
}

export function runDust(game, dust) {
  if (dust.time < dust.settlesAt && isAtEnd(game, dust)) {
    dust.settlesAt = dust.time;
  }

  const gathered = Math.min(1, dust.time / GATHERS);
  const speed = SLOWEST + (SPEED - SLOWEST) * gathered;
  dust.speed = dust.time < dust.settlesAt ? speed : 0;
  dust.y = groundAt(game.terrain, dust.x);
  dust.dead = dust.time >= dust.settlesAt + DUST.settles;
}
