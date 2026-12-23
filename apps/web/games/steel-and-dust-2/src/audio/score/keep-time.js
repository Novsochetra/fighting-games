import { nextStep, stepSeconds } from './conductor.js';

const LOOKAHEAD_SECONDS = 0.22;

// a page that stood still comes back on the beat it would be on by now, as a tape ran on without it
function skipLate(conductor, { now, beat }) {
  const late = Math.max(0, Math.ceil((now - conductor.next) / beat));
  conductor.next += late * beat;
  conductor.step += late;
}

// counts a little ahead of the music, so that what is due on a beat is known before it
export function keepTime(audio, { score, mood }) {
  const { conductor, answers } = audio.score;
  const now = audio.context.currentTime;
  skipLate(conductor, { now, beat: stepSeconds(score[conductor.section ?? mood.section]) });

  while (conductor.next < now + LOOKAHEAD_SECONDS) {
    answers.push(...nextStep(conductor, { score, mood }));
  }
}
