import { GRAVITY_WARDEN_COLORS } from '../../../art/warden-colors.js';
import { PULL, RING_AT } from '../../../data/enemies/gravity-warden-beats.js';
import { RING_HIT } from '../../../data/enemies/gravity-warden-hits.js';
import { randomBetween } from '../../../lib/math.js';
import { heroesOf, inFight } from '../../coop/heroes.js';
import { nudge } from '../../fighters/terrain-motion.js';
import { shake } from '../../fx/camera-fx.js';
import { groundAt } from '../../stage/terrain.js';
import { inside, passes, shareOf } from './duel.js';
import { clearRow, faceHero, glideTo } from './place.js';
import { columnOver, pebbles } from './dust.js';
import { strikeHeroes } from '../strike-heroes.js';

const CHEST_UP = 55;
// under half of a hero's run, so he can always walk out of it
const STRONGEST = 1;
const GATHERS = 30;
const LETS_GO = 14;
const CLOSE = 12;
const COINS = 1.1;
const FROM_ROUND = 150;
const SPARK_PACE = 3.6;
const HUMS_EVERY = 44;
const BLINKS_FOR = 6;
const STRIKES_FOR = 4;
export const RING_SPREADS = 14;

const isHeld = ({ state }) => state === 'ult' || state === 'dash';

function drawHeroes(game, boss, force) {
  for (const hero of heroesOf(game).filter(inFight)) {
    const gap = boss.x - hero.x;
    if (Math.abs(gap) > CLOSE && !isHeld(hero)) {
      nudge(game.terrain, hero, Math.sign(gap) * force);
    }
  }
}

function drawCoins(game, boss) {
  for (const piece of game.loot.filter(({ carrier }) => !carrier)) {
    const gap = boss.x - piece.x;
    if (Math.abs(gap) > CLOSE && groundAt(game.terrain, piece.x + Math.sign(gap)) >= piece.y - 1) {
      piece.x += Math.sign(gap) * COINS;
    }
  }
}

function drawGrains(game, boss) {
  const chest = { x: boss.x + boss.facing * 5, y: boss.y - CHEST_UP };
  const side = game.tickCount % 2 ? 1 : -1;
  const from = { x: side * randomBetween(60, FROM_ROUND), y: randomBetween(-30, 50) };
  const life = Math.round(Math.hypot(from.x, from.y) / SPARK_PACE);
  const { light, stone } = GRAVITY_WARDEN_COLORS;
  game.particles.push({
    ...{ kind: 'mote', x: chest.x + from.x, y: chest.y + from.y, life, maxLife: life },
    ...{ vx: -from.x / life, vy: -from.y / life },
    color: game.tickCount % 3 ? light : stone[2],
  });
}

function burst(game, boss, act) {
  if (passes(act, PULL.bursts)) {
    const { half } = RING_AT;
    pebbles(game, { x: boss.x, y: boss.y, count: 14, spread: half * 0.8, up: 3.4 });
    shake(game, 6, 20);
    boss.duel.ring.spread = 1.6;
    game.io.sfx('wardenRing', false, { x: boss.x });
  }

  if (act.age < PULL.bursts) {
    return;
  }

  boss.duel.burst = shareOf(act, PULL.bursts, PULL.bursts + RING_SPREADS);
  if (act.age < PULL.bursts + STRIKES_FOR) {
    const area = columnOver({ x: boss.x, floor: act.floor }, RING_AT);
    strikeHeroes(game, { area, x: boss.x, hit: RING_HIT, struck: act.struck });
  }
}

function pull(game, boss, act) {
  const gathered = shareOf(act, PULL.draws, PULL.draws + GATHERS);
  const left = 1 - shareOf(act, PULL.bursts - LETS_GO * 2, PULL.bursts - LETS_GO);
  drawHeroes(game, boss, STRONGEST * gathered * left);
  drawCoins(game, boss);
  drawGrains(game, boss);
  if (Math.floor(act.age - PULL.draws) % HUMS_EVERY === 0) {
    game.io.sfx('wardenPull', false, { x: boss.x });
  }
}

const isBlinking = ({ age }) => PULL.blinks.some((beat) => age >= beat && age < beat + BLINKS_FOR);

function warnOfRing(game, boss, act) {
  const [first] = PULL.blinks;
  if (act.age >= first && act.age < PULL.bursts) {
    const share = shareOf(act, first, PULL.bursts);
    boss.duel.marks.push({ x: boss.x, floor: act.floor, half: RING_AT.half, share });
  }

  if (PULL.blinks.some((beat) => passes(act, beat))) {
    game.io.sfx('wardenBlink', false, { x: boss.x });
  }
}

export function playPull(game, boss, act) {
  const { duel } = boss;
  act.struck ??= new Set();
  duel.pose = ['pull', act.age < PULL.opens || act.age > PULL.over - 12 ? 0 : 1];
  duel.mood = 'drawn';
  duel.blinks = isBlinking(act);
  if (act.age < PULL.opens) {
    faceHero(game, boss);
  }

  glideTo(boss, { x: inside(duel, boss.x, 70), y: clearRow(game, boss.x) }, { most: 1.5 });
  act.floor = groundAt(game.terrain, boss.x);
  if (passes(act, PULL.opens)) {
    game.io.sfx('wardenOpens', false, { x: boss.x });
  }

  if (act.age >= PULL.draws && act.age < PULL.bursts - LETS_GO) {
    pull(game, boss, act);
  }

  warnOfRing(game, boss, act);
  burst(game, boss, act);
}
