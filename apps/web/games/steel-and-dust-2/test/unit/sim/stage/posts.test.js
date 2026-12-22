import { afterEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { layoutMission } from '../../../../src/data/missions/layout.js';
import { missionAt } from '../../../../src/data/missions/index.js';
import { missionEnemyKinds } from '../../../../src/data/missions/mission-enemies.js';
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
