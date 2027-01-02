import { screenEdges } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';

// it gathers itself before it runs, so who has just stepped off the mark can still jump it
const SLOWEST = 0.6;
const SPEED = 2.4;
const GATHERS = 24;
const DAMAGE = 8;
const AHEAD = 8;
// it runs up a root, but not up the wall at the end of the court
const CLIMBS = 20;
export const WAVE = { rises: 8, sinks: 14, lasts: 84 };

export function releaseWave(game, { x, direction }) {
  game.projectiles.push({
    ...{ kind: 'siegeWave', side: 'enemy', x, y: groundAt(game.terrain, x), direction },
    ...{ speed: SLOWEST, time: 0, sinksAt: WAVE.lasts, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isRunning = ({ time, sinksAt }) => time >= WAVE.rises && time < sinksAt;

function isAtEnd(game, { x, y, direction }) {
  const { left, right } = screenEdges(game);
  const ahead = x + direction * AHEAD;

  return ahead < left || ahead > right || groundAt(game.terrain, ahead) < y - CLIMBS;
}

export function runWave(game, wave) {
  if (wave.time < wave.sinksAt && isAtEnd(game, wave)) {
    wave.sinksAt = wave.time;
  }

  const gathered = Math.min(1, wave.time / GATHERS);
  wave.speed = wave.time < wave.sinksAt ? SLOWEST + (SPEED - SLOWEST) * gathered : SLOWEST;
  wave.y = groundAt(game.terrain, wave.x);
  wave.dead = wave.time >= wave.sinksAt + WAVE.sinks;
}
