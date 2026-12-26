import { describe, expect, it } from 'vitest';
import { ENEMY_ATLAS } from '../../../../src/data/enemies/atlas/index.js';
import { framePieces, wholeFrame } from '../../../../src/render/fighters/frame-pieces.js';

const entry = [4, 6, 20, 30, 2, 1];
const bands = [4, 6, 20, 10, 2, 1, 40, 6, 12, 15, 8, 11];

describe("the pieces of an enemy's frame", () => {
  it('are read from the atlas once, however often the frame is drawn', () => {
    const [walking] = ENEMY_ATLAS.gnoll;
    const drawn = walking.find(Boolean);

    expect(framePieces(drawn)).toBe(framePieces(drawn));
    expect(wholeFrame(bands)).toBe(wholeFrame(bands));
  });

  it('are one for most, which is the whole of it', () => {
    const piece = { sx: 4, sy: 6, width: 20, height: 30, left: 2, top: 1 };

    expect(framePieces(entry)).toEqual([piece]);
    expect(wholeFrame(entry)).toEqual([piece]);
  });

  it('are its bands for a frame cut across, and one picture put together of them for a tint', () => {
    expect(framePieces(bands).map(({ sx, top }) => [sx, top])).toEqual([
      [4, 1],
      [40, 11],
    ]);

    const [whole] = wholeFrame(bands);
    expect(whole).toMatchObject({ left: 2, top: 1, width: 20, height: 25 });
    expect(whole.parts.map(({ x, y }) => [x, y])).toEqual([
      [0, 0],
      [6, 10],
    ]);
  });
});
