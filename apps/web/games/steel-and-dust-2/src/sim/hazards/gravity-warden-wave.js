import { groundAt, isWall } from '../stage/terrain.js';

// it gathers itself before it runs, so who has just stepped off the mark can still jump it
const SLOWEST = 0.5;
const SPEED = 2.3;
const GATHERS = 24;
const DAMAGE = 8;
const AHEAD = 8;
const SINKING = 0.3;
export const WAVE = { rises: 9, sinks: 16, lasts: 74 };

export function releaseWave(game, { x, y, direction }) {
  game.projectiles.push({
    ...{ kind: 'wardenWave', side: 'enemy', x, y, direction, speed: SLOWEST },
    ...{ time: 0, sinksAt: WAVE.lasts - WAVE.sinks, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isRunning = ({ time, sinksAt }) => time >= WAVE.rises && time < sinksAt;

export function runWave(game, wave) {
  const { terrain } = game;
  if (wave.time < wave.sinksAt && isWall(terrain, wave.x + wave.direction * AHEAD, wave.y)) {
    wave.sinksAt = wave.time;
  }

  const gathered = Math.min(1, wave.time / GATHERS);
  wave.speed = wave.time < wave.sinksAt ? SLOWEST + (SPEED - SLOWEST) * gathered : SPEED * SINKING;
  wave.y = groundAt(terrain, wave.x);
  wave.dead = wave.time >= wave.sinksAt + WAVE.sinks;
}
