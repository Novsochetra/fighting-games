// rows are screen rows: the sea's surface is 196, a deck at rise 0 is 184
const WATERLINE = 196;

const glowStrip = (sprite, [from, to], { surface, alpha, drift }) => ({
  kind: 'seaStrip',
  plane: 'front',
  sprite,
  from,
  to,
  surface,
  alpha,
  drift,
});

export const seaGlow = (from, to, strength = 1) => [
  glowStrip('glow-surf', [from, to], {
    surface: WATERLINE - 2,
    alpha: 0.55 * strength,
    drift: 0.25,
  }),
  glowStrip('glow-specks', [from, to], {
    surface: WATERLINE + 2,
    alpha: 0.3 * strength,
    drift: 0.05,
  }),
];

export const sprite = (name, [x, y], alpha, flicker = 0.12) => ({ name, x, y, alpha, flicker });

const pileRings = (xs) =>
  xs.map((x, i) => ({
    ...sprite(i % 2 ? 'ring-soft' : 'ring-thin', [x, WATERLINE - 4], 0.9),
    pulse: 110 + (i % 3) * 23,
  }));
const reflections = (xs) => xs.map((x) => sprite('reflect-long', [x, WATERLINE + 1], 0.6, 0.35));

export const lights = (list, plane = 'front') => ({ kind: 'lightSprites', plane, lights: list });

export const glowSteps = (spans) => ({
  kind: 'glowSteps',
  plane: 'front',
  spans,
  frames: [0, 1, 2, 3, 4, 5, 6].map((frame) => `step-${frame}`),
  lift: 4,
  alpha: 0.9,
});

export const farBeam = (x, y, alpha) => ({
  kind: 'beamSweep',
  plane: 'back',
  sprite: 'beam-long',
  x,
  y,
  period: 480,
  alpha,
  parallax: 0.12,
});

export const fishTrails = (from, to) => ({
  kind: 'seaTrails',
  plane: 'front',
  trails: [
    { sprite: 'trail-fish', from, to, y: 203, speed: 1.4, every: 420, start: 0, alpha: 0.7 },
    {
      sprite: 'trail-dart',
      from: to,
      to: from,
      y: 208,
      speed: 2,
      every: 560,
      start: 200,
      alpha: 0.6,
    },
  ],
});

export const VILLAGE_GLOW = [
  ...seaGlow(-300, 1460),
  glowSteps([[-300, 1460]]),
  farBeam(353, 38, 0.35),
  fishTrails(-200, 1300),
  lights([
    ...pileRings([
      -260, -200, -140, -80, -20, 40, 100, 160, 200, 320, 380, 440, 500, 560, 620, 690, 750, 820,
      900, 980, 1060, 1120,
    ]),
    ...pileRings([240, 280]),
    ...reflections([-40, 200, 640]),
  ]),
];

export const PIER_GLOW = [
  ...seaGlow(-300, 960),
  glowSteps([[-300, 960]]),
  // out of the lamp room of the far headland's lighthouse (pier-far keeps its tower whole)
  farBeam(352, 23, 0.45),
  lights(
    [
      { ...sprite('moon-trail', [125, 108], 1), pulse: 260, parallax: 0.03 },
      { ...sprite('glow-specks', [190, 120], 0.25), pulse: 260, parallax: 0.03 },
    ],
    'back',
  ),
  fishTrails(-100, 900),
  // the raiders' boats' long wakes, seen before the boats: the boat raid's warning
  {
    kind: 'seaTrails',
    plane: 'front',
    trails: [
      {
        sprite: 'trail-wake',
        from: 900,
        to: 420,
        y: 206,
        speed: 1.4,
        every: 240,
        start: 0,
        alpha: 1,
        // only while the hero walks up to the boat wave (it comes at 590)
        near: [440, 640],
      },
    ],
  },
  lights([
    ...pileRings([-150, -60, 40, 130, 230, 330, 420, 470, 600, 700, 820, 920]),
    ...reflections([572, 836]),
  ]),
  // each lamp's halo round its head and a soft oval of its light on the planks under it, never a
  // box down the deck's face
  lights([
    sprite('halo-amber', [572, 100], 0.8),
    sprite('halo-amber', [836, 98], 0.5),
    sprite('pool-deck', [572, 148], 0.9, 0.15),
    sprite('pool-deck', [836, 148], 0.6, 0.15),
  ]),
];
