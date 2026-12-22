import { STUFF } from '../models/materials.js';
import { rgb } from './colors.js';

const UNUSED = ['#3a3a48', '#74748a', '#b4b4c4'];

// Three tones (shade, middle, light) for each material a prop may use, in the shader's order.
export function rampsFor(ramps) {
  const ordered = Array.from({ length: STUFF.fall }, () => UNUSED.map(rgb));

  for (const [name, tones] of Object.entries(ramps)) {
    ordered[STUFF[name]] = tones.map(rgb);
  }

  return ordered;
}
