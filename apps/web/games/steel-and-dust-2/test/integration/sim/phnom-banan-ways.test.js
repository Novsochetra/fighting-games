import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { riseOf, routeGame, startAt, step } from '../../support/route-walker.js';
import { press, release } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const indexOf = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

// walks on to the right, jumping where the floor ahead rises or falls by more than a step
function walkOn(game, to, reach = JUMP_UP) {
  const { player: hero } = game;
  const rises = [];
  press(game, 'right');
  for (let i = 0; i < 1500 && hero.x < to; i++) {
    const ahead = floorBelow(game.terrain, hero.x + LOOK_AHEAD, hero.y - reach);
    const jumps = Math.abs(hero.y - ahead) > STEP_UP && !hero.airborne;
    game.input.pressed.jump = jumps;
    game.input.held.jump = jumps;
    step(game);
    rises.push(riseOf(hero));
  }

  release(game, 'right');

  return { reached: hero.x, lowest: Math.min(...rises), highest: Math.max(...rises) };
}

// where the upper way is come to and where the lower one is stood in, as offsets from the zone's left
// wall with the lowest rise of each, and where both end; `climb` where the upper one starts with a
// jump as high as that
const TWO_WAYS = [
  { place: 'the creek mouth', scene: 'river', over: [190, 16], under: [260, -8], end: 400 },
  { place: 'the loading stage', scene: 'river', over: [570, 32], under: [640, 8], end: 790 },
  { place: 'the sagging span', scene: 'bridge', over: [60, 48], under: [150, 8], end: 240 },
  { place: "the fishermen's stage", scene: 'bridge', over: [100, 48], under: [280, 16], end: 400 },
  { place: 'the pulled-down span', scene: 'bridge', over: [620, 24], under: [700, 8], end: 800 },
  { place: 'the torn stair', scene: 'stair', over: [430, 40], under: [500, -8], end: 620 },
  { place: 'the old drain', scene: 'stair', over: [810, 40], under: [880, 24], end: 1000 },
  {
    place: 'the low hall under the shelf',
    scene: 'shrine',
    over: [90, 64],
    under: [150, -8],
    end: 250,
  },
  {
    place: 'the pool under the arch',
    scene: 'shrine',
    over: [800, 0],
    under: [830, -8],
    end: 910,
    climb: 48,
  },
  { place: 'the low passage', scene: 'deep', over: [680, 40], under: [760, 8], end: 830 },
];

function walkFrom(scene, { from, rise, end, climb }) {
  const { game, zone } = routeGame('phnomBanan', indexOf(scene));
  startAt(game, zone.left + from);
  if (rise !== undefined) {
    game.player.y = GROUND_Y - rise;
  }

  const walk = walkOn(game, zone.left + end, climb);

  return { ...walk, reached: walk.reached - zone.left, hero: game.player };
}

describe('a place on the way through Phnom Banan with two ways', () => {
  it.each(TWO_WAYS)('$place is crossed over', ({ scene, over: [from, rise], end, climb }) => {
    const { reached, lowest, hero } = walkFrom(scene, { from, end, climb });

    expect(reached).toBeGreaterThanOrEqual(end);
    expect(lowest).toBeGreaterThanOrEqual(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });

  it.each(TWO_WAYS)('$place is crossed under', ({ scene, under: [from, rise], end }) => {
    const { reached, lowest, hero } = walkFrom(scene, { from, rise, end });

    expect(reached).toBeGreaterThanOrEqual(end);
    expect(lowest).toBe(rise);
    expect(hero.hp).toBe(hero.maxHp);
  });
});
