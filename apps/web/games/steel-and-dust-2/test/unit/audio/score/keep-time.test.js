import { describe, expect, it } from 'vitest';
import { createConductor, stepSeconds } from '../../../../src/audio/score/conductor.js';
import { keepTime } from '../../../../src/audio/score/keep-time.js';

const score = { road: { bpm: 120 } };
const beat = stepSeconds(score.road);
const mood = { section: 'road', heat: 0, tone: 'danger' };

function timeKept() {
  const audio = {
    context: { currentTime: 0 },
    score: { conductor: createConductor(), answers: [] },
  };
  const keepAt = (now) => {
    audio.context.currentTime = now;
    keepTime(audio, { score, mood });

    return audio.score;
  };

  return keepAt;
}

describe('the time of a score', () => {
  it('is counted a little ahead of the music', () => {
    const { conductor } = timeKept()(0);

    expect(conductor.next).toBeGreaterThan(0.2);
    expect(conductor.next).toBeCloseTo(conductor.step * beat);
  });

  it('comes back on its beat after a page stood still, with nothing late to play', () => {
    const keepAt = timeKept();
    keepAt(0).answers.length = 0;
    const now = 10.03;
    const { conductor, answers } = keepAt(now);

    expect(conductor.next).toBeCloseTo(conductor.step * beat);
    expect(conductor.next - now).toBeLessThan(0.22 + beat);
    expect(answers.every(({ start }) => start >= now)).toBe(true);
    expect(answers.length).toBeLessThanOrEqual(2);
  });
});
