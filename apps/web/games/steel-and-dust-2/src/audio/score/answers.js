import { stepSeconds } from './conductor.js';
import { isDue } from './is-due.js';
import { clipsFor, eventsOf } from './reactions.js';
import { playAnswer } from './tape/tape.js';

// Howler plays at once or not at all, so an answer waits here for its beat
export function playDueAnswers(audio) {
  const { score, context } = audio;
  const due = score.answers.filter(({ start }) => isDue(context, start));
  score.answers = score.answers.filter((each) => !due.includes(each));
  due.forEach((each) => playAnswer(score.tape, each));
}

export function answer(audio, { game, score }) {
  const { conductor, watch, answers } = audio.score;
  const beat = stepSeconds(score[conductor.section]);
  const now = audio.context.currentTime + 0.005;
  const start = conductor.next - Math.floor((conductor.next - now) / beat) * beat;
  answers.push(...clipsFor(eventsOf(game, watch)).map((clip) => ({ ...clip, start })));
}
