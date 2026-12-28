import { describe, expect, it } from 'vitest';
import { SWING_BLOCK } from '../../../src/data/swing-blocks.js';
import {
  SWING_BEAT,
  stoneSpot,
  swingAngle,
  swingPhase,
  swingSpeed,
} from '../../../src/sim/hazards/swing-block-beat.js';
import { createSwingBlocks, updateSwingBlocks } from '../../../src/sim/hazards/swing-blocks.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const SPOT = 300;
const { rest, haul, back, halfWidth, halfHeight, pulley, length } = SWING_BLOCK;
const RELEASE = rest + haul;
const HERO_HEIGHT = 40;

function yardGame() {
  const { game, sounds } = createLootGame();
  game.player.x = SPOT - 150;
  game.camera.x = SPOT - 192;
  game.swingBlocks = createSwingBlocks([{ x: SPOT, y: game.player.y, piece: 'stone' }]);

  return { game, sounds, block: game.swingBlocks[0] };
}

function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateSwingBlocks(game);
  }
}

describe("a slung stone's beat", () => {
  it('hangs still, is hauled back to the left and swings through to the right', () => {
    expect(swingPhase(0)).toEqual({ phase: 'rest', at: 0 });
    expect(Math.abs(swingAngle(rest - 1))).toBeLessThan(2);
    expect(swingAngle(RELEASE)).toBeCloseTo(-back);
    expect(swingAngle(RELEASE + SWING_BLOCK.period / 2)).toBeGreaterThan(back / 2);
  });

  it('never jumps from one tick to the next', () => {
    for (let time = 1; time < SWING_BEAT * 2; time++) {
      const turned = swingAngle(time % SWING_BEAT) - swingAngle((time - 1) % SWING_BEAT);
      expect(Math.abs(turned), `at ${time}`).toBeLessThan(5);
    }
  });

  it('runs hard enough to fell on its way over and back, and on no later swing', () => {
    const ways = [];
    for (let time = 0; time < SWING_BEAT; time++) {
      const speed = swingSpeed(time);
      if (Math.abs(speed) >= SWING_BLOCK.fells && ways.at(-1) !== Math.sign(speed)) {
        ways.push(Math.sign(speed));
      }
    }

    expect(ways).toEqual([1, -1]);
  });

  it('passes under a jump and over nobody who stands', () => {
    const { y } = stoneSpot({ x: 0, y: 0, time: 0 });

    expect(-y - halfHeight).toBeLessThan(HERO_HEIGHT);
    expect(-y - halfHeight).toBeGreaterThan(8);
    expect(pulley - length).toBeGreaterThan(halfHeight);
  });
});

describe('a slung stone', () => {
  it('creaks as it is hauled back and rushes as it is let go, where it is seen', () => {
    const { game, sounds } = yardGame();
    run(game, SWING_BEAT);
    expect(soundKeys(sounds)).toEqual(['creak', 'swingHeavy']);

    sounds.length = 0;
    game.camera.x = SPOT + 400;
    run(game, SWING_BEAT);
    expect(sounds).toEqual([]);
  });

  it('fells the raider in its way, once on its way over, and no one beyond it', () => {
    const { game } = yardGame();
    const inTheWay = spawnEnemy(game, 'grunt', SPOT);
    const beyond = spawnEnemy(game, 'grunt', SPOT + halfWidth + length + 24);
    run(game, RELEASE);
    expect(inTheWay.hp).toBe(inTheWay.def.hp);

    run(game, SWING_BLOCK.period / 2);
    expect(inTheWay.hp).toBeLessThan(inTheWay.def.hp);
    expect(beyond.hp).toBe(beyond.def.hp);
  });

  it('knocks the hero down without killing him, and leaves him be while it hangs', () => {
    const { game } = yardGame();
    game.player.x = SPOT;
    const { hp } = game.player;
    run(game, RELEASE);
    expect(game.player.hp).toBe(hp);

    run(game, SWING_BLOCK.period / 2);
    expect(game.player.hp).toBeLessThan(hp);
    expect(game.player.hp).toBeGreaterThan(0);
  });
});
