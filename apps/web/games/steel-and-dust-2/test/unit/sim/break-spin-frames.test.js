import { describe, expect, it } from 'vitest';
import { heroMoves } from '../../../src/data/styles/index.js';
import { heroAnimation } from '../../../src/sim/hero-animation.js';

const MOVES = heroMoves('breakspin', 'fists');

function framesOf(move) {
  const { startup, active, recovery } = move;
  const length = startup + active + recovery;

  return Array.from({ length }, (_, moveTime) =>
    heroAnimation({ state: 'attack', move, moveTime, animTime: moveTime }),
  );
}

function framesFrom(move, from, to) {
  return new Set(
    framesOf(move)
      .slice(from, to)
      .map(([, frame]) => frame),
  );
}

describe("Break Spin's frames", () => {
  it('turn through the spin alone while a sweep strikes, never back through its wind-up', () => {
    const { startup, active } = MOVES.S2;
    expect(framesFrom(MOVES.S2, startup, startup + active)).toEqual(new Set([3, 4]));
  });

  it('hold the kick on the way back from it, where a move names the frame it settles from', () => {
    const { startup, active } = MOVES.S1;
    const after = startup + active;
    expect(framesOf(MOVES.S1)[after]).toEqual(['side_kick', 2]);
    expect(framesOf(MOVES.S1).at(-1)).toEqual(['side_kick', 4]);
  });

  it('keep the drop kick while the hit holds him, then show the back flip as he bounces off', () => {
    const flip = { from: ['drop_kick', 2], to: ['drop_kick', 3], until: 20 };
    const air = { state: 'air', vy: -3, animTime: 10, flip };
    expect(heroAnimation({ ...air, hitstop: 4 })).toEqual(['drop_kick', 2]);
    expect(heroAnimation({ ...air, hitstop: 0 })).toEqual(['drop_kick', 3]);
    expect(heroAnimation({ ...air, hitstop: 0, animTime: 20 })[0]).toBe('jump');
  });
});
