import { describe, expect, it } from 'vitest';
import { layPieces } from '../../../../src/render/tiles/stretch-behind.js';

describe('the still pieces laid into a stretch', () => {
  it('lie as they are, but a painted shade (`glaze`) on the stone behind it alone', () => {
    const modes = [];
    const kept = [];
    const context = {
      globalCompositeOperation: 'source-over',
      save: () => kept.push(context.globalCompositeOperation),
      restore: () => (context.globalCompositeOperation = kept.pop()),
      drawImage: (image) => modes.push([image, context.globalCompositeOperation]),
    };

    layPieces(context, [
      { art: { image: 'cavern', glaze: true }, left: 0, top: 0 },
      { art: { image: 'jar' }, left: 0, top: 0 },
    ]);

    expect(modes).toEqual([
      ['cavern', 'source-atop'],
      ['jar', 'source-over'],
    ]);
  });
});
