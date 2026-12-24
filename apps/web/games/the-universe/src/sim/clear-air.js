import { clamp, smooth } from './core.js';

const THICK_AIR = [4, 12];

export const murkOf = ({ fog, dust, rain, storm }) =>
  clamp(fog * 1.4 + dust * 1.3 + rain * 0.35 + storm * 0.4);

// a small planet has so little ground in sight that true air over it reads as fog, so the air near the
// eye is thinned; a planet under a crushing sky keeps its murk
export const clearness = ({ press }, murk) => (1 - 0.8 * smooth(...THICK_AIR, press)) * (1 - murk);
