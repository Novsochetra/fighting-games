import { FLOOD } from '../../data/flood.js';
import { basinShore } from './basin-shore.js';
import { MOAT } from '../../data/moat.js';
import { isDeep, surfaceAt } from '../../data/missions/floods.js';
import { waterAt } from '../../data/missions/moats.js';
import { groundAt, highestSurfaceAt } from '../../data/missions/terrain.js';
import { screenEdges } from '../fighters/arena-bounds.js';

const DROWNED_SCAN = 160;
const STEP = 2;

const spans = (deck, x) => x >= deck.x && x <= deck.x + deck.width;

function floorsAt(terrain, x) {
  const row = surfaceAt(terrain, x);
  const decks = terrain.platforms.filter((deck) => spans(deck, x) && deck.y >= row - FLOOD.climb);
  const ground = waterAt(terrain, x) ? [] : [groundAt(terrain, x)];

  return [...ground, ...decks.map((deck) => deck.y)];
}

function footingAt(terrain, x, { deepest, highest }) {
  const row = surfaceAt(terrain, x);
  if (row === null) {
    return null;
  }

  const floors = floorsAt(terrain, x).filter((y) => y - row <= deepest && row - y <= highest);

  return floors.length ? Math.max(...floors) : null;
}

function standsClear(terrain, x, look) {
  const y = footingAt(terrain, x, look);
  const ends = [x - FLOOD.edge, x + FLOOD.edge].map((end) => footingAt(terrain, end, look));

  return y !== null && ends.every((end) => end !== null && Math.abs(end - y) <= FLOOD.edge)
    ? y
    : null;
}

function searchFooting(terrain, { x, min, max }, look) {
  for (let step = 0; step <= FLOOD.reach; step += STEP) {
    // the way on counts for half the distance of the way back, so a body is carried on up the road
    for (const spot of [x + step, x - step / 2]) {
      const y = spot >= min && spot <= max ? standsClear(terrain, spot, look) : null;
      if (y !== null) {
        return { x: spot, y, side: Math.sign(spot - x) || 1 };
      }
    }
  }

  return null;
}

// where the way back is gone with its bridge, the bank on the far side, however far it is
function farBank(terrain, { to }) {
  const x = to + MOAT.bankIn;

  return { x, y: groundAt(terrain, x), side: 1 };
}

// the nearest spot out of the water: a low bank, or any bank, or one shallow enough to wade in;
// null when the flood has left none in reach
export function nearestShore(terrain, body) {
  const gap = waterAt(terrain, body.x);
  if (gap?.onward) {
    return farBank(terrain, gap);
  }

  const bank = basinShore(terrain, body);
  if (bank) {
    return bank;
  }

  const { ankle, wade, climb } = FLOOD;
  const looks = [
    { deepest: ankle, highest: climb },
    { deepest: ankle, highest: Infinity },
    { deepest: wade, highest: Infinity },
  ];

  for (const look of looks) {
    const shore = searchFooting(terrain, body, look);
    if (shore) {
      return shore;
    }
  }

  return null;
}

const drowned = (terrain, x) =>
  !waterAt(terrain, x)?.lake && isDeep(terrain, x, groundAt(terrain, x));

// a stretch of ground too deep to walk, as a moat's span, for a raider to leap
export function drownedSpan(terrain, x) {
  if (!terrain.floods || !drowned(terrain, x)) {
    return null;
  }

  let from = Math.floor(x);
  while (x - from < DROWNED_SCAN && drowned(terrain, from - 1)) {
    from--;
  }

  let to = Math.floor(x) + 1;
  while (to - x < DROWNED_SCAN && drowned(terrain, to)) {
    to++;
  }

  return { from, to };
}

export function drownedBetween(terrain, from, to) {
  if (!terrain.floods) {
    return false;
  }

  for (let x = from; x <= to; x += STEP) {
    if (drowned(terrain, x)) {
      return true;
    }
  }

  return false;
}

// where a raider comes down or up at x: there, but on the nearest shore of the screen where the
// flood is over his depth
export function overFooting(game, x) {
  const { terrain } = game;
  if (!terrain.floods || !isDeep(terrain, x, highestSurfaceAt(terrain, x))) {
    return x;
  }

  const { left, right } = screenEdges(game);

  return nearestShore(terrain, { x, min: left, max: right })?.x ?? x;
}
