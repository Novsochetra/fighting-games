import { clamp } from '../../lib/math.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { footingAt } from '../stage/terrain.js';

export function rushTarget({ targets }, index) {
  const alive = targets.filter((target) => target.state !== 'ko' && !target.removed);

  return alive.length ? alive[index % alive.length] : null;
}

// where a hero who rushes from raider to raider strikes `target` from, `reach` px off it: he keeps to
// the side he comes from, so he drives them on; past a screen edge he takes the other. With nobody
// there he goes `stepOn` px on
export function rushSpot(game, player, { target, reach, stepOn }) {
  const { min, max } = arenaBounds(game, player);
  if (!target) {
    const x = clamp(player.x + player.facing * stepOn, min, max);

    return { x, y: footingAt(game.terrain, x), target, facing: player.facing };
  }

  const side = target.x >= player.x ? 1 : -1;
  const away = reach * target.scale;
  const near = target.x - side * away;
  const x = near < min || near > max ? target.x + side * away : near;

  return {
    x: clamp(x, min, max),
    y: Math.min(target.y, footingAt(game.terrain, x)),
    target,
    facing: target.x >= x ? 1 : -1,
  };
}

export function moveAlong(player, { from, spot }, along) {
  player.x = from.x + (spot.x - from.x) * along;
  player.y = from.y + (spot.y - from.y) * along;
}
