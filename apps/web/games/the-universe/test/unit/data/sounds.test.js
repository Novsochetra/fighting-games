import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import {
  CUE_SPANS_MS,
  LOOP_SPANS_MS,
  MOMENT_CUES,
  SHIP_CUE_SPANS_MS,
  SHIP_LOOP_SPANS_MS,
  SONG_SPANS_MS,
  SOUND_FOLDER,
  STORY_SPANS_MS,
} from '../../../src/data/sounds.js';

const GAME = join(import.meta.dirname, '../../..');

const overlaps = (sprite) => {
  const parts = Object.values(sprite).sort(([one], [other]) => one - other);

  return parts.filter(([start], i) => i > 0 && start < parts[i - 1][0] + parts[i - 1][1]);
};

describe('the sound files', () => {
  it('are all there', () => {
    const files = [
      'cues',
      'loops',
      'ship',
      ...Object.keys(STORY_SPANS_MS),
      ...Object.keys(SONG_SPANS_MS),
    ].map((name) => `${name}.mp3`);

    expect(files.filter((file) => !existsSync(join(GAME, SOUND_FOLDER, file)))).toEqual([]);
  });

  it('hold sounds that do not run into each other', () => {
    expect(overlaps(CUE_SPANS_MS)).toEqual([]);
    expect(overlaps(LOOP_SPANS_MS)).toEqual([]);
    expect(overlaps({ ...SHIP_LOOP_SPANS_MS, ...SHIP_CUE_SPANS_MS })).toEqual([]);
    expect(overlaps(STORY_SPANS_MS.scenes)).toEqual([]);
    expect(overlaps(STORY_SPANS_MS.narrator)).toEqual([]);
  });

  it('have a sound for each kind of big moment', () => {
    expect(Object.values(MOMENT_CUES).filter((name) => !CUE_SPANS_MS[name])).toEqual([]);
  });
});
