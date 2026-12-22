import { banks } from './banks.js';
import { greatTemple } from './great.js';
import { life } from './life.js';
import { withSolids } from './solids.js';
import { smallTemples } from './temples.js';

export const props = (land) => [
  ...[...greatTemple(), ...smallTemples(land)].map(withSolids),
  ...banks(),
  ...life(land),
];
