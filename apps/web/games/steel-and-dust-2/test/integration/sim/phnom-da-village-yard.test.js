import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_DA_VILLAGE_DRESS } from '../../../src/data/backdrops/phnom-da-dress-village.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { gridOf } from '../../../src/data/missions/specs/21-phnom-da-grid.js';
import { VILLAGE_DRESS } from '../../../src/data/missions/specs/21-phnom-da-village-dress.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { hop, riseAt, riseOf, routeGame, startAt, walkTo } from '../../support/route-walker.js';

const ART = new URL('../../../assets/backdrops/phnom-da/', import.meta.url);
const MISSION = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE = MISSION.zones.findIndex((zone) => zone.scene === 'village');
const { at: block } = gridOf(12);
const GAP = { from: block(42), to: block(45) };
// how far the torn joists of the lost bay stand out from either deck
const JOIST = 10;

const pictureOf = (name) =>
  readPngAlpha(fileURLToPath(new URL(`${PHNOM_DA_VILLAGE_DRESS[name].file}.png`, ART)));

function columnsDrawn({ width, height, alpha }) {
  const isDrawn = (x) => Array.from({ length: height }, (_, y) => alpha(x, y)).some(Boolean);

  return Array.from({ length: width }, (_, x) => x).filter(isDrawn);
}

describe('the flooded yard of the Stilt Village', () => {
  it('drops two steps from the boat shed to the yard, and is climbed back in one jump', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(600));
    expect(riseOf(game.player)).toBe(64);

    walkTo(game, at(645));
    expect(riseOf(game.player)).toBe(32);

    hop(game, { to: at(600) });
    expect(riseOf(game.player)).toBe(64);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('has the raft alone to come down on between the two decks, wherever he steps off', () => {
    const { game, at } = routeGame('phnomDa', ZONE);

    for (const offset of [GAP.from + 8, GAP.from + 24, GAP.to - 8]) {
      startAt(game, at(GAP.from - 8));
      walkTo(game, at(offset), { limit: 60 });
      expect(riseOf(game.player), `offset ${offset}`).toBeLessThanOrEqual(0);
    }
  });

  it('draws nothing between the torn ends of the lost bay that looks like a way down', () => {
    const [middle, name] = VILLAGE_DRESS.find(([, piece]) => piece === 'torn-ends');
    const picture = pictureOf(name);
    const left = middle - picture.width / 2;
    const between = columnsDrawn(picture)
      .map((column) => left + column)
      .filter((offset) => offset > GAP.from + JOIST && offset < GAP.to - JOIST);

    expect(between).toEqual([]);
  });

  it('has a landing two blocks wide past the raft, so whoever falls there lies on it', () => {
    const { game, at } = routeGame('phnomDa', ZONE);

    for (const column of [45, 46]) {
      expect(riseAt(game, at(block(column) + 8)), `block ${column}`).toBe(32);
    }
  });
});
