import { RISE, WRATH } from '../../../data/enemies/gravity-warden-beats.js';
import { smoothstep } from '../../../lib/math.js';
import { bowFire } from '../../hazards/fires.js';
import { shake } from '../../fx/camera-fx.js';
import { addRing } from '../../fx/effects.js';
import { showBossCard } from '../../stage/spawn-enemy.js';
import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { inside, passes, shareOf } from './duel.js';
import { clearRow, faceHero, glideTo } from './place.js';
import { RING_PIECES } from './ring.js';
import { pebbles } from './dust.js';

// so far over his row all of him is out of the picture, and a piece of his ring so far under it behind the wall
const SKY = 190;
const UNDER = 88;
const BOWS_FOR = 6;

function bowFires(game, { middle }) {
  for (const fire of game.fires ?? []) {
    bowFire(fire, fire.x < middle ? 1 : -1, BOWS_FOR);
  }
}

function rumble(game, { middle }) {
  shake(game, 3, 20);
  pebbles(game, { x: middle, y: clearRow(game, middle) - 116, count: 5, spread: 150 });
  game.io.sfx('wardenRumble', false, { x: middle });
}

function raiseRing(game, duel, act) {
  duel.ring.pieces.forEach((piece, i) => {
    const from = RISE.rings + i * RISE.between;
    piece.drop = UNDER * (1 - smoothstep(shareOf(act, from, from + RISE.climbs)));
    if (passes(act, from)) {
      game.io.sfx('wardenPiece', false, { x: duel.middle });
    }
  });
}

const RING_IS_UP = RISE.rings + (RING_PIECES - 1) * RISE.between + RISE.climbs;

function comeDown(game, boss, act) {
  const row = clearRow(game, boss.duel.middle);
  const share = smoothstep(shareOf(act, RISE.comes, RISE.there));
  boss.duel.above = SKY * (1 - share);
  Object.assign(boss, { x: boss.duel.middle, y: row });
}

export function roar(game, boss) {
  const { glow } = GRAVITY_WARDEN_COLORS;
  addRing(game, { x: boss.x + boss.facing * 12, y: boss.y - 58, color: glow, big: true });
  shake(game, 5, 34);
  game.io.sfx('wardenRoar', false, { x: boss.x });
}

function wake(game, boss, act) {
  const { duel } = boss;
  duel.eyes = act.age < RISE.wakes ? RISE.eyes.filter((beat) => act.age >= beat).length : null;
  if (RISE.eyes.some((beat) => passes(act, beat))) {
    game.io.sfx('wardenEye', false, { x: boss.x });
  }

  if (act.age >= RISE.named && act.age < RISE.over - 10) {
    duel.pose = ['pull', 1];
    duel.mood = 'blur';
  }

  if (passes(act, RISE.named)) {
    boss.shown = true;
    showBossCard(game, boss);
    roar(game, boss);
  }
}

export function playRise(game, boss, act) {
  const { duel } = boss;
  Object.assign(duel, { pose: ['idle', 0], mood: 'drawn', hidden: act.age < RISE.comes });
  if (act.age < RISE.wakes) {
    bowFires(game, duel);
  }

  if (RISE.rumbles.some((beat) => passes(act, beat))) {
    rumble(game, duel);
  }

  if (act.age <= RING_IS_UP) {
    raiseRing(game, duel, act);
  }

  comeDown(game, boss, act);
  faceHero(game, boss);
  wake(game, boss, act);
}

export function playWrath(game, boss, act) {
  const { duel } = boss;
  if (act.age < 8) {
    faceHero(game, boss);
  }

  duel.mood = 'blur';
  duel.pose = ['pull', act.age < 8 || act.age > WRATH.calm ? 0 : 1];
  duel.amber =
    Math.min(shareOf(act, 6, WRATH.roar), 1 - shareOf(act, WRATH.calm, WRATH.over)) * 0.7;
  glideTo(boss, { x: inside(duel, boss.x, 60), y: clearRow(game, boss.x) - 6 }, { most: 1.5 });
  if (passes(act, WRATH.roar)) {
    roar(game, boss);
  }
}
