import { EDITABLE_LISTS } from './spec-ops.js';

// the entries of a spec that are not as they were written: each list's entries are matched with
// the original's, like for like, so a deletion or a copy does not mark every entry after it
function editedOf(zone, original, zoneIndex) {
  return EDITABLE_LISTS.flatMap((list) => {
    const left = new Map();
    for (const entry of original?.[list] ?? []) {
      const text = JSON.stringify(entry);
      left.set(text, (left.get(text) ?? 0) + 1);
    }

    return (zone[list] ?? []).flatMap((entry, index) => {
      const text = JSON.stringify(entry);
      const count = left.get(text) ?? 0;
      left.set(text, count - 1);

      return count > 0 ? [] : [`${zoneIndex}/${list}/${index}`];
    });
  });
}

export function editedKeys(original, current) {
  if (original === current) {
    return new Set();
  }

  return new Set(current.zones.flatMap((zone, i) => editedOf(zone, original.zones[i], i)));
}
