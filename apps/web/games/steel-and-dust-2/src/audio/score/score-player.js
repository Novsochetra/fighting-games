import { missionAt } from '../../data/missions/index.js';
import { SCORES } from '../../data/scores/index.js';
import { hallOf } from '../context/hall.js';
import { answer, playDueAnswers } from './answers.js';
import { createConductor } from './conductor.js';
import { closeDesk, openDesk, steerDesk } from './desk.js';
import { keepTime } from './keep-time.js';
import { moodOf } from './mood.js';
import { createWatch, isStruck } from './reactions.js';
import { keepTapes, runTape } from './tape/run-tape.js';
import { createTape, holdReels, plugTape, stopTape, unplugTape } from './tape/tape.js';

const RUN_MODES = new Set(['play', 'pause', 'over']);

export const createScore = () => ({
  conductor: createConductor(),
  watch: createWatch(),
  desk: null,
  tape: createTape(),
  answers: [],
});

const scoreOf = (game) => SCORES[missionAt(game.missionIndex)?.score] ?? null;

export const hasScore = (game) => RUN_MODES.has(game.mode) && Boolean(scoreOf(game));

function rest(audio) {
  stopTape(audio.score.tape);
  unplugTape(audio.score.tape);
  closeDesk(audio.score.desk);
  Object.assign(audio.score, {
    desk: null,
    conductor: createConductor(),
    watch: createWatch(),
    answers: [],
  });
}

function perform(audio, game) {
  const { context, score: state } = audio;
  if (!state.desk) {
    state.desk = openDesk(audio);
    plugTape(state.tape, state.desk);
  }

  const mood = moodOf(game);
  steerDesk(state.desk, {
    tone: mood.tone,
    isStruck: isStruck(game),
    now: context.currentTime,
  });

  const score = scoreOf(game);
  keepTime(audio, { score, mood });
  runTape(audio, score[state.conductor.section]);
  playDueAnswers(audio);
  if (game.mode === 'play') {
    answer(audio, { game, score });
  }
}

function fallSilent(audio, game) {
  if (audio.score.desk) {
    rest(audio);
  }

  if (audio.context && !scoreOf(game)) {
    holdReels(audio, []);
  }
}

function play(audio, game) {
  // made here, on the title, before the road's blows and calls need it
  hallOf(audio);
  keepTapes(audio, { game, score: scoreOf(game) });
  if (hasScore(game) && !game.clearTime) {
    perform(audio, game);
  } else if (audio.score.desk) {
    rest(audio);
  }
}

export function updateScore(audio, game) {
  try {
    if (audio.context?.state === 'running' && scoreOf(game)) {
      play(audio, game);
    } else {
      fallSilent(audio, game);
    }
  } catch {
    // a node the browser refuses must not stop the game
  }
}
