import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { depthAt } from '../../../src/data/missions/floods.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { settleFloods } from '../../../src/sim/hazards/flood-rise.js';
import { leavesCauseway } from '../../../src/sim/hazards/tides.js';
import { callReinforcements } from '../../../src/sim/stage/reinforcements.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { floorBelow, groundAt } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import { riseOf, routeGame, startAt, step, walkTo } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks, tap } from '../../support/test-game.js';

const mission = MISSIONS.find(({ theme }) => theme === 'phnomDa');
const COURT = mission.zones.findIndex(({ boss }) => boss);
const PAVING = 32;
// the middle of the raiders' stage, their landing on its posts, the step up to the causeway's pier and
// the pier, the lookout over it, the door's own sill on the plinth, the raiders' loot past it, and
// the last of the plinth on the screen
const STAGE = 36;
const LANDING = { from: 60, to: 92, rise: 16 };
const STEP = { at: 100, rise: 48 };
const PIER = { from: 108, to: 140, rise: 64 };
const LOOKOUT = { from: 60, to: 108, rise: 88 };
const PORCH = { at: 300, rise: 48 };
const LOOT = { at: 342, rise: 72 };
const EDGE = 378;
const originalRandom = Math.random;

const court = () => routeGame('phnomDa', COURT);

// the water stands where the Yeak calls it to
function raiseWater(game) {
  const flood = game.terrain.floods.find(({ zone }) => zone === COURT);
  Object.assign(flood, { level: flood.turned, target: flood.turned });

  return flood;
}

// a jump straight up, then a touch of one side in the air: a jump with the side held from the ground is
// a leap, far over whatever is close by
function climb(game, direction, ticks = 9) {
  step(game, 40);
  tap(game, 'jump');
  step(game, 4);

  press(game, direction);
  step(game, ticks);
  release(game, direction);
  step(game, 60);
}

// how near a raider sent in from `side` comes to a hero who stands still at `spot`
function closestApproach(kind, { side, spot, high = false }) {
  const { game, zone, at } = court();
  Object.assign(game.stage, { waveIndex: 0, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = zone.left;
  stand(game, game.player, at(spot));
  game.player.y = floorBelow(game.terrain, at(spot), 0);
  spawnEnemy(game, kind, side);

  const raider = game.fighters.at(-1);
  let nearest = Infinity;
  for (let tick = 0; tick < 1200; tick++) {
    if (high) {
      raiseWater(game);
    }

    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    nearest = Math.min(nearest, Math.hypot(raider.x - game.player.x, raider.y - game.player.y));
  }

  return nearest;
}

describe("the way over the Tower's Court", () => {
  it('goes from the stage down to the landing, up over the pier to the paving, to the porch, and back', () => {
    const { game, at } = court();
    startAt(game, at(STAGE), { onDeck: true });
    expect(riseOf(game.player)).toBe(PAVING);

    walkTo(game, at(LANDING.from + 12));
    expect(riseOf(game.player)).toBe(LANDING.rise);

    walkTo(game, at(STEP.at), { jumps: [at(LANDING.to - 12)] });
    expect(riseOf(game.player)).toBe(STEP.rise);

    climb(game, 'right', 5);
    expect(riseOf(game.player)).toBe(PIER.rise);

    walkTo(game, at(PIER.to + 40));
    expect(riseOf(game.player)).toBe(PAVING);

    walkTo(game, at(PORCH.at));
    expect(riseOf(game.player)).toBe(PORCH.rise);

    const jumps = [at(PIER.to + 14), at(LANDING.from + 12)];
    expect(walkTo(game, at(STAGE), { jumps }).x).toBeLessThanOrEqual(at(STAGE));
    expect(riseOf(game.player)).toBe(PAVING);
  });

  it("goes on past the tower's door to the end of the plinth, and up onto the raiders' loot there", () => {
    const { game, at } = court();
    startAt(game, at(PORCH.at));
    walkTo(game, at(EDGE));
    expect(game.player.x).toBeGreaterThanOrEqual(at(EDGE) - 2);
    expect(riseOf(game.player)).toBe(PORCH.rise);

    climb(game, 'left', 5);
    expect(riseOf(game.player)).toBe(LOOT.rise);
  });

  it('is jumped up to the lookout on the shear legs from the step and from the pier', () => {
    for (const from of [STEP.at, PIER.from + 8, PIER.to - 10]) {
      const { game, at } = court();
      startAt(game, at(from));
      climb(game, 'left');
      expect(riseOf(game.player), `from ${from}`).toBe(LOOKOUT.rise);
    }
  });

  it('is come down from the lookout onto the pier, dry over the high water', () => {
    const { game, at } = court();
    startAt(game, at(LOOKOUT.to - 10), { onDeck: true });
    expect(riseOf(game.player)).toBe(LOOKOUT.rise);

    walkTo(game, at(PIER.from + 6));
    expect(riseOf(game.player)).toBe(PIER.rise);
  });

  it('keeps the middle of the court level, wide enough to fight him on', () => {
    const { game, at } = court();
    for (let x = PIER.to + 2; x < 266; x += 4) {
      expect(184 - groundAt(game.terrain, at(x))).toBe(PAVING);
    }
  });

  it('lets the Yeak reach over the open water, clear of the shear legs and of the tower', () => {
    const { bossBounds, left } = mission.zones[COURT];
    const [from, to] = bossBounds.map((x) => x - left);
    const [club, body] = [60, 34];

    expect(from - club).toBeGreaterThanOrEqual(LOOKOUT.to - 12);
    expect(to + body).toBeLessThan(PORCH.at);
    expect(to - from).toBeGreaterThanOrEqual(60);
  });

  it("lets no wave of the flood up onto the tower's plinth", () => {
    const { game, at } = court();
    const floor = 184 - PAVING;

    expect(leavesCauseway(game.terrain, floor, at(264))).toBe(false);
    for (let x = 270; x <= EDGE; x += 4) {
      expect(leavesCauseway(game.terrain, floor, at(x))).toBe(true);
    }
  });

  it('has footing right to the edge of the screen, over the open water', () => {
    const { game, zone, at } = court();
    startAt(game, at(STAGE), { onDeck: true });
    game.camera.x = zone.left;
    for (const x of [zone.left + 6, zone.left + 59]) {
      Object.assign(game.player, { x, y: 184 - PAVING });
      step(game, 40);
      expect(riseOf(game.player)).toBe(PAVING);
    }
  });

  it('is walked at the highest water ankle-deep, but for the landing, which is jumped', () => {
    const { game, at } = court();
    settleFloods(game, at(STAGE));
    const { turned } = raiseWater(game);
    const floor = 184 - PAVING;

    expect(floor - turned).toBeLessThanOrEqual(FLOOD.ankle);
    expect(depthAt(game.terrain, at(STAGE), floor)).toBeLessThanOrEqual(FLOOD.ankle);
    expect(LANDING.to - LANDING.from).toBeLessThan(64);
    for (let x = at(LANDING.from); x < at(EDGE); x += 8) {
      const depth = depthAt(game.terrain, x, groundAt(game.terrain, x));
      const drowned = x < at(LANDING.to);
      expect(drowned ? depth > FLOOD.wade : depth <= FLOOD.ankle).toBe(true);
    }
  });
});

describe('who the Yeak calls for', () => {
  it('has the first of them leap in onto the lookout, and come down to the hero from there', () => {
    const { game, zone, at } = court();
    Object.assign(game.stage, { waveIndex: 0, spawnQueue: [] });
    game.fighters = game.fighters.filter(({ side }) => side === 'player');
    game.arena = { left: zone.left, right: zone.right };
    game.camera.x = zone.left;
    stand(game, game.player, at(200));
    game.boss = { state: 'idle', entering: false };
    for (let call = 0; call <= 420; call++) {
      callReinforcements(game);
    }

    const raider = game.fighters.at(-1);
    const rises = [];
    for (let tick = 0; tick < 400; tick++) {
      Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
      runTicks(game, 1);
      rises.push(raider.airborne ? null : riseOf(raider));
    }

    expect(rises).toContain(LOOKOUT.rise);
    expect(rises.at(-1)).toBeLessThan(LOOKOUT.rise);
    expect(Math.abs(raider.x - game.player.x)).toBeLessThan(90);
  });

  beforeEach(() => {
    Math.random = seededRandom(2107);
  });

  afterEach(() => {
    Math.random = originalRandom;
  });

  mission.reinforcements.forEach((kind) => {
    [STAGE, PIER.from + 16, 190, PORCH.at, LOOT.at + 20].forEach((spot) => {
      it(`${kind} reaches a hero at ${spot}, from either side`, () => {
        for (const side of [-1, 1]) {
          expect(closestApproach(kind, { side, spot })).toBeLessThan(72);
        }
      });
    });

    it(`${kind} reaches him through the high water too`, () => {
      expect(closestApproach(kind, { side: 1, spot: 150, high: true })).toBeLessThan(72);
    });
  });
});
