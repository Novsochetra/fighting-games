import { STEP_UP, floorBelow, platformUnder } from '../../stage/terrain.js';
import { HOP_REACH } from './hop.js';

const STRIDE = 8;

const isOver = (roof, { x }) => x > roof.x && x < roof.x + roof.width;

// whether a raider up on the roof could walk on from its end, hopping what is in his way, to the hero
function leadsTo(terrain, { x, width, y }, hero) {
  const side = hero.x < x ? -1 : 1;
  let feetY = y;
  for (let spot = side < 0 ? x : x + width; (hero.x - spot) * side > 0; spot += side * STRIDE) {
    const floor = floorBelow(terrain, spot, feetY - HOP_REACH);
    if (floor - feetY > STEP_UP) {
      return false;
    }

    feetY = floor;
  }

  return Math.abs(feetY - hero.y) <= STEP_UP;
}

const roofUnder = (terrain, hero) => {
  const deck = platformUnder(terrain, hero.x, hero.y);

  return deck?.roof ? deck : null;
};

const roofLeadingTo = (terrain, raider, hero) =>
  terrain.platforms.find(
    (one) => one.roof && raider.y > one.y && isOver(one, raider) && leadsTo(terrain, one, hero),
  );

// a roof (`roof`) is a road of its own: whoever stands under it leaps up through it, from however far
// down, so a hero up there never leaves his raiders waiting below; nor does one on the bank it leads on to,
// on a road whose raiders find a way (`raidersFindAWay` on its mission)
export function planRoofLeap(terrain, raider, { hero, road }) {
  const roof = road?.raidersFindAWay
    ? roofLeadingTo(terrain, raider, hero)
    : roofUnder(terrain, hero);
  if (!roof || !isOver(roof, raider) || raider.y <= roof.y) {
    return null;
  }

  return { action: 'hop', toX: raider.x, faceX: null, rise: raider.y - roof.y };
}
