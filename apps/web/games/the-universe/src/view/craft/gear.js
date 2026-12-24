import { GRAPHITE, NAVY, RUBBER } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';

export const CORE = 2.7;

export const LEGS = [
  [0, 4.2],
  [-2.05, -2.4],
  [2.05, -2.4],
];

function sculptLeg(clay, [x, along], part) {
  const ground = -CORE;
  const top = [x * 0.85, -0.55, along];
  const knee = [x * 0.98, -1.5, along + 0.12];
  const foot = [x, ground + 0.25, along];

  clay.hold(part, { pivot: [x * 0.85, -0.75, along] });
  clay.paint('paint', NAVY);
  clay.tube([top, knee], [0.24, 0.2], 10);
  clay.paint('paint', GRAPHITE);
  clay.tube([knee, foot], [0.13, 0.11], 10);
  clay.paint('paint', RUBBER);
  clay.tube(
    [
      [x * 0.85, -0.7, along - 0.75],
      [x * 0.99, -1.75, along - 0.02],
    ],
    [0.08, 0.07],
    8,
  );
  plate(
    clay,
    board({ at: [x, ground + 0.085, along], facing: [0, 1, 0], up: [0, 0, 1] }),
    box(0.86, 1.1, 0.24),
    { depth: 0.2, bevel: 0.1 },
  );
}

export function sculptGear(clay, part) {
  LEGS.forEach((leg) => sculptLeg(clay, leg, part));
}
