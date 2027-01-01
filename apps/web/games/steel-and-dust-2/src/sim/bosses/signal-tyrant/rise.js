import { RISE } from '../../../data/enemies/signal-tyrant-beats.js';
import { shake } from '../../fx/camera-fx.js';
import { showBossCard } from '../../stage/spawn-enemy.js';
import { passes, shareOf } from './duel.js';
import { pound } from './dust.js';
import { faceHero, rowAt } from './place.js';
import { roar } from './wrath.js';
import { atRest } from './stand.js';

const SKY = 210;
const LIGHTS_UP = 20;

function wakeShip(game, { duel }, act) {
  if (passes(act, RISE.crown)) {
    shake(game, 3, 24);
    game.io.sfx('tyrantCrown', false, { x: duel.places.crown.x });
  }

  RISE.masts.forEach((beat, i) => {
    if (passes(act, beat)) {
      game.io.sfx('tyrantMast', false, { x: duel.places.masts[i].x });
    }
  });
  duel.fan = shareOf(act, RISE.masts[0], RISE.masts[1] + LIGHTS_UP);
  duel.roar = shareOf(act, RISE.crown, RISE.crown + LIGHTS_UP) * 0.6;
}

function fallIn(game, boss, act) {
  const { duel } = boss;
  const { column, falls, lands } = RISE;
  const floor = rowAt(game, duel.middle);
  Object.assign(boss, { x: duel.middle, y: floor });
  duel.above = SKY * (1 - shareOf(act, falls, lands));
  if (act.age >= column) {
    const opens = shareOf(act, column, column + 10);
    const closes = shareOf(act, lands + 6, lands + 22);
    duel.column = { x: duel.middle, floor, share: Math.min(opens, 1 - closes) };
  }

  if (passes(act, column)) {
    game.io.sfx('tyrantColumn', false, { x: duel.middle });
  }

  if (passes(act, lands)) {
    pound(game, { x: duel.middle, floor }, { half: 40, force: 7 });
    game.io.sfx('tyrantLands', false, { x: duel.middle });
  }
}

function wake(game, boss, act) {
  const { duel } = boss;
  const [from, to] = RISE.line;
  duel.lit = act.age < to ? shareOf(act, from, to) : null;
  if (passes(act, from)) {
    game.io.sfx('tyrantWakes', false, { x: boss.x });
  }

  if (act.age < RISE.stands) {
    duel.pose = act.age < RISE.lands ? ['leap', 1] : ['leap', 2];
    return;
  }

  duel.pose = act.age < RISE.named || act.age > RISE.over - 12 ? atRest(duel) : ['signal', 0];
  if (passes(act, RISE.named)) {
    boss.shown = true;
    showBossCard(game, boss);
    roar(game, boss);
  }
}

export function playRise(game, boss, act) {
  boss.duel.hidden = act.age < RISE.falls;
  wakeShip(game, boss, act);
  fallIn(game, boss, act);
  faceHero(game, boss);
  wake(game, boss, act);
}
