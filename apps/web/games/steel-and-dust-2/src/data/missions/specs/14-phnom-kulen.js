import { bank, dais, mound, stairs } from '../ground-shapes.js';
import { FALLS_CLIMB, LOG_DAM } from './14-phnom-kulen-outlines.js';

// north from the lake to the holy mountain at golden dawn: up a jungle trail over roots and a
// gully, along the carved river to the raiders' log dam, up beside the great falls ledge by ledge,
// and through the brick ruins on top to the pool where the tiger the raiders caged has broken
// loose. Its raiders drop in on ropes out of the trees, heave rocks from afar, and send a monkey
// after the loot a fallen raider spills
export const PHNOM_KULEN = {
  name: 'Phnom Kulen',
  theme: 'phnomKulen',
  boss: 'khla',
  // the Vine Raider drops on a rope from the trees, so he fights only where boughs hang over the
  // road: the trail and the tiger's pool
  reinforcements: ['knife', 'vineman', 'roller'],
  crates: ['sword', 'ration', 'spear', 'ration', 'axe', 'ration'],
  props: [],
  // the raiders' log dam across the river, its deck on the dam's walkway
  pieces: [{ kind: 'kulenDam', zone: 1, at: 627 }],
  lakeProps: 'kulen',
  entry: 'tonleSapDoorOut',
  endWall: 'phnomKulenDoor',
  zones: [
    {
      label: 'Kulen Trail',
      scene: 'trail',
      screens: 2,
      ground: [
        ...mound(60, 140, 10, 30),
        ...dais(170, [
          [14, 8],
          [14, 16],
          [70, 24],
        ]),
        ...mound(470, 600, 12, 40),
        ...mound(620, 700, 8, 24),
      ],
      // a gully with a rope bridge over it that gives way under the hero; with the bridge gone he
      // can still walk off the edge, fall in and climb out on the far side, a little hurt
      gullies: [[320, 360]],
      fallingPlanks: [340],
      fences: [420],
      breakables: [
        [226, 'crate'],
        [610, 'jar'],
        [660, 'basket'],
      ],
      platforms: [
        { at: 214, width: 80, rise: 30, kind: 'oldtimber' },
        { at: 490, width: 80, rise: 30, kind: 'logdeck' },
      ],
      waves: [
        ['knife', 'sling', 'grunt'],
        ['vineman', 'knife', 'vineman'],
        ['shield', 'roller', 'jackal', 'macaque'],
      ],
    },
    {
      label: 'River of Lingas',
      scene: 'river',
      screens: 3,
      ground: [
        ...bank(120, 190, 16),
        ...stairs(300, [
          [56, 8],
          [56, 16],
          [84, 24],
        ]),
        ...LOG_DAM,
        ...mound(820, 960, 12, 40),
        ...mound(1000, 1080, 8, 30),
      ],
      fences: [520],
      breakables: [
        [70, 'sack'],
        [900, 'basket'],
        [1040, 'jar'],
      ],
      platforms: [
        { at: 60, width: 80, rise: 30, kind: 'lingaslab' },
        { at: 400, width: 80, rise: 32, kind: 'lingaslab' },
      ],
      waves: [
        ['sling', 'knife', 'monk'],
        ['roller', 'scrapper', 'macaque'],
        ['assassin', 'scrapper', 'knife', 'jackal'],
        ['shield', 'scrapper', 'roller', 'macaque'],
      ],
    },
    {
      label: 'Waterfall Climb',
      scene: 'climb',
      screens: 3,
      ground: FALLS_CLIMB,
      breakables: [
        [170, 'jar'],
        [500, 'crate'],
      ],
      platforms: [
        { at: 80, width: 80, rise: 30, kind: 'oldtimber' },
        { at: 200, width: 80, rise: 28, kind: 'logdeck' },
        { at: 300, width: 80, rise: 40, kind: 'mossledge' },
        { at: 420, width: 80, rise: 30, kind: 'oldtimber' },
      ],
      waves: [
        ['knife', 'scrapper', 'sling'],
        ['scrapper', 'roller', 'knife'],
        ['shield', 'sling', 'macaque', 'jackal'],
      ],
    },
    {
      label: 'Summit Ruins',
      scene: 'summit',
      screens: 2,
      ground: [
        ...dais(60, [
          [14, 8],
          [14, 16],
          [14, 24],
          [90, 32],
        ]),
        ...dais(250, [
          [16, 12],
          [60, 24],
        ]),
        ...mound(470, 580, 12, 36),
        ...mound(610, 700, 8, 24),
      ],
      platforms: [
        { at: 110, width: 80, rise: 30, kind: 'brickslab' },
        { at: 480, width: 80, rise: 30, kind: 'brickslab' },
      ],
      breakables: [
        [300, 'sack'],
        [655, 'crate'],
      ],
      waves: [
        ['monk', 'sling', 'assassin', 'tombguard'],
        ['shield', 'roller', 'knife', 'macaque'],
        ['juggernaut', 'sentry', 'assassin', 'scrapper'],
      ],
    },
    { boss: 'khla', label: "Tiger's Pool", scene: 'pool' },
  ],
};
