import { dove, frog, myna, stalker } from './banteay-chhmar-air-life.js';
import { ducks } from './banteay-chhmar-air-village.js';
import { perched, seq } from './banteay-chhmar-air-make.js';

// `x` is the zone's offset, `foot` the row it stands on
const MYNA_FLIGHT = seq('bz-myna-flight', 8);
const [SITS, PECKS, LOOKS] = seq('bz-myna', 3);

const smallMyna = (x, foot, phase) => {
  const bird = myna(x, foot, phase);

  return {
    ...bird,
    frames: [SITS, SITS, PECKS, SITS, LOOKS, SITS, PECKS, PECKS],
    flees: { ...bird.flees, frames: MYNA_FLIGHT, period: 3 },
  };
};

// on a ridge no hero comes near, so they only sit and bow
const ridgeDove = (x, foot, phase) => {
  const bird = dove(x, foot, phase);

  return { ...bird, flees: { ...bird.flees, near: 40 } };
};

const hen = (kind, x, foot, phase = 0) => {
  const [walks, steps, pecks, lifts] = seq(`bz-hen${kind}`, 4);

  return {
    x,
    foot,
    phase,
    frames: [walks, pecks, lifts, walks, pecks, pecks, walks, steps],
    period: 17,
    flees: { near: 42, frames: [walks, steps], period: 4, vx: 1.5, vy: 0, ticks: 70 },
  };
};

const chicks = (x, foot) => ({ x, foot, frames: seq('bz-chicks', 3), period: 14 });

const [ASLEEP, EAR, HALF, UP] = seq('bz-dog', 4);
const DOZES = [ASLEEP, ASLEEP, ASLEEP, ASLEEP, ASLEEP, EAR, ASLEEP, ASLEEP, ASLEEP];

const dog = (x, foot) => ({
  x,
  foot,
  faces: 'right',
  frames: [...DOZES, HALF, UP, UP, UP, UP, HALF, ...DOZES],
  period: 22,
});

export const BARAY_LIFE = [
  perched([
    smallMyna(120, 136, 3),
    smallMyna(410, 144, 40),
    smallMyna(426, 144, 7),
    smallMyna(1072, 144, 19),
    ridgeDove(608, 80, 11),
    frog(334, 184, 5),
    stalker([366, 438], 196, { sink: 4 }),
    dog(584, 120),
    hen('', 896, 152, 13),
    hen('-grey', 912, 152, 70),
    hen('-cream', 620, 120, 40),
    chicks(884, 152),
  ]),
  // on the stream under the bridge
  ducks([674, 724], [{ behind: 15, sink: 5 }]),
];
