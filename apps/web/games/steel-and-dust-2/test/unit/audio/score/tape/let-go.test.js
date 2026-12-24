import { describe, expect, it, vi } from 'vitest';
import { letGoWhenEnded } from '../../../../../src/audio/score/tape/let-go.js';

const howlWith = (bufferSource) => ({ _sounds: [{ _id: 7, _node: { bufferSource } }] });

describe('letGoWhenEnded', () => {
  it('disconnects a source once it has ended, not before', () => {
    const source = { disconnect: vi.fn() };
    const whenGone = vi.fn();
    letGoWhenEnded(howlWith(source), 7, whenGone);
    expect(source.disconnect).not.toHaveBeenCalled();
    expect(whenGone).not.toHaveBeenCalled();

    source.onended();
    expect(source.disconnect).toHaveBeenCalledTimes(1);
    expect(whenGone).toHaveBeenCalledTimes(1);
  });

  it('has nothing to wait for when the sound has no source', () => {
    const whenGone = vi.fn();
    letGoWhenEnded(howlWith(null), 7, whenGone);
    letGoWhenEnded(howlWith({}), 8, whenGone);

    expect(whenGone).toHaveBeenCalledTimes(2);
  });
});
