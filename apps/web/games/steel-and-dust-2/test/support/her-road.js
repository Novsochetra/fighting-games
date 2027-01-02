import { layoutMission } from '../../src/data/missions/layout.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { createTestGame } from './test-game.js';

const flat = (rise) => [
  [-300, rise],
  [1152, rise],
];

// a hall where her light goes before the heroes: a lamp, waded water, a stone that falls, a jar
const HALL = {
  screens: 3,
  ground: [
    [-300, 0],
    [300, 0],
    [300, -16],
    [420, -16],
    [420, -8],
    [436, -8],
    [436, 0],
    [1152, 0],
  ],
  shallows: [[300, 420, { wade: 0.6 }]],
  breakables: [[360, 'jar']],
  fallingBlocks: [{ at: 640, trigger: 620 }],
  lamps: [
    [250, 40],
    [700, 40],
  ],
  lure: {
    from: 200,
    stops: [
      { at: 360, rise: 34, until: 'loot' },
      { at: 640, rise: 48, until: 'stones' },
      { at: 860, rise: 40, until: 60 },
    ],
    out: 1100,
  },
  waves: [{ kinds: ['knife'], at: 1000 }],
};

// a terrace a roped block swings over, and a roof with a weak stone over a bay
const TERRACE = {
  screens: 3,
  ground: [
    [-300, 32],
    [500, 32],
    [500, 80],
    [600, 80],
    [600, 0],
    [700, 0],
    [700, 80],
    [1152, 80],
  ],
  derricks: [{ at: 260, top: 148, length: 112, reach: 70, beat: 200, first: 'right' }],
  slabs: [[650, 80, 104]],
  slabArt: 'dress/roof-weak',
  lureBelow: [{ from: 600, to: 700, rise: 24 }],
  waves: [['grunt'], { kinds: ['knife'], at: 1000 }],
};

const COURT = {
  boss: 'guardian',
  lamps: [
    [60, 40],
    [130, 40],
    [300, 40],
  ],
  lampsOut: true,
  gateLamp: [350, 60],
};

const SPEC = {
  name: 'Her road',
  theme: 'banteaySrei',
  boss: 'guardian',
  reinforcements: ['knife'],
  crates: ['ration'],
  props: [],
  endWall: 'angkorWatDoor',
  zones: [{ ...HALL }, { ...TERRACE }, { ground: flat(0), ...COURT }],
};

export const [HALL_ZONE, TERRACE_ZONE, COURT_ZONE] = [0, 1, 2];

// a road of the tests' own laid over the game's first mission; `leave` puts that back
export function herRoad() {
  const [first] = MISSIONS;
  MISSIONS[0] = layoutMission(SPEC, 0);
  const [mission] = MISSIONS;

  return {
    mission,

    leave: () => {
      MISSIONS[0] = first;
    },
  };
}

// a game on it with the hero standing `at` in a zone, whose fight has not begun; `sounds` are the
// keys of what is heard from here on
export function herGame(zoneIndex, at, options = {}) {
  const sounds = [];
  const io = { sfx: (key) => sounds.push(key) };
  const game = createTestGame({ io, ...options });
  selectMission(game, 0);
  startPlay(game);
  game.gateRun = null;

  const zone = MISSIONS[0].zones[zoneIndex];
  Object.assign(game.stage, { zoneIndex, waveIndex: -1, spawnQueue: [] });
  placeHero(game, zone.left + at);
  game.camera.x = game.player.x - 160;
  sounds.length = 0;

  return { game, zone, sounds };
}

export function placeHero(game, x) {
  const spot = { x, y: groundAt(game.terrain, x), vx: 0, vy: 0, airborne: false, state: 'idle' };
  Object.assign(game.player, spot);
}
