import { inOrder, playing } from './neak-pean-dress-make.js';

const BEAT = [0, 1, 2, 3, 4, 5, 6, 7];

export const NEAK_PEAN_EGRETS = {
  // the egret that sits on a cover of the road, and is off before the raider under it leaps
  egret: inOrder('egret-tell', [0, 1, 2], 40),
  // long enough to reach the side of the screen at the pace of its tell
  'egret-flight': inOrder('egret-flight', Array.from({ length: 9 }, () => BEAT).flat(), 4),
  // one standing about the road, looking round and fishing, which takes off as a hero comes near
  ...playing('egret-bolting', 12, 4, {
    bolts: {
      rests: 3,
      restPeriod: 95,
      near: 80,
      wings: BEAT.length,
      rise: 0.9,
      speed: 1.4,
      ceiling: 56,
    },
  }),
};
