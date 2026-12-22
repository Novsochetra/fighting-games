// the floor of the Fig Ruin gives way (rows are the shaft's own, whose first lies 48 under the walk line)
const WALK = -48;

// the paving over the cellar in the pieces it breaks into, `x` from the middle of the exit and `rise`
// over the walk line: when in the brace each starts to go, how many rows and how far
// it tilts, and how fast it falls after that
export const FIG_FLOOR = {
  pieces: [
    { name: 'fall-floor-0', x: -41, rise: 2, from: 0.42, sinks: 5, tilt: 2, falls: 0.8 },
    { name: 'fall-floor-1', x: -27, rise: 3, from: 0.6, sinks: 3, tilt: -1, falls: 1.15 },
    { name: 'fall-floor-2', x: -7, rise: 2, from: 0.2, sinks: 7, tilt: 1, falls: 1 },
    { name: 'fall-floor-3', x: 4, rise: 3, from: 0.5, sinks: 4, tilt: -2, falls: 1.3 },
    { name: 'fall-floor-4', x: 19, rise: 3, from: 0.34, sinks: 6, tilt: -3, falls: 0.7 },
  ],
  puffs: [0, 1, 2, 3, 4].map((step) => `fall-puff-${step}`),
};

const onShaft = (effect) => ({ ...effect, plane: 'front', layer: 'fall-shaft' });

// the day comes in with the hole and is all there ten ticks later
const day = (alpha, during) =>
  onShaft({
    kind: 'lightSprites',
    during,
    lights: [{ name: 'fi-fall-beam', x: 292, y: WALK, alpha, flicker: 0.06 }],
  });

// the dust rolls out both ways along the floor from the hole's two lips
const RING_HIGH = 34;
const ring = (sprite, during) =>
  onShaft({
    ...{ kind: 'seaStrip', color: 'mote', sprite, during, drift: 0, alpha: 0.9 },
    ...{ from: 128, to: 344, surface: WALK - RING_HIGH + 2 },
  });

export const FIG_FALL_AIR = [
  day(0.12, [0.0005, 0.012]),
  day(0.24, [0.012, 0.04]),
  day(0.36, [0.04, 0.72]),
  ring('fi-ring-0', [0.0005, 0.008]),
  ring('fi-ring-1', [0.008, 0.026]),
  ring('fi-ring-2', [0.026, 0.056]),
  ring('fi-ring-3', [0.056, 0.092]),
  ring('fi-ring-4', [0.092, 0.13]),
];

const TURNS = [0, 1, 2, 3, 4, 5, 6, 7];

// pieces of the paving that go down with him, a little slower or faster than he does, each turning at a
// pace of its own
const chunk = (name, { back = false, ...place }) => {
  const turns = back ? [...TURNS].reverse() : TURNS;
  const frames = turns.map((turn) => `fall-chunk-${name}-${turn}`);

  return { name: frames[0], frames, front: true, fade: [0, 0.004, 0.84, 0.94], ...place };
};

export const FIG_FALL_CHUNKS = [
  chunk('a', { x: 166, from: -58, parallax: 0.12, period: 9 }),
  chunk('b', { x: 268, from: -74, parallax: -0.05, period: 5, back: true }),
  chunk('c', { x: 284, from: -30, parallax: 0.2, period: 7 }),
  chunk('b', { x: 138, from: 18, parallax: 0.26, period: 6 }),
];
