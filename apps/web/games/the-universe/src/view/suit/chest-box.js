import { GRAPHITE, NAVY, SCREEN_BLUE } from '../../art/model-colors.js';
import { board, box, moved, plate, round } from '../sculpt/plates.js';

const CHEST_BOX = [
  [0.084, -0.058],
  [0.132, -0.012],
  [0.132, 0.018],
  [0.096, 0.058],
  [-0.096, 0.058],
  [-0.132, 0.018],
  [-0.132, -0.012],
  [-0.084, -0.058],
];

export function sculptChestBox(clay) {
  const chest = board({ at: [0, 1.212, 0.135], facing: [0, 0.06, 1] });

  clay.paint('paint', NAVY);
  plate(clay, chest, moved(box(0.1, 0.05, 0.012), 0, -0.07), { depth: 0.045, bevel: 0.008 });
  clay.paint('cloth');
  plate(clay, chest, CHEST_BOX, { depth: 0.062, bevel: 0.014 });
  clay.paint('paint', GRAPHITE);
  plate(clay, chest, moved(box(0.12, 0.056, 0.007), 0, 0.006), { depth: 0.066, bevel: 0.003 });
  clay.paint('paint', NAVY);
  plate(clay, chest, moved(box(0.11, 0.046, 0.005), 0, 0.006), { depth: 0.069, bevel: 0.002 });
  clay.paint('lamp', SCREEN_BLUE);

  for (const height of [-0.004, 0.015]) {
    plate(clay, chest, moved(box(0.04, 0.008, 0.002), 0.024, height), {
      depth: 0.071,
      bevel: 0.001,
    });
  }

  for (const side of [-1, 1]) {
    sculptClasp(clay, board({ at: [side * 0.13, 1.172, 0.136], facing: [side * 0.35, 0, 1] }));
  }
}

function sculptClasp(clay, place) {
  clay.paint('stripe');
  plate(clay, place, round(0.039, 6), { depth: 0.052, bevel: 0.01 });
  clay.paint('paint', NAVY);
  plate(clay, place, round(0.015, 6), { depth: 0.064, bevel: 0.003 });
  clay.paint('cloth');
  plate(clay, place, round(0.008, 6), { depth: 0.068, bevel: 0.002 });
}
