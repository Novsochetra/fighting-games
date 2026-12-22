// the wind across the high zones, all of it going right: leaves and white petals or seed, and
// streaks of it behind the fighters
export const wind = ({ leaves, petals, streaks, speed }) => [
  { kind: 'leaves', plane: 'front', count: leaves, drift: 1.2, wind: speed, fleck: true },
  { kind: 'leaves', plane: 'front', count: petals, drift: 1.1, wind: speed * 1.2, color: 'petals' },
  {
    kind: 'gusts',
    color: 'windStreaks',
    plane: 'back',
    count: streaks,
    speed: -speed * 1.6,
    length: 16,
    top: 30,
    bottom: 180,
    drift: 1,
    alpha: 0.55,
  },
];

export const hawk = (x, y, radius) => ({
  kind: 'vultures',
  plane: 'back',
  count: 1,
  x,
  y,
  radius,
  turn: 0.009,
  drift: 0.1,
});

// the Cliff Edge's walk line by offset: the sanctuary's plinth, the dip, the knuckle at the lip's root
export const EDGE_ROAD = [
  [-400, 120],
  [96, 128],
  [104, 136],
  [224, 128],
  [232, 120],
];
