import { rowAt } from '../bosses/signal-tyrant/place.js';
import { screenEdges } from '../fighters/arena-bounds.js';

// it gathers itself before it runs, so who has just stepped off the mark can still jump it
const SLOWEST = 0.6;
const SPEED = 2.3;
const GATHERS = 24;
const DAMAGE = 8;
const AHEAD = 8;
const SINKING = 0.3;
// no step of the floor is too high for it, but the wall at the end of the road is
const CLIMBS = 20;
export const WAVE = { rises: 9, sinks: 16, lasts: 78 };

export function releaseWave(game, { x, y, direction, lasts = WAVE.lasts }) {
  game.projectiles.push({
    ...{ kind: 'tyrantWave', side: 'enemy', x, y, direction, speed: SLOWEST },
    ...{ time: 0, sinksAt: lasts - WAVE.sinks, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isRunning = ({ time, sinksAt }) => time >= WAVE.rises && time < sinksAt;

function isAtEnd(game, { x, y, direction }) {
  const { left, right } = screenEdges(game);
  const ahead = x + direction * AHEAD;

  return ahead < left || ahead > right || rowAt(game, ahead) < y - CLIMBS;
}

export function runWave(game, wave) {
  if (wave.time < wave.sinksAt && isAtEnd(game, wave)) {
    wave.sinksAt = wave.time;
  }

  const gathered = Math.min(1, wave.time / GATHERS);
  wave.speed = wave.time < wave.sinksAt ? SLOWEST + (SPEED - SLOWEST) * gathered : SPEED * SINKING;
  wave.y = rowAt(game, wave.x);
  wave.dead = wave.time >= wave.sinksAt + WAVE.sinks;
}
