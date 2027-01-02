import { describe, expect, it } from 'vitest';
import { placeMarks } from '../../../../../dev/boss-lab/src/view/timeline.js';

const framesWith = (length, marks) =>
  Array.from({ length }, (_, at) => ({ marks: marks[at] ?? [] }));

describe('the marks under the slide', () => {
  it('stand where their frame is, as a share of the slide', () => {
    const frames = framesWith(101, { 0: ['fist up'], 50: ['lands'] });
    expect(placeMarks(frames, 101)).toEqual([
      { name: 'fist up', at: 0, share: 0, row: 0 },
      { name: 'lands', at: 50, share: 0.5, row: 0 },
    ]);
  });

  it('go one row down when they would lie over each other', () => {
    const frames = framesWith(101, { 50: ['lands', 'hero is hit'], 52: ['calm'], 80: ['falls'] });
    expect(placeMarks(frames, 101).map(({ row }) => row)).toEqual([0, 1, 2, 0]);
  });

  it('tell a thing that came twice on one frame once', () => {
    expect(placeMarks(framesWith(3, { 1: ['shots', 'shots'] }), 3)).toHaveLength(1);
  });
});
