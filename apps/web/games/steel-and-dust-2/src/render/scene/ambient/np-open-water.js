import { groundAt } from '../../../data/missions/terrain.js';
import { waterRowAt } from './water-row.js';

// how far the water at a spot may lie off the row a leap was written for, the depth a fish needs
// under it, and how thick a deck is
const SLACK = 3;
const DEPTH = 6;
const DECK = 8;

// under an arch the masonry stands over the water, so the arc needs room below its underside
const isUnderArch = (hollows, x, { top, water }) =>
  hollows.some(
    (one) => x >= one.from && x < one.to && one.bottom <= top && one.floor >= water + DEPTH,
  );

const isDecked = (decks, x, { top, water }) =>
  decks.some(
    (deck) =>
      x >= deck.x && x <= deck.x + deck.width && deck.y < water + SLACK && deck.y + DECK > top,
  );

function isOpenColumn(game, x, { line, top, hollows }) {
  const water = waterRowAt(game, x);
  if (water === null || Math.abs(water - line) > SLACK) {
    return false;
  }

  const span = { top, water };
  const deep = groundAt(game.terrain, x) >= water + DEPTH || isUnderArch(hollows, x, span);

  return deep && !isDecked(game.terrain.platforms ?? [], x, span);
}

// a leap is written for open water, and plays only while the whole box of its arc is still open, so
// a fish is never pasted over stone or wood. A mover without `open` always plays
export function isOpenWater({ open }, { game, zoneLeft = 0 }) {
  if (!open || !game?.terrain) {
    return true;
  }

  const hollows = game.mission?.zones.flatMap((zone) => zone.tiles?.hollows ?? []) ?? [];
  const spot = { line: open.line, top: open.line - open.height, hollows };

  for (let x = open.from; x <= open.to; x++) {
    if (!isOpenColumn(game, zoneLeft + x, spot)) {
      return false;
    }
  }

  return true;
}
