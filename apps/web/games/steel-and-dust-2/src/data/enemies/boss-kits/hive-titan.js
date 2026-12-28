// the Hive Titan never walks: it is always in a move of its own (sim/bosses/hive-titan/), one after another, each
// kind once before any comes again
export const HIVE_TITAN_KIT = {
  movement: 'colossus',
  greeting: 'hiveTitanRise',
  close: { range: 0, moves: ['hiveTitanPalm'] },
  skills: [
    { move: 'hiveTitanPalm', range: [0, 400], chance: 1, cooldown: 0 },
    { move: 'hiveTitanSweep', range: [0, 400], chance: 1, cooldown: 0 },
    { move: 'hiveTitanStones', range: [0, 400], chance: 1, cooldown: 0 },
    { move: 'hiveTitanClap', range: [0, 400], chance: 1, cooldown: 0 },
    { move: 'hiveTitanBreath', range: [0, 400], chance: 1, cooldown: 0 },
  ],
  ultimate: { move: 'hiveTitanLastRing', below: 0.35, every: 1800 },
  phaseTwo: {
    below: 0.5,
    pace: 1.18,
    cooldown: 0.8,
    swaps: {
      hiveTitanPalm: 'hiveTitanTwoPalms',
      hiveTitanSweep: 'hiveTitanSweepAndPalm',
      hiveTitanStones: 'hiveTitanDuskSweep',
    },
    opener: 'hiveTitanWrath',
  },
};
