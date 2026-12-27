import { standing, standingBehind } from './23-preah-khan-court-ground.js';

// every rise is over the road's line, not over the ground under the piece

// the screen of the fight, offsets 0 to 384, is ChatGPT's own painting piece by piece (`pk_court_painted.py`): the great
// wall with its two stone Garudas and the hole in the shape of the third, the plinth it stands on, and the lit room
// behind the doorway of the rest house, which is itself the road's end door
const FIGHT_BEHIND = [
  [127, 'garuda-wall', 36],
  [0, 'plinth-painted', 2],
  [311, 'rest-room', 25],
];

// the pedestal he comes back to, what the hero hides behind, and the floor over the feet of it all
const FIGHT = [
  [184, 'pedestal-painted', 2],
  [100, 'cornice-fallen', 1],
  [240, 'stump-broad', 1],
  [0, 'floor-painted', -32],
];

// left of the fight's screen the same wall goes on: its broken end, the third stone Garuda, and the plinth under them
const WAY_IN_BEHIND = [
  [-123, 'wall-west', 35],
  [-141, 'plinth-way', 0],
];

// the terrace with the moat's water in its arch, the step down and the left base, on the very rows a hero walks on
const WAY_IN = [
  [-138, 'terrace-water', -32],
  [-157, 'terrace', -32],
];

// never more than these three in sight: the first is off over the wall before a hero is there
const MYNAS = [
  [24, 'court-myna', 142],
  // on the cornice over the fight, until Krut comes
  [142, 'coping-myna', 142],
  [212, 'coping-myna-late', 142],
];

export const COURT_DRESS = [
  ...[...WAY_IN_BEHIND, ...FIGHT_BEHIND].map(standingBehind),
  ...[...WAY_IN, ...FIGHT, ...MYNAS].map(standing),
];
