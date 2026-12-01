import { COLORS } from '../../art/colors.js';
import { GYRO } from '../../data/lake-hazards.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';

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
