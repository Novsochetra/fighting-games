import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { FLAT_TERRAIN } from '../../../src/data/missions/terrain.js';
import {
  blockWall,
  dropThrough,
  floorUnder,
  followFloor,
  isFlat,
  nudge,
  placeOnGround,
} from '../../../src/sim/fighters/terrain-motion.js';
import { STEP_UP } from '../../../src/sim/stage/terrain.js';
import { buildTerrain } from '../../support/terrain-game.js';

// a ramp up 20px from x 100 to 140, a level top to 200, a sheer 20px drop at 200, then a 20px
// sheer step up at 300, and a log 40px up over the road from 400 to 460
const ROAD = buildTerrain({
  ground: [
    [100, 0],
    [140, 20],
    [200, 20],
    [200, 0],
    [300, 0],
    [300, 20],
    [360, 20],
    [360, 0],
  ],
  platforms: [{ at: 400, width: 60, rise: 40, kind: 'planks' }],
});
const LOG_TOP = GROUND_Y - 40;

function fighter(overrides) {
  return {
    x: 0,
    y: GROUND_Y,
    vy: 0,
    airborne: false,
    entering: false,
    state: 'idle',
    ...overrides,
  };
}

describe('the flat road', () => {
  it('is recognised by having no height table and no platforms', () => {
    expect(isFlat(FLAT_TERRAIN)).toBe(true);
    expect(isFlat(ROAD)).toBe(false);
    expect(isFlat(buildTerrain())).toBe(false);
  });

  it('leaves every fighter exactly where it was', () => {
    const lifted = fighter({ x: 50, y: GROUND_Y - 3 });
    followFloor(FLAT_TERRAIN, lifted);
    placeOnGround(FLAT_TERRAIN, lifted);
    expect(lifted).toMatchObject({ y: GROUND_Y - 3, airborne: false, state: 'idle' });
    expect(blockWall(FLAT_TERRAIN, fighter({ x: 52 }), { x: 50, y: GROUND_Y })).toBe(0);
    nudge(FLAT_TERRAIN, lifted, 1.2);
    expect(lifted.x).toBe(51.2);
    expect(dropThrough({ terrain: FLAT_TERRAIN }, lifted)).toBe(false);
  });
});

describe('a fighter on its feet', () => {
  it('follows a ramp up and down', () => {
    const walker = fighter({ x: 120 });
    followFloor(ROAD, walker);
    expect(walker).toMatchObject({ y: GROUND_Y - 10, airborne: false });
    walker.x = 116;
    followFloor(ROAD, walker);
    expect(walker).toMatchObject({ y: GROUND_Y - 8, airborne: false });
  });

  it('walks off a drop taller than a step and starts to fall', () => {
    const walker = fighter({ x: 201, y: GROUND_Y - 20, state: 'walk' });
    followFloor(ROAD, walker);
    expect(walker).toMatchObject({ y: GROUND_Y - 20, airborne: true, state: 'air' });
  });

  it('stays on a platform while it spans the fighter, and falls off its end', () => {
    const walker = fighter({ x: 459, y: LOG_TOP, state: 'walk' });
    followFloor(ROAD, walker);
    expect(walker).toMatchObject({ y: LOG_TOP, airborne: false });
    walker.x = 461;
    followFloor(ROAD, walker);
    expect(walker).toMatchObject({ airborne: true, state: 'air' });
  });

  it('steps up from a deck onto a tread of it, and down again, but never onto a plain deck', () => {
    const deckAt = (at, rise, extra) => ({ at, width: 20, rise, kind: 'planks', ...extra });
    const trunk = buildTerrain({
      platforms: [
        deckAt(400, 40),
        deckAt(412, 46, { tread: true }),
        deckAt(424, 53, { tread: true }),
        deckAt(436, 59),
      ],
    });
    const walker = fighter({ x: 411, y: LOG_TOP, state: 'walk' });
    const riseAfter = (x) => {
      walker.x = x;
      followFloor(trunk, walker);

      return GROUND_Y - walker.y;
    };

    expect([411, 413, 425, 437, 423, 411].map(riseAfter)).toEqual([40, 46, 53, 53, 46, 40]);
    expect(walker.airborne).toBe(false);
  });

  it('is not caught by a tread it walks in under from further below', () => {
    const tread = { at: 400, width: 40, rise: 72, kind: 'planks', tread: true };
    const walker = fighter({ x: 420, y: GROUND_Y - 20, state: 'walk' });
    followFloor(buildTerrain({ platforms: [tread] }), walker);

    expect(walker).toMatchObject({ y: GROUND_Y - 20, airborne: true });
  });

  it('keeps a raider walking in from off screen on the ground, whatever it rises to', () => {
    const raider = fighter({ x: 310, entering: true, state: 'walk' });
    followFloor(ROAD, raider);
    expect(raider.y).toBe(GROUND_Y - 20);
  });

  it('measures the floor under it from its feet', () => {
    expect(floorUnder(ROAD, fighter({ x: 430, y: LOG_TOP - 5 }))).toBe(LOG_TOP);
    expect(floorUnder(ROAD, fighter({ x: 430 }))).toBe(GROUND_Y);
  });
});

describe('walls', () => {
  it('send a fighter back to where it stood and tell which side it hit', () => {
    const walker = fighter({ x: 300.5 });
    expect(blockWall(ROAD, walker, { x: 299, y: GROUND_Y })).toBe(1);
    expect(walker.x).toBe(299);
  });

  it('let a small step or a ramp through', () => {
    const climber = fighter({ x: 300.5 });
    expect(blockWall(ROAD, climber, { x: 299, y: GROUND_Y - 20 + STEP_UP })).toBe(0);
    expect(climber.x).toBe(300.5);
    expect(blockWall(ROAD, fighter({ x: 121 }), { x: 119, y: GROUND_Y - 9 })).toBe(0);
  });

  it('do not stop a raider walking in from off screen', () => {
    const raider = fighter({ x: 300.5, entering: true });
    expect(blockWall(ROAD, raider, { x: 299, y: GROUND_Y })).toBe(0);
  });

  it('stop a push or a pull at the face of a step, and a push up a ramp follows it', () => {
    const pushed = fighter({ x: 299 });
    nudge(ROAD, pushed, 1.2);
    expect(pushed.x).toBe(299);
    const climber = fighter({ x: 120, y: GROUND_Y - 10 });
    nudge(ROAD, climber, 2);
    expect(climber).toMatchObject({ x: 122, y: GROUND_Y - 11 });
  });
});

describe('dropping through a platform', () => {
  it('puts a fighter on a platform one pixel below its top, in the air', () => {
    const hero = fighter({ x: 430, y: LOG_TOP, state: 'walk', vy: 0 });
    expect(dropThrough({ terrain: ROAD }, hero)).toBe(true);
    expect(hero).toMatchObject({ y: LOG_TOP + 1, airborne: true, state: 'air' });
    expect(floorUnder(ROAD, hero)).toBe(GROUND_Y);
  });

  it('does nothing on the ground or in the air', () => {
    expect(dropThrough({ terrain: ROAD }, fighter({ x: 430 }))).toBe(false);
    expect(dropThrough({ terrain: ROAD }, fighter({ x: 430, y: LOG_TOP, airborne: true }))).toBe(
      false,
    );
  });
});

describe('the end of a deck over a lake', () => {
  const lakeWith = (deck) => ({
    ...buildTerrain({
      ground: [
        [100, 0],
        [100, -80],
        [600, -80],
        [600, 0],
      ],
    }),
    water: [{ from: 100, to: 600, level: GROUND_Y + 40, lake: true }],
    platforms: [{ x: 200, y: GROUND_Y, width: 100, afloat: true, ...deck }],
  });
  const walkTo = (terrain, x, fromX) => {
    const walker = fighter({ x });

    return { side: blockWall(terrain, walker, { x: fromX, y: GROUND_Y }), x: walker.x };
  };

  it('stops his middle, and one with a `brink` stops him while his foot is still on it', () => {
    expect(walkTo(lakeWith({}), 299, 296)).toEqual({ side: 0, x: 299 });
    expect(walkTo(lakeWith({}), 302, 299)).toEqual({ side: 1, x: 299 });

    const terrain = lakeWith({ brink: 8 });
    expect(walkTo(terrain, 291, 288)).toEqual({ side: 0, x: 291 });
    expect(walkTo(terrain, 294, 291)).toEqual({ side: 1, x: 291 });
    expect(walkTo(terrain, 205, 209)).toEqual({ side: -1, x: 209 });
  });

  it('lets him come back from it, and walk on over a deck that lies against it', () => {
    const terrain = lakeWith({ brink: 8 });
    expect(walkTo(terrain, 296, 299)).toEqual({ side: 0, x: 296 });

    terrain.platforms.push({ x: 300, y: GROUND_Y, width: 60, afloat: true });
    expect(walkTo(terrain, 302, 299)).toEqual({ side: 0, x: 302 });
  });
});

describe('a fallen tower, a solid deck that is a road of its own', () => {
  const DECK = { x: 400, y: GROUND_Y - 64, width: 128, kind: 'spTowerBridge', afloat: true };
  const roadWith = (deck) => ({ terrain: { ...FLAT_TERRAIN, platforms: [deck] } });
  const standingOn = ({ y }, side) => fighter({ x: 460, y, side });

  it('holds a hero, while a raider comes down through it as he leapt up it', () => {
    const game = roadWith({ ...DECK, roof: true });

    expect(dropThrough(game, standingOn(DECK, 'player'))).toBe(false);
    expect(dropThrough(game, standingOn(DECK, 'enemy'))).toBe(true);
  });

  it('holds everyone where it is a boat, with nothing but water under it', () => {
    const game = roadWith(DECK);

    expect(dropThrough(game, standingOn(DECK, 'player'))).toBe(false);
    expect(dropThrough(game, standingOn(DECK, 'enemy'))).toBe(false);
  });
});

describe('a teleport', () => {
  it('lands on the ground of its new spot', () => {
    const blinker = fighter({ x: 330 });
    placeOnGround(ROAD, blinker);
    expect(blinker.y).toBe(GROUND_Y - 20);
  });
});
