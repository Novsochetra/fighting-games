import { KINDS } from './object-kinds.js';

// the things a mission's scene shows that its zones' lists place, each with the box the game draws
// it in and the picture that box shows (`mask`), so a click lands on what is drawn there and not on
// the air around it; `layer` is the order the game draws them in, the highest on top
export const LAYERS = {
  walls: 0,
  behind: 1,
  deck: 2,
  dress: 3,
  live: 4,
  art: 5,
  breakable: 6,
  fence: 7,
  topple: 8,
};

export const refOf = (zone, list, index) => ({ zone, list, index });

export function thing(spec, ref, { box, mask = null, layer }) {
  const entry = spec.zones[ref.zone][ref.list][ref.index];

  return {
    key: `${ref.zone}/${ref.list}/${ref.index}`,
    ref,
    entry,
    name: KINDS[ref.list].name(entry),
    box,
    mask,
    layer,
  };
}

// the entries of a list each zone writes, laid out one zone after another, back to their zones
export function byZone(spec, list, laid) {
  let index = 0;

  return spec.zones.flatMap((zone, zoneIndex) =>
    (zone[list] ?? []).map((_, i) => ({ ref: refOf(zoneIndex, list, i), laid: laid[index++] })),
  );
}
