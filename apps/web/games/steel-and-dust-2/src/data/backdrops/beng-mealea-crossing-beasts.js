import { ordered } from './beng-mealea-frames.js';

export const playing = (name, order) => ordered(`dress/${name}`, order);
export const framed = (name, order, rest) => {
  const frames = playing(`crossing-${name}`, order);

  return { file: frames[0], frames, ...rest };
};

// a small white egret stands about, looks up, preens, and is off as the raft comes near: `near` is how
// close it lets the raft come, `alert` how it stands and looks before it crouches and leaps, `rise` how
// steeply it goes, `wings` which beat of them it is on. It is whole till the screen's edge has it (`ticks`). The painted flight looks right, so one that
// stands looking left turns as it leaps
const LOOKS = {
  right: { sheet: 'crossing-egret', still: '00103200' },
  left: { sheet: 'crossing-egret-left', still: '02001030' },
};
const egret = (looks, { near, rise, speed, alert, wings }) => {
  const { sheet, still } = LOOKS[looks];
  const rests = playing(sheet, still);

  return {
    file: rests[0],
    frames: [...rests, ...playing(sheet, `${alert}4`), ...playing('crossing-egret', `5${wings}`)],
    period: 7,
    sink: 1,
    bolts: { rests: rests.length, restPeriod: 30, wings: 4, near, speed, rise, ticks: 330 },
  };
};

// no two of them ever go on one beat, climb or pace, even when all of them are startled at once
const FLOCK = {
  'crossing-roost-left-second': egret('left', {
    ...{ near: 160, rise: 0.3, speed: 2 },
    ...{ alert: '0011', wings: '8967' },
  }),
  'crossing-roost-right-last': egret('right', {
    ...{ near: 150, rise: 2, speed: 1.5 },
    ...{ alert: '01111011', wings: '7896' },
  }),
};

// she lies between two stones of the old road, and as the raft comes by on this side of her she lets
// herself down a hand's breadth, blows, and comes up again: a bird that takes off, but stays (`ticks`
// without end, no `speed`), so what follows her dip, for good, is her lying there as before
// lying there she breathes, flicks an ear, and now and then dips her muzzle
const LYING = [0, 1, 2, 0, 3, 1, 0, 12, 13, 14, 15, 0, 4, 2, 5, 3, 0, 1];
const DIPS = [6, 7, 8, 9, 10, 11];
const LIES_ON = LYING.flatMap((mood) => [mood, mood]);
const BUFFALO = framed('buffalo', [...LYING, ...DIPS, ...LIES_ON], {
  period: 14,
  sink: 13,
  bolts: {
    rests: LYING.length,
    restPeriod: 17,
    wings: LIES_ON.length,
    near: 150,
    speed: 0,
    rise: 0,
    ticks: Infinity,
    turns: false,
  },
});

// out of the water in the sun, its neck out: it looks up, blinks, and has its head in while the raft is by
const TERRAPIN = framed('terrapin', '00001000020000103333', {
  period: 26,
  stirs: { frames: 4, period: 9 },
});

export const CROSSING_BEASTS = {
  ...FLOCK,
  'crossing-kingfisher': framed('kingfisher', '000010000200001100', { period: 24, sink: 1 }),
  'crossing-egret-rider': egret('right', {
    near: 172,
    rise: 0.35,
    speed: 2.2,
    alert: '1',
    wings: '6789',
  }),
  'crossing-buffalo': BUFFALO,
  'crossing-terrapin': TERRAPIN,
};
