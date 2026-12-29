import { REST, STRUCK } from '../../../data/enemies/gravity-warden-beats.js';
import { heroNear } from '../../coop/heroes.js';
import { shake } from '../../fx/camera-fx.js';
import { passes } from './duel.js';
import { clearRow, faceHero, glideTo, keepInside, sinkDown } from './place.js';
import { pebbles } from './dust.js';

// between two moves he hangs this far off the hero
const OFF_HERO = 92;
const FLOATS = { share: 0.05, most: 1.3 };
const REELS = { share: 0.24, most: 5 };
const RISES = { share: 0.12, most: 2 };
const STEAM_EVERY = 16;

export function playHover(game, boss) {
  const { duel } = boss;
  const hero = heroNear(game, boss.x);
  const side = boss.x < hero.x ? -1 : 1;
  faceHero(game, boss);
  Object.assign(duel, { pose: ['idle', 0], sways: true });
  glideTo(
    boss,
    { x: keepInside(duel, hero.x + side * OFF_HERO), y: clearRow(game, boss.x) },
    FLOATS,
  );
}

function lieDown(game, boss, act, { sinks, wakes }) {
  const { duel } = boss;
  if (act.age < wakes) {
    duel.pose = ['rest', 0];
    duel.mood = 'down';
    sinkDown(game, boss, act);
  } else {
    duel.pose = ['rest', 1];
    glideTo(boss, { y: clearRow(game, boss.x) }, RISES);
  }

  if (passes(act, sinks)) {
    pebbles(game, { x: boss.x, y: boss.y, count: 12, spread: 44, up: 2 });
    shake(game, 4, 16);
    game.io.sfx('wardenSinks', false, { x: boss.x });
  }

  if (act.age > sinks && act.age < wakes && Math.floor(act.age) % STEAM_EVERY === 0) {
    pebbles(game, { x: boss.x, y: boss.y - 40, count: 1, spread: 24 });
  }

  if (passes(act, wakes)) {
    game.io.sfx('wardenWakes', false, { x: boss.x });
  }
}

export const playRest = (game, boss, act) => lieDown(game, boss, act, REST);

export function playStruck(game, boss, act) {
  if (act.age >= STRUCK.reels) {
    lieDown(game, boss, act, { sinks: STRUCK.reels + 10, wakes: STRUCK.wakes });
    return;
  }

  Object.assign(boss.duel, { pose: ['hurt', 0], mood: 'down' });
  glideTo(boss, { y: clearRow(game, boss.x) - 6 }, REELS);
}
