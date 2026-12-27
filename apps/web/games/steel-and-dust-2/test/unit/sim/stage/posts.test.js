import { afterEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { layoutMission } from '../../../../src/data/missions/layout.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { missionEnemyKinds } from '../../../../src/data/missions/mission-enemies.js';
import { createFighter } from '../../../../src/sim/fighters/create-fighter.js';
import { separateFighters } from '../../../../src/sim/fighters/separate.js';
import { isBeforeHisWave, relievePosts } from '../../../../src/sim/stage/posts.js';
import { restartRun } from '../../../../src/sim/stage/flow.js';
import { standingEnemies } from '../../../../src/sim/stage/zones.js';
import { createTerrainGame } from '../../../support/terrain-game.js';
import { runTicks } from '../../../support/test-game.js';

const SPEC = {
  name: 'Test Road',
  theme: 'pineRidge',
  boss: 'khan',
  reinforcements: ['grunt'],
  crates: [],
  endWall: 'poolDoor',
  zones: [
    {
      screens: 2,
      waves: [
        ['grunt'],
        {
          at: 400,
          kinds: [],
          standing: [
            ['hodman', 500],
            ['hauler', 520, 48],
          ],
        },
      ],
    },
    { boss: 'khan', label: 'Camp' },
  ],
};
const WALL = { at: 640, width: 80, rise: 96, kind: 'log' };

// the first road's second wave stands on a wall top this once
function postedGame() {
  const waves = missionAt(0).zones[0].waves;
  waves[1].standing = [{ kind: 'hodman', x: 680 }];
  const game = createTerrainGame({ length: 3000, platforms: [WALL] });
  game.crates = [];
  runTicks(game, 1);

  return { game, raider: game.fighters.find(({ kind }) => kind === 'hodman') };
}

describe('a raider of a wave who stands somewhere from the start', () => {
  afterEach(() => {
    delete missionAt(0).zones[0].waves[1].standing;
  });

  it("is placed from the zone's left wall, on the top there or under a height", () => {
    const [zone] = layoutMission(SPEC, 4).zones;
    expect(zone.waves[1].standing).toEqual([
      { kind: 'hodman', x: zone.left + 500 },
      { kind: 'hauler', x: zone.left + 520, raise: 48 },
    ]);
  });

  it('is one of the kinds whose sheets the road loads', () => {
    postedGame();
    expect(missionEnemyKinds(0)).toContain('hodman');
  });

  it('is on the wall top as the road begins, and waits there out of the fight', () => {
    const { game, raider } = postedGame();

    expect(raider).toMatchObject({ x: 680, y: GROUND_Y - 96, state: 'idle', facing: -1 });

    runTicks(game, 200);

    expect(raider).toMatchObject({ x: 680, y: GROUND_Y - 96 });
    expect(raider.posted).toEqual({ zone: 0, wave: 1 });
  });

  it('holds back no wave before his own, and counts in the fight once he is relieved', () => {
    const { game, raider } = postedGame();
    game.fighters = [game.player, raider];

    expect(standingEnemies(game)).toBe(0);

    raider.posted = null;

    expect(standingEnemies(game)).toBe(1);
  });

  it('fights once his wave comes, and is not put there twice', () => {
    const { game, raider } = postedGame();
    game.player.x = 600;
    game.camera.x = 420;
    game.arena = { left: 300, right: 1800 };
    game.stage.waveIndex = 1;
    runTicks(game, 1);

    expect(raider.posted).toBeNull();
    expect(raider.entering).toBe(false);
    expect(game.fighters.filter(({ kind }) => kind === 'hodman')).toHaveLength(1);
  });

  it('is back at his post when the road is started over', () => {
    const { game, raider } = postedGame();
    raider.removed = true;
    runTicks(game, 2);
    restartRun(game);
    game.gateRun = null;
    runTicks(game, 1);

    const posted = game.fighters.filter(({ kind }) => kind === 'hodman');

    expect(posted).toHaveLength(1);
    expect(posted[0].posted).toEqual({ zone: 0, wave: 1 });
  });

  it('wakes to a blow before then', () => {
    const { game, raider } = postedGame();
    raider.hp -= 5;
    runTicks(game, 1);

    expect(raider.posted).toBeNull();
  });
});

describe('one at his post on a road with alert posts', () => {
  afterEach(() => {
    delete missionAt(0).alertPosts;
    delete missionAt(0).zones[0].waves[1].standing;
  });

  function alertGame() {
    missionAt(0).alertPosts = true;

    return postedGame();
  }

  const comeUp = ({ game }) => {
    Object.assign(game.player, { x: 645, y: GROUND_Y - 96 });
    game.camera.x = 420;
    relievePosts(game);
  };

  it('wakes to a hero who comes right up to him before his wave; elsewhere he does not', () => {
    const alert = alertGame();
    Object.assign(alert.game.player, { x: 610, y: GROUND_Y - 96 });
    relievePosts(alert.game);
    expect(alert.raider.posted).not.toBeNull();

    comeUp(alert);
    expect(alert.raider.posted).toBeNull();

    delete missionAt(0).alertPosts;
    const other = postedGame();
    comeUp(other);
    expect(other.raider.posted).not.toBeNull();
  });

  it('holds back no wave before his own once woken', () => {
    const { game, raider } = alertGame();
    raider.hp -= 5;
    relievePosts(game);
    expect(isBeforeHisWave(game, raider)).toBe(true);

    game.stage.waveIndex = 1;
    expect(isBeforeHisWave(game, raider)).toBe(false);
  });

  it('is not shoved off it by the raiders who pass him', () => {
    const { game, raider } = alertGame();
    const passing = createFighter('enemy', 'grunt', raider.x - 3, raider.y);
    separateFighters([raider, passing], game.terrain, missionAt(0));
    expect(raider.x).toBe(680);
  });
});

describe('a thrower at his post on a road that leaves them behind', () => {
  const KIND = 'sling';
  afterEach(() => {
    delete missionAt(0).leavesBehind;
    delete missionAt(0).zones[0].waves[1].standing;
  });

  function throwerGame({ leavesBehind = true, kind = KIND } = {}) {
    missionAt(0).leavesBehind = leavesBehind;
    missionAt(0).zones[0].waves[1].standing = [{ kind, x: 680 }];
    const game = createTerrainGame({ length: 3000, platforms: [] });
    game.crates = [];
    runTicks(game, 1);
    const raider = game.fighters.find((one) => one.kind === kind);
    game.fighters = [game.player, raider];
    Object.assign(game, { arena: { left: 300, right: 2400 } });
    Object.assign(game.stage, { waveIndex: 1, spawnQueue: [] });
    game.player.x = 700;
    game.camera.x = 500;
    relievePosts(game);

    return { game, raider };
  }

  // the screen runs on past him with the hero, and takes along whoever it may
  function runOn({ game, raider }, to) {
    for (let left = game.camera.x; left <= to; left += 2) {
      game.camera.x = left;
      game.player.x = left + 161;
      raider.x = raider.posted ? raider.x : Math.max(raider.x, left + 6);
      relievePosts(game);
    }
  }

  it('is not taken along by the edge of the screen, nor does he hold a wave back from then on', () => {
    const scene = throwerGame();
    expect(scene.raider.posted).toBeNull();
    runOn(scene, 900);

    expect(scene.raider.x).toBeLessThan(690);
    expect(isBeforeHisWave(scene.game, scene.raider)).toBe(true);
    expect(standingEnemies(scene.game)).toBe(0);
  });

  it('fights on when the hero comes back to him, or a shot finds him', () => {
    const scene = throwerGame();
    runOn(scene, 900);
    scene.game.camera.x = 600;
    relievePosts(scene.game);
    expect(scene.raider.posted).toBeNull();

    runOn(scene, 900);
    expect(scene.raider.posted).not.toBeNull();
    scene.raider.hp -= 5;
    relievePosts(scene.game);
    expect(scene.raider.posted).toBeNull();
  });

  it('is gone with his zone', () => {
    const scene = throwerGame();
    runOn(scene, 900);
    scene.game.stage.zoneIndex = 1;
    relievePosts(scene.game);

    expect(scene.raider.removed).toBe(true);
  });

  it.each([
    ['one with a blade', { kind: 'knife' }],
    ['anyone on every other road', { leavesBehind: false }],
  ])('comes on with the screen all the same: %s', (_who, how) => {
    const scene = throwerGame(how);
    runOn(scene, 900);

    expect(scene.raider.posted).toBeNull();
    expect(scene.raider.x).toBeGreaterThan(900);
  });
});
