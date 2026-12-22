import { highestSurfaceAt } from '../../data/missions/terrain.js';
import { clamp } from '../../lib/math.js';
import { arenaBounds, screenEdges } from '../fighters/arena-bounds.js';
import { missionOf } from '../stage/mission.js';
import { groundAt } from '../stage/terrain.js';

// where a pair sits and perches on a road that was not laid out for it
const PLINTH_IN = 72;
const PERCH_UP = 72;

export function pairGroundAt(game, x) {
  const zone = missionOf(game).zones.find((each) => x >= each.left && x <= each.right);
  if (zone?.pair) {
    return zone.pair;
  }

  const { left, right } = screenEdges(game);

  return {
    plinths: [left + PLINTH_IN, right - PLINTH_IN],
    rise: 0,
    faces: [1, -1],
    perch: { x: (left + right) / 2, up: PERCH_UP },
  };
}

export const nearestPlinth = ({ plinths }, x) =>
  plinths.reduce((best, at) => (Math.abs(at - x) < Math.abs(best - x) ? at : best));

export function sittingFace({ plinths, faces }, x) {
  const [near, far] = plinths.map((plinth) => Math.abs(plinth - x));

  return near <= far ? faces[0] : faces[1];
}

export function plinthSpot(game, { rise }, x) {
  const top = highestSurfaceAt(game.terrain, x);

  return { x, y: Math.min(top, groundAt(game.terrain, x) - rise) };
}

export function perchSpot(game, boss) {
  const { perch } = boss.ai.ground ?? pairGroundAt(game, boss.x);

  return { x: perch.x, y: groundAt(game.terrain, perch.x) - perch.up };
}

export function floorSpot(game, boss, x) {
  const { min, max } = arenaBounds(game, boss);
  const inside = clamp(x, min, max);

  return { x: inside, y: groundAt(game.terrain, inside) };
}
