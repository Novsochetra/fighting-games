import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { surfaceIn } from '../../../src/data/missions/ambushes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { layoutMission } from '../../../src/data/missions/layout.js';
import { waterRowAt } from '../../../src/sim/hazards/water-spots.js';
import { pendingAmbushes } from '../../../src/sim/stage/ambush.js';
import { startPlay } from '../../../src/sim/stage/flow.js';
import { createScenarioGame } from '../../support/game-driver.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const POOL = [232, 296];

// a road of one wide zone cut by a pool, whose last wave, the one that locks it, comes out of the water
const poolRoad = (theme) => ({
  name: 'Pool Road',
  theme,
  boss: 'yutthka',
  reinforcements: ['knife'],
  crates: ['ration', 'ration'],
  props: [],
  endWall: `${theme}Door`,
  zones: [
    {
      screens: 2,
      moats: [[...POOL, 'pool']],
      waves: [
        { ...surfaceIn(['diver', 'knife'], [264]), at: 60 },
        { ...surfaceIn(['diver']), at: 200 },
      ],
    },
    { boss: 'yutthka' },
  ],
});

const raiders = (game) =>
  game.fighters.filter(({ side, state }) => side === 'enemy' && state !== 'ko');
const divers = (game) => game.projectiles.filter((shot) => shot.kind === 'lurker');

function startAt(offset) {
  const game = createScenarioGame('moss', MISSIONS.length - 1);
  startPlay(game);
  const zone = MISSIONS.at(-1).zones[0];
  Object.assign(game.player, { x: zone.left + offset, invincible: 1e6 });
  game.camera.x = zone.left;
  runTicks(game, 40);

  return { game, zone };
}

function knockOutAll(game) {
  for (const raider of raiders(game)) {
    raider.hp = 0;
    raider.removed = true;
  }

  game.fighters = game.fighters.filter((fighter) => !fighter.removed);
}

function untilAshore(game) {
  let least = Infinity;
  for (let i = 0; i < 260 && (divers(game).length || pendingAmbushes(game)); i++) {
    runTicks(game, 1);
    least = Math.min(least, raiders(game).length + pendingAmbushes(game));
  }

  return least;
}

describe.each(['phnomDa', 'neakPean'])('a wave that comes up out of the water of %s', (theme) => {
  beforeAll(() => {
    MISSIONS.push(layoutMission(poolRoad(theme), MISSIONS.length));
  });
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });
  afterAll(() => {
    MISSIONS.pop();
  });

  it('brings its diver out of the pool onto the bank and walks the rest in', () => {
    const { game, zone } = startAt(150);
    expect(divers(game).map(({ x }) => x - zone.left)).toEqual([264]);

    expect(untilAshore(game)).toBeGreaterThanOrEqual(1);
    const kinds = raiders(game).map(({ kind }) => kind);
    expect(kinds.sort()).toEqual(['diver', 'knife']);

    runTicks(game, 60);
    const diver = raiders(game).find(({ kind }) => kind === 'diver');
    expect(waterRowAt(game.terrain, diver.x)).toBe(null);
    expect(diver.hp).toBe(diver.maxHp);
  });

  it('holds a locked zone until the last of them is out and beaten', () => {
    const { game } = startAt(150);
    untilAshore(game);
    knockOutAll(game);
    game.player.x += 60;
    for (let i = 0; i < 200 && game.stage.waveIndex < 1; i++) {
      runTicks(game, 1);
    }

    runTicks(game, 30);
    expect(game.stage.waveIndex).toBe(1);
    expect(divers(game)).toHaveLength(1);

    untilAshore(game);
    expect(raiders(game).map(({ kind }) => kind)).toEqual(['diver']);
    expect(game.stage.zoneIndex).toBe(0);
    knockOutAll(game);
    runTicks(game, 60);
    expect(game.stage.zoneIndex).toBe(1);
  });
});
