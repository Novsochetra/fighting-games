import { boatIn } from '../ambushes.js';
import { CROSSING_DRESS } from './24-beng-mealea-crossing-dress.js';
import { colsFrom, deck, spans } from './24-beng-mealea-grid.js';

const col = colsFrom(8);

// the water starts on the road before the zone, at the end of the causeway's stage, and ends where all of
// the far stage's windlass is on the screen as the road stops for its last fight
const LAKE = [col(-13), col(42.5)];

// two that lie side by side are never the same boat twice, on whichever side
const DUGOUTS = ['bmDugout', 'bmDugoutOld'];

// one raft on one rope, the temple growing ahead
export const MOAT_CROSSING = {
  label: 'The Moat Crossing',
  scene: 'crossing',
  screens: 2,
  tiles: 'bm-deck',
  // the rope of the raft creaks as it takes the weight
  ambience: { water: 0.55, wind: 0.2, calls: { creak: 11 } },
  ground: [
    [-300, 0],
    [768, 0],
  ],
  lake: LAKE,
  loneStones: true,
  wash: 'moat',
  piers: ['bmStageNear', 'bmStageFar'],
  boats: ['bmRaft'],
  raiderBoat: [DUGOUTS, DUGOUTS],
  drift: { sheet: 'bmDrift', frames: [0], first: 260, every: 240 },
  // three of them fly in the scene's own air, and none over the great tower
  egrets: false,
  // the landing's stage on its posts, then the quay of the outer gate, whose steps the field's ground
  // has: a zone's tiles are laid to the middle of the road after it
  materials: spans(col, [[49, 60, 'bm-rubble']]),
  // one length of the old causeway, alone in the water, its broken end a step down to the raft
  platforms: [
    // the fishers' stage, the first thing to step up on from the raft
    deck(col, [6, 9], 32, { kind: 'bmFisherStage48' }),
    // then, a jump apart, what the old road has left: a sunk block, a column with a jar on its head, a
    // pier, the stone a dead tree has hold of. The raft waits for nobody, and he need not take it
    deck(col, [11, 13], 8, { kind: 'bmSunkBlock32' }),
    deck(col, [14, 16], 32, { kind: 'bmColumnAlone32' }),
    deck(col, [18, 20], 24, { kind: 'bmLastHead32' }),
    deck(col, [22, 24], 16, { kind: 'bmHeldBlock32' }),
    deck(col, [26, 28], 24, { kind: 'bmLoneLength32' }),
    deck(col, [28, 33], 40, { kind: 'bmLoneLength80' }),
    // past it the road is down: a column that leans, the length it bore, awash, and on that the fishers'
    // other stage, a step from the landing. The raft comes to rest before them: what is lower than its
    // cargo lies right behind that, or one would land on stone that the deck hides
    deck(col, [34.25, 35.75], 16, { kind: 'bmTippedHead24' }),
    deck(col, [39, 41.5], 8, { kind: 'bmSunkLength40' }),
    deck(col, [40.25, 42.25], 32, { kind: 'bmTrapStage32' }),
  ],
  // the far stage's own picture has its boards and its piles: no ground is drawn under it
  hollows: spans(col, [[42, 48, 0]]),
  dress: CROSSING_DRESS,
  breakables: [[col(15), 'jar', 'top']],
  // a boat comes in on a side only while it can start over the water there: the right until the far
  // stage is near. The last ones are helped from the old stones, by a slinger and one who leaps down
  // onto the deck as it goes by
  waves: [
    { ...boatIn(['knife', 'vaulter']), at: 120 },
    { ...boatIn(['knife', 'sling']), at: 250 },
    {
      ...boatIn(['vaulter', 'scrapper', 'knife']),
      at: 380,
      standing: [
        ['sling', col(31.5), 40],
        ['knife', col(29.5), 40],
      ],
    },
  ],
};
