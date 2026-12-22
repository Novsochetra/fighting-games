import { COLORS } from '../../art/colors.js';
import { GYRO } from '../../data/lake-hazards.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';

export function gyroBox(gyro) {
  return {
    x: gyro.x - GYRO.halfWidth,
    y: gyro.y - GYRO.halfHeight,
    width: GYRO.halfWidth * 2,
    height: GYRO.halfHeight * 2,
  };
}

export function downGyro(game, gyro) {
  Object.assign(gyro, { state: 'downed', vy: -1.2, bombs: 0 });
  game.score += GYRO.downBonus;
  addFloatText(game, { x: gyro.x, y: gyro.y - 20, text: 'Shot down!', color: COLORS.gold });
  shake(game, 4, 16);
}

// a shot has no swing to count once, so the gyrocopter keeps a short cooldown
export function strikeGyro(game, gyro) {
  if (gyro.state !== 'flying' || gyro.cooldown > 0) {
    return;
  }

  gyro.hits++;
  gyro.cooldown = 12;
  addSparks(game, { x: gyro.x, y: gyro.y, count: 10, color: COLORS.gold, speed: 2.4 });
  if (gyro.hits >= GYRO.toughness) {
    downGyro(game, gyro);
  } else {
    shake(game, 2, 6);
    game.io.sfx('armor', false, { x: gyro.x });
  }
}
