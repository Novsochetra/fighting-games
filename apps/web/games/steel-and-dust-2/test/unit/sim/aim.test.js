import { describe, expect, it } from 'vitest';
import { autoFace } from '../../../src/sim/fighters/aim.js';

const HERO = { x: 100, y: 200 };
const TOO_HIGH = 80;
const DARK = { vanish: [10, 40] };

const enemyBehind = (more = {}) => ({
  side: 'enemy',
  state: 'idle',
  def: {},
  x: HERO.x - 50,
  y: HERO.y,
  ...more,
});

function facingAfter(...enemies) {
  const player = { ...HERO, facing: 1 };
  autoFace({ settings: { aim: true }, fighters: enemies }, player);

  return player.facing;
}

describe('the hero who turns to whom he strikes', () => {
  it('turns to a raider on his own level, and not to one far over his head', () => {
    expect(facingAfter(enemyBehind())).toBe(-1);
    expect(facingAfter(enemyBehind({ y: HERO.y - TOO_HIGH }))).toBe(1);
  });

  it('turns to a boss who floats however high she hangs', () => {
    expect(facingAfter(enemyBehind({ y: HERO.y - TOO_HIGH, def: { floats: true } }))).toBe(-1);
  });

  it('does not give away where she is while her light is out', () => {
    const dark = { state: 'attack', move: DARK, moveTime: 20, def: { floats: true } };

    expect(facingAfter(enemyBehind(dark))).toBe(1);
    expect(facingAfter(enemyBehind({ ...dark, moveTime: 40 }))).toBe(-1);
  });
});
