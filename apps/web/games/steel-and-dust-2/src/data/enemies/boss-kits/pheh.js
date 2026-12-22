export const PHEH_KIT = {
  movement: 'duelist',
  close: { range: 48, moves: ['swipe', 'emberCleave'] },
  skills: [
    { move: 'crescentDash', range: [70, 400], chance: 0.045, cooldown: 280 },
    { move: 'crossbowBolt', range: [140, 400], chance: 0.03, cooldown: 300 },
    { move: 'firePot', range: [90, 360], chance: 0.035, cooldown: 260 },
    { move: 'warDrum', range: [60, 400], chance: 0.02, cooldown: 900, alone: true },
  ],
  ultimate: { move: 'ashTempest', below: 0.4, every: 1400 },
  phaseTwo: {
    below: 0.5,
    pace: 1.3,
    cooldown: 0.65,
    opener: 'warDrum',
    chains: { firePot: 3 },
    // the war wagon's crossbow has burnt by half health, so he leaps at the hero instead
    swaps: { crescentDash: 'fireLine', crossbowBolt: 'burningLeap' },
  },
};
