import { COLORS } from '../../art/colors.js';
import { BOAT } from '../../data/boats.js';
import { BOMB, GYRO } from '../../data/lake-hazards.js';
import { overlaps, hurtBox } from '../combat/boxes.js';
import { addFloatText, addRing } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';
import { explode, splashDown } from './bomb-blast.js';
import { gyroBox } from './gyro-down.js';

// the bomb falls in the convoy's way, so it lands where its shadow lies
export function dropBomb(game, { x, y }) {
  game.lakeRaid.bombs.push({ x, y, vx: BOAT.speed, vy: 0.4, batted: false, time: 0 });
  game.io.sfx('sizzle', false, { x });
}

export function bombBox(bomb) {
  return {
    x: bomb.x - BOMB.halfSize,
    y: bomb.y - BOMB.halfSize,
    width: BOMB.halfSize * 2,
    height: BOMB.halfSize * 2,
  };
}

const BATTED_GRAVITY = BOMB.gravity * 0.2;

export function climbTicks(height, rise) {
  const speed = -rise;
  const left = speed * speed - 2 * BATTED_GRAVITY * height;

  // out of reach, it aims for the tick its climb stops
  return left > 0 ? (speed - Math.sqrt(left)) / BATTED_GRAVITY : speed / BATTED_GRAVITY;
}

// the hero's blow sends it back up: at the gyrocopter if it is still over the decks, aimed to
// meet its belly, the first of it the bomb reaches, where it will be by then
function aimAt(gyro, bomb, rise) {
  const belly = gyro.y + GYRO.halfHeight / 2;
  const ticks = Math.max(8, climbTicks(bomb.y - belly, rise));
  const lead = (gyro.direction * GYRO.speed + BOAT.speed) * ticks;

  return (gyro.x + lead - bomb.x) / ticks;
}

export function batBomb(game, bomb, direction) {
  const gyro = game.lakeRaid.gyro;
  const [speed, rise] = BOMB.batSpeed;
  const vx = gyro?.state === 'flying' ? aimAt(gyro, bomb, rise) : direction * speed;

  Object.assign(bomb, { batted: true, vx, vy: rise, time: 0 });
  addSparks(game, { x: bomb.x, y: bomb.y, count: 8, color: COLORS.gold, speed: 2.6 });
  addRing(game, { x: bomb.x, y: bomb.y, color: COLORS.gold });
  addFloatText(game, { x: bomb.x, y: bomb.y - 12, text: 'Hit back!', color: COLORS.gold });
  game.io.sfx('armor', false, { x: bomb.x });
}

const lakeLevel = (game) => game.terrain.water?.find((span) => span.lake)?.level ?? Infinity;

export const floorUnderBomb = (game, bomb) => floorBelow(game.terrain, bomb.x, bomb.y);

// over open water it goes in at the surface, not down at the lake's bed
function fallOn(game, bomb) {
  const water = lakeLevel(game);
  const floor = Math.min(floorUnderBomb(game, bomb), water);

  bomb.vy += BOMB.gravity;
  bomb.x += bomb.vx;
  bomb.y = Math.min(bomb.y + bomb.vy, floor);

  if (bomb.y < floor) {
    return false;
  }

  if (floor >= water) {
    splashDown(game, bomb);
  } else {
    explode(game, bomb);
  }

  return true;
}

function struckRaider(game, bomb) {
  const box = bombBox(bomb);

  return game.fighters.some((fighter) => {
    const body = fighter.side === 'enemy' ? hurtBox(fighter) : null;

    return body && overlaps(box, body);
  });
}

function flyBack(game, bomb) {
  bomb.x += bomb.vx;
  bomb.y += bomb.vy;
  bomb.vy += BATTED_GRAVITY;

  const gyro = game.lakeRaid.gyro;
  const hitGyro = gyro?.state === 'flying' && overlaps(bombBox(bomb), gyroBox(gyro));
  if (
    hitGyro ||
    struckRaider(game, bomb) ||
    bomb.y >= floorUnderBomb(game, bomb) ||
    bomb.time > 90
  ) {
    explode(game, bomb, hitGyro ? gyro : null);
    return true;
  }

  return false;
}

export function updateBombs(game) {
  const raid = game.lakeRaid;
  raid.bombs = raid.bombs.filter((bomb) => {
    bomb.time++;

    return !(bomb.batted ? flyBack(game, bomb) : fallOn(game, bomb));
  });
}
