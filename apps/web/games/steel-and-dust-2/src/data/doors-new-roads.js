// the doors of the roads the second game adds, from Phnom Da on, laid out as DOORS says (doors.js)
export const NEW_ROAD_DOORS = {
  // Phnom Da's tower on its hill
  // (concepts/stages/phnom-da/scripts/pd_door.py)
  phnomDaDoor: {
    file: 'phnom-da',
    width: 242,
    // its porch's sill: the road climbs its stair as ground, so the porch is set on the road
    feetY: 228,
    // turned round on the next road it stands on its own base, and the hero comes down that stair
    baseY: 260,
    opening: [70, 156, 89, 227],
    steps: [1, 33],
    // the whole tower, its plinth running on past the screen's edge
    shownPast: 143,
  },
  // Sambor Prei Kuk's gate pavilion on the lions' terrace, the last door of its road
  // (tools/side_doors.py --own)
  samborPreiKukDoor: {
    file: 'sambor-prei-kuk',
    width: 276,
    feetY: 230,
    opening: [97, 87, 118, 167],
    steps: [0, 63],
    // as much of the pavilion as stands clear of the pier that leans before it
    shownPast: 54,
  },
  // Beng Mealea's last standing gate, on the court's right shoulder, the last door of its road
  // (concepts/stages/beng-mealea/scripts/bm_door.py)
  bengMealeaDoor: {
    file: 'beng-mealea',
    width: 264,
    feetY: 276,
    opening: [114, 168, 146, 248],
    steps: [0, 24],
    // its whole gable, and the pillar on the doorway's far side
    shownPast: 54,
    // the gate behind the next road's start is a painting of its own, narrower than this one's mirror
    turned: { opening: [116, 168, 142, 248], steps: [226, 182] },
  },
  // the round hatch of the ship on the lake's floor, seen from the front past the boss's screen: painted one pixel
  // to one of the world's, so each is two by two here. Its leaf's rust hangs under its sill
  tonleSapDoor: {
    file: 'tonle-sap',
    width: 266,
    feetY: 286,
    baseY: 288,
    opening: [70, 132, 150, 276],
    steps: [50, 68],
    turned: { steps: [260, 204] },
    shownPast: 116,
  },
  // Preah Khan's rest house, the last door of its road: its lit room is laid behind its open doorway
  // (concepts/stages/preah-khan-kampong-svay/scripts/pk_court_painted_house.py)
  preahKhanDoor: {
    file: 'preah-khan-painted',
    width: 232,
    // a pixel of the world over its base, whose lit edge is the floor's
    feetY: 230,
    opening: [56, 96, 108, 190],
    steps: [0, 50],
    // whole, to the screen's edge
    shownPast: 124,
  },
  // Neak Pean's gate pavilion at the far end of the island
  // (concepts/stages/neak-pean/scripts/np_door.py)
  neakPeanDoor: {
    file: 'neak-pean',
    width: 272,
    feetY: 206,
    opening: [79, 88, 111, 161],
    steps: [0, 45],
    // as much of the wall as stands before its window
    shownPast: 50,
  },
  // Banteay Srei at dawn: the temple's small rose gate at its end, and the village's thatched gate at
  // its start (concepts/stages/banteay-srei-28/scripts/road_gates.py)
  banteaySreiDawnDoor: {
    file: 'banteay-srei-dawn',
    width: 312,
    feetY: 219,
    opening: [70, 108, 104, 180],
    steps: [0, 39],
    // as much of it as the platform's paved end holds
    shownPast: 48,
  },
  banteaySreiVillageDoor: {
    file: 'banteay-srei-village',
    width: 310,
    feetY: 199,
    opening: [82, 82, 124, 160],
    steps: [0, 39],
    // up to the jar at its wall
    shownPast: 38,
  },
};
