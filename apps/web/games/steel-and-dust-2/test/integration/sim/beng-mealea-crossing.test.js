import { afterEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { BENG_MEALEA, clearedZone, zoneOf } from '../../support/beng-mealea-route.js';
import { restoreRandom } from '../../support/beng-mealea-waves.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release } from '../../support/test-game.js';

const CROSSING = zoneOf('crossing');
const zone = BENG_MEALEA.zones[CROSSING];
const [LOW, HIGH] = BENG_MEALEA.terrain.platforms.filter(({ kind }) => kind.startsWith('bmLone'));
const COLUMN = BENG_MEALEA.terrain.platforms.find(({ kind }) => kind === 'bmColumnAlone32');
const JUMP = 80;

const riseOf = ({ y }) => GROUND_Y - y;

function aboard({ posted = false } = {}) {
  const { game } = clearedZone('crossing');
  const raft = game.boats.find(({ kind }) => kind === 'bmRaft');
  Object.assign(game.stage, { waveIndex: -1, posted: posted ? CROSSING - 1 : CROSSING });
  stand(game, game.player, raft.x + raft.width / 2);
  game.player.y = raft.y;
  game.camera.x = game.player.x - 160;

  return { game, raft };
}

function ride(game, until, { waves = false } = {}) {
  for (let i = 0; i < 1600 && !until(); i++) {
    Object.assign(game.player, { hp: game.player.maxHp, invincible: 99 });
    if (!waves) {
      game.stage.spawnQueue = [];
      game.fighters = [game.player];
      game.lakeRaid.logs = [];
    }

    tick(game);
  }
}

function jumpUp(game) {
  press(game, 'jump');
  for (let i = 0; i < JUMP; i++) {
    game.fighters = [game.player];
    tick(game);
  }

  release(game, 'jump');
}

afterEach(restoreRandom);

describe('The Moat Crossing', () => {
  it('has four heights over the deck of the raft', () => {
    const [stones, boards] = BOAT_KINDS.bmRaft.roofs.map(([, , rise]) => rise);

    expect(stones).toBe(24);
    expect(boards).toBe(16);
    expect(riseOf(COLUMN)).toBe(32);
    expect(riseOf(LOW)).toBe(24);
    expect(riseOf(HIGH)).toBe(40);
  });

  it('has its hero up on the roped stones, and sailing on with them', () => {
    const { game, raft } = aboard();
    const [stones] = raft.roofs;
    ride(game, () => raft.sailing);
    game.player.x = stones.x + stones.width / 2;

    jumpUp(game);
    const from = raft.x;
    const along = game.player.x - raft.x;
    ride(game, () => raft.x > from + 100);

    expect(game.player.y).toBe(raft.y - 24);
    expect(game.player.x - raft.x).toBeCloseTo(along);
  });

  it.each([
    ['a column by itself', COLUMN],
    ['its broken end', LOW],
    ['the length itself', HIGH],
  ])('has its hero jump off the raft onto the old causeway: %s', (_, deck) => {
    const { game, raft } = aboard();
    ride(game, () => game.player.x > deck.x - 28);

    jumpUp(game);

    expect(game.player.y).toBe(deck.y);
    expect(raft.x).toBeGreaterThan(zone.left - 200);
  });

  it('lets its hero down from the lone column onto the raft again, a jar the richer', () => {
    const { game, raft } = aboard();
    ride(game, () => game.player.x > COLUMN.x - 28);
    jumpUp(game);
    const stern = raft.x;

    game.player.x = COLUMN.x + COLUMN.width + 4;
    game.player.airborne = true;
    ride(game, () => !game.player.airborne);

    const jar = BENG_MEALEA.breakables.find(({ x }) => x > COLUMN.x && x < COLUMN.x + COLUMN.width);
    expect(jar.y).toBe(COLUMN.y);
    expect(stern).toBeLessThan(COLUMN.x);
    expect(game.player.y).toBe(raft.y);
  });

  it.each([1, 2, 3, 4])(
    'leaves nobody on the old causeway once the raft is by, late as his wave may be (seed %i)',
    (seed) => {
      Math.random = seededRandom(seed);
      const { game, raft } = aboard({ posted: true });
      const posts = new Set();

      ride(
        game,
        () => {
          game.fighters
            .filter(({ posted }) => posted?.zone === CROSSING)
            .forEach((one) => posts.add(one));

          return raft.x >= raft.mooring;
        },
        { waves: true },
      );
      ride(game, () => false, { waves: true });

      expect([...posts].map(({ kind }) => kind).sort()).toEqual(['knife', 'sling']);
      for (const raider of posts) {
        const { state, x, y } = raider;
        const isAboard = y === raft.y && x >= raft.x;

        expect(state === 'ko' || isAboard, `${raider.kind} at ${x - zone.left}, ${y}`).toBe(true);
      }
    },
  );

  // Bug: raiders who had come up to a hero on the old causeway dropped off it again as the raft went by
  // under them, back and forth, and the fight stood still
  it('leaves the raiders with a hero who stays up there, and sends them after the raft without him', () => {
    Math.random = seededRandom(3);
    const { game, raft } = aboard();
    ride(game, () => raft.x > HIGH.x - 30);

    const middle = HIGH.x + HIGH.width / 2;
    const knife = spawnRaiderAt(game, 'knife', { x: middle + 20, y: HIGH.y });
    const stay = (x) => {
      Object.assign(game.player, { x, y: HIGH.y, airborne: false, hp: 100, invincible: 99 });
      game.stage.spawnQueue = [];
      tick(game);
    };

    const heights = new Set();
    for (let i = 0; i < 240; i++) {
      stay(middle);
      heights.add(Math.round(knife.y));
    }

    expect(raft.x).toBeGreaterThan(HIGH.x);
    expect([...heights]).toEqual([HIGH.y]);

    game.player.x = raft.x + raft.width - 20;
    game.player.y = raft.y;
    ride(game, () => knife.y > HIGH.y, { waves: true });
    expect(knife.y).toBeGreaterThan(HIGH.y);
  });

  it('has nothing under the old causeway but the water and the raft', () => {
    expect(floorBelow(BENG_MEALEA.terrain, HIGH.x + 8, HIGH.y + 1)).toBeGreaterThan(GROUND_Y + 12);
  });
});
