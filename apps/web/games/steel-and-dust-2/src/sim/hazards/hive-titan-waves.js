import { lerp } from '../../lib/math.js';
import { groundAt, isWall } from '../stage/terrain.js';

const SPEED = 2.4;
// it gathers itself before it is as fast as that, so who has just got out from under the palm can jump it
const SLOWEST = 0.5;
const GATHERS = 22;
const DAMAGE = 8;
export const WAVE_RISES = 9;
export const WAVE_SINKS = 10;
export const WAVE_LASTS = 62;
const FROM_PALM = 16;
const AHEAD = 6;
const SINKING = 0.3;

export function releaseWaves(game, { x, y }) {
  for (const direction of [-1, 1]) {
    game.projectiles.push({
      kind: 'dustWave',
      x: x + direction * FROM_PALM,
      y,
      direction,
      speed: SLOWEST,
      side: 'enemy',
      time: 0,
      sinksAt: WAVE_LASTS - WAVE_SINKS,
      damage: DAMAGE,
      hitTargets: new Set(),
    });
  }
}

export const isRunning = (wave) => wave.time >= WAVE_RISES && wave.time < wave.sinksAt;

export function runWave(game, wave) {
  const { terrain } = game;
  if (wave.time < wave.sinksAt && isWall(terrain, wave.x + wave.direction * AHEAD, wave.y)) {
    wave.sinksAt = wave.time;
  }

  const gathered = Math.min(1, wave.time / GATHERS);
  wave.speed = wave.time < wave.sinksAt ? lerp(SLOWEST, SPEED, gathered) : SPEED * SINKING;
  wave.y = groundAt(terrain, wave.x);
  wave.dead = wave.time >= wave.sinksAt + WAVE_SINKS;
}
