import { screenEdges } from '../fighters/arena-bounds.js';
import { lightChips } from '../bosses/signal-tyrant/dust.js';
import { smoothstep } from '../../lib/math.js';
import { isWall } from '../stage/terrain.js';

const SPEED = 5.2;
const DAMAGE = 13;
// it comes down from the cannon's mouth to its lane over so much of its way
const SINKS = 54;
const AHEAD = 12;
const UNDER = 10;
const STEP = 6;

const rowAlong = ({ from, lane }, gone) =>
  from.y + (lane - from.y) * smoothstep(Math.min(1, gone / SINKS));

const isStopped = ({ terrain }, { x, y, direction }) =>
  isWall(terrain, x + direction * AHEAD, y + UNDER);

export function wayOfBolt(game, { from, direction, lane }) {
  const { left, right } = screenEdges(game);
  const points = [];
  for (let gone = 0; ; gone += STEP) {
    const x = from.x + direction * gone;
    const y = rowAlong({ from, lane }, gone);
    if (x < left || x > right || isStopped(game, { x, y, direction })) {
      return points;
    }

    points.push({ x, y });
  }
}

export function fireBolt(game, { from, direction, lane }) {
  game.projectiles.push({
    ...{ kind: 'tyrantBolt', side: 'enemy', x: from.x, y: from.y, direction, speed: SPEED },
    ...{ from, lane, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export function flyBolt(game, bolt) {
  bolt.y = rowAlong(bolt, Math.abs(bolt.x - bolt.from.x));
  if (isStopped(game, bolt)) {
    bolt.dead = true;
    lightChips(game, { x: bolt.x, y: bolt.y, count: 12, up: 2.4 });
    game.projectiles.push({
      ...{ kind: 'tyrantBurst', side: 'enemy', x: bolt.x + bolt.direction * 6, y: bolt.y },
      ...{ direction: bolt.direction, speed: 0, time: 0, damage: 0, hitTargets: new Set() },
    });
    game.io.sfx('tyrantBursts', false, { x: bolt.x });
  }
}

export const BURST_LASTS = 16;

export function burnOut(game, burst) {
  burst.dead = burst.time >= BURST_LASTS;
}
