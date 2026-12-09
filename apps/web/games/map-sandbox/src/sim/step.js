import { VIEW_WIDTH } from '../config.js';
import { moveAcross, moveDown } from './collide.js';
import { HERO_HEIGHT, heroAt } from './hero.js';
import { reachesFlag, takeCoins } from './pickups.js';

const RUN_SPEED = 1.6;
const ACCEL = 0.25;
const GRAVITY = 0.35;
const JUMP_SPEED = 5.6;
const FALL_SPEED = 6;

function steer(hero, input) {
  const wanted = (Number(input.right) - Number(input.left)) * RUN_SPEED;
  const change = Math.max(-ACCEL, Math.min(ACCEL, wanted - hero.vx));
  hero.vx += change;
  if (wanted !== 0) {
    hero.facing = Math.sign(wanted);
  }

  if (input.jump && hero.onGround) {
    hero.vy = -JUMP_SPEED;
  }
}

function fall(hero) {
  hero.vy = Math.min(hero.vy + GRAVITY, FALL_SPEED);
}

function fellOut(world) {
  const { hero, tiles } = world;
  if (hero.y < tiles.rows * tiles.tileSize + HERO_HEIGHT) {
    return;
  }

  world.io.markDeath({ map: world.index, x: Math.round(hero.x), y: tiles.rows * tiles.tileSize });
  world.deaths++;
  world.hero = heroAt(tiles, world.start);
}

function follow(world) {
  const length = world.tiles.columns * world.tiles.tileSize;
  const wanted = world.hero.x - VIEW_WIDTH / 2;

  world.camera = Math.max(0, Math.min(wanted, length - VIEW_WIDTH));
}

export function step(world, input) {
  if (world.cleared) {
    return;
  }

  const { hero, tiles } = world;
  steer(hero, input);
  fall(hero);
  moveAcross(tiles, hero);
  moveDown(tiles, hero);

  fellOut(world);
  takeCoins(world);
  world.cleared = reachesFlag(world);
  follow(world);
}
