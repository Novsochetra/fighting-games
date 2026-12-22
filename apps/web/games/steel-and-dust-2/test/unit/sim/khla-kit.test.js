import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { KHLA_KIT } from '../../../src/data/enemies/boss-kits/khla.js';
import { thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const KULEN = 13;

function tigerAt(distance, { missionIndex = KULEN, share = 1 } = {}) {
  const game = createPlayingGame();
  game.missionIndex = missionIndex;
  game.player.x = 120;
  spawnEnemy(game, 'khla', 1);
  const tiger = game.fighters.find((fighter) => fighter.kind === 'khla');
  Object.assign(tiger, { entering: false, x: 120 + distance, facing: -1 });
  tiger.ai.cooldown = 0;
  tiger.hp = share * tiger.maxHp;

  return { game, tiger };
}

const think = (game, tiger) =>
  thinkKitBoss(game, tiger, { kit: KHLA_KIT, distance: Math.abs(tiger.x - game.player.x) });

describe("the Kulen Tiger's kit", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('paces to and fro at the edge of its pounce, stopping to watch, while it gathers itself', () => {
    const { game, tiger } = tigerAt(120);
    tiger.ai.cooldown = 200;
    const states = new Set();
    const directions = new Set();
    for (let i = 0; i < 120; i++) {
      think(game, tiger);
      states.add(tiger.state);
      directions.add(tiger.state === 'walk' ? tiger.walkDirection : 0);
    }

    expect([...states].sort()).toEqual(['idle', 'walk']);
    expect([...directions].sort()).toEqual([-1, 0, 1]);
  });

  it('springs back from a hero who closes on it', () => {
    const { game, tiger } = tigerAt(62);
    tiger.ai.cooldown = 200;
    think(game, tiger);
    expect(tiger.walkDirection).toBe(-1);
  });

  it('swipes or slams up close, roars at a hero just out of reach and pounces from afar', () => {
    const close = tigerAt(40);
    think(close.game, close.tiger);
    expect(['clawSwipe', 'pawSlam']).toContain(close.tiger.move.id);
    const near = tigerAt(70);
    think(near.game, near.tiger);
    expect(near.tiger.move.id).toBe('tigerRoar');
    const far = tigerAt(180);
    think(far.game, far.tiger);
    expect(far.tiger.move.id).toBe('tigerPounce');
  });

  it('pounces twice in a row below half health', () => {
    const { game, tiger } = tigerAt(180, { share: 0.45 });
    think(game, tiger);
    expect(tiger.move.id).toBe('tigerPounce');
    expect(tiger.ai.kit.chain).toEqual({ move: 'tigerPounce', left: 1 });
  });

  it('springs onto its ledge below 40% on its own road, and not on another', () => {
    const own = tigerAt(150, { share: 0.37 });
    think(own.game, own.tiger);
    expect(own.tiger.move.id).toBe('ledgeLeap');
    const other = tigerAt(150, { missionIndex: 0, share: 0.37 });
    think(other.game, other.tiger);
    expect(other.tiger.move.id).not.toBe('ledgeLeap');
  });
});
