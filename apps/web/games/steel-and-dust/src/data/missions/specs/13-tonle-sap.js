import { boatIn } from '../ambushes.js';

// south from the Bayon to the great lake in the rainy season: a floating village on its stilts and
// its market on moored rafts, then a chase across the open water on the village's own boats, the
// raiders racing in on engine boats from both sides, and the Crocodile King waiting in his pool at
// the lake's end
export const TONLE_SAP = {
  name: 'Tonle Sap',
  theme: 'tonleSap',
  boss: 'crocKing',
  reinforcements: ['assassin', 'sling', 'knife'],
  crates: ['sword', 'ration', 'spear', 'ration', 'axe', 'ration'],
  props: [],
  entry: 'templeGateBroken',
  // the Bayon's gate stands behind the hero in the lake's night, not the temple's daylight
  entryAtNight: true,
  endWall: 'poolDoor',
  zones: [
    {
      label: 'Stilt Village',
      scene: 'village',
      screens: 2,
      // a gap in the boardwalk down to the lake: a raider knocked into it is out at once. The gaps
      // stay clear of the screen each zone's last wave locks
      moats: [[300, 344]],
      fallingPlanks: [322],
      breakables: [
        [250, 'jar'],
        [520, 'basket'],
        [700, 'barrel'],
      ],
      platforms: [
        { at: 150, width: 80, rise: 28, kind: 'planks-night' },
        { at: 420, width: 80, rise: 30, kind: 'planks-night' },
        { at: 600, width: 80, rise: 26, kind: 'planks-night' },
      ],
      waves: [
        ['knife', 'sling', 'assassin'],
        ['scrapper', 'bomber', 'knife', 'assassin'],
        ['shield', 'sling', 'scrapper', 'jackal'],
      ],
    },
    {
      label: 'Floating Market',
      scene: 'market',
      screens: 3,
      moats: [
        [260, 300],
        [640, 676],
      ],
      // stakes across the deck's end before the second gap: break them to jump it
      fences: [612],
      breakables: [
        [96, 'crate'],
        [384, 'jar'],
        [560, 'barrel'],
        [772, 'basket'],
        [1000, 'crate'],
      ],
      platforms: [
        { at: 120, width: 80, rise: 26, kind: 'planks-night' },
        { at: 460, width: 80, rise: 32, kind: 'planks-night' },
        { at: 820, width: 80, rise: 28, kind: 'planks-night' },
      ],
      waves: [
        ['sling', 'knife', 'jackal', 'assassin'],
        ['shield', 'bomber', 'scrapper'],
        ['assassin', 'sling', 'knife', 'jackal'],
        ['shield', 'scrapper', 'bomber', 'assassin'],
      ],
    },
    {
      label: 'Boat Chase',
      scene: 'lake',
      screens: 4,
      // open water from bank to bank, crossed on the village's boats; every raider comes by boat
      lake: [60, 1476],
      piers: ['pierMarket', 'pierForest'],
      // logs drift down on the convoy and a gyrocopter bombs its decks
      drift: true,
      gyro: true,
      boats: ['longboat', 'ferry', 'longboat', 'ferry'],
      waves: [
        boatIn(['knife', 'assassin']),
        boatIn(['sling', 'scrapper', 'knife']),
        boatIn(['assassin', 'bomber', 'jackal', 'knife']),
        boatIn(['shield', 'sling', 'assassin', 'scrapper']),
      ],
    },
    { boss: 'crocKing', label: "Croc's Pool", scene: 'pool', raft: 'poolRaft' },
  ],
};
