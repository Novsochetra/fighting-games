import { TILE } from './tile-cells.js';

const HALF_COLUMN = TILE / 2;

const kitAt = ({ kit, materials }, x) =>
  materials.find(({ from, to }) => x >= from && x < to)?.kit ?? kit;

const isStrip = (kits, name) => Boolean(kits[name]?.shading?.strip);
// a neighbour's kit that failed to load never holds this zone's ground back
const canWear = (kits, name) => isStrip(kits, name) && (kits[name].ready || !kits[name].settled);

// the zones a zone is walked into from and out to; a ride between two is no road
function walkedNeighbours(zones, index) {
  const [before, zone, after] = [zones[index - 1], zones[index], zones[index + 1]];

  return {
    before: before && !before.exit ? before.tiles : null,
    after: after && !zone.exit ? after.tiles : null,
  };
}

// what a strip zone's ground is laid in: its own `materials`, then the kit of the zones beside it,
// each past the line half way to it, so the two meet in the same stones whichever of them is drawn
export function roadMaterials({ zones }, index, { span, kits }) {
  const { tiles } = zones[index];
  if (!isStrip(kits, tiles?.kit)) {
    return tiles?.materials;
  }

  const [start, end] = [span.from, span.to].map((x) => Math.round(x / TILE) * TILE);
  const { before, after } = walkedNeighbours(zones, index);
  const past = [
    before && { from: -Infinity, to: start, kit: kitAt(before, start - HALF_COLUMN) },
    after && { from: end, to: Infinity, kit: kitAt(after, end + HALF_COLUMN) },
  ];

  return [...tiles.materials, ...past.filter((beside) => beside && canWear(kits, beside.kit))];
}
