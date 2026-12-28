import { gridOf } from './27-banteay-chhmar-grid.js';

const { at } = gridOf(4);

const alive = (offset, name, ...where) => [
  [offset, name, ...where],
  [offset, `${name}-live`, ...where],
];

const BANK = [
  [at(-9), 'br-marigold-pot', 'top'],
  [at(-7), 'br-shrine', 'top'],
  [at(-6) + 14, 'br-boy-bowl', 'top'],
  [at(-3), 'br-tree', 'behind', 40],
  [at(-1) + 8, 'br-tuft', 'top'],
  [at(-10) + 4, 'br-tuft-low', 'top'],
  [at(1), 'br-jar-lidded', 'top'],
  ...alive(at(7) + 8, 'bz-outlet', 'behind', -64),
  [at(5) + 14, 'br-roots-short', 'hang'],
  [at(5), 'br-tuft'],
  [at(8), 'br-tuft-low'],
  [at(9), 'br-marigolds'],
  [at(12) + 6, 'br-tuft-low'],
];

const BED = [
  ...alive(at(15) + 2, 'bz-prow', 'behind'),
  [at(14), 'br-cracks-wide'],
  [at(15) + 6, 'br-shells'],
  [at(20) + 8, 'br-pebbles-few'],
  [at(24), 'br-lotus-dry'],
  [at(26) + 10, 'br-tuft-green'],
  ...alive(at(30) + 8, 'bz-culvert', 'behind', 0),
];

const VILLAGE = [
  [at(31), 'br-house', 'behind', 40],
  [at(28) + 6, 'br-basket-stack', 'behind', 56],
  [at(34), 'br-grandmother', 'behind'],
  ...alive(at(37) + 8, 'bz-store', 'behind', -56),
  [at(36), 'br-mortar'],
  [at(39), 'br-winnow'],
  [at(38) + 2, 'br-rice-tray'],
  [at(43) + 8, 'bz-dike-arch', 'behind'],
  [at(48) + 6, 'br-girl-points'],
  [at(51), 'bz-buried', 'behind', -64],
  [at(50) + 10, 'br-silk', 'behind', 4],
  [at(53), 'br-house-dark', 'behind', -8],
];

const FORD = [
  [at(54) + 4, 'br-palm-tall', 'behind', -14],
  [at(57), 'br-kitchen', 'behind'],
  [at(58) - 2, 'br-woman-hearth', 'behind'],
  ...alive(at(58) + 8, 'bz-conduit', 'behind', -64),
  [at(57) + 4, 'br-roots-short', 'hang'],
  [at(62) + 14, 'br-tuft'],
  [at(64) + 2, 'br-tuft-green'],
  [at(70) + 4, 'br-tuft-green'],
  [1123, 'bz-tamarind', 24],
];

// `[offset, piece, where]` each: every piece is one of data/backdrops/banteay-chhmar-dress-baray.js or of
// banteay-chhmar-dress-zone-baray.js
export const BARAY_DRESS = [...BANK, ...BED, ...VILLAGE, ...FORD];

// the kitchen's hearth, the one great fire of the morning
export const BARAY_LIGHTS = [
  { kind: 'pool', at: at(56) + 11, rise: 44, size: 'middle', wall: true },
];
