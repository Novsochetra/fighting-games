import { playing, playingFx } from './phnom-da-ride-layers.js';

// the flood lies 24 rows under the deck when he boards, on the screen's row 144; it keeps under it as
// the deck comes down to the row it rides at (at SETTLED, a share of the ride), climbs the shaft with
// it, and is left behind from LEAVES on: one strip, laid three times
const START = 144;
export const UNDER = 176;
const SETTLED = 0.055;
// it comes in over the cave's own water, so nothing on it is there at once
const CLOSED = 0.02;
const LEAVES = 0.5;
// as the cave goes out of sight under it, what breaks in through the drain turns the dark lake into
// the hill's own ochre flood, before the raiders come up out of it
const TURNS = [0.1, 0.2];

const topFrom = (row, { height, line }) => -(row - line + height);

const kept = ({ height, line, ...piece }, fade) => ({
  ...piece,
  from: topFrom(UNDER, { height, line }),
  parallax: 0,
  fade,
});

const boarded = ({ height, line, ...piece }, travel) => ({
  ...piece,
  from: topFrom(START, { height, line }),
  parallax: (UNDER - START) / (SETTLED * travel),
  fade: [0, CLOSED, SETTLED, SETTLED],
});

const leftBehind = ({ height, line, ...piece }, travel) => ({
  ...piece,
  from: Math.round(LEAVES * travel) + topFrom(UNDER, { height, line }),
  parallax: 1,
  fade: [LEAVES, LEAVES, 2, 3],
});

const FLOOD = { front: true, x: -408, width: 1024, drifts: 1, height: 104, line: 8 };
const LAKE = { ...playingFx('flood', 13), ...FLOOD };
const SILT = { ...playing('hoist-silt', 13), ...FLOOD };

// the raiders' things swept out of the cave, the foam round the pier, the lamp's light: its first
// column stands 20 left of the screen as the hoist sets off
const ADRIFT = {
  ...playing('cave-adrift', 11),
  front: true,
  x: -208,
  drifts: 1,
  height: 84,
  line: 22,
};

export const hoistFlood = (travel) => [
  boarded(LAKE, travel),
  kept(LAKE, [SETTLED, SETTLED, TURNS[1], TURNS[1]]),
  kept(SILT, [...TURNS, LEAVES, LEAVES]),
  leftBehind(SILT, travel),
  boarded(ADRIFT, travel),
  kept(ADRIFT, [SETTLED, SETTLED, LEAVES, LEAVES]),
  leftBehind(ADRIFT, travel),
];
