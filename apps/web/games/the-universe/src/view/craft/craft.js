import { Clay } from '../sculpt/clay.js';
import { shadeFolds } from '../sculpt/shade.js';
import { sculptCockpit } from './cockpit.js';
import { sculptEngines } from './engines.js';
import { sculptFin } from './fin.js';
import { CORE, sculptGear } from './gear.js';
import { sculptHull } from './hull.js';
import { sculptLightRing } from './light-ring.js';
import { sculptShoulder } from './shoulder.js';
import { sculptSpine } from './spine.js';
import { sculptWing } from './wing.js';
import { sculptPod } from './wing-pod.js';

export const PARTS = { body: 0, gear: 1, ring: 2 };

const BLOCKS = [
  { at: [0, 0.3, 2.5], size: 1.1 },
  { at: [0, 0.6, -0.5], size: 1.4 },
  { at: [0, 0.6, -3.2], size: 1.4 },
  ...[-1, 1].flatMap((side) => [
    { at: [side * 2.05, -0.1, -0.6], size: 0.8 },
    { at: [side * 2.05, -0.1, -3], size: 0.8 },
    { at: [side * 1.62, -0.86, -5], size: 0.8 },
  ]),
];

// the ship is sculpted round its middle, but it stands on the ground
function raise({ pos, piv }, height) {
  for (let i = 1; i < pos.length; i += 3) {
    pos[i] += height;
    piv[i] += height;
  }
}

export function sculptCraft() {
  const clay = new Clay();

  sculptHull(clay);
  sculptSpine(clay);
  sculptCockpit(clay);
  sculptEngines(clay);

  for (const side of [-1, 1]) {
    sculptShoulder(clay, side);
    sculptWing(clay, side);
    sculptPod(clay, side);
    sculptFin(clay, side);
  }

  sculptGear(clay, PARTS.gear);
  sculptLightRing(clay, PARTS.ring);

  shadeFolds(clay.mesh, BLOCKS);
  raise(clay.mesh, CORE);

  return clay.mesh;
}
