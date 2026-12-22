import { afterEach, describe, expect, it } from 'vitest';
import { TOPPLE } from '../../../src/data/topples.js';
import { strikeRoad } from '../../../src/sim/hazards/road-props.js';
import {
  createTopples,
  knockAllShores,
  shoreBox,
  updateTopples,
} from '../../../src/sim/hazards/topples.js';
import { resetRun } from '../../../src/sim/reset-run.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { FALL_TICKS, TOWER, toppleGame } from '../../support/topple-game.js';

let road = null;

function setUp(zone) {
  road = toppleGame(zone);

  return road;
}

afterEach(() => road.restore());

const run = (game, ticks) => {
  for (let i = 0; i < ticks; i++) {
    updateTopples(game);
  }
};

const strike = (game, area) => strikeRoad(game, area, 1, new Set());

describe('a leaning tower on two shores', () => {
  it('stands while its shores do', () => {
    const { game, topple } = setUp();
    run(game, 200);

    expect(topple.state).toBe('standing');
    expect(game.terrain.platforms).toEqual([]);
  });

  it('sends the bird off a cover under it as it gives way, and not before', () => {
    const { game, topple } = setUp();
    const hider = { tell: { flees: true } };
    game.covers = [{ x: topple.x + 40, y: 200, hider, flushed: null }];

    strike(game, shoreBox(topple.shores[0]));

    expect(game.covers[0].flushed).toBeNull();

    knockAllShores(game, topple);

    expect(game.covers[0].flushed).toEqual({ tell: hider.tell, tick: game.tickCount });
  });

  it('only leans as the first goes, though one great blow reaches both', () => {
    const { game, topple, sounds } = setUp();
    const [first, second] = topple.shores.map(shoreBox);
    const both = { ...first, width: second.x + second.width - first.x };

    strike(game, both);
    strike(game, both);

    expect(topple.state).toBe('leaning');
    expect(topple.shores.map(({ standing }) => standing)).toEqual([false, true]);
    expect(sounds).toEqual(expect.arrayContaining(['timber', 'creak']));
  });

  it('lets the second be struck once the warning has been seen, and is down 56 ticks later', () => {
    const { game, topple, sounds } = setUp();
    strike(game, shoreBox(topple.shores[0]));
    run(game, TOPPLE.guard - 1);
    strike(game, shoreBox(topple.shores[1]));

    expect(topple.state).toBe('leaning');

    run(game, 1);
    strike(game, shoreBox(topple.shores[1]));

    expect(topple.state).toBe('giving');

    run(game, TOPPLE.give);

    expect(topple.state).toBe('falling');

    run(game, TOPPLE.fall);

    expect(FALL_TICKS).toBe(56);
    expect(topple).toMatchObject({ state: 'down', landedAt: game.tickCount });
    expect(sounds).toEqual(expect.arrayContaining(['towerGroan', 'towerFall']));
  });

  it('takes as long to give way as it says, and falls as fast as any other', () => {
    const { game, topple } = setUp({ topples: [{ ...TOWER, give: 36 }] });
    knockAllShores(game, topple);
    run(game, 35);

    expect(topple.state).toBe('giving');

    run(game, 1);

    expect(topple.state).toBe('falling');

    run(game, TOPPLE.fall);

    expect(topple.state).toBe('down');
  });

  it('becomes one solid deck on the list the tiles are kept by, which its raiders leap up to', () => {
    const { game, topple, at } = setUp();
    const { platforms } = game.terrain;
    knockAllShores(game, topple);
    run(game, FALL_TICKS + 100);

    expect(game.terrain.platforms).toBe(platforms);
    expect(platforms).toEqual([
      {
        x: at(TOWER.at),
        y: 184 - TOWER.top,
        width: TOWER.length,
        kind: 'spTowerBridge',
        afloat: true,
        roof: true,
      },
    ]);
    expect(floorBelow(game.terrain, at(TOWER.at + 60), -Infinity)).toBe(184 - TOWER.top);
  });

  it('stands again on the next run, its bridge gone', () => {
    const { game, topple } = setUp();
    knockAllShores(game, topple);
    run(game, FALL_TICKS);
    resetRun(game, 0);

    expect(game.topples[0].state).toBe('standing');
    expect(game.terrain.platforms).toEqual([]);
  });

  it('is brought down at once by what takes out all that holds it, and never twice', () => {
    const { game, topple } = setUp();
    knockAllShores(game, topple);

    expect(topple.state).toBe('giving');
    expect(topple.shores.every(({ standing }) => !standing)).toBe(true);

    run(game, FALL_TICKS);
    knockAllShores(game, topple);

    expect(topple.state).toBe('down');
    expect(game.terrain.platforms).toHaveLength(1);
  });
});

describe("a pier kept for the boss's own fight", () => {
  const HOME = 340;
  const PIER = {
    at: 200,
    top: 0,
    length: 70,
    look: 'terracePier',
    forBoss: true,
    shores: [{ at: 210 }],
  };

  function kept() {
    const scene = setUp({ ground: [[0, 0]], topples: [PIER] });
    const boss = { x: HOME, ai: { home: HOME }, move: null };

    return { ...scene, boss, swing: () => strike(scene.game, shoreBox(scene.topple.shores[0])) };
  }

  it('sheds dust from its shore at a blow and holds, before the boss is met', () => {
    const { game, topple, swing } = kept();
    run(game, 300);
    game.particles = [];
    swing();

    expect(topple.state).toBe('standing');
    expect(topple.shores[0].standing).toBe(true);
    expect(game.particles.length).toBeGreaterThan(0);
  });

  it('sheds it once a blow, though the blow lasts some ticks', () => {
    const { game, sounds, swing } = kept();
    for (let i = 0; i < 6; i++) {
      swing();
      run(game, 1);
    }

    expect(sounds.filter((key) => key === 'blunt')).toHaveLength(1);
  });

  it('holds two seconds from his waking, though the first blow throws him off his plinth', () => {
    const { game, topple, boss, swing } = kept();
    game.boss = boss;
    boss.x = HOME - 40;
    run(game, 119);
    swing();

    expect(topple.state).toBe('standing');

    run(game, 20);
    swing();

    expect(topple.state).toBe('giving');
  });

  it('comes down at his own roar whenever he gives it', () => {
    const { game, topple, boss } = kept();
    game.boss = boss;
    knockAllShores(game, topple);

    expect(topple.state).toBe('giving');
  });
});

describe('the other things to fell', () => {
  it('come down by a blow on their own trunk when nothing holds them up', () => {
    const tree = { ...TOWER, look: 'tree', deck: 'spTreeBridge', shores: undefined };
    const { game, topple, sounds } = setUp({ topples: [tree] });

    expect(topple.shores).toHaveLength(1);

    strike(game, shoreBox(topple.shores[0]));
    run(game, FALL_TICKS);

    expect(topple.state).toBe('down');
    expect(sounds).toContain('timber');
    expect(sounds).not.toContain('towerFall');
  });

  it('leave no floor where they have no deck, and may fall left', () => {
    const { game, topple, at } = setUp({
      ground: [[0, 0]],
      topples: [
        { at: 300, top: 0, length: 70, look: 'terracePier', direction: -1, shores: [{ at: 284 }] },
      ],
    });
    game.player.x = at(260);
    knockAllShores(game, topple);
    run(game, FALL_TICKS);

    expect(topple.state).toBe('down');
    expect(game.terrain.platforms).toEqual([]);
    expect(game.player.hp).toBeLessThan(game.player.maxHp);
  });

  it('are nothing at all on a road without them', () => {
    expect(createTopples()).toEqual([]);
    expect(() => updateTopples({ ...setUp().game, topples: undefined })).not.toThrow();
  });
});
