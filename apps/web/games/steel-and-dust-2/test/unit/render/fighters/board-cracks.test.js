import { describe, expect, it, vi } from 'vitest';
import { drawBoardCracks } from '../../../../src/render/fighters/board-cracks.js';
import { drawEnemyFrame } from '../../../../src/render/fighters/enemy-sprites.js';

vi.mock('../../../../src/render/fighters/enemy-sprites.js', () => ({ drawEnemyFrame: vi.fn() }));

const at = { id: 'prow', frame: ['walk', 3], x: 10, y: 20, facing: -1 };

const drawnAfter = (hits, frame = at.frame) => {
  drawEnemyFrame.mockClear();
  drawBoardCracks({}, {}, { hits, at: { ...at, frame } });

  return drawEnemyFrame.mock.calls.map(([, , options]) => options);
};

describe('the cracks of a bow board', () => {
  it('are none while it is whole', () => {
    expect([undefined, 0, 1].flatMap((hits) => drawnAfter(hits))).toEqual([]);
  });

  it('are the same frame of the same sheet, from the rows of the stage it is at', () => {
    expect(drawnAfter(2)).toEqual([{ ...at, frame: ['cracked-walk', 3] }]);
    expect(drawnAfter(5)).toEqual([{ ...at, frame: ['split-walk', 3] }]);
  });

  it('are none where the board turns its edge to us, or has left him', () => {
    expect(drawnAfter(5, ['turn', 0])).toEqual([]);
    expect(drawnAfter(5, ['dead', 5])).toEqual([]);
  });
});
