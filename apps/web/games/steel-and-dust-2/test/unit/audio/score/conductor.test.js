import { describe, expect, it } from 'vitest';
import { createConductor, nextStep, stepSeconds } from '../../../../src/audio/score/conductor.js';

const score = { road: { bpm: 120 }, cave: { bpm: 90 } };
const mood = (more) => ({ section: 'road', heat: 0, tone: 'clear', ...more });

const play = (conductor, steps, wanted) =>
  Array.from({ length: steps }, () => nextStep(conductor, { score, mood: wanted }));

describe('the conductor', () => {
  it('follows a fight at once and lets it go only a while after the last raider', () => {
    const conductor = createConductor();
    play(conductor, 1, mood({ heat: 2 }));
    expect(conductor.heat).toBe(2);

    play(conductor, 12, mood());
    expect(conductor.heat).toBe(2);
    play(conductor, 1, mood());
    expect(conductor.heat).toBe(0);
  });

  it('goes to the next part on the first beat of a bar, at its own pace', () => {
    const conductor = createConductor();
    play(conductor, 5, mood());
    play(conductor, 11, mood({ section: 'cave' }));
    expect(conductor.section).toBe('road');

    const barEnd = conductor.next;
    play(conductor, 1, mood({ section: 'cave' }));
    expect(conductor).toMatchObject({ section: 'cave', since: barEnd });
    expect(conductor.next - barEnd).toBeCloseTo(stepSeconds(score.cave));
  });

  it('beats like a heart when a hero is near the end', () => {
    const steps = play(createConductor(), 8, mood({ tone: 'danger' }));

    expect(steps.map((clips) => clips.length)).toEqual([1, 0, 0, 1, 0, 0, 0, 0]);
    expect(steps[3]).toEqual([
      { clip: 'heart', level: expect.any(Number), start: 3 * stepSeconds(score.road) },
    ]);
  });
});
