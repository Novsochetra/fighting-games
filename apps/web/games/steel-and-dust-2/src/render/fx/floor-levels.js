import { STEP_UP } from '../../sim/stage/terrain.js';

export function floorLevels(floorAt, { from, to, near }) {
  const levels = [];
  for (let x = from; x < to; x++) {
    const y = floorAt(x);
    const last = levels[levels.length - 1];
    if (last?.to === x && last.y === y) {
      last.to = x + 1;
    } else if (Math.abs(y - near) <= STEP_UP) {
      levels.push({ from: x, to: x + 1, y });
    }
  }

  return levels;
}
