import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { hop, riseOf, routeGame, startAt, step, walkTo } from '../../support/route-walker.js';
import { tap } from '../../support/test-game.js';

const MISSION = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE_INDEX = MISSION.zones.findIndex((zone) => zone.scene === 'terraces');

const LANDING = 230;
// where the way over the terrace is broken
const BREACH = 248;
const FIRST_TERRACE = 300;
// the paving the frangipani has heaved up, at the terrace's broken end
const KNOLL = 414;
const PIT_FLOOR = 480;
const COURT = 600;
const COURT_POOL = 656;
const UPPER_TERRACE = 900;
const LOW_WAY = 1004;
const LAST_WALL = 1112;

const walkingFrom = (offset, look) => {
  const route = routeGame('phnomDa', ZONE_INDEX);
  startAt(route.game, route.at(offset), look);

  return route;
};

describe('the way over the Brick Terraces', () => {
  it('climbs from the hoist by the stair, and jumps the breach onto the first terrace, dry', () => {
    const { game, at } = walkingFrom(40);

    expect(riseOf(game.player)).toBe(32);
    walkTo(game, at(LANDING));
    expect(riseOf(game.player)).toBe(48);
    walkTo(game, at(FIRST_TERRACE), { jumps: [at(BREACH - 8)] });
    expect(game.player.x).toBeGreaterThanOrEqual(at(FIRST_TERRACE));
    expect(riseOf(game.player)).toBe(64);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('jumps the breach back down onto the landing, dry', () => {
    const { game, at } = walkingFrom(FIRST_TERRACE);

    walkTo(game, at(LANDING), { jumps: [at(286)] });
    expect(riseOf(game.player)).toBe(48);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('has a level floor of seven blocks on the first terrace, for the wave that is fought there', () => {
    const { game, at } = walkingFrom(FIRST_TERRACE);
    const from = at(BREACH + 32);
    const floor = game.terrain.heights.slice(from, from + 7 * 16);

    expect(new Set(floor).size).toBe(1);
  });

  it('hops up onto the paving the tree has lifted at the terrace end', () => {
    const { game, at } = walkingFrom(FIRST_TERRACE);

    walkTo(game, at(384));
    expect(riseOf(game.player)).toBe(64);
    hop(game, { to: at(394) });
    expect(riseOf(game.player)).toBe(80);
  });

  it('crosses the collapse on the whole end of the terrace and a hop up onto the scaffold stage, dry', () => {
    const { game, at } = walkingFrom(KNOLL);

    expect(riseOf(game.player)).toBe(80);
    walkTo(game, at(470));
    expect(riseOf(game.player)).toBe(64);
    hop(game, { from: at(446), to: at(488) });
    expect(riseOf(game.player)).toBe(80);
    walkTo(game, at(COURT_POOL), { jumps: [at(560)] });
    expect(riseOf(game.player)).toBe(40);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes down into the collapse past the drain, and climbs out by its steps', () => {
    const { game, at } = walkingFrom(PIT_FLOOR);

    expect(riseOf(game.player)).toBe(0);
    walkTo(game, at(446));
    expect(riseOf(game.player)).toBe(0);
    walkTo(game, at(COURT_POOL), { jumps: [at(520), at(536), at(552)] });
    expect(riseOf(game.player)).toBe(40);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('climbs back onto the terrace out of the collapse, by the fallen step at its foot', () => {
    const { game, at } = walkingFrom(PIT_FLOOR);

    hop(game, { from: at(446), to: at(432) });
    expect(riseOf(game.player)).toBe(16);
    hop(game, { from: at(432), to: at(446) });
    expect(riseOf(game.player)).toBe(64);
    hop(game, { from: at(434), to: at(410) });
    expect(riseOf(game.player)).toBe(80);
  });

  it('climbs onto the scaffold stage from the steps on the court side', () => {
    const { game, at } = walkingFrom(566);

    expect(riseOf(game.player)).toBe(32);
    hop(game, { to: at(530) });
    expect(riseOf(game.player)).toBe(80);
  });

  it('wades the pool before the blind door, a step down and a step up', () => {
    const { game, at } = walkingFrom(COURT);

    walkTo(game, at(COURT_POOL));
    expect(riseOf(game.player)).toBe(40);
    walkTo(game, at(710));
    expect(riseOf(game.player)).toBe(48);
  });

  it('goes up the wide stair through the doorframe to the upper terrace', () => {
    const { game, at } = walkingFrom(COURT);

    walkTo(game, at(816));
    expect(riseOf(game.player)).toBe(80);
    walkTo(game, at(UPPER_TERRACE));
    expect(riseOf(game.player)).toBe(64);
  });

  it('leaves by the stage over the water, onto the last wall', () => {
    const { game, at } = walkingFrom(980, { onDeck: true });

    walkTo(game, at(1003));
    expect(riseOf(game.player)).toBe(64);
    hop(game, { to: at(1040) });
    expect(riseOf(game.player)).toBeGreaterThanOrEqual(80);
    walkTo(game, at(LAST_WALL), { jumps: [game.player.x] });
    expect(game.player.x).toBeGreaterThanOrEqual(at(LAST_WALL));
    expect(riseOf(game.player)).toBe(96);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes over the fallen vault at the terrace end on what is left of its paving, and back', () => {
    const { game, at } = walkingFrom(UPPER_TERRACE);

    walkTo(game, at(1000));
    expect(riseOf(game.player)).toBe(64);
    walkTo(game, at(UPPER_TERRACE));
    expect(riseOf(game.player)).toBe(64);
  });

  it('climbs out of the fallen vault by the lump that lies in it, up through the paving', () => {
    const { game, at } = walkingFrom(LOW_WAY);
    expect(riseOf(game.player)).toBe(0);

    hop(game, { to: at(980) });
    expect(riseOf(game.player)).toBe(16);
    tap(game, 'jump');
    step(game, 60);
    expect(riseOf(game.player)).toBe(64);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes from the fallen pier up onto the scaffold, or back onto the terrace', () => {
    const { game, at } = walkingFrom(1024);
    expect(riseOf(game.player)).toBe(32);
    hop(game, { to: at(1042) });
    expect(riseOf(game.player)).toBe(80);

    startAt(game, at(1024));
    hop(game, { to: at(1006) });
    expect(riseOf(game.player)).toBe(64);
  });

  it('has the camp wall to jump up to, from the terrace and from the doorway', () => {
    const { game, at } = walkingFrom(UPPER_TERRACE);

    hop(game, { from: at(912), to: at(884) });
    expect(riseOf(game.player)).toBe(104);

    startAt(game, at(820));
    hop(game, { to: at(846) });
    expect(riseOf(game.player)).toBe(104);
  });

  it('has a roof to jump up to on the gallery, and a high stage over the last gap', () => {
    const { game, at } = walkingFrom(330);
    const roof = floorBelow(game.terrain, at(330), -Infinity);

    hop(game, { from: at(320), to: at(332) });
    expect(game.player.y).toBe(roof);

    startAt(game, at(1033), { onDeck: true });
    hop(game, { to: at(1040) });
    expect(riseOf(game.player)).toBe(112);
  });
});
