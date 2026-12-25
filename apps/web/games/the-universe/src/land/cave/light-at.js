import { LIGHT_STEP } from './cave-shape.js';
import { CHANNELS } from './light-channels.js';

// rock is dark, so counting its places too would dim the wall beside them
export function lightAt({ index, side, half, light }, spot, out = new Float32Array(CHANNELS)) {
  const base = spot.map((part) => part / LIGHT_STEP - 0.5);
  const low = base.map(Math.floor);
  let sum = 0;
  out.fill(0);

  for (let corner = 0; corner < 8; corner++) {
    const step = [corner & 1, (corner >> 1) & 1, corner >> 2];
    const [i, j, layer] = low.map((part, axis) => part + step[axis] + half);
    const weight = step.reduce((product, on, axis) => {
      const share = base[axis] - low[axis];

      return product * (on ? share : 1 - share);
    }, 1);
    const isInside = Math.min(i, j, layer) >= 0 && Math.max(i, j, layer) < side;
    const node = isInside ? index[(layer * side + j) * side + i] : -1;
    if (node >= 0) {
      sum += weight;
      for (let part = 0; part < CHANNELS; part++) {
        out[part] += weight * light[node * CHANNELS + part];
      }
    }
  }

  return sum > 1e-3 ? out.map((part) => part / sum) : out;
}
