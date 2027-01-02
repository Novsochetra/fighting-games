import { describe, expect, it } from 'vitest';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { BRIDGE_BOAT_KINDS } from '../../../src/data/bridge-boats.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { onBoat } from '../../../src/data/missions/specs/13-tonle-sap-boats.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { routeGame, startAt, step } from '../../support/route-walker.js';

const mission = MISSIONS.find((one) => one.theme === 'tonleSap');
const CHASE = mission.zones.findIndex((zone) => zone.scene === 'chase');
const zone = mission.zones[CHASE];
const { scenes } = PAINTED_BACKDROPS.tonleSap;
const timesOf = (things) => new Set(things.filter(({ bob }) => bob).map(({ bobAt }) => bobAt));

describe('the boats of the boat chase', () => {
  it('lie under decks that keep time with their pictures', () => {
    const decks = mission.terrain.platforms.filter(({ x }) => x >= zone.left && x < zone.right);
    const painted = timesOf([...scenes.chase.layers, ...scenes.chase.fronts]);

    for (const time of timesOf(decks)) {
      expect(painted).toContain(time);
    }

    expect(timesOf(onBoat('ship', [{}])).size).toBe(1);
  });

  it('carry a hero who stands on them, never letting him fall or shake on his feet', () => {
    const { game, at } = routeGame('tonleSap', CHASE);
    startAt(game, at(200));
    game.player.y = 192;
    const rows = [];
    for (let i = 0; i < 360; i++) {
      step(game);
      expect(game.player.airborne).toBe(false);
      expect(game.player.y).toBe(floorBelow(game.terrain, game.player.x, game.player.y - 4));
      rows.push(game.player.y);
    }

    expect(new Set(rows)).toEqual(new Set([191, 192, 193]));
    expect(rows.filter((row, i) => i > 0 && row !== rows[i - 1]).length).toBeLessThan(12);
  });

  it('are raided from boats with a seat for each of the men they bring', () => {
    for (const { kinds, spots, boat } of zone.waves) {
      const { seats } = BRIDGE_BOAT_KINDS[boat];

      expect(kinds.length).toBeLessThanOrEqual(
        Math.max(seats.length * spots.length, seats.length + 1),
      );
    }
  });
});
