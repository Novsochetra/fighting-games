// the lake's carp that leap beside the raft as it climbs, out of the way of what comes up behind them:
// one timed leap for every old offering they knock aboard (`gifts` of the Conduit's exit), from the side
// of the raft the well leaves open to them
import { CONDUIT_EXIT } from '../missions/specs/25-neak-pean-exits.js';

const LOOKS = [0, 1, 2, 3, 4, 5, 6, 7];
const PICTURE = 64;
// one of the False Naga's drones gives nothing: it goes by as they leave the one side of the well for
// the other (np_false_naga_well.py)
const DRONE = { from: 'right', folder: 'ride/np-drone-back', start: 200 };
// the raft's two sides on the island's screen, and how close a leap comes to them
const SIDES = { left: 24, right: 120 };
const CLEAR = 4;
// ticks each of its looks shows, and from its first splash to the gift
const EVERY = 5;
export const THROWS_AT = 12;

const leftOf = (from) => (from === 'left' ? SIDES.left - CLEAR - PICTURE : SIDES.right + CLEAR);

const leapOf = ({ folder, from, start }, water) => ({
  name: `${folder}-7`,
  frames: LOOKS.map((look) => `${folder}-${look}`),
  period: EVERY,
  x: leftOf(from),
  drifts: 1,
  ticks: [start, start + LOOKS.length * EVERY],
  ...water,
});

// `water` is how a layer keeps level with the well's water (neak-pean-well.js), by the line of a carp's
// pictures and of the drone's
export const leaps = (carpWater, droneWater) => [
  ...CONDUIT_EXIT.gifts.map(({ at, from }) =>
    leapOf(
      {
        folder: from === 'left' ? 'ride/np-carp' : 'ride/np-carp-back',
        from,
        start: at - THROWS_AT,
      },
      carpWater,
    ),
  ),
  leapOf(DRONE, droneWater),
];
