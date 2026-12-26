import { FX_COLORS } from '../../art/fx-colors.js';
import { randomBetween } from '../../lib/math.js';
import { shake } from '../fx/camera-fx.js';
import { rideProgress } from './ride-motion.js';
import { strikeDeck } from './ride-swing.js';

// the last ticks before the winch slips, in which its rope trembles harder and harder
export const STRAINS = 36;
// how high over the deck the screen ends, where the grit comes from
const OVERHEAD = 132;
const GRIT = 7;

// raiders who leap aboard jam the winch (`jams`: { every, slips, until }): every `every` ticks it
// slips for `slips` of them and is caught with a jolt, no further down than that fight's `until`, a
// share of the way
const isDown = ({ fights, jams: { until } }, progress) =>
  progress >= until[Math.max(0, until.length - 1 - fights.length)];

function dropGrit(game, ride) {
  const { x, width } = ride.carrier;
  for (let i = 0; i < GRIT; i++) {
    game.particles.push({
      kind: 'chunk',
      x: x + randomBetween(4, width - 4),
      y: ride.to.floor - OVERHEAD - randomBetween(0, 24),
      vx: randomBetween(-0.3, 0.3),
      vy: randomBetween(0.5, 2),
      life: 50,
      maxLife: 50,
      color: i % 2 ? FX_COLORS.reliefStone : FX_COLORS.reliefShade,
    });
  }
}

function catchDeck(game, ride) {
  const { x, width } = ride.carrier;
  const end = ride.jam.time % 2 ? 0.2 : 0.8;
  strikeDeck(game, ride, { x: x + width * end, by: 3 });
  shake(game, 2, 9);
  dropGrit(game, ride);
  game.io.sfx('heavy');
}

// steps a winch that is jammed, and tells whether it slips on this tick
export function stepJam(game, ride) {
  if (!ride.jams) {
    return false;
  }

  const { every } = ride.jams;
  ride.jam ??= { time: 0 };
  ride.jam.time++;
  const beat = ride.jam.time % every;
  if (beat === every - STRAINS) {
    game.io.sfx('creak');
  }

  if (ride.jam.time < every) {
    return false;
  }

  const { slips } = ride.jams;
  if (beat === slips) {
    catchDeck(game, ride);
  }

  return beat < slips && !isDown(ride, rideProgress(ride));
}

export function freeWinch(ride) {
  ride.jam = null;
}

// how near the rope is to slipping, from 0 to 1
export function strainOf({ jams, jam }) {
  if (!jams || !jam) {
    return 0;
  }

  const left = jams.every - (jam.time % jams.every);

  return Math.max(0, 1 - left / STRAINS);
}
