import { LAKE_COLORS } from '../../art/lake-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BOAT, LAKE } from '../../data/boats.js';
import { GYRO } from '../../data/lake-hazards.js';
import { addSparks } from '../fx/particles.js';
import { addSplash } from '../summons/splashes.js';
import { dropBomb } from './gyro-bombs.js';

export function launchGyro(game) {
  const raid = game.lakeRaid;
  const direction = raid.passes % 2 ? -1 : 1;
  const x =
    direction > 0
      ? game.camera.x - GYRO.halfWidth * 2
      : game.camera.x + VIEW_WIDTH + GYRO.halfWidth * 2;

  const low = raid.passes % 2 === 1;
  const bombs = raid.passes >= GYRO.laterFrom ? GYRO.laterBombs : GYRO.bombs;
  raid.passes++;
  raid.gyro = {
    x,
    y: low ? GYRO.lowY : GYRO.y,
    direction,
    state: 'flying',
    bombs,
    wait: 0,
    time: 0,
    vy: 0,
    hits: 0,
    cooldown: 0,
  };
}

function overDecks(game, gyro) {
  const left = game.camera.x + GYRO.inset;

  return gyro.x > left && gyro.x < left + VIEW_WIDTH - GYRO.inset * 2;
}

function fly(game, gyro) {
  gyro.x += gyro.direction * GYRO.speed + BOAT.speed;
  gyro.wait = Math.max(0, gyro.wait - 1);
  gyro.cooldown = Math.max(0, gyro.cooldown - 1);
  if (gyro.hits > 0 && gyro.time % GYRO.smokeEvery === 0) {
    addSparks(game, { x: gyro.x, y: gyro.y, count: 1, color: LAKE_COLORS.smoke, speed: 0.5 });
  }

  if (gyro.bombs > 0 && gyro.wait === 0 && overDecks(game, gyro)) {
    dropBomb(game, { x: gyro.x, y: gyro.y + GYRO.halfHeight / 2 });
    Object.assign(gyro, { bombs: gyro.bombs - 1, wait: GYRO.bombEvery });
  }

  const ahead = gyro.direction > 0 ? gyro.x - game.camera.x - VIEW_WIDTH : game.camera.x - gyro.x;
  if (ahead > GYRO.halfWidth * 2) {
    gyro.state = 'gone';
  }
}

function fall(game, gyro) {
  gyro.vy += 0.08;
  gyro.y += gyro.vy;
  gyro.x += gyro.direction * GYRO.sinkSpeed * 0.4 + BOAT.speed;
  if (gyro.time % 4 === 0) {
    addSparks(game, { x: gyro.x, y: gyro.y, count: 1, color: LAKE_COLORS.smoke, speed: 0.6 });
  }

  if (gyro.y >= LAKE.level) {
    gyro.state = 'gone';
    addSplash(game, { x: gyro.x, y: LAKE.level });
    game.io.sfx('splash', false, { x: gyro.x });
  }
}

export function updateGyro(game) {
  const raid = game.lakeRaid;
  const gyro = raid.gyro;
  if (!gyro) {
    return;
  }

  gyro.time++;
  if (gyro.state === 'flying') {
    fly(game, gyro);
  } else if (gyro.state === 'downed') {
    fall(game, gyro);
  }

  if (gyro.state === 'gone') {
    raid.gyro = null;
  }
}
