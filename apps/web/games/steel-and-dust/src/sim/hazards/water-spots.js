import { SURFACE } from '../../data/ambush.js';
import { surfaceAt } from '../../data/missions/floods.js';
import { groundAt, waterAt } from '../stage/terrain.js';

const spans = (deck, x) => x >= deck.x && x <= deck.x + deck.width;

export function waterRowAt(terrain, x) {
  const flood = terrain.floods ? surfaceAt(terrain, x) : null;
  const water = waterAt(terrain, x);

  return flood ?? (water?.pool ? water.level : null);
}

function footingAt(terrain, x, row) {
  const decks = terrain.platforms.filter((deck) => spans(deck, x)).map((deck) => deck.y);
  const floors = [groundAt(terrain, x), ...decks].filter(
    (y) => y <= row && row - y <= SURFACE.reach,
  );

  return floors.length ? Math.max(...floors) : null;
}

const standsClear = (terrain, x, row) => {
  const y = footingAt(terrain, x, row);
  const ends = [x - SURFACE.clear, x + SURFACE.clear].map((end) => footingAt(terrain, end, row));

  return y !== null && ends.every((end) => end === y) ? y : null;
};

// where a raider who comes up at x comes down: a little toward the hero on the floor right over the
// water, or on the bank on the hero's side if it is in reach, else on the other. Null where he would only fall back in
export function landingBeside(terrain, x, heroX) {
  const row = waterRowAt(terrain, x);
  if (row === null) {
    return null;
  }

  const toward = heroX >= x ? 1 : -1;
  for (const side of [toward, -toward]) {
    for (let step = 0; step <= SURFACE.across; step += 2) {
      const spot = x + side * (step + (step ? 0 : SURFACE.landIn));
      const y = standsClear(terrain, spot, row);
      if (y !== null) {
        return { x: spot, y };
      }
    }
  }

  return null;
}
