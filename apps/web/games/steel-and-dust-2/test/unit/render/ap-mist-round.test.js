import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { drawMistRound, mistLeft } from '../../../src/render/fx/ap-mist-round.js';
import { createPainter } from '../../../src/render/painter.js';
import { createStamps } from '../../../src/render/stamps.js';
import { RecordingCanvas, createRecordingContext } from '../../support/recording-canvas.js';

const stamps = createStamps((width, height) =>
  Object.assign(new RecordingCanvas(), { width, height }),
);

function mistRoundHer(own, mist) {
  const { context, log } = createRecordingContext(null);
  const owner = { x: 200, y: 130, vx: 0, facing: 1, ...own };
  const painter = { ...createPainter(context), stamps };
  drawMistRound(painter, { y: 185, time: 200, owner, ...mist }, { fx: {} });
  const [alpha] = log.filter((line) => line.startsWith('globalAlpha='));
  const drawn = log.find((line) => line.startsWith('drawImage('));

  return drawn
    ? { alpha: Number(alpha.split('=')[1]), left: Number(drawn.match(/\),(-?\d+)/)[1]) }
    : null;
}

describe('the mist round her', () => {
  it('comes along a little behind her', () => {
    const { left } = mistRoundHer();
    expect(mistRoundHer({ vx: 2 }).left).toBeLessThan(left);
    expect(mistRoundHer({ vx: -2 }).left).toBeGreaterThan(left);
  });

  it('is thinner the higher she is, and gone from high up or once she is', () => {
    expect(mistRoundHer({ y: 110 }).alpha).toBeLessThan(mistRoundHer({ y: 140 }).alpha);
    expect(mistRoundHer({ y: 60 })).toBeNull();
    expect(mistRoundHer({}, { owner: null })).toBeNull();
    expect(mistRoundHer({}, { leaves: 0 })).toBeNull();
  });

  // her strike was hard to see in the second half of the fight
  it('parts for each blow of her lash, and comes back between them', () => {
    const move = ENEMY_MOVES.hairLashTwice;
    const [first, second] = move.lashes;
    for (const at of [first, second]) {
      for (const moveTime of [at - 8, at, at + 14]) {
        expect(mistLeft({ move, moveTime }), `tick ${moveTime}`).toBeCloseTo(0.25);
      }
    }

    expect(mistLeft({ move, moveTime: 2 })).toBe(1);
    expect(mistLeft({ move: null, moveTime: 0 })).toBe(1);
    expect(mistLeft({ move: ENEMY_MOVES.apSwoop, moveTime: 40 })).toBe(1);
  });
});
