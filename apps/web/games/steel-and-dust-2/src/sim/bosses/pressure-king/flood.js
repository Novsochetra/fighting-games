import { FLOOD } from '../../../data/enemies/pressure-king-beats.js';
import { allHeroesDown } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { drainFlood, letWaterIn } from '../../hazards/pressure-king-flood.js';
import { showHint } from '../../hints.js';
import { passes, shareOf } from '../duel-acts.js';
import { breathe } from './walk.js';

const HOLDS_UP = 20;
const TOLD_AT = 30;
const DARK = 0.3;
const SHUTS_IN = 14;

const strikeDue = ({ age }) =>
  FLOOD.strikes.find((strike) => age >= strike - FLOOD.warn && age < strike + HOLDS_UP);

function poseOf(duel, act) {
  if (strikeDue(act) !== undefined) {
    return ['claw', 0];
  }

  return act.age >= FLOOD.whitens && act.age < FLOOD.stands ? ['pressure', 0] : breathe(duel);
}

// the whole move is on one clock with the water, which is the sim's own: he is no faster in it than it is
export function playFlood(game, boss, act) {
  const { duel } = boss;
  if (allHeroesDown(game)) {
    drainFlood(game);
    act.age = act.over;
    return;
  }

  duel.pose = poseOf(duel, act);
  duel.white = Math.min(
    shareOf(act, FLOOD.whitens, FLOOD.rises),
    1 - shareOf(act, FLOOD.drains, FLOOD.over),
  );
  duel.dims = DARK * duel.white;
  if (act.age === 0) {
    letWaterIn(game, { left: duel.left, right: duel.right, floor: boss.y, boss });
    game.io.sfx('kingWhitens', false, { x: boss.x });
  }

  if (passes(act, FLOOD.rises)) {
    shake(game, 3, 50);
    game.io.sfx('kingWater', false, { x: duel.middle });
  }

  if (passes(act, TOLD_AT)) {
    showHint(game, 'kingFlood');
  }

  duel.steams = Math.min(duel.white, 1 - shareOf(act, FLOOD.stands - SHUTS_IN, FLOOD.stands));
  if (FLOOD.strikes.some((strike) => passes(act, strike - FLOOD.warn))) {
    game.io.sfx('kingCrackles', false, { x: boss.x });
  }
}
