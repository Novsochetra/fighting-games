import { heroNear, heroesOf } from '../coop/heroes.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { bodyPoint } from '../fighters/body-point.js';
import { showHint } from '../hints.js';
import { addBurst } from '../summons/bursts.js';
import { groundAt } from '../stage/terrain.js';

export const FEATHER = { damage: 9, speed: 5, stands: 280, shivers: 16, fades: 40, most: 6 };
// half the feather's length: it is drawn round its middle and strikes with its tip
export const TIP = 20;
// where a thrown one leaves his wing, in his own units (body-point.js)
const HAND = { ahead: 12, up: 37 };
// how far apart the three of a fan come down
const SPREAD = 46;
// a standing one holds a walker this far off its quill
const KEEPS_OFF = 7;
// no more than this in a tick, faster than a hero runs: one it comes down beside is eased aside
const PUSHES = 3.5;
const STOPPED = new Set(['idle', 'walk', 'run']);

const featherOf = (boss, more) => ({
  side: boss.side,
  time: 0,
  damage: FEATHER.damage,
  hitTargets: new Set(),
  ...more,
});

export const tipOf = ({ x, y, angle, direction }) => ({
  x: x + direction * Math.cos(angle) * TIP,
  y: y + Math.sin(angle) * TIP,
});

function throwAt(game, boss, { from, toX, hitTargets }) {
  const dx = toX - from.x;
  const dy = groundAt(game.terrain, toX) - from.y;
  const angle = Math.atan2(dy, Math.abs(dx));

  game.projectiles.push(
    featherOf(boss, {
      ...from,
      kind: 'krutFeather',
      hitTargets,
      direction: dx < 0 ? -1 : 1,
      angle,
      speed: Math.cos(angle) * FEATHER.speed,
      vy: Math.sin(angle) * FEATHER.speed,
    }),
  );
}

// one at the hero, one short of them and one past them; in a corner the fan opens away from it, so
// nobody is safer there
function fanOver(game, x) {
  const { left, right } = screenEdges(game);
  const shift = Number(x - SPREAD < left) - Number(x + SPREAD > right);

  return [-1, 0, 1].map((place) => x + (place + shift) * SPREAD);
}

export function throwFeathers(game, boss) {
  showHint(game, 'feather');
  const from = bodyPoint(boss, HAND);
  const { x } = heroNear(game, boss.x);
  // the three strike a hero once between them
  const hitTargets = new Set();
  for (const toX of fanOver(game, x)) {
    throwAt(game, boss, { from, toX, hitTargets });
  }

  game.io.sfx('swingSpear', true, { x: boss.x, dir: boss.facing });
}

const isStanding = ({ kind, dead }) => kind === 'krutFeatherStuck' && !dead;

const isStaying = (shot) =>
  isStanding(shot) && !shot.fades && shot.life - shot.time > FEATHER.fades;

function letGo(shot) {
  shot.life = Math.min(shot.life, shot.time + FEATHER.fades);
}

export function stick(game, shot, x) {
  const staying = game.projectiles.filter(isStaying);
  if (!shot.fades && staying.length >= FEATHER.most) {
    letGo(staying[0]);
  }

  Object.assign(shot, {
    kind: 'krutFeatherStuck',
    x,
    y: groundAt(game.terrain, x),
    time: 0,
    speed: 0,
    vy: 0,
    life: shot.fades ?? FEATHER.stands,
  });
  shot.hitTargets = new Set();
  game.io.sfx('swingSpear', false, { x, vol: 0.4, rate: 0.7 });
}

export function flyFeather(game, shot) {
  shot.y += shot.vy;
  const tip = tipOf(shot);
  if (tip.y >= groundAt(game.terrain, tip.x)) {
    stick(game, shot, tip.x);
  }
}

function holdOff(shot, hero) {
  const dx = hero.x - shot.x;
  const inWay = Math.abs(dx) < KEEPS_OFF && Math.abs(hero.y - shot.y) < 4;
  if (inWay && !hero.airborne && STOPPED.has(hero.state)) {
    hero.x += (Math.sign(dx) || -hero.facing) * Math.min(PUSHES, KEEPS_OFF - Math.abs(dx));
  }
}

// it comes apart into small ones that rock down: two looks, each either way round, so that no two of a rank are twins
function fallApart(game, { x, y }) {
  const place = Math.floor(x / 40);
  const sprite = place % 2 ? 'krutPlumes' : 'krutPlumesB';
  const direction = place % 4 < 2 ? 1 : -1;
  // behind the fighters: they strike nobody, and hide no face and no tell
  addBurst(game, { sprite, x, y, scale: 1, direction, behind: true });
}

// one that stands stops who walks into it, on the side they came from, but not a dash or a jump
export function standFeather(game, shot) {
  if (shot.time >= shot.life) {
    shot.dead = true;
    fallApart(game, shot);
    return;
  }

  if (!shot.fades) {
    heroesOf(game).forEach((hero) => holdOff(shot, hero));
  }
}

export function shedFeathers(game) {
  game.projectiles.filter(isStanding).forEach(letGo);
}

const lay = (game, boss, more) =>
  game.projectiles.push({
    x: boss.x,
    direction: boss.facing,
    speed: 0,
    side: boss.side,
    time: 0,
    ...more,
  });

export const layGouge = (game, boss) =>
  lay(game, boss, { kind: 'krutGouge', y: boss.y, life: 300 });

export function fadeGouge(_game, mark) {
  mark.dead = mark.time >= mark.life;
}
