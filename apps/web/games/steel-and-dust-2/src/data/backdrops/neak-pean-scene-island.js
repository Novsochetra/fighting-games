// the False Naga robs the island of its gold (sim/bosses/false-naga-light.js), and the freed water brings
// it back: the lake first, then the stone, then the sky, so many ticks after it
const STONE_LATER = 12;
const SKY_LATER = 28;

// one screen, into whose sky the raft's ride comes up
export const ISLAND_SCENE = {
  plate: { name: 'island-sky', parallax: 0.03, robbed: 'island-sky-robbed', robs: SKY_LATER },
  grade: {
    multiply: ['noon', 0.04],
    // no `sun`: that wash is laid in wide steps, which show on this pale sky; the low sun is added as
    // light (LOW_SUN in neak-pean-air-island-life.js), so the sky stays blue and the shade teal
    phaseTwo: { multiply: ['goldNoon', 0.16], lift: ['goldLift', 0.05] },
  },
  layers: [
    {
      name: 'island-cloudbank',
      robbed: 'island-cloudbank-robbed',
      robs: SKY_LATER,
      parallax: 0.03,
      anchor: 'zone',
      shiftX: -16,
      once: true,
      fade: true,
      sway: { amount: 12, period: 3000 },
    },
    {
      name: 'island-clouds',
      robbed: 'island-clouds-robbed',
      robs: SKY_LATER,
      parallax: 0.05,
      anchor: 'zone',
      drift: 0.03,
      once: true,
      fade: true,
    },
    {
      name: 'island-far',
      robbed: 'island-far-robbed',
      parallax: 0.12,
      anchor: 'zone',
      once: true,
      fade: true,
      ripple: { top: 100, amount: 1, period: 90 },
    },
    {
      name: 'island-temple',
      robbed: 'island-temple-robbed',
      robs: STONE_LATER,
      parallax: 1,
      anchor: 'zone',
      shiftX: -16,
      once: true,
      fade: true,
      ride: false,
      stir: [
        [53, 46, 60, 19],
        [41, 66, 62, 16],
        [199, 38, 30, 22],
        [269, 16, 58, 40],
      ],
    },
  ],
  hitRim: 'struck',
  crowdRim: 'crowd',
  // the lotus and the reeds before the corners stir: neak-pean-air-island-life.js plays them
  fronts: [],
  ambient: [],
};
