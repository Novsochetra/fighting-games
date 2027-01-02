import { groundAt, isWall } from '../stage/terrain.js';

// it heaps up before it runs, so who has just stepped off the mark can still jump it
const SLOWEST = 0.6;
const SPEED = 2.4;
const GATHERS = 20;
const DAMAGE = 8;
const AHEAD = 8;
export const KING_WAVE = { rises: 8, sinks: 16, lasts: 132, tall: 13, half: 8 };

// the blow throws up what water lies on the dock's floor, and it runs off both ways: whom the blow itself or one of the two has
// `struck` is not struck by the other
export function releaseKingWave(game, { x, y, direction, struck }) {
  game.projectiles.push({
    ...{ kind: 'kingWave', side: 'enemy', x, y, from: x, direction, speed: SLOWEST, time: 0 },
    ...{ sinksAt: KING_WAVE.lasts - KING_WAVE.sinks, damage: DAMAGE, hitTargets: struck },
  });
}

export const isRunning = ({ time, sinksAt }) => time >= KING_WAVE.rises && time < sinksAt;

export function runKingWave(game, wave) {
  const { terrain } = game;
  if (wave.time < wave.sinksAt && isWall(terrain, wave.x + wave.direction * AHEAD, wave.y)) {
    wave.sinksAt = wave.time;
  }

  wave.speed = SLOWEST + (SPEED - SLOWEST) * Math.min(1, wave.time / GATHERS);
  wave.y = groundAt(terrain, wave.x);
  wave.dead = wave.time >= wave.sinksAt + KING_WAVE.sinks;
}

export const KING_WAVE_RULE = {
  range: KING_WAVE.lasts + 20,

  area: ({ x, y }) => ({
    ...{ x: x - KING_WAVE.half, y: y - KING_WAVE.tall },
    ...{ width: KING_WAVE.half * 2, height: KING_WAVE.tall },
  }),

  hit: { knockback: [2.4, -2.8], knockdown: true, hitstop: 5, hitstun: 18 },
  enemyWeapon: 'hammer',
  armed: isRunning,
};
