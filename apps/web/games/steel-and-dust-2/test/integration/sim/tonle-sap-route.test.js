import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { hop, riseOf, routeGame, startAt, step } from '../../support/route-walker.js';
import { press, release } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'tonleSap');
// the first column of each zone's painting from its left wall: the places below are written in the
// painting's own columns and rows, as the specs are
const DESIGNS = { village: 68, market: -8, chase: -100, forest: -192 };
// a boat's boards lie this little over or under their painted row
const BOB = 1;
const LOOK_AHEAD = 14;
const STEP_UP = 8;
// how far over his feet the hero looks for a floor: a low way's, or as high as he can jump
const LOW = 24;
const HIGH = 56;
// not so much as the drums on the ram, which he would leap over into the water behind them
const OVER_A_GAP = 20;

function onRoute(scene) {
  const { game, zone } = routeGame(
    'tonleSap',
    mission.zones.findIndex((one) => one.scene === scene),
  );

  return { game, hero: game.player, at: (column) => zone.left + DESIGNS[scene] + column };
}

// only a player's own inputs: he walks on, and jumps where the floor ahead rises or falls by more
// than a step
function walk(game, to, reach) {
  const { player: hero } = game;
  const side = to > hero.x ? 1 : -1;
  const direction = side > 0 ? 'right' : 'left';
  const rises = [];
  press(game, direction);
  for (let i = 0; i < 2500 && side * (to - hero.x) > 0; i++) {
    const ahead = floorBelow(game.terrain, hero.x + side * LOOK_AHEAD, hero.y - reach);
    const jumps = Math.abs(hero.y - ahead) > STEP_UP && !hero.airborne;
    Object.assign(game.input.pressed, { jump: jumps });
    Object.assign(game.input.held, { jump: jumps });
    step(game);
    if (!hero.airborne) {
      rises.push(riseOf(hero));
    }
  }

  release(game, direction);

  return { passed: side * (hero.x - to) >= 0, highest: Math.max(...rises) };
}

// a stretch of the road, [from, to], the row he starts on where it is not the ground's, and how
// high he looks; `under` is the row he must stay below and `over` the one he must come up to
const WAYS = [
  { name: 'the whole village, to the right', scene: 'village', way: [-300, 1650], reach: HIGH },
  { name: 'the whole village, to the left', scene: 'village', way: [1640, -290], reach: LOW },
  { name: 'the whole market, to the right', scene: 'market', way: [-200, 1050], reach: LOW },
  { name: 'the whole market, to the left', scene: 'market', way: [1050, -190], reach: HIGH },
  { name: "the tall house's porch", scene: 'village', way: [60, 420], reach: HIGH, over: 112 },
  {
    name: 'the boats under the porch',
    scene: 'village',
    way: [200, 420],
    row: 185,
    reach: LOW,
    under: 140,
  },
  {
    name: 'the roof of the covered boat and the bough',
    scene: 'village',
    way: [700, 1060],
    reach: HIGH,
    over: 109,
  },
  {
    name: 'the deck of the covered boat and the root',
    scene: 'village',
    way: [745, 990],
    row: 187,
    reach: LOW,
    under: 130,
  },
  {
    name: 'the goods, the high raft and the upper floor of the barge',
    scene: 'market',
    way: [120, 690],
    reach: HIGH,
    over: 112,
  },
  {
    name: 'the rafts and the lower deck of the barge',
    scene: 'market',
    way: [120, 700],
    row: 176,
    reach: LOW,
    under: 140,
  },
  {
    name: 'the whole chase, to the right',
    scene: 'chase',
    way: [-40, 1520],
    row: 176,
    reach: LOW,
  },
  {
    name: 'the whole chase, to the left',
    scene: 'chase',
    way: [1520, -40],
    row: 192,
    reach: OVER_A_GAP,
  },
  {
    name: 'the deck of the cargo boat',
    scene: 'chase',
    way: [735, 950],
    row: 183,
    reach: LOW,
    under: 150,
  },
  {
    name: 'the roof of the engine hall and the wheelhouse on it',
    scene: 'chase',
    way: [1000, 1300],
    row: 143,
    reach: HIGH,
    over: 114,
  },
  {
    name: 'the deck of the engine ship',
    scene: 'chase',
    way: [1036, 1330],
    row: 170,
    reach: LOW,
    under: 150,
  },
  { name: 'the whole forest, to the right', scene: 'forest', way: [20, 1230], reach: HIGH },
  { name: 'the whole forest, to the left', scene: 'forest', way: [1230, 20], reach: LOW },
  {
    name: 'the lower limb of the giant tree',
    scene: 'forest',
    way: [210, 700],
    reach: HIGH,
    over: 103,
  },
  {
    name: 'the hollow of the giant tree',
    scene: 'forest',
    way: [330, 700],
    row: 171,
    reach: LOW,
    under: 150,
  },
  {
    name: 'the back of the alien hull',
    scene: 'forest',
    way: [1000, 1230],
    reach: HIGH,
    over: 101,
  },
];

// from a place to stand on, [column, row], one jump after another, each [from, toward] and the row
// it ends on
const CLIMBS = [
  {
    name: 'up the heap of goods onto the awning of the stall',
    scene: 'market',
    start: [120, 176],
    jumps: [
      [136, 154, 128],
      [154, 172, 128],
      [164, 100, 103],
    ],
  },
  {
    name: 'from the sacks onto the high raft',
    scene: 'market',
    start: [196, 136],
    jumps: [[198, 262, 122]],
  },
  {
    name: 'over the hole in the upper floor of the barge',
    scene: 'market',
    start: [560, 112],
    jumps: [[570, 620, 112]],
  },
  {
    name: 'from the barge onto the roof of the noodle boat',
    scene: 'market',
    start: [660, 112],
    jumps: [[680, 740, 148]],
  },
  {
    name: "from the cargo boat's bow onto its roof",
    scene: 'chase',
    start: [716, 168],
    jumps: [[718, 754, 121]],
  },
  {
    name: 'from the lower limb of the giant tree onto its bough',
    scene: 'forest',
    start: [470, 103],
    jumps: [[476, 440, 64]],
  },
];

describe('the way through the tiled zones of the Tonle Sap', () => {
  it.each(WAYS)('$name is walked with a walk and a jump, unhurt', (stretch) => {
    const { scene, way, row, reach, over = 0, under = GROUND_Y } = stretch;
    const { game, hero, at } = onRoute(scene);
    startAt(game, at(way[0]));
    hero.y = row ?? hero.y;

    const { passed, highest } = walk(game, at(way[1]), reach);

    expect(passed).toBe(true);
    expect(hero.hp).toBe(hero.maxHp);
    if (over) {
      expect(highest).toBeGreaterThanOrEqual(GROUND_Y - over);
    }

    if (under < GROUND_Y) {
      expect(highest).toBeLessThan(GROUND_Y - under);
    }
  });

  it.each(CLIMBS)('leads $name', ({ scene, start: [column, row], jumps }) => {
    const { game, hero, at } = onRoute(scene);
    startAt(game, at(column));
    hero.y = row;

    for (const [from, toward, floor] of jumps) {
      hop(game, { from: at(from), to: at(toward) });
      expect(Math.abs(hero.y - floor), `${from}`).toBeLessThanOrEqual(BOB);
    }
  });
});
