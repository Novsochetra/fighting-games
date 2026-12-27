import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { endCombo } from '../combat/combo.js';
import { endMove } from '../fighters/actions.js';
import { GRAVITY } from '../fighters/physics.js';
import { landingDust } from '../fx/landing-dust.js';
import { addBurst } from '../summons/bursts.js';
import { isWet } from './boat-motion.js';

const RISES = 12;
// how high over the deck his leap goes, and how far in from its edge he comes down
const OVER = 16;
const IN = 26;
const GRACE = 50;

// he comes down on the bed in a burst of it, lies there (`bedFall` of the lake: `lies`, ticks), and leaps back
// aboard by himself; the second and his combo are the price
export function fallOnBed(game, hero, { water, boat }) {
  const { x } = hero;
  const { lies, dry, wet } = water.bedFall;
  const inPool = isWet(boat, x);

  endCombo(game);
  Object.assign(hero, { y: water.level, vx: 0, vy: 0, airborne: false, airDashUsed: false });
  endMove(game, hero);
  // the bed is no floor of the road, so he is held there as one in the air is
  Object.assign(hero, { airborne: true, pogoCount: 0, airHits: 0, state: 'down', stateTime: 0 });
  Object.assign(hero, { fallen: { boat, lies, onPlates: !inPool, time: 0 }, invincible: GRACE });

  const burst = { x, y: water.level, scale: WORLD_SIZE };
  addBurst(game, { ...burst, sprite: inPool ? wet : dry, behind: !inPool });
  game.io.sfx(inPool ? 'splash' : 'dustBurst', false, { x });
}

// up off the bed and down on the deck again by the same pull as any jump
function setOff(hero, { boat }) {
  const side = hero.x < boat.x + boat.width / 2 ? -1 : 1;
  const drop = hero.y - boat.y + OVER;
  const up = Math.sqrt(2 * drop * GRAVITY);
  const ticks = Math.round(up / GRAVITY + Math.sqrt((2 * OVER) / GRAVITY));

  Object.assign(hero, { state: 'air', vy: -up, facing: -side });
  hero.fallen.leap = {
    ...{ ticks, left: ticks, up, from: { x: hero.x, y: hero.y } },
    at: side < 0 ? IN : boat.width - IN,
  };
}

function comeAboard(game, hero, { boat, leap }) {
  Object.assign(hero, { x: boat.x + leap.at, y: boat.y, vy: 0, airborne: false, state: 'idle' });
  Object.assign(hero, { fallen: null, landedAt: hero.animTime, invincible: GRACE });
  landingDust(game, { x: hero.x, floor: boat.y });
  game.io.sfx('land');
}

function leapOn(game, hero) {
  const { boat, leap } = hero.fallen;
  leap.left--;
  if (leap.left <= 0) {
    comeAboard(game, hero, hero.fallen);
    return;
  }

  const time = leap.ticks - leap.left;
  const way = time / leap.ticks;
  hero.x = leap.from.x + (boat.x + leap.at - leap.from.x) * way;
  hero.y = leap.from.y - leap.up * time + (GRAVITY * time * time) / 2;
  hero.vy = GRAVITY * time - leap.up;
}

export function updateFallen(game, hero) {
  const { fallen } = hero;
  fallen.time++;
  hero.stateTime++;
  hero.invincible = GRACE;

  if (fallen.leap) {
    leapOn(game, hero);
  } else if (fallen.time >= fallen.lies + RISES) {
    setOff(hero, fallen);
    game.io.sfx('jump');
  } else if (fallen.time === fallen.lies) {
    Object.assign(hero, { state: 'getup', stateTime: 0 });
  }
}
