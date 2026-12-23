import { afterAll, afterEach, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { waterAt } from '../../../src/sim/stage/terrain.js';
import { BREACH, FENCE_AT, SPAN, heapGame, heapRoad, play } from '../../support/heap-road.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release } from '../../support/test-game.js';

const originalRandom = Math.random;
const ROAD_Y = 152;
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

beforeEach(() => {
  Math.random = seededRandom(24);
});

afterEach(() => {
  Math.random = originalRandom;
});

function movesOf(game, raider, ticks) {
  const moves = [];
  let last = null;
  play(game, ticks, () => {
    if (raider.move && raider.move !== last) {
      moves.push(raider.move.id);
    }

    last = raider.move;
  });

  return moves;
}

const mash = (tick) => (tick % 9 === 0 ? press : release);

describe('the Pole Vaulter in a fight', () => {
  it('jabs from afar, drops in and is gone again over the hero’s head', () => {
    const { game, raiders } = heapGame({ x: road.at(340), raiders: [['vaulter', road.at(420)]] });
    game.fences = [];
    const moves = movesOf(game, raiders[0], 2400);

    expect(new Set(moves)).toEqual(new Set(['farJab', 'vaultIn', 'poleHop']));
    expect(raiders[0].hp).toBe(raiders[0].maxHp);
  });

  it('comes over the breach after the hero, every time, and never falls in', () => {
    for (let seed = 1; seed <= 12; seed++) {
      Math.random = seededRandom(seed);
      const start = { x: road.at(720), raiders: [['vaulter', road.at(566)]] };
      const { game, raiders } = heapGame(start);
      const [raider] = raiders;
      const ticks = play(game, 400, () => raider.x > road.at(680) && !raider.airborne);

      expect(ticks, `seed ${seed}`).toBeLessThan(400);
      expect(raider.state, `seed ${seed}`).not.toBe('ko');
    }
  });

  it('comes in over the breach from the bank beyond it, where others come in from the other side', () => {
    const { game } = heapGame({ x: road.at(740) });
    game.camera.x = road.at(BREACH[0] - 4);
    game.fences = [];
    for (const kind of ['vaulter', 'knife']) {
      spawnEnemy(game, kind, -1);
    }

    const [vaulter, knife] = game.fighters.slice(-2);
    expect(vaulter.x).toBeLessThan(road.at(BREACH[0]));
    expect(knife.x).toBeGreaterThan(road.at(BREACH[1]));
    play(game, 120, () => {
      game.camera.x = road.at(BREACH[0] - 4);
    });
    expect(vaulter.state).not.toBe('ko');
    expect(vaulter.x).toBeGreaterThan(road.at(BREACH[1]));
  });

  it('comes over where a span has dropped, not down into the pit', () => {
    const { game, raiders } = heapGame({ x: road.at(150), raiders: [['vaulter', road.at(290)]] });
    const [span] = game.fallingPlanks;
    game.terrain.platforms.splice(game.terrain.platforms.indexOf(span.platform), 1);
    span.state = 'gone';
    let lowest = 0;
    play(game, 300, () => {
      lowest = Math.max(lowest, raiders[0].y);
    });

    expect(raiders[0].x).toBeLessThan(road.at(200));
    expect(lowest).toBe(ROAD_Y);
  });

  it('drops in over a thorn fence that holds everyone else', () => {
    const start = { x: road.at(FENCE_AT - 40), raiders: [['vaulter', road.at(FENCE_AT + 45)]] };
    const { game, raiders } = heapGame(start);
    play(game, 2);
    startMove(game, raiders[0], 'vaultIn');
    play(game, 50);

    expect(raiders[0].x).toBeLessThan(road.at(FENCE_AT));
    play(game, 100);
    expect(raiders[0].x).toBeLessThan(road.at(FENCE_AT));
  });

  it('can be caught as he lands: a blow then finds him still', () => {
    const { game, raiders } = heapGame({ x: road.at(340), raiders: [['vaulter', road.at(362)]] });
    const [raider] = raiders;
    raider.ai.vaultTo = { x: road.at(280), y: ROAD_Y };
    startMove(game, raider, 'poleHop');
    const { active, startup } = raider.move;
    play(game, startup + active + 1);

    expect(raider.airborne).toBe(false);
    expect(raider.state).toBe('attack');
    expect(raider.hitboxActive).toBe(false);
  });
});

describe('the Sawyer in a fight', () => {
  const atSpan = (hero, sawyer) => heapGame({ x: road.at(hero), raiders: [['sawyer', sawyer]] });

  it('saws the span through while the hero looks on, and it drops', () => {
    const { game, sounds, raiders } = atSpan(120, road.at(330));
    const ticks = play(game, 600, () => game.fallingPlanks[0].state === 'gone');

    expect(ticks).toBeGreaterThan(150 + 50);
    expect(ticks).toBeLessThan(360);
    expect(sounds).toEqual(expect.arrayContaining(['sawRasp', 'creak', 'boardsDown']));
    expect(raiders[0].y).toBe(ROAD_Y);
  });

  it('stays at his post in a crowd, his blade on the boards, and the others get by him', () => {
    const post = SPAN + 32 + 12;
    const others = [post + 30, post + 44, post + 60].map((at, i) => [
      ['knife', 'thornman', 'bomber'][i],
      road.at(at),
    ]);
    const { game, raiders } = heapGame({
      x: road.at(140),
      raiders: [['sawyer', road.at(post)], ...others],
    });
    const [sawyer, knife] = raiders;
    const [span] = game.fallingPlanks;
    game.fences = [];

    let worst = 0;
    let knifeAt = Infinity;
    play(game, 400, () => {
      if (sawyer.move?.saws) {
        worst = Math.max(worst, Math.abs(sawyer.x - road.at(post)));
      }

      knifeAt = Math.min(knifeAt, knife.x);

      return span.state !== 'whole';
    });

    expect(span.state).toBe('shaking');
    expect(worst).toBeLessThanOrEqual(1);
    expect(knifeAt).toBeLessThan(road.at(post - 30));
  });

  it('leaves a run of spans to the hero, who has each of them drop after him', () => {
    const { game, raiders } = heapGame({ x: road.at(740), raiders: [['sawyer', road.at(770)]] });
    const moves = movesOf(game, raiders[0], 400);
    expect(moves).toContain('sawHack');
    expect(moves).not.toContain('sawPost');
    expect(game.fallingPlanks.slice(1).every(({ state }) => state === 'whole')).toBe(true);
  });

  it('drops it under the hero who is on it, who falls to the floor below and walks away', () => {
    const { game } = atSpan(SPAN, road.at(276));
    const [span] = game.fallingPlanks;
    span.state = 'whole';
    play(game, 400, () => span.state === 'gone');
    play(game, 40);

    expect(game.player.y).toBeGreaterThan(ROAD_Y);
    expect(waterAt(game.terrain, game.player.x)).toBeNull();
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('stops for a blow, turns on the hero with his saw, and starts over', () => {
    const { game, raiders } = atSpan(296, road.at(276));
    const [raider] = raiders;
    const [span] = game.fallingPlanks;
    game.player.facing = -1;
    play(game, 100, () => raider.move?.saws && raider.moveTime > 40);
    play(game, 60, (tick) => {
      mash(tick)(game, 'light');

      return raider.hp < raider.maxHp;
    });
    release(game, 'light');

    expect(raider.move?.saws).toBeFalsy();
    expect(span.state).toBe('whole');
    const moves = movesOf(game, raider, 700);
    expect(moves).toContain('sawHack');
    expect(moves).toContain('sawPost');
  });
});

describe('the Thorn Bearer in a fight', () => {
  function duel(hero) {
    const { game, raiders } = heapGame({ x: road.at(320), raiders: [['thornman', road.at(352)]] });
    game.fences = [];
    Object.assign(raiders[0], { facing: -1 });

    return { game, raider: raiders[0], ticks: play(game, 260, hero(game, raiders[0])) };
  }

  it('stops light blows from the front', () => {
    const { raider } = duel((game) => () => {
      Object.assign(game.player, { x: road.at(322), facing: 1 });
      game.player.move = null;
      game.player.state = 'idle';
      press(game, 'light');
    });

    expect(raider.hp).toBe(raider.maxHp);
  });

  it('is open from behind for as long as he takes to come round', () => {
    const { game, raider } = duel((one, bearer) => (tick) => {
      if (tick === 40) {
        Object.assign(one.player, { x: bearer.x + 22, facing: -1 });
      }

      return tick === 42;
    });
    expect(raider.facing).toBe(-1);
    play(game, 40, (tick) => mash(tick)(game, 'light'));
    release(game, 'light');

    expect(raider.hp).toBeLessThan(raider.maxHp);
  });

  it('shoves whoever stands before him back, a little hurt, into thorns if there are any', () => {
    const at = road.at(FENCE_AT);
    const { game, sounds, raiders } = heapGame({ x: at + 14, raiders: [['thornman', at + 38]] });
    Object.assign(raiders[0], { facing: -1 });
    play(game, 1);
    startMove(game, raiders[0], 'thornShove');
    let lost = 0;
    play(game, 45, () => {
      lost += game.player.maxHp - game.player.hp;
    });

    expect(sounds).toContain('thornPrick');
    expect(lost).toBe(5 + 6);
    expect(game.player.x).toBeGreaterThan(at);
  });
});

describe('the three of them together', () => {
  it('each do their own part: one in front, one at the span, one dropping in', () => {
    const { game, raiders } = heapGame({
      x: road.at(330),
      raiders: [
        ['thornman', road.at(400)],
        ['sawyer', road.at(300)],
        ['vaulter', road.at(420)],
      ],
    });
    game.fences = [];
    const [bearer, sawyer, vaulter] = raiders;

    const seen = { thornman: new Set(), sawyer: new Set(), vaulter: new Set() };
    const watch = () =>
      raiders.forEach((raider) => raider.move && seen[raider.kind].add(raider.move.id));
    play(game, 80, watch);
    expect(bearer.x - game.player.x).toBeLessThan(vaulter.x - game.player.x - 30);
    expect(sawyer.move.id).toBe('sawPost');

    play(game, 820, watch);
    expect(seen.sawyer).toContain('sawHack');
    expect(seen.thornman).toContain('thornShove');
    expect(seen.vaulter).toContain('vaultIn');
    expect(game.fallingPlanks[0].state).toBe('gone');
  });
});
