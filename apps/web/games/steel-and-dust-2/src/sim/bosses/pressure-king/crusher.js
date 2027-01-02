import { CLAW_AT, CRUSHER } from '../../../data/enemies/pressure-king-beats.js';
import { CLAW_HIT } from '../../../data/enemies/pressure-king-hits.js';
import { KING_AT } from '../../../data/enemies/pressure-king-spots.js';
import { releaseKingWave } from '../../hazards/pressure-king-wave.js';
import { passes, shareOf } from '../duel-acts.js';
import { strikeHeroes } from '../strike-heroes.js';
import { bits, hotSparks, pound } from './dust.js';
import { dockOf } from './duel.js';
import { breathe } from './walk.js';

const [AHEAD] = KING_AT.clawDown;
const STRIKES_FOR = 3;
const SHAKES_FROM = 12;

function poseOf(duel, { age }) {
  if (age < CRUSHER.up || age >= CRUSHER.lifts) {
    return breathe(duel);
  }

  return ['claw', age < CRUSHER.lands ? 0 : 1];
}

function comeDown(game, { x, floor, struck }) {
  pound(game, { x, floor }, { half: CLAW_AT.half, force: 7 });
  bits(game, { x, y: floor, count: 10, spread: CLAW_AT.half, up: 4.4 });
  hotSparks(game, { x, y: floor - 4, count: 14, speed: 3.4 });
  releaseKingWave(game, { x: x - 12, y: floor, direction: -1, struck });
  releaseKingWave(game, { x: x + 12, y: floor, direction: 1, struck });
  game.io.sfx('kingSlams', false, { x });
}

export function playCrusher(game, boss, act) {
  const { duel } = boss;
  const [x, floor] = [boss.x + boss.facing * AHEAD, boss.y];
  act.struck ??= new Set();
  duel.pose = poseOf(duel, act);

  duel.mark = {
    ...{ x, floor, half: CLAW_AT.half, dock: dockOf(boss) },
    share: shareOf(act, 0, CRUSHER.lands),
    cools: shareOf(act, CRUSHER.lands, CRUSHER.lifts),
  };

  if (act.age < CRUSHER.lands) {
    duel.burns = shareOf(act, CRUSHER.up, CRUSHER.falls);
    // all of him gathers, then goes up and over with it
    const isStraining = act.age > CRUSHER.falls - SHAKES_FROM;
    duel.aside = isStraining ? (Math.floor(act.age) % 2) * -boss.facing : 0;
  }

  if (passes(act, CRUSHER.up)) {
    game.io.sfx('kingLifts', false, { x: boss.x });
  }

  if (passes(act, CRUSHER.falls)) {
    game.io.sfx('kingFalls', false, { x });
  }

  if (passes(act, CRUSHER.lands)) {
    comeDown(game, { x, floor, struck: act.struck });
  }

  if (act.age >= CRUSHER.lands && act.age < CRUSHER.lands + STRIKES_FOR) {
    const { half, tall } = CLAW_AT;
    const area = { x: x - half, y: floor - tall, width: half * 2, height: tall };
    strikeHeroes(game, { area, x, direction: boss.facing, hit: CLAW_HIT, struck: act.struck });
  }
}
