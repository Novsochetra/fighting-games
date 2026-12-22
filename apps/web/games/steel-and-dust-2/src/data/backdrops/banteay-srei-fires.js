import { COURT_GLOW } from './banteay-srei-lights.js';

export const COURT_BLAZE = [
  {
    kind: 'ash',
    color: 'embers',
    plane: 'front',
    count: 44,
    drift: 1.4,
    wind: -0.4,
    top: 70,
    bottom: 200,
  },
  { kind: 'ash', plane: 'back', count: 36, drift: 0.9, wind: -0.25 },
];

export const COURT_DAYBREAK = {
  plate: { name: 'back-sunrise', parallax: 0.03 },
  grade: { multiply: ['sunrise', 0.03], lift: ['court', 0.1], sun: ['sunRim', 0.26] },
  fade: 180,
  douse: { pieces: ['basket'], out: 'basket-out', stagger: 45 },
  quench: [COURT_GLOW, 'embers'],
  thin: ['court-smoke'],
};

export const BASKET_SMOKE = {
  kind: 'smoke',
  plane: 'back',
  emitters: [
    { x: 37, y: 138 },
    { x: 251, y: 138 },
  ],
  tileWidth: 4000,
  drift: 1,
  lean: -0.3,
};

const flames = (size, emitters) => ({
  kind: 'flames',
  plane: 'front',
  drift: 1,
  size,
  round: true,
  emitters: emitters.map(([x, y]) => ({ x, y })),
});

// the gallery's fire comes up through the two holes burnt in its roof, burns on the hall's floor
// under the first and licks along its eaves
export const ROOF_FIRE = [
  flames(10, [
    [420, 124],
    [484, 124],
    [420, 184],
  ]),
  flames(5, [
    [388, 113],
    [456, 113],
    [540, 113],
  ]),
];
