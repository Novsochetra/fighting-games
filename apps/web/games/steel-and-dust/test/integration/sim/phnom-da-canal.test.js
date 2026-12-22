import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { isConvoy } from '../../../src/sim/hazards/boat-motion.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { seededRandom } from '../../support/seeded-random.js';
import {
  hop,
  riseAt,
  riseOf,
  routeGame,
  startAt,
  step,
  walkTo,
} from '../../support/route-walker.js';
import { press, release, runTicks, tap } from '../../support/test-game.js';

const originalRandom = Math.random;
const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const CANAL = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'canal');
const LAKE = PHNOM_DA.terrain.water.find((span) => span.lake);
const BOARDS = PHNOM_DA.terrain.platforms.find(
  ({ x, bare }) => bare && x === PHNOM_DA.zones[CANAL].left + 682,
);
const REACH = 72;
const CROSSING = 1000;

const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);
const ferryOf = (game) => game.boats.find((boat) => isConvoy(boat));

describe('the road over the old canal', () => {
  it(
    'climbs the levee and goes down its steps to the ferry, which carries him to the village',
    { timeout: 30000 },
    () => {
      const { game, at } = routeGame('phnomDa', CANAL);
      startAt(game, at(-290));
      walkTo(game, at(-200), { jumps: [at(-282)] });
      expect(riseOf(game.player)).toBe(48);

      walkTo(game, LAKE.from + 40);
      const ferry = ferryOf(game);
      expect(game.player.y).toBe(ferry.y);

      step(game, CROSSING);
      expect(ferry.x).toBe(ferry.mooring);
      expect(game.player.x).toBeGreaterThan(at(900));

      const { hp } = game.player;
      walkTo(game, at(1140));
      expect(game.player.x).toBeGreaterThanOrEqual(at(1140));
      expect(game.player.hp).toBe(hp);
    },
  );

  it('lets him go back over the levee from the near stage', () => {
    const { game, at } = routeGame('phnomDa', CANAL);
    startAt(game, at(80));
    walkTo(game, at(-290), { jumps: [at(-24), at(-88), at(-152)] });

    expect(game.player.x).toBeLessThanOrEqual(at(-290));
    expect(riseOf(game.player)).toBe(riseAt(game, game.player.x));
  });

  it('is dry from the levee to the ferry', () => {
    const { game, at } = routeGame('phnomDa', CANAL);
    startAt(game, at(-160));
    const { hp } = game.player;
    walkTo(game, at(90));

    expect(game.player.x).toBeGreaterThanOrEqual(at(90));
    expect(game.player.hp).toBe(hp);
  });
});

describe("the ferry's roof", () => {
  it('takes him up from the planks and on over the water, and lets him down through its thatch', () => {
    const { game } = routeGame('phnomDa', CANAL);
    startAt(game, LAKE.from + 45, { onDeck: true });
    const ferry = ferryOf(game);
    const [roof] = ferry.roofs;
    walkTo(game, roof.x + roof.width / 2);
    tap(game, 'jump');
    step(game, 70);
    expect(game.player.y).toBe(roof.y);

    step(game, 240);
    expect(game.player.y).toBe(roof.y);
    expect(game.player.x - roof.x).toBeGreaterThan(0);
    expect(game.player.x - roof.x).toBeLessThan(roof.width);

    press(game, 'down');
    tap(game, 'jump');
    release(game, 'down');
    step(game, 40);
    expect(game.player.y).toBe(ferry.y);
  });
});

describe('the ways up over the decks', () => {
  it('steps off the rice sacks onto the planks at a walk', () => {
    const { game } = routeGame('phnomDa', CANAL);
    startAt(game, LAKE.from + 20, { onDeck: true });
    const ferry = ferryOf(game);
    expect(game.player.y).toBe(ferry.roofs[1].y);

    walkTo(game, ferry.x + 110);
    expect(game.player.y).toBe(ferry.y);
    expect(game.player.x).toBeGreaterThan(ferry.roofs[1].x + ferry.roofs[1].width);
  });

  it('takes him up onto the shelter at the near stage and the frame at the far one', () => {
    for (const [offset, rise] of [
      [34, 48],
      [1130, 48],
    ]) {
      const { game, at } = routeGame('phnomDa', CANAL);
      startAt(game, at(offset));
      tap(game, 'jump');
      step(game, 60);
      expect(riseOf(game.player)).toBe(rise);
    }
  });

  it("leads from the frame over the stall's ridge and down to the bank", () => {
    // the canal beaten, its last stretch is the village's road
    const { game } = routeGame('phnomDa', CANAL + 1);
    const at = (offset) => PHNOM_DA.zones[CANAL].left + offset;
    startAt(game, at(1116), { onDeck: true });
    hop(game, { to: at(1190) });
    expect(riseOf(game.player)).toBe(56);

    walkTo(game, at(1250));
    expect(riseOf(game.player)).toBe(riseAt(game, game.player.x));
  });
});

// the hero stands unhurt on the deck, or on its roof (`up`), and strikes nobody, and nothing drifts
// down to sweep a raider off; whoever has come within reach is let go, so that the next wave comes
function crossUnderRaid({ up = false } = {}) {
  const { game } = routeGame('phnomDa', CANAL);
  startAt(game, LAKE.from + 50);
  if (up) {
    const [roof] = ferryOf(game).roofs;
    Object.assign(game.player, { x: roof.x + roof.width / 2, y: roof.y });
  }

  // the drift's clock never comes round, so no log is launched
  game.lakeRaid.clock = -Infinity;
  const met = [];
  const seen = new Set();

  for (let tick = 0; tick < CROSSING * 2; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    for (const raider of game.fighters.filter(({ side }) => side === 'enemy')) {
      seen.add(raider);
      if (Math.hypot(raider.x - game.player.x, raider.y - game.player.y) < reachOf(raider.kind)) {
        met.push(raider.kind);
        game.fighters = game.fighters.filter((fighter) => fighter !== raider);
      }
    }
  }

  return { met, seen: seen.size };
}

describe('the sampan that comes from ahead', () => {
  it("is a third height over open water: from the ferry's canopy onto her roof and down again", () => {
    const { game } = routeGame('phnomDa', CANAL);
    startAt(game, LAKE.from + 50);
    game.lakeRaid.clock = -Infinity;
    step(game, 330);
    game.fighters = game.fighters.filter(({ side }) => side !== 'enemy');
    launchRaiderBoat(game, { kind: 'sling', side: 1, boat: 'pdSampan' });
    const sampan = game.boats.find(({ kind }) => kind === 'pdSampan');
    const [roof] = sampan.roofs;
    const [slinger] = sampan.raiders;
    for (let tick = 0; tick < 400 && sampan.state === 'racing'; tick++) {
      // she may put him off on the last boards past the gate as she goes by them
      if (!slinger.airborne) {
        expect([roof.y, BOARDS.y]).toContain(slinger.y);
      }

      Object.assign(game.player, { invincible: 99 });
      runTicks(game, 1);
    }

    const [canopy] = ferryOf(game).roofs;
    expect(roof.x - canopy.x - canopy.width).toBeLessThan(60);

    game.fighters = [game.player];
    // held alongside with nobody aboard, so that only the way up is tried
    sampan.wait = -Infinity;
    Object.assign(game.player, { x: canopy.x + canopy.width - 6, y: canopy.y, invincible: 999 });
    hop(game, { to: roof.x + roof.width, settle: 0 });
    expect(game.player.y).toBe(roof.y);
  });
});

describe('the raid over a whole crossing', () => {
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('strands nobody on a perch behind her, up or down', { timeout: 60000 }, () => {
    for (const up of [false, true]) {
      for (const seed of [77, 154, 231]) {
        Math.random = seededRandom(seed);
        const { met, seen } = crossUnderRaid({ up });
        expect(seen - met.length, `seed ${seed}, up ${up}`).toBeLessThanOrEqual(0);
      }
    }
  });
});

describe('the raid on the ferry', () => {
  beforeEach(() => {
    Math.random = seededRandom(2121);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('brings every raider of every wave to the hero on his deck', { timeout: 30000 }, () => {
    const { met, seen } = crossUnderRaid();
    const { waves, posted } = PHNOM_DA.zones[CANAL];
    const due = waves.flatMap(({ kinds }) => kinds);

    expect(seen).toBeGreaterThanOrEqual(due.length);
    expect(met).toHaveLength(seen);
    expect(new Set(met)).toEqual(new Set([...due, ...posted.map(({ kind }) => kind)]));
  });

  it('brings them to him up on the roof too', { timeout: 30000 }, () => {
    const { met, seen } = crossUnderRaid({ up: true });
    const due = PHNOM_DA.zones[CANAL].waves.flatMap(({ kinds }) => kinds);

    expect(seen).toBeGreaterThanOrEqual(due.length);
    expect(met).toHaveLength(seen);
  });
});
