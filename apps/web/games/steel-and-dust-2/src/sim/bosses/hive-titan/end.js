import { COLORS } from '../../../art/colors.js';
import { randomBetween } from '../../../lib/math.js';
import { shake } from '../../fx/camera-fx.js';
import { showBanner } from '../../fx/effects.js';
import { bringBackSun, flareSun } from '../../stage/sun.js';
import { addBurst } from '../../summons/bursts.js';
import { duelOf, easeTo } from './duel.js';
import { soundGong } from './gongs.js';
import { poseParts } from './hover.js';
import { show, strikePose } from './poses.js';
import { fallWreck, pop, throwWreck } from './wreck.js';

// in ticks from the blow that stops him
export const END = {
  gongs: [34, 62],
  opens: 96,
  bead: 112,
  sun: 124,
  shuts: 150,
  lands: 172,
  cracks: 186,
  claws: [212, 232],
  blast: 268,
  words: 300,
  rest: 372,
};
const HANDS_FALL = { share: 0.12, most: 5 };
const POPS_EVERY = 9;
const FLASHES = 12;
const CLAW_PIECES = [
  [8, 10, 5],
  [9, 6, 7],
];
const HEAD_PIECES = [0, 1, 2, 3, 4, 5, 6, 7, 11, 10];

function lookOf(time) {
  if (time < END.opens) {
    return 'sad';
  }

  if (time < END.shuts) {
    return 'given';
  }

  return time < END.cracks ? 'peace' : 'breaking';
}

function giveSun(game, duel, time) {
  const gong = duel.gongs[END.gongs.indexOf(time)];
  if (gong) {
    soundGong(game, duel, gong);
    flareSun(game);
  }

  if (time === END.bead) {
    game.io.sfx('hiveTitanSun', false, { x: duel.face.x });
  }

  if (time === END.sun) {
    bringBackSun(game);
  }
}

function announceWin(game, time) {
  if (time === END.words) {
    const { banner } = game.boss.def.yields;
    showBanner(game, { text: banner, sub: 'Grab the loot', color: COLORS.gold, time: 88 });
  }
}

function hangStill(duel, time) {
  Object.assign(duel, { want: { ...duel.home }, look: lookOf(time) });
  easeTo(duel.face, duel.want, { share: 0.07, most: 3 });
  for (const hand of duel.hands) {
    easeTo(hand, { x: hand.x, y: duel.floor }, HANDS_FALL);
    show(hand, 'limp');
  }
}

function comeApart(game, duel, time) {
  const { face, hands, floor } = duel;
  const share = (time - END.cracks) / (END.blast - END.cracks);
  face.x = duel.home.x + Math.sin(time * 2.3) * (0.8 + share * 2.6);
  if (time % POPS_EVERY === 0) {
    pop(game, { x: face.x + randomBetween(-44, 44), y: face.y + randomBetween(-48, 24) });
  }

  const i = END.claws.indexOf(time);
  if (i >= 0) {
    const at = { x: hands[i].x, y: floor - 22 };
    hands[i].gone = true;
    pop(game, { ...at, shakes: 4 });
    throwWreck(duel, { ...at, pieces: CLAW_PIECES[i], force: 0.7 });
  }
}

function blowUp(game, duel) {
  const { face } = duel;
  face.gone = true;
  addBurst(game, { sprite: 'hiveTitanBlast', x: face.x, y: face.y - 12 });
  throwWreck(duel, { x: face.x, y: face.y - 12, pieces: HEAD_PIECES });
  game.flashTime = FLASHES;
  shake(game, 8, 40);
  game.io.sfx('hiveTitanBlast', false, { x: face.x });
}

function stop(game, boss, duel) {
  Object.assign(duel, { acts: [], rings: [], struck: [], comes: false, wreck: [] });
  boss.parts = [];
  strikePose(duel.face, 'sad');
  game.projectiles = game.projectiles.filter(({ side }) => side !== 'enemy');
}

export function updateHiveTitanEnd(game, boss) {
  const duel = duelOf(game, boss);
  const { yielding } = boss;
  const time = yielding.time++;
  duel.time++;
  if (time === 0) {
    stop(game, boss, duel);
  }

  giveSun(game, duel, time);
  announceWin(game, time);
  if (time < END.blast) {
    hangStill(duel, time);
  }

  if (time >= END.cracks && time < END.blast) {
    comeApart(game, duel, time);
  }

  if (time === END.blast) {
    blowUp(game, duel);
  }

  fallWreck(duel);
  poseParts(duel);
  if (time >= END.rest) {
    yielding.phase = 'rest';
  }
}
