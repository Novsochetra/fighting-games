import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { WAKING, WALL_STEP } from '../../data/wall-soldiers.js';
import { heroNear } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { createFighter } from '../fighters/create-fighter.js';
import { refreshPose } from '../pose/refresh-pose.js';

// the soldiers' places in a carved wall. One is `asleep` while its carving is whole, `waking` while the
// light runs round it, `empty` once he has stepped out, and `filling` while he comes back as light
export const createWallPlaces = (places = []) =>
  places.map((place) => ({ ...place, state: 'asleep', time: 0 }));

const isSeen = ({ left, right }, { x }) =>
  x >= left + WALL_STEP.margin && x <= right - WALL_STEP.margin;

function nearest(places, x) {
  return places.reduce(
    (best, place) => (!best || Math.abs(place.x - x) < Math.abs(best.x - x) ? place : best),
    null,
  );
}

export function sleeperNear(game, { kind, x }) {
  const edges = screenEdges(game);
  const asleep = (game.wallPlaces ?? []).filter(
    (place) => place.state === 'asleep' && (!kind || place.kind === kind) && isSeen(edges, place),
  );

  return nearest(asleep, x);
}

export function homeOf(game, soldier) {
  const { home, kind, x } = soldier;
  if (home) {
    return home;
  }

  const empty = (place) => place.kind === kind && place.state === 'empty' && !place.soldier;

  return nearest((game.wallPlaces ?? []).filter(empty), x);
}

// wakes a soldier of the wall: `kind` picks who (anyone without it), `near` where along the road, a
// hero's own spot without it. Gives the soldier, who counts as standing in the zone from now on but
// can't be hit until he is out, or null when no carving in sight can wake
export function wakeSoldier(game, { kind, near } = {}) {
  const { left, right } = screenEdges(game);
  const x = near ?? heroNear(game, (left + right) / 2).x;
  const place = sleeperNear(game, { kind, x });
  if (!place) {
    return null;
  }

  const soldier = createFighter('enemy', place.kind, place.x, place.y);
  Object.assign(place, { state: 'waking', time: 0, soldier });
  Object.assign(soldier, {
    facing: place.facing,
    state: 'waking',
    home: place,
    inStone: { parts: WAKING, time: 0 },
  });

  refreshPose(soldier);
  game.fighters.push(soldier);

  return soldier;
}

// a soldier due in a wave steps out of the wall, unless he comes by boat or no carving of his is near
export const wakeInWall = (game, { kind, ambush }) =>
  Boolean(ENEMY_TYPES[kind].wakes) && ambush !== 'boat' && wakeSoldier(game, { kind }) !== null;
