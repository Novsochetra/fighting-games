import { STANDING_REACH } from '../../data/enemies/raider-reach.js';
import { STEP_UP, floorBelow, isWall, waterAt } from '../stage/terrain.js';

// how far a raider is drawn { behind, before } his spot as he stands, on a road where nobody stands half over a drop or
// in the face of a step (`keepsWithin` on its mission: by how much he still may); null elsewhere, and for a boss
export function reachOf(road, { def }) {
  const reach = STANDING_REACH[def?.sprite];
  if (road?.keepsWithin === undefined || !reach) {
    return null;
  }

  return { behind: reach[0] - road.keepsWithin, before: reach[1] - road.keepsWithin };
}

// how far off, within `reach` px toward `side`, the floor ends in a drop or at a face too tall to walk up; null where it
// goes on
export function brinkToward(terrain, { x, y }, side, reach) {
  let feetY = y;
  for (let at = 1; at <= reach; at++) {
    const column = x + side * at;
    const floor = floorBelow(terrain, column, feetY);
    const isFace = isWall(terrain, column, feetY);
    if (isFace || floor - feetY > STEP_UP) {
      return { at, isFace, isWater: waterAt(terrain, column) !== null };
    }

    feetY = floor;
  }

  return null;
}

// which way he has to go, by his own facing, to have all of him clear of the brinks on either side: 0 where he is, or
// where the other side has no more room for him. `slack` px he may stick out
export function wayIn({ terrain, road }, raider, slack = 0) {
  const reach = reachOf(road, raider);
  if (!reach) {
    return 0;
  }

  const isOut = (way, over) =>
    brinkToward(
      terrain,
      raider,
      way * raider.facing,
      over + (way > 0 ? reach.before : reach.behind),
    ) !== null;
  const way = (isOut(1, -slack) && -1) || (isOut(-1, -slack) && 1) || 0;

  return way !== 0 && isOut(way, 1) ? 0 : way;
}

// whether he can be moved on toward `side` and still have floor under all of him
export function hasFloorToward(terrain, road, raider, side) {
  const reach = reachOf(road, raider);

  return (
    !reach ||
    !brinkToward(terrain, raider, side, 1 + (side === raider.facing ? reach.before : reach.behind))
  );
}
