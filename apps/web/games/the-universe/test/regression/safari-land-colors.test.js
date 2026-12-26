import { describe, expect, it } from 'vitest';
import { SHAPE, SHAPE_FRAG } from '../../src/land/patch/patch-shader.js';

// Safari's own packing gave zeros, so grass and snow were drawn as bare rock on an iPhone
describe('the land kept for an iPhone', () => {
  it('is packed by hand', () => {
    [SHAPE, SHAPE_FRAG].forEach((shader) =>
      expect(shader).not.toMatch(/(un)?pack(Unorm|Snorm|Half)/i),
    );
  });
});
