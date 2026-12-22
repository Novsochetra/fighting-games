import { STUFF } from '../materials.js';
import { shardBand, spread } from './frozen-ice.js';

const GATE_STEPS = 17;

// From the hole outward: how far toward the brow, and how far the face bulges there.
const FACE = [
  [0, 0.8],
  [0.26, 1.08],
  [0.62, 1],
  [1, 0.78],
];

// Old ice shows deep blue round the hole; toward the brow it is paler, and the hole itself is blue.
const SKINS = [
  STUFF.iceDeep,
  STUFF.ice,
  STUFF.snow,
  STUFF.snow,
  STUFF.snow,
  STUFF.ice,
  STUFF.iceDeep,
  STUFF.iceDeep,
];

const angleAt = (step) => (step / GATE_STEPS) * Math.PI;

function sliceAt(random, step, { hole, brow, deep }) {
  const angle = angleAt(step);
  const outX = -Math.cos(angle);
  const outY = Math.sin(angle);
  const square = 1 / Math.max(Math.abs(outX), outY, 0.76);
  const inner = [outX * hole[0], outY * hole[1]];
  const outer = [outX * brow[0] * square, outY * brow[1] * square];

  const corner = (share, depth) => [
    inner[0] + (outer[0] - inner[0]) * share + spread(random, 0.035),
    inner[1] + (outer[1] - inner[1]) * share + spread(random, 0.045) * outY - 0.12,
    depth * deep * (1 + spread(random, 0.16)),
  ];

  return [
    ...FACE.map(([share, bulge]) => corner(share, bulge)),
    ...[...FACE].reverse().map(([share, bulge]) => corner(share, -bulge)),
  ];
}

export function addGate(mesh, random, shape) {
  const slices = Array.from({ length: GATE_STEPS + 1 }, (_, step) => sliceAt(random, step, shape));

  slices
    .slice(1)
    .forEach((slice, step) =>
      shardBand(mesh, random, [slices[step], slice], (side) => SKINS[side]),
    );

  return slices.map((slice) => slice[0]);
}
