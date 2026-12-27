import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { randomBetween } from '../../lib/math.js';
import { POOL_LEVEL, standsInWater } from '../../data/missions/moats.js';
import { currentZone, missionOf } from '../stage/mission.js';
import { waterRound } from '../stage/waded-water.js';
import { addDrops } from './sea-spray.js';

const zoneDust = (game) => (game.stage ? (FX_COLORS[currentZone(game)?.dust] ?? null) : null);

export const dustColor = (game) => zoneDust(game) ?? COLORS.dustTan;

// what comes down with old stone and wood: the zone's own dust, or the grey-green of old roots
export const rubbleDust = (game) => zoneDust(game) ?? FX_COLORS.rootDust;

export function addSparks(game, { x, y, count, color, speed }) {
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const velocity = randomBetween(speed * 0.4, speed);
    game.particles.push({
      kind: 'spark',
      x,
      y,
      vx: Math.cos(angle) * velocity,
      vy: Math.sin(angle) * velocity,
      life: randomBetween(8, 14) | 0,
      maxLife: 14,
      color: i % 3 ? color : COLORS.white,
    });
  }
}

export const isInWater = (game, { x, y }) =>
  Boolean(game.stage) && standsInWater(missionOf(game), { x, floor: y });

export function addDust(game, { x, y, count, color }) {
  if (isInWater(game, { x, y })) {
    addDrops(game, { x, level: POOL_LEVEL, count: count + 1 });

    return;
  }

  // none rises off a floor under water
  if (game.wading?.spans.length && waterRound(game.wading.spans, { x, y })) {
    return;
  }

  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'dust',
      x: x + randomBetween(-5, 5),
      y: y - 1,
      vx: randomBetween(-1, 1),
      vy: randomBetween(-0.6, -0.1),
      life: randomBetween(14, 24) | 0,
      maxLife: 24,
      size: 2,
      color: color || zoneDust(game) || COLORS.dustTan,
    });
  }
}
