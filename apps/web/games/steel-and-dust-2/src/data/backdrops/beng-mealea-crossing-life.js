import { ordered } from './beng-mealea-frames.js';

const WINGS = ordered('dress/dragonfly', '0123');

// they keep behind the raft: red and as quick, they would be taken for something thrown
export const DRAGONFLIES = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'road',
  trails: [
    { y: 158, from: 60, to: 210, speed: 0.9, every: 420 },
    { y: 166, from: 420, to: 300, speed: 0.7, every: 510, start: 130 },
    { y: 166, from: 580, to: 650, speed: 0.6, every: 460, start: 60 },
  ].map((trail) => ({ ...trail, frames: WINGS, period: 3, solid: true, blend: 'source-over' })),
};

export const LOTUS_PICKER = {
  kind: 'swimmers',
  plane: 'back',
  swimmers: [
    {
      frames: ordered('dress/crossing-rower', '0123'),
      period: 13,
      from: 548,
      to: 612,
      speed: 0.2,
      rest: 120,
      paces: true,
      row: 160,
      parallax: 0.8,
      wake: 12,
    },
  ],
};
