import { BOW, FACE, GATHER, RISE } from '../../data/gallop-balaha.js';
import { BALAHA } from '../../data/gallop-run.js';
import { heroesOf } from '../coop/heroes.js';
import { idle, perform } from './poses.js';

const nearest = (game, x) => Math.min(...heroesOf(game).map((hero) => Math.abs(hero.x - x)));

export function stand({ game, horse }) {
  if (perform(horse, FACE)) {
    return;
  }

  Object.assign(horse, { facing: -1, pose: idle(horse) });
  const passed = heroesOf(game).some((hero) => hero.x > horse.x + BALAHA.greets);
  if (nearest(game, horse.x) < BALAHA.greets) {
    horse.mode = 'kneeling';
  } else if (passed) {
    Object.assign(horse, { mode: 'rising', steps: GATHER });
  }
}

export function kneel({ game, horse }) {
  const now = perform(horse, BOW);
  if (!now) {
    Object.assign(horse, { mode: 'rising', steps: RISE });
  } else if (now.step.pose === 'bow' && now.at === 0) {
    game.io.sfx('bells', false, { x: horse.x });
  }
}

export function riseUp({ game, horse }) {
  if (!perform(horse, horse.steps)) {
    Object.assign(horse, { mode: 'going', facing: -1, hop: 0 });
    game.io.sfx('whinny', false, { x: horse.x });
  }
}

export function runOff({ horse }) {
  horse.gait += BALAHA.far.pace;
  if (horse.clock >= BALAHA.gone) {
    horse.mode = 'gone';
  }
}
