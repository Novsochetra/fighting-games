import { PRESSURE, STEAM_AT } from '../../data/enemies/pressure-king-beats.js';
import { shake } from '../fx/camera-fx.js';

const DAMAGE = 11;

// a joint in the dock's floor, `blowsIn` ticks from letting go: it throws a hero toward those that are done
export function openJoint(game, { x, floor, blowsIn, direction, dock }) {
  game.projectiles.push({
    ...{ kind: 'kingSteam', side: 'enemy', x, y: floor, floor, blowsIn, direction, dock, speed: 0 },
    ...{ time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export const isBlowing = ({ time, blowsIn }) => time >= blowsIn && time < blowsIn + PRESSURE.blows;

export const jointShare = ({ time, blowsIn }) => Math.min(1, time / blowsIn);

function letGo(game, { x }) {
  shake(game, 3, 9);
  game.io.sfx('kingJoint', false, { x });
}

export function boilJoint(game, joint) {
  const { time, blowsIn } = joint;
  if (time === blowsIn) {
    letGo(game, joint);
  }

  joint.dead = time >= blowsIn + PRESSURE.blows + PRESSURE.fades;
}

export const KING_STEAM_RULE = {
  range: 400,

  area: ({ x, floor }) => ({
    ...{ x: x - STEAM_AT.half, y: floor - STEAM_AT.tall },
    ...{ width: STEAM_AT.half * 2, height: STEAM_AT.tall },
  }),

  hit: { knockback: [1.6, -4.4], knockdown: true, hitstop: 5, hitstun: 20 },
  enemyWeapon: 'none',
  armed: isBlowing,
};
