import { ordered } from './beng-mealea-frames.js';

export const playing = (name, order) => ordered(`dress/${name}`, order);
export const framed = (name, order, rest) => {
  const frames = playing(`crossing-${name}`, order);

  return { file: frames[0], frames, ...rest };
};

// a small white egret stands about, looks up, preens, and is off as the raft comes near: `near` is how
// close it lets the raft come, `alert` how it stands and looks before it crouches and leaps, `rise` how
// steeply it goes, `wings` which beat of them it is on. It is whole till the screen's edge has it (`ticks`).
// The painted flight looks right, so one that stands looking left turns as it leaps
const LOOKS = {
  right: { sheet: 'egret', still: '00102200' },
  left: { sheet: 'egret-left', still: '02001020' },
};
const egret = (looks, { near, rise, speed, alert, wings }) => {
  const { sheet, still } = LOOKS[looks];
  const rests = playing(sheet, still);

  return {
    file: rests[0],
    frames: [...rests, ...playing(sheet, `${alert}2`), ...playing('egret', `3${wings}`)],
    period: 7,
    sink: 1,
    bolts: { rests: rests.length, restPeriod: 30, wings: 4, near, speed, rise, ticks: 330 },
  };
};

// no two of them ever go on one beat, climb or pace, even when all of them are startled at once
const FLOCK = {
  'crossing-roost-left-second': egret('left', {
    ...{ near: 160, rise: 0.3, speed: 2 },
    ...{ alert: '0011', wings: '6745' },
  }),
  'crossing-roost-right-last': egret('right', {
    ...{ near: 150, rise: 2, speed: 1.5 },
    ...{ alert: '01111011', wings: '5674' },
  }),
};

// she grazes on what grows between two stones of the old road, and as the raft comes by she lifts her head and
// looks after it: a bird that takes off, but stays (`ticks` without end, no `speed`)
const GRAZES = '000102000345000120';
const LOOKS_UP = '6667666866696667';
const BUFFALO = {
  ...{ file: 'dress/buffalo-0', frames: playing('buffalo', GRAZES + LOOKS_UP) },
  ...{ period: 14, sink: 3 },
  bolts: {
    rests: GRAZES.length,
    restPeriod: 17,
    wings: LOOKS_UP.length,
    near: 150,
    speed: 0,
    rise: 0,
    ticks: Infinity,
    turns: false,
  },
};

export const CROSSING_BEASTS = {
  ...FLOCK,
  'crossing-kingfisher': {
    ...{ file: 'dress/kingfisher-0', frames: playing('kingfisher', '000010000200001100') },
    ...{ period: 24, sink: 1 },
  },
  'crossing-egret-rider': egret('right', {
    near: 172,
    rise: 0.35,
    speed: 2.2,
    alert: '1',
    wings: '4567',
  }),
  'crossing-buffalo': BUFFALO,
  'crossing-terrapin': { file: 'dress/terrapin-0', sink: 1 },
};
