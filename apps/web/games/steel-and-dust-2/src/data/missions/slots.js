// a saved run holds its mission's slot, and the boss's health and the loot go by it, so a mission
// taken out leaves its slot empty and those behind it keep theirs (19 was the first Banteay Srei)
const EMPTY_SLOTS = [19];

export function slotOf(index) {
  return EMPTY_SLOTS.reduce((slot, empty) => (slot >= empty ? slot + 1 : slot), index);
}

export function indexOfSlot(slot) {
  return EMPTY_SLOTS.includes(slot)
    ? null
    : slot - EMPTY_SLOTS.filter((empty) => empty < slot).length;
}
