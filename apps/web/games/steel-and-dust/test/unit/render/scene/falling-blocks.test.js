import { describe, expect, it } from 'vitest';
import { blockPicture } from '../../../../src/render/scene/falling-blocks.js';

const NAMES = { block: 'stone', landed: 'stone-landed', shatter: 'stone-shatter' };

describe('the picture of a block the roots hold', () => {
  it('is the stone while it hangs and falls, and the landed stone once it stays on the floor', () => {
    expect(blockPicture({ stays: true, state: 'falling' }, NAMES)).toBe('stone');
    expect(blockPicture({ stays: true, state: 'landed' }, NAMES)).toBe('stone-landed');
    expect(blockPicture({ stays: true, state: 'landed' }, { block: 'stone' })).toBe('stone');
  });

  it('is the shattering course for a block that does not stay', () => {
    expect(blockPicture({ stays: false, state: 'falling' }, NAMES)).toBe('stone-shatter');
  });
});
