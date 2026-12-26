import { FALSE_NAGA_POINTS } from '../../data/enemies/false-naga-sheet.js';
import { drawnAt } from './false-naga-seat.js';

export function pointOn(boss, { ahead, up }) {
  const { x, y, facing } = drawnAt(boss);

  return { x: Math.round(x + facing * ahead), y: Math.round(y - up) };
}

export const falseNagaPoint = (boss, name) => pointOn(boss, FALSE_NAGA_POINTS[name]);
