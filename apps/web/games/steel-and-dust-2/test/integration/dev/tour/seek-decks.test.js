import { describe, expect, it } from 'vitest';
import { seekTo } from '../../../../dev/tour/src/timeline/seek.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import {
  BED,
  MOAT,
  RIDE,
  convoyBoat,
  keepAlive,
  rideGame,
  useRide,
} from '../../../support/baray-ride.js';
import { createChaseGame } from '../../../support/lake-game.js';

useRide();

const { left } = RIDE.zones[BED];

describe('a seek over a lake crossed on one deck', () => {
  it('has the deck under the hero wherever he is set down, and on its way', () => {
    const { game, boat } = rideGame(BED);
    seekTo(game, RIDE, left + 760);

    expect([game.player.x, game.player.y]).toEqual([left + 760, boat.y]);
    expect(boat.x + boat.width / 2).toBe(left + 760);
    const { x } = boat;
    keepAlive(game, 50);
    expect(boat.x).toBe(x + Math.trunc(50 * 0.45));
    expect(game.player.y).toBe(boat.y);
  });

  it('has it moored behind him past the lake, and back at its bank when he goes back', () => {
    const { game, boat, sounds } = rideGame(BED);
    const { x } = boat;
    seekTo(game, RIDE, RIDE.zones[MOAT].left + 20);
    expect(boat.x).toBe(boat.mooring);
    keepAlive(game, 5);
    expect(sounds).not.toContain('trumpet');

    seekTo(game, RIDE, left + 20);
    expect([boat.x, boat.sailing, convoyBoat(game, MOAT).sailing]).toEqual([x, false, false]);
  });

  it('leaves the carts and the devils behind', () => {
    const { game } = rideGame(BED);
    seekTo(game, RIDE, left + 560);
    keepAlive(game, 160);
    expect(game.boats.some(({ raiders }) => raiders)).toBe(true);
    expect(game.lakeRaid.devils.length + (game.lakeRaid.raised?.length ?? 0)).toBeGreaterThan(0);

    seekTo(game, RIDE, left + 200);
    expect(game.boats.some(({ raiders }) => raiders)).toBe(false);
    expect(game.terrain.platforms.some(({ raiders }) => raiders)).toBe(false);
    expect([game.lakeRaid.devils, game.lakeRaid.raised]).toEqual([[], []]);
  });

  it('counts a devil he is set down past as gone by, and raises one still before him', () => {
    const { game } = rideGame(BED);
    const [{ at }] = RIDE.zones[BED].dustDevils;
    seekTo(game, RIDE, at + 40);
    keepAlive(game, 30);
    expect(game.lakeRaid.devils).toEqual([]);

    seekTo(game, RIDE, at - 5);
    keepAlive(game, 30);
    expect(game.lakeRaid.devils).toHaveLength(1);
  });

  it('moves no boat of a convoy', () => {
    const { game } = createChaseGame();
    const places = game.boats.map(({ x }) => x);
    seekTo(game, missionAt(game.missionIndex), game.player.x + 900);

    expect(game.boats.map(({ x }) => x)).toEqual(places);
  });
});
