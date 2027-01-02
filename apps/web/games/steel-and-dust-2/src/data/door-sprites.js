import { DOORS } from './doors.js';

// the way in stands at the start of the road, cut by the road's edge as the way out is by its end
const WAY_IN_FEET_X = 20;
// the doorway's far frame and a strip of the wall beyond it stay on screen, so the black hole still
// reads as a door in a building rather than a gap at the edge
const SHOWN_PAST_DOORWAY = 40;

const screenEdgeOf = ({ width, opening, shownPast = SHOWN_PAST_DOORWAY }) =>
  Math.min(width, opening[2] + shownPast);

function turnedRound({ width, opening: [left, top, right, bottom], steps: [foot, head] }) {
  return {
    opening: [width - right, top, width - left, bottom],
    steps: [width - foot, width - head],
  };
}

function doorPair([kind, door]) {
  const { file, width, feetY, baseY = feetY, opening, steps } = door;
  const [left, , right] = opening;
  const closing = {
    file: `doors/${file}.png`,
    width,
    paintedRight: screenEdgeOf(door),
    feetX: (left + right) / 2,
    feetY,
    doorway: { opening, steps, dark: true },
  };
  const wayIn = {
    ...closing,
    file: `doors/${file}-out.png`,
    feetX: WAY_IN_FEET_X + width - screenEdgeOf(door),
    feetY: baseY,
    doorway: { ...turnedRound(door), ...door.turned, dark: true },
  };

  return [
    [kind, closing],
    [`${kind}Out`, wayIn],
  ];
}

const BY_KIND = Object.fromEntries(Object.entries(DOORS).flatMap(doorPair));

// the gatehouse of the Tonle Sap's village stands at the start of its road alone, painted one pixel to
// one of the world's, so each is two by two here (concepts/stages/tonle-sap-2/gate/scripts/gate.py); the
// screen's edge cuts the back of it, so the house goes on behind the hero
const STILT_GATE_OFF_SCREEN = 96;
const STILT_GATE = {
  file: 'doors/stilt-gate-out.png',
  width: 276,
  paintedRight: 276,
  feetX: WAY_IN_FEET_X + STILT_GATE_OFF_SCREEN,
  feetY: 186,
  doorway: { opening: [186, 78, 208, 152], steps: [276, 242], dark: true },
};

// Ta Prohm's old entrance stands at the start of its road alone, its great face and its door turned
// the way the road goes (concepts/stages/ta-prohm/gate/scripts/gate.py); the screen's edge cuts the back
// of it but not the face, so the temple goes on behind the hero
const FACE_GATE_OFF_SCREEN = 70;
const FACE_GATE = {
  file: 'doors/ta-prohm-gate-out.png',
  width: 242,
  paintedRight: 241,
  feetX: WAY_IN_FEET_X + FACE_GATE_OFF_SCREEN,
  feetY: 318,
  doorway: { opening: [142, 183, 166, 274], steps: [240, 190], dark: true },
};

// Koh Ker's building stands behind the hero at the start of Bokor in the mountain's mist
// (bokor/scripts/bk_entry_door.py), Bokor's at the start of Koh Rong in the beach's dusk
// (koh-rong/scripts/), Banteay Srei's old hall at the start of Phnom Da under the flooded fields'
// grey sky (phnom-da/scripts/pd_entry_door.py) and Sambor Prei Kuk's at the start of Beng Mealea in
// the moat's warm morning (beng-mealea/scripts/bm_new_door.py)
export const DOOR_SPRITES = {
  ...BY_KIND,
  stiltGateOut: STILT_GATE,
  taProhmGateOut: FACE_GATE,
  kohKerDoorMistOut: { ...BY_KIND.kohKerDoorOut, file: 'doors/koh-ker-out-mist.png' },
  bokorDoorDuskOut: { ...BY_KIND.bokorDoorOut, file: 'doors/bokor-out-dusk.png' },
  banteaySreiDoorMistOut: {
    ...BY_KIND.banteaySreiDoorOut,
    file: 'doors/banteay-srei-out-mist.png',
  },
  samborPreiKukDoorDawnOut: {
    ...BY_KIND.samborPreiKukDoorOut,
    file: 'doors/sambor-prei-kuk-out-dawn.png',
  },
};
