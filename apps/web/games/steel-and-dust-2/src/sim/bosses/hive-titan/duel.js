import { clamp, shareOver } from '../../../lib/math.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { currentZone } from '../../stage/mission.js';
import { groundAt } from '../../stage/terrain.js';

// how far his claws keep from his head, and how far their tips hang over the floor
export const HANDS_APART = 108;
export const HOVER = 40;
// held out over the floor, where a blow from it reaches them
export const OFFERED = 17;
// the middle of his throat over the floor, while he floats behind the terrace and while he bends down
export const FACE_UP = 46;
export const FACE_LOW = 33;
const HAND_MARGIN = 24;

const part = (extra, pose) => ({ ...extra, pose, way: [], posed: 0, frame: null });

const handOf = (side, { x, floor }) =>
  part({ side, x: x + side * HANDS_APART, y: floor - HOVER, aside: 0 }, 'hang');

function placeOf(game) {
  const { left, right } = screenEdges(game);
  const home = currentZone(game)?.faceHome;
  const x = home?.x ?? (left + right) / 2;
  const floor = groundAt(game.terrain, x);

  return {
    left,
    right,
    floor,
    home: { x, y: floor - FACE_UP },
    gongs: (home?.gongs ?? []).map((at) => ({ x: at, struckAt: null, ready: false })),
  };
}

// all of the fight is on the boss himself, so it goes with him
function startDuel(game, boss) {
  const place = placeOf(game);
  boss.duel = {
    ...place,
    face: part({ ...place.home }, 'calm'),
    hands: [
      handOf(-1, { ...place.home, floor: place.floor }),
      handOf(1, { ...place.home, floor: place.floor }),
    ],
    want: { ...place.home },
    comes: false,
    acts: [],
    struck: [],
    rings: [],
    wreck: [],
    bag: [],
    share: 1,
    time: 0,
  };
  boss.parts = [];

  return boss.duel;
}

export const duelOf = (game, boss) => boss.duel ?? startDuel(game, boss);

export const inside = ({ left, right }, x, margin = HAND_MARGIN) =>
  clamp(x, left + margin, right - margin);

export function easeTo(moved, { x, y }, { share = 0.12, most = 8 } = {}) {
  moved.x += clamp((x - moved.x) * share, -most, most);
  moved.y += clamp((y - moved.y) * share, -most, most);
}

// whether an act comes to this beat of it on this tick, however fast he has become
export const passes = ({ last, age }, beat) => last < beat && age >= beat;

export const shareOf = ({ age }, from, to) => shareOver([from, to], age);
