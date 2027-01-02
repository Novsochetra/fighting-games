import { LANCE } from '../../../data/enemies/prism-hunter-places.js';
import { passes, shareOf } from './duel.js';
import { lightChips } from './chips.js';
import { strikeLight } from './strikes.js';

// a beam that has burned takes so long to go out, and hurts nobody any more
export const FADES = 8;

export const mouthOf = ({ x, y, facing }) => ({
  x: x + facing * LANCE.mouth.ahead,
  y: y - LANCE.mouth.up,
});

export const legsThrough = (points) =>
  points.slice(1).map((point, i) => ({ from: points[i], to: point }));

export function shineAlong(game, boss, act, { legs, beats, shows, hit, sound }) {
  const { duel } = boss;
  const { fires, burns } = beats;
  const from = mouthOf(boss);
  if (act.age >= shows && act.age < fires) {
    duel.light = { legs, stage: 'line', share: shareOf(act, shows, fires), charges: true };
  }

  if (passes(act, fires)) {
    lightChips(game, { ...from, count: 8, spread: 5, up: 1.6 });
    game.io.sfx(sound, false, { x: from.x });
  }

  if (act.age >= fires && act.age < fires + burns) {
    duel.light = { legs, stage: 'burns', share: 1, age: act.age - fires };
    act.struck ??= new Set();
    strikeLight(game, { legs, x: boss.x, direction: boss.facing, hit, struck: act.struck });
  } else if (act.age >= fires + burns && act.age < fires + burns + FADES) {
    const share = 1 - shareOf(act, fires + burns, fires + burns + FADES);
    duel.light = { legs, stage: 'fades', share };
  }
}
