import { GROUND_Y } from '../../config.js';
import { TRUNK } from '../topples.js';
import { groundAt } from './terrain.js';

// the first floor at or under `y` at x: a stump standing in the gap, or the ground
function floorUnder(terrain, x, y) {
  const decks = terrain.platforms.filter(
    (deck) => deck.y >= y && x >= deck.x && x <= deck.x + deck.width,
  );

  return Math.min(groundAt(terrain, x), ...decks.map((deck) => deck.y));
}

// one written without shores stands by itself, and a blow on its own trunk fells it
function shoresOf({ shores, direction }, { left, x, y, terrain }) {
  if (!shores) {
    const foot = x - direction * TRUNK.behind;

    return [{ x: foot, y: floorUnder(terrain, foot, y), trunk: true }];
  }

  return shores.map(({ at }) => ({ x: left + at, y: floorUnder(terrain, left + at, y) }));
}

// a zone's `topples`: [{ at, top, length, look, deck, shores: [{ at }], direction }]. `at` is the
// near edge of what it falls across, from the zone's left wall, and `top` the rise of its walk line
// once it is down; one with a `deck` (a picture in the backdrop's `decks`) becomes a floor there, one
// without breaks up where it lands. It falls right unless its `direction` is -1, and takes `give`
// ticks to give way if the usual ones are too few to get out from under it. On a boss's own ground it
// is kept for the boss (`forBoss`)
export function layoutTopples(zoneSpecs, zones, terrain) {
  return zoneSpecs.flatMap((spec, index) =>
    (spec.topples ?? []).map(({ at, top, shores, deck = null, direction = 1, ...kind }) => {
      const { left } = zones[index];
      const x = left + at;
      const y = GROUND_Y - top;
      const placed = shoresOf({ shores, direction }, { left, x, y, terrain });

      const forBoss = Boolean(spec.boss) && { forBoss: true };

      return { ...kind, x, y, deck, direction, zone: index, ...forBoss, shores: placed };
    }),
  );
}
