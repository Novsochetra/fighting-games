import { heroesOf } from '../../coop/heroes.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { takeRow } from '../../fighters/hover.js';
import { addLyingDust } from '../../fx/lying-dust.js';
import { chipStone, splitSand } from '../../fx/split-sand.js';
import { runShadow } from '../../hazards/krut-shadow.js';
import { groundAt } from '../../stage/terrain.js';
import { faceBefore, isInLee } from './places.js';
import { OUTSIDE } from './room.js';

// how near the screen's edge a pass ends that does not go on out into the storm, his talons in the very
// corner, and how low over the floor they go
const EDGE = 30;
const LOW = 3;
// he pulls up over a stone with a hero behind it, from this near to it
const NEAR_STONE = 58;
const OVER_STONE = 46;
const STONE_HEIGHT = 40;
// the sand he drives before him strikes the stone from this near to the hero behind it on
const SAND_AHEAD = 100;
const CLIMB = 4.5;
// he lifts over a step in the ground from this far before it
const LOOKS_AHEAD = 24;
const WAKE_EVERY = 4;

// the pass goes the way he faces, from where he is to the other end of the screen, or out past it
function wayOut(game, boss, { pass }) {
  const { left, right } = screenEdges(game);
  const by = pass.through ? -OUTSIDE : EDGE;

  return boss.facing > 0 ? right - by : left + by;
}

// his shadow runs the whole way first, so the player reads the floor and not the sky
export function sendShadow(game, boss, move) {
  const { ticks } = move.pass;
  runShadow(game, boss, { from: boss.x, to: wayOut(game, boss, move), ticks });
}

function setOff(game, boss, move) {
  boss.ai.pass = { from: boss.x, to: wayOut(game, boss, move) };
  game.io.sfx('swingAxeBig', false, { x: boss.x, dir: boss.facing });
  game.io.sfx('wingBeat', false, { x: boss.x });
}

const shelteredNear = (game, boss) =>
  heroesOf(game).filter(
    (hero) =>
      Math.abs(hero.x - boss.x) < NEAR_STONE &&
      !hero.airborne &&
      isInLee(game, hero.x, boss.facing),
  );

// the stone's face to him that a hero is behind, while he comes at it, or null
function faceAhead(game, boss, hero) {
  const way = boss.facing;
  const ahead = (hero.x - boss.x) * way;
  const x = faceBefore(game, hero.x, way);
  if (x === null || hero.airborne || ahead < 0 || ahead > SAND_AHEAD) {
    return null;
  }

  return { x, y: groundAt(game.terrain, x), height: STONE_HEIGHT, way };
}

function breakGust(game, boss) {
  for (const hero of heroesOf(game)) {
    const face = faceAhead(game, boss, hero);
    if (face) {
      splitSand(game, face);
    }
  }
}

function spare(game, boss, hero) {
  if (!boss.hitTargets.has(hero)) {
    boss.hitTargets.add(hero);
    const x = faceBefore(game, hero.x, boss.facing);
    const y = groundAt(game.terrain, x);
    chipStone(game, { x, y, height: STONE_HEIGHT, way: boss.facing });
    game.io.sfx('armor', false, { x, rate: 0.7 });
  }
}

const highestAhead = ({ terrain }, { x, facing }) =>
  Math.min(groundAt(terrain, x), groundAt(terrain, x + facing * LOOKS_AHEAD));

// over the ground ahead, or over the stone they are behind, whichever is higher: never one on top of the
// other, which would take his head up behind the health bars
function rowOver(game, boss, sheltered) {
  const stones = sheltered.map((hero) => groundAt(game.terrain, hero.x) - OVER_STONE);

  return Math.min(highestAhead(game, boss), ...stones) - LOW;
}

export const isPassing = (move, time) =>
  Boolean(move.pass) && time >= move.startup && time < move.startup + move.active;

function liftSand(game, { x, facing }, count) {
  const sprite = `krutDustWake${count % 2 ? 'B' : ''}${facing > 0 ? '' : 'Left'}`;
  addLyingDust(game, { sprite, x, y: groundAt(game.terrain, x), behind: true });
}

export function flyPass(game, boss, move, time) {
  if (time === move.startup) {
    setOff(game, boss, move);
  }

  const { from, to } = boss.ai.pass;
  boss.x = from + ((to - from) * (time + 1 - move.startup)) / move.active;
  boss.vx = 0;

  const sheltered = shelteredNear(game, boss);
  sheltered.forEach((hero) => spare(game, boss, hero));
  breakGust(game, boss);

  const gap = rowOver(game, boss, sheltered) - boss.y;
  takeRow(boss, boss.y + Math.sign(gap) * Math.min(CLIMB, Math.abs(gap)));

  if (time % WAKE_EVERY === 0) {
    liftSand(game, boss, time / WAKE_EVERY);
  }
}
