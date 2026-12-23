import { afterEach, describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS, LAKE, RAIDER_LANE } from '../../../src/data/boats.js';
import { waterlineOf } from '../../../src/render/scene/boats-under-way.js';
import { tick } from '../../../src/sim/tick.js';
import { BENG_MEALEA, clearedZone, zoneOf } from '../../support/beng-mealea-route.js';
import { restoreRandom } from '../../support/beng-mealea-waves.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';

const CROSSING = zoneOf('crossing');
const zone = BENG_MEALEA.zones[CROSSING];
// the far stage's first pile stands here, and a boat before it would be drawn over its boards
const STAGE = 690;
// a raider who has fought this long is beaten, so his boat lies empty and goes
const FIGHTS = 200;

function aboard() {
  const { game } = clearedZone('crossing');
  const raft = game.boats.find(({ kind }) => kind === 'bmRaft');
  Object.assign(game.stage, { waveIndex: -1, posted: CROSSING - 1 });
  stand(game, game.player, raft.x + raft.width / 2);
  game.player.y = raft.y;
  game.camera.x = game.player.x - 160;

  return { game, raft };
}

function beatTheOldest(game, met) {
  const enemies = game.fighters.filter(({ side }) => side === 'enemy');
  for (const enemy of enemies) {
    met.set(enemy, met.get(enemy) ?? game.tickCount);
  }

  const isBeaten = (one) => met.has(one) && game.tickCount - met.get(one) > FIGHTS;
  game.fighters = game.fighters.filter((one) => !isBeaten(one));
  game.boats.forEach((boat) => {
    boat.raiders &&= boat.raiders.filter((one) => !isBeaten(one));
  });
}

// where the bow of every dugout has got to, from the zone's left wall, over the whole crossing
function bowsOver(seed) {
  Math.random = seededRandom(seed);
  const { game, raft } = aboard();
  const met = new Map();
  const furthest = new Map();
  for (let i = 0; i < 2400; i++) {
    Object.assign(game.player, { hp: game.player.maxHp, invincible: 99 });
    beatTheOldest(game, met);
    tick(game);
    for (const boat of game.boats.filter(({ raiders }) => raiders)) {
      furthest.set(
        boat,
        Math.max(furthest.get(boat) ?? -Infinity, boat.x + boat.width - zone.left),
      );
    }
  }

  return { bows: [...furthest.values()], raft };
}

afterEach(restoreRandom);

describe('the dugouts of the Moat Crossing', () => {
  it.each([1, 2, 3])('never reach the far stage, come or go (seed %i)', (seed) => {
    const { bows, raft } = bowsOver(seed);

    expect(raft.x).toBe(raft.mooring);
    expect(bows.length).toBeGreaterThan(1);
    expect(Math.max(...bows)).toBeLessThan(STAGE);
  });
});

// they once met the water twelve rows over the raft's, before columns that stand nearer, and so
// hung in the air; and changed sides of those columns in one frame as they went
describe('how a dugout lies beside the raft', () => {
  const dugout = BOAT_KINDS.bmDugout;

  it('has its deck and its waterline close to the raft, on this side of the old stones', () => {
    Math.random = seededRandom(1);
    const { game, raft } = aboard();
    for (let i = 0; i < 600 && !game.boats.some(({ raiders }) => raiders); i++) {
      tick(game);
    }

    const boat = game.boats.find(({ raiders }) => raiders);

    expect(raft.y - boat.y).toBe(dugout.lane);
    expect(waterlineOf(boat)).toBe(LAKE.swell - dugout.lane + dugout.draught);
  });

  it('leaves the boats of the older lakes in their own lane', () => {
    const punt = { kind: 'pdPunt', y: BOAT_DECK_Y - RAIDER_LANE };

    expect(BOAT_KINDS.pdPunt.lane).toBeUndefined();
    expect(waterlineOf(punt)).toBe(LAKE.swell - RAIDER_LANE);
  });
});
