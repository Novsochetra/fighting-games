import { waterAt, waterBetween } from '../../data/missions/moats.js';
import { groundAt } from '../../data/missions/terrain.js';

export { groundAt, waterAt, waterBetween };

// the tallest step a fighter walks up or down without jumping or falling
export const STEP_UP = 8;

// the row a hero's ultimate runs on and its beasts, thorns and flames rise from: the ground, or over a lake
// crossed on one deck that deck's own (`footing`), as the bed is far under it, and so over a hole fought over on
// its paving (`paved`)
export function footingAt(terrain, x) {
  const { paved } = terrain;
  if (paved && x >= paved.from && x <= paved.to) {
    return paved.y;
  }

  return waterAt(terrain, x)?.footing ?? groundAt(terrain, x);
}

function spans(platform, x) {
  return x >= platform.x && x <= platform.x + platform.width;
}

// the first surface at or below y: the ground is solid, a platform only catches what is above it
export function floorBelow(terrain, x, y) {
  let floor = groundAt(terrain, x);
  for (const platform of terrain.platforms) {
    if (platform.y < floor && platform.y >= y && spans(platform, x)) {
      floor = platform.y;
    }
  }

  return floor;
}

export function platformUnder(terrain, x, y) {
  return terrain.platforms.find((platform) => platform.y === y && spans(platform, x)) ?? null;
}

// the solid deck (a bridge, an old span, a boat) no more than a step over or under those feet
export function bridgeAt(terrain, x, y) {
  const isBridge = (deck) => deck.afloat && Math.abs(deck.y - y) <= STEP_UP && spans(deck, x);

  return terrain.platforms.find(isBridge) ?? null;
}

const DECK_SEARCH = 160;

// a body set down over a lake stands on the nearest deck rather than sinking
export function footingNear(terrain, x) {
  if (!waterAt(terrain, x)?.lake) {
    return x;
  }

  for (let step = 0; step <= DECK_SEARCH; step++) {
    for (const spot of [x + step, x - step]) {
      if (floorBelow(terrain, spot, -Infinity) < groundAt(terrain, spot)) {
        return spot;
      }
    }
  }

  return x;
}

// a fighter on the ground cannot walk into a rise taller than a step
export function isWall(terrain, toX, feetY) {
  return groundAt(terrain, toX) < feetY - STEP_UP;
}

// the x where the first face too tall to walk up begins, within `reach` of a fighter walking
// toward `side`, or null; its feet follow slopes, small steps and the platform under it on the
// way, so a hill is never mistaken for a wall
export function faceAhead(terrain, { x, y }, side, reach) {
  let feetY = y;
  for (let step = 1; step <= reach; step++) {
    const column = Math.floor(x + side * step);
    if (isWall(terrain, column, feetY)) {
      return side > 0 ? column : column + 1;
    }

    feetY = floorBelow(terrain, column, feetY);
  }

  return null;
}
