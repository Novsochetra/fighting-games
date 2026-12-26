import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { shake } from '../fx/camera-fx.js';
import { addDust } from '../fx/particles.js';
import { hitArea } from '../hazards/shot-hits.js';
import { rideProgress } from './ride-motion.js';
import { strikeDeck } from './ride-swing.js';

// one of the raiders' sacks, let go after their fight (`sack`: { at, damage }): its shadow marks
// the deck first, and a hero who stays under it is knocked down
export const SACK = { warn: 48, fall: 16, lies: 40 };
export const SACK_REACH = 10;
const HIT = { knockback: [2.2, -2.6], knockdown: true, hitstop: 8, hitstun: 24 };

const stillFighting = (ride) => ride.held || ride.fights?.length > 0;

function letGo(game, ride) {
  const { x, width } = ride.carrier;
  const under = heroNear(game, x + width / 2).x;

  Object.assign(ride.sack, { time: 0, x: clamp(under, x + SACK_REACH, x + width - SACK_REACH) });
  game.io.sfx('creak');
}

function strike(game, ride) {
  const { x, damage } = ride.sack;
  const y = ride.to.floor;
  // whoever it strikes is thrown away from where it lands
  const direction = heroNear(game, x).x >= x ? 1 : -1;
  const shot = { kind: 'boulder', side: 'enemy', x, y, direction, damage, hitTargets: new Set() };

  hitArea(game, {
    shot,
    area: { x: x - SACK_REACH, y: y - 16, width: SACK_REACH * 2, height: 16 },
    hit: HIT,
  });
  shake(game, 2, 8);
  addDust(game, { x, y, count: 6 });
  strikeDeck(game, ride, { x, by: 4 });
  game.io.sfx('land', false, { x });
}

export function stepSack(game, ride) {
  const { sack } = ride;
  if (!sack) {
    return;
  }

  if (sack.time === undefined) {
    if (!stillFighting(ride) && rideProgress(ride) >= sack.at) {
      letGo(game, ride);
    }

    return;
  }

  sack.time++;
  if (sack.time === SACK.warn + SACK.fall) {
    strike(game, ride);
  }
}
