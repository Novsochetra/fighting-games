import { BEHIND_THE_FALLS } from './14-phnom-kulen-cave.js';
import { OPEN_CROWN } from './14-phnom-kulen-crown.js';
import { STONE_ELEPHANT } from './14-phnom-kulen-elephant.js';
import { GREAT_FALLS } from './14-phnom-kulen-falls.js';
import { CARVED_RIVER } from './14-phnom-kulen-river.js';
import { LYCHEE_TRAIL } from './14-phnom-kulen-trail.js';

// up the holy mountain from the morning mist to dusk: the pickers' trail, the carved river, the cave behind its falls,
// the cliff beside the great one, the stone elephant's terraces and the crown, where somebody's ship came down
export const PHNOM_KULEN = {
  name: 'Phnom Kulen',
  theme: 'phnomKulen',
  boss: 'prismHunter',
  reinforcements: ['runner', 'sawyer', 'sling'],
  crates: ['sword', 'ration', 'spear', 'ration', 'axe', 'ration'],
  props: [],
  lakeProps: 'kulen',
  raidersFindAWay: true,
  shakeOverscan: 'edges',
  // nobody waits on a ledge over a hero who stays under it
  crew: { comesDown: { below: 34, beside: 90, inRange: 120, after: 70, hemmed: 24 } },
  entry: 'phnomKulenEntryDoorOut',
  endWall: 'phnomKulenDoor',
  // the trail goes up in steps from its gate, so moves are shown on the level stone under the elephant
  demoFrom: 5660,
  zones: [LYCHEE_TRAIL, CARVED_RIVER, BEHIND_THE_FALLS, GREAT_FALLS, STONE_ELEPHANT, OPEN_CROWN],
};
