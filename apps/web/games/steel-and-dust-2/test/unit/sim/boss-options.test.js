import { afterEach, describe, expect, it } from 'vitest';
import { KHAN_KIT } from '../../../src/data/enemies/boss-kits/khan.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { missionOf } from '../../../src/sim/stage/mission.js';
import { callReinforcements } from '../../../src/sim/stage/reinforcements.js';
import { updateZones } from '../../../src/sim/stage/zones.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';

const BECKON = 420;

function bossGame(def = {}) {
  const { game } = createLootGame();
  const boss = spawnEnemy(game, 'khan', game.player.x + 200);
  boss.def = { ...boss.def, ...def };
  game.boss = boss;

  return { game, boss };
}

describe('a boss who fights alone', () => {
  const calledBy = (def) => {
    const { game } = bossGame(def);
    game.stage.spawnQueue = [];
    for (let i = 0; i <= BECKON; i++) {
      callReinforcements(game);
    }

    return game.stage.spawnQueue.length;
  };

  it('calls nobody in, as every other does', () => {
    expect(calledBy({ fightsAlone: true })).toBe(0);
    expect(calledBy({})).toBe(1);
  });
});

describe('the raiders a boss calls in', () => {
  it('come from the left alone on a road that says so', () => {
    const { game } = bossGame();
    const mission = missionOf(game);
    mission.reinforcedFrom = 'left';
    for (let i = 0; i <= BECKON * 12; i++) {
      callReinforcements(game);
    }

    delete mission.reinforcedFrom;
    const sides = game.stage.spawnQueue.map(({ side }) => side);
    expect(sides.length).toBeGreaterThan(8);
    expect(new Set(sides)).toEqual(new Set([-1]));
  });
});

describe('the banner over a fallen boss', () => {
  const bannerOf = (def) => {
    const { game, boss } = bossGame(def);
    knockOut(game, boss, 1);

    return game.banner.text;
  };

  it('is the one his type gives, or that he is down', () => {
    expect(bannerOf({ fallText: 'The lions rest' })).toBe('The lions rest');
    expect(bannerOf({})).toBe('Gravel Khan down');
  });
});

describe('a boss with a greeting', () => {
  it('opens the fight with it, once', () => {
    const { game, boss } = bossGame();
    const kit = { ...KHAN_KIT, greeting: 'guardianRoar' };
    const think = () => {
      Object.assign(boss, { state: 'idle', move: null });
      boss.ai.cooldown = 0;
      thinkKitBoss(game, boss, { kit, distance: 200 });

      return boss.move?.id;
    };

    expect(think()).toBe('guardianRoar');
    expect(think()).not.toBe('guardianRoar');
  });
});

describe('a boss who wakes late on his own ground', () => {
  const [zone] = missionAt(0).zones;
  const [first] = zone.waves;

  afterEach(() => {
    zone.waves[0] = first;
  });

  const metAfter = (wakes) => {
    const { game } = createLootGame();
    zone.waves[0] = { ...first, kinds: ['khan'], waitsAt: zone.at + 200, ...(wakes && { wakes }) };
    game.player.x = zone.at;
    let ticks = -1;
    while (!game.boss && ticks < 400) {
      updateZones(game);
      ticks++;
    }

    return ticks;
  };

  it('is met that many ticks after the hero comes in, where another is at once', () => {
    expect([metAfter(), metAfter(150)]).toEqual([1, 150]);
  });
});
