import { beforeEach, describe, expect, it } from 'vitest';
import { DERRICK } from '../../../src/data/derricks.js';
import {
  blockAt,
  blockBox,
  createDerricks,
  isSlow,
  updateDerricks,
} from '../../../src/sim/hazards/derrick-swing.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const PULLEY = 300;
const BEAT = 200;

function swingGame(over = {}) {
  const { game, sounds } = createLootGame();
  const floor = game.player.y;
  game.player.x = PULLEY - 150;
  game.camera.x = PULLEY - 192;
  game.arena = { left: 0, right: 1000 };
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0 });
  const derrick = { x: PULLEY, y: floor - 116, length: 112, reach: 70, beat: BEAT, side: 1 };
  game.derricks = createDerricks([{ ...derrick, zone: 0, wave: 0, ...over }]);

  return { game, sounds, derrick: game.derricks[0], floor };
}

function run(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    updateDerricks(game);
    each(blockAt(game.derricks[0]));
  }
}

// past its shaking and into its whole swing, back in the middle and on its way to the right
const underWay = (game) => run(game, DERRICK.loosed + BEAT);

describe('a block roped to a derrick', () => {
  let scene;
  beforeEach(() => {
    scene = swingGame();
  });

  it('hangs still until its wave has come', () => {
    const { game, derrick } = swingGame({ wave: 1 });
    run(game, 300);

    expect(derrick.state).toBe('still');
    expect(blockAt(derrick).x).toBe(PULLEY);

    game.stage.waveIndex = 1;
    run(game, 1);
    expect(derrick.state).toBe('loosed');
  });

  it('says so for more than half a second before it moves', () => {
    const { game, derrick, sounds } = scene;
    run(game, DERRICK.loosed);

    expect(DERRICK.loosed).toBeGreaterThanOrEqual(30);
    expect(blockAt(derrick).x).toBe(PULLEY);
    expect(soundKeys(sounds)).toEqual(['blockCreak']);
  });

  it('swings as far to each side as it reaches, the side it was given first', () => {
    const { game } = scene;
    const xs = [];
    run(game, DERRICK.loosed + BEAT * 2, ({ x }) => xs.push(x));
    const first = xs.find((x) => Math.abs(x - PULLEY) > 5);

    expect(first).toBeGreaterThan(PULLEY);
    expect(Math.max(...xs)).toBeCloseTo(PULLEY + 70, 0);
    expect(Math.min(...xs)).toBeCloseTo(PULLEY - 70, 0);
    const steps = xs.slice(1).map((x, i) => Math.abs(x - xs[i]));
    expect(Math.max(...steps)).toBeLessThan(2.6);
  });

  it('comes low in the middle and climbs at its ends, its rope always as long', () => {
    const { game, floor } = scene;
    underWay(game);
    run(game, BEAT, ({ x, y }) => {
      expect(Math.hypot(x - PULLEY, y - (floor - 116))).toBeCloseTo(112);
    });

    expect(blockAt(scene.derrick).y).toBeCloseTo(floor - 4, 0);
  });

  it('throws a raider it meets the way it goes, for the hero, once a pass', () => {
    const { game, derrick } = scene;
    underWay(game);
    const raider = spawnEnemy(game, 'juggernaut', PULLEY + 20);
    const { score } = game;
    run(game, 14);

    expect(raider.hp).toBeLessThan(raider.maxHp);
    expect(raider.vx).toBeGreaterThan(0);
    expect(game.score).toBeGreaterThan(score);
    expect(derrick.struck).toEqual([raider]);

    const { hp } = raider;
    raider.x = blockAt(derrick).x + 4;
    run(game, 3);
    expect(raider.hp).toBe(hp);
  });

  it('knocks the hero down too, but only hangs there at the ends of its swing', () => {
    const { game } = scene;
    underWay(game);
    run(game, BEAT / 4 - 6);
    const { hp } = game.player;
    const block = blockAt(scene.derrick);
    Object.assign(game.player, { x: block.x, y: block.y });
    run(game, 12);
    expect(game.player.hp).toBe(hp);

    game.player.x = PULLEY;
    game.player.y = scene.floor;
    run(game, BEAT / 4);
    expect(game.player.hp).toBeLessThan(hp);
    expect(game.player.state).toBe('juggle');
  });

  // the ticks from the middle of its swing till it hangs slow at the end it is going to
  const untilSlow = (game) => {
    let ticks = 0;
    while (!isSlow(game.derricks[0], blockAt(game.derricks[0]))) {
      run(game, 1);
      ticks++;
    }

    return ticks;
  };

  it('goes from one who stood under it as it turned without a blow, and has him the next time', () => {
    const { game, derrick } = scene;
    const { player } = game;
    underWay(game);
    untilSlow(game);
    run(game, 8);
    player.x = blockAt(derrick).x - 6;
    const { hp } = player;
    run(game, 60);
    expect(blockAt(derrick).x).toBeLessThan(player.x - DERRICK.halfWidth - 10);
    expect(player.hp).toBe(hp);

    player.x = PULLEY + 30;
    run(game, BEAT);
    expect(player.hp).toBeLessThan(hp);
  });

  it('lets one by who runs in as it slows, out over the side it came from', () => {
    for (let wait = 0; wait < 24; wait += 4) {
      const { game, derrick } = swingGame();
      const { player } = game;
      underWay(game);
      untilSlow(game);
      run(game, wait);
      const { hp } = player;
      player.x = PULLEY + 70 + 28;
      run(game, 70, () => {
        player.x -= 2.5;
      });

      expect(player.hp, `${wait} ticks on`).toBe(hp);
      expect(player.x).toBeLessThan(blockAt(derrick).x);
    }
  });

  it.each([
    ['short and slow', { reach: 36, beat: 210 }],
    ['long and quick', { reach: 70, beat: 180 }],
  ])('strikes whoever stands in its middle, a swing %s', (_, swing) => {
    const { game } = swingGame(swing);
    const { hp } = game.player;
    game.player.x = PULLEY + 6;
    run(game, DERRICK.loosed + swing.beat * 2);

    expect(game.player.hp).toBeLessThan(hp);
  });

  it('strikes with its leading side alone, wherever he stands on its way', () => {
    for (let x = PULLEY - 90; x <= PULLEY + 90; x += 5) {
      const { game, derrick } = swingGame();
      const { player } = game;
      const { hp } = player;
      player.x = x;
      run(game, DERRICK.loosed + BEAT * 3, (block) => {
        if (player.hp < hp && derrick.first === undefined) {
          derrick.first = (x - block.x) * Math.sign(block.speed);
        }
      });

      expect(derrick.first ?? 0, `a hero at ${x}`).toBeGreaterThan(-DERRICK.behind - 1);
    }
  });

  it('creaks at each end and rushes through the middle', () => {
    const { game, sounds } = scene;
    underWay(game);
    sounds.length = 0;
    run(game, BEAT);

    expect(soundKeys(sounds).filter((key) => key === 'blockCreak')).toHaveLength(2);
    expect(soundKeys(sounds).filter((key) => key === 'blockWhoosh')).toHaveLength(2);
  });

  it('dies away once the zone is won, and hangs still for good', () => {
    const { game, derrick } = scene;
    underWay(game);
    game.stage.zoneIndex = 1;
    run(game, BEAT * DERRICK.settle + 2);

    expect(derrick.state).toBe('hung');
    expect(blockAt(derrick)).toMatchObject({ x: PULLEY, speed: 0 });
  });

  it('is a body of stone over its foot, its sling left out', () => {
    expect(blockBox({ x: 100, y: 180 })).toEqual({ x: 87, y: 154, width: 26, height: 26 });
  });
});
