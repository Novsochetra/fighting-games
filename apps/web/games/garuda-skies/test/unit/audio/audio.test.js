import { describe, expect, it } from 'vitest';
import { createAudio } from '../../../src/audio/audio.js';
import { SOUNDS } from '../../../src/data/sounds.js';
import { audioWindow } from '../../support/fake-audio.js';

const LEVELS = { effects: 1, music: 1 };

function unlocked() {
  const { window, contexts } = audioWindow();
  const audio = createAudio(window, () => LEVELS);
  audio.unlock();
  const [context] = contexts;

  return { audio, context, contexts, struck: () => context.oscillators.length };
}

describe('the sound of the game', () => {
  it('makes nothing before the first tap', () => {
    const { window, contexts } = audioWindow();
    const audio = createAudio(window, () => LEVELS);
    audio.play('confirm');
    audio.tune('menu');
    audio.hush();

    expect(contexts).toHaveLength(0);
  });

  it('opens the audio once, however many taps follow', () => {
    const { audio, contexts } = unlocked();
    audio.unlock();

    expect(contexts).toHaveLength(1);
  });

  it('plays every sound it has', () => {
    const { audio, context } = unlocked();
    for (const sound of Object.keys(SOUNDS)) {
      const before = context.oscillators.length + context.buffers.length;
      audio.play(sound);

      expect(context.oscillators.length + context.buffers.length).toBe(
        before + SOUNDS[sound].length,
      );
    }
  });

  it('strikes one sound once when it is asked for twice at a time', () => {
    const { audio, context, struck } = unlocked();
    const quiet = struck();
    audio.play('move');
    audio.play('move');
    expect(struck()).toBe(quiet + 1);

    context.currentTime = 1;
    audio.play('move');

    expect(struck()).toBe(quiet + 2);
  });

  it('leaves out a sound too far away to hear', () => {
    const { audio, struck } = unlocked();
    const quiet = struck();
    audio.play('move', { volume: 0.01 });

    expect(struck()).toBe(quiet);
  });

  it('is silent, not broken, in a browser without audio', () => {
    const audio = createAudio({ navigator: {} }, () => LEVELS);

    expect(() => {
      audio.unlock();
      audio.applyLevels();
      audio.play('confirm');
      audio.tune('menu');
    }).not.toThrow();
  });
});
