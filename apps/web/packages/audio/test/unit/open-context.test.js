import { describe, expect, it, vi } from 'vitest';
import { openContext } from '../../src/open-context.js';

class FakeContext {}

const build = (context) => ({ context });

describe('opening the sound', () => {
  it.each(['AudioContext', 'webkitAudioContext'])('hands a new %s to the game’s graph', (name) => {
    const rig = openContext({ [name]: FakeContext, navigator: {} }, build);

    expect(rig.context).toBeInstanceOf(FakeContext);
  });

  it('gives nothing, and builds nothing, without Web Audio', () => {
    const graph = vi.fn();

    expect(openContext({ navigator: {} }, graph)).toBeNull();
    expect(graph).not.toHaveBeenCalled();
  });

  it('gives nothing when the browser refuses a context', () => {
    const AudioContext = function AudioContext() {
      throw new Error('no audio hardware');
    };

    expect(openContext({ AudioContext, navigator: {} }, build)).toBeNull();
  });

  it('gives nothing when the graph cannot be built', () => {
    const graph = () => {
      throw new Error('no such node');
    };

    expect(openContext({ AudioContext: FakeContext, navigator: {} }, graph)).toBeNull();
  });
});

describe('the silent switch of an iPhone', () => {
  it('is played through', () => {
    const audioSession = { type: 'auto' };

    openContext({ AudioContext: FakeContext, navigator: { audioSession } }, build);

    expect(audioSession.type).toBe('playback');
  });

  it('does not stop the sound where the session cannot be set', () => {
    const audioSession = {
      set type(_value) {
        throw new TypeError('read-only');
      },
    };
    const window = { AudioContext: FakeContext, navigator: { audioSession } };

    expect(openContext(window, build)).not.toBeNull();
  });

  it('is left alone in a window that has no navigator', () => {
    expect(openContext({ AudioContext: FakeContext }, build)).not.toBeNull();
  });
});
