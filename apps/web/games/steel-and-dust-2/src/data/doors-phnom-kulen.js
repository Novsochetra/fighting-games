// Phnom Kulen opens on the pickers' thatched house (turned round, `phnomKulenEntryDoorOut`) and ends at the
// small brick shrine on the crown's rim, laid out as DOORS says (doors.js); cut by
// concepts/stages/phnom-kulen-2/scripts/pk_gate_pieces.py
export const PHNOM_KULEN_DOORS = {
  phnomKulenEntryDoor: {
    file: 'phnom-kulen-in',
    width: 268,
    feetY: 185,
    opening: [60, 76, 108, 153],
    steps: [0, 33],
    // up to the window's far side
    shownPast: 110,
  },
  phnomKulenDoor: {
    file: 'phnom-kulen',
    width: 276,
    feetY: 189,
    opening: [91, 78, 116, 151],
    steps: [0, 44],
    shownPast: 112,
  },
};
