import { depthAt, isDeep } from '../../data/missions/floods.js';
import { isOpenRoof, walksOffOpenRoof } from '../gallop/thatch.js';
import { deckRow } from '../stage/deck-entry.js';
import {
  STEP_UP,
  bridgeAt,
  floorBelow,
  footingNear,
  groundAt,
  isWall,
  platformUnder,
  waterAt,
} from '../stage/terrain.js';
import { isHovering } from './hover.js';

// a flat road keeps the old arithmetic exactly, so every helper here leaves it alone
export function isFlat(terrain) {
  return !terrain.heights && !terrain.platforms.length;
}

// on a flat road everyone is on one level, whatever their feet say
export function onOneLevel(terrain, first, second) {
  return isFlat(terrain) || Math.abs(first.y - second.y) <= STEP_UP;
}

export function floorUnder(terrain, fighter) {
  return floorBelow(terrain, fighter.x, fighter.y);
}

// a teleport lands on the ground of the spot it reaches; over a lake, on the nearest deck, and over the
// deep of a flood on the deck there, if it has one
export function placeOnGround(terrain, fighter) {
  if (isFlat(terrain)) {
    return;
  }

  if (waterAt(terrain, fighter.x)?.lake) {
    fighter.x = footingNear(terrain, fighter.x);
    fighter.y = floorBelow(terrain, fighter.x, -Infinity);
    return;
  }

  fighter.y = deckRow(terrain, fighter.x);
}

const ON_FOOT = new Set(['idle', 'walk', 'run']);

export function leaveGround(fighter) {
  fighter.airborne = true;
  if (ON_FOOT.has(fighter.state)) {
    fighter.state = 'air';
  }
}

// one who comes in over a gap keeps to its bridge (stage/entry-spots.js), or to the decks of a flood
// (stage/deck-entry.js)
function entryFloor(terrain, { x, y, byBridge, byDeck, footX = x }) {
  if (byDeck) {
    return deckRow(terrain, footX);
  }

  const bridge = byBridge ? bridgeAt(terrain, x, y) : null;

  return bridge?.y ?? groundAt(terrain, footX);
}

// a deck only catches what is over it, so a `tread` no higher than a step is looked for from there
function floorAfoot(terrain, { x, y }) {
  const over = floorBelow(terrain, x, y - STEP_UP);

  return over < y && platformUnder(terrain, x, over)?.tread ? over : floorBelow(terrain, x, y);
}

// a boss who wades, floats or is on the wing minds no floor either
const keepsOwnHeight = (fighter) =>
  fighter.state === 'ult' ||
  fighter.inStone ||
  Boolean(fighter.def?.wades || fighter.def?.floats || fighter.def?.hangs) ||
  isHovering(fighter);

// a fighter on its feet keeps them on slopes and small steps and falls off anything taller;
// raiders walking in from off screen stay on the ground whatever it does, and the ultimate places
// the hero itself
export function followFloor(terrain, fighter) {
  if (isFlat(terrain) || fighter.airborne || keepsOwnHeight(fighter)) {
    return;
  }

  if (fighter.entering) {
    fighter.y = entryFloor(terrain, fighter);
    return;
  }

  const floor = floorAfoot(terrain, fighter);
  if (floor - fighter.y > STEP_UP) {
    leaveGround(fighter);
  } else {
    fighter.y = floor;
  }
}

// feet stop where the flood is over their depth, unless they stand that deep already
function sinksAt(terrain, fighter, toX) {
  if (!terrain.floods || fighter.airborne) {
    return false;
  }

  const floor = floorBelow(terrain, toX, fighter.y);

  return (
    isDeep(terrain, toX, floor) &&
    depthAt(terrain, toX, floor) > depthAt(terrain, fighter.x, fighter.y)
  );
}

function stepsOffRoof(terrain, fighter, toX) {
  if (isOpenRoof(terrain, fighter.y)) {
    return walksOffOpenRoof(terrain, fighter, toX);
  }

  const floor = floorBelow(terrain, toX, fighter.y);

  return Boolean(platformUnder(terrain, toX, floor)?.roofs);
}

// feet on the road or a deck stop at the edge of the water; only a body in the air can come down
// in it. A deck over the water is floor like the road, and a boat moored against another or the
// bank is walked onto, as is a boat's deck off a roof over it. The hero can walk off a dry gully's edge
function wadesIn(terrain, fighter, toX) {
  if (sinksAt(terrain, fighter, toX)) {
    return true;
  }

  const water = waterAt(terrain, toX);
  if (fighter.airborne || water === null || (water.gully && fighter.side === 'player')) {
    return false;
  }

  return (
    floorBelow(terrain, toX, fighter.y) - fighter.y > STEP_UP &&
    !stepsOffRoof(terrain, fighter, toX)
  );
}

// a foot goes before its fighter: a deck may stop him that far from its end (`brink`)
function footAhead(terrain, fighter, from) {
  const brink = platformUnder(terrain, from.x, from.y)?.brink ?? 0;

  return fighter.x + Math.sign(fighter.x - from.x) * brink;
}

// a rise taller than a step, measured from where the feet were, or the edge of a moat sends the
// fighter back to where it stood; returns the side it ran into, or 0
export function blockWall(terrain, fighter, from) {
  if (isFlat(terrain) || fighter.entering || fighter.x === from.x) {
    return 0;
  }

  const footX = footAhead(terrain, fighter, from);
  if (!isWall(terrain, fighter.x, from.y) && !wadesIn(terrain, fighter, footX)) {
    return 0;
  }

  const side = Math.sign(fighter.x - from.x);
  fighter.x = from.x;

  return side;
}

// pushes and pulls stop at the face of a step and keep a fighter on its feet on a slope
export function nudge(terrain, fighter, distance) {
  if (isFlat(terrain)) {
    fighter.x += distance;
    return;
  }

  const toX = fighter.x + distance;
  if (!isWall(terrain, toX, fighter.y) && !wadesIn(terrain, fighter, toX)) {
    fighter.x = toX;
    followFloor(terrain, fighter);
  }
}

// a boat's deck is no platform to step off: under it is the lake. A fallen tower holds its heroes too,
// while raiders come down through that roof as they leapt up it
const holdsUp = ({ afloat, roof }, { side }) => Boolean(afloat) && !(roof && side === 'enemy');

// stepping off the top of a platform: one pixel below it, the floor under it takes over
export function dropThrough(game, fighter) {
  const { terrain } = game;
  if (!terrain.platforms.length || fighter.airborne) {
    return false;
  }

  const platform = platformUnder(terrain, fighter.x, fighter.y);
  if (!platform || holdsUp(platform, fighter)) {
    return false;
  }

  Object.assign(fighter, { y: platform.y + 1, vy: 0, airborne: true, state: 'air' });

  return true;
}
