// each picture stands on a soft contact shadow, so it sinks as deep as its shadow into the ground
const numbered = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// on shadows 2 rows deep
export const SMALL = [
  ...numbered('moat', 12),
  ...numbered('wall', 9),
  ...numbered('burn', 11),
  ...numbered('terrace', 11),
  ...numbered('offer', 9),
  ...numbered('raid', 12),
  ...numbered('rubble', 10),
  ...numbered('court', 8),
  'gate-east',
  'gate-great',
  'library',
  'raider-gate',
  'raider-gate-open',
  'lamp-shelf',
  'treadwheel',
  'basket-out',
];

// on shadows 3 rows deep
export const COVERS = [
  'hide-straw',
  'hide-cart',
  'hide-boat',
  'hide-guardian',
  'hide-pediment',
  'hide-blocks',
  'hide-siege-cart',
  'hide-crates',
  'hide-shrine',
  'hide-urn',
  'hide-pediment-court',
  'hide-guardian-court',
  'hide-crates-terrace',
];

// no shadow: set into a wall, hanging, in the water or flying
export const FLAT = [
  ...numbered('carved', 6),
  ...numbered('crack', 3),
  ...numbered('vine', 3),
  ...numbered('soot', 3),
  ...numbered('moss', 2),
  ...[48, 72, 96, 120, 144, 168].map((length) => `chain-${length}`),
  'band-lotus',
  'band-rosette',
  'seam-pilaster',
  'false-door',
  'false-window',
  'spout',
  'beam-falling',
  'posts-run',
  'niche',
  'root-hang',
  'nest-root',
  'heron-0',
  'turtle',
  'lotus-bud',
  'lotus-open',
  'lotus-pad-0',
  'lotus-pad-1',
  'cattail',
  'gecko-0',
  'kingfisher-0',
];
