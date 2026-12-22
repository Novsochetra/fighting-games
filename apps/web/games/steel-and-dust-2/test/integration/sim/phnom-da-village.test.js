import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { GROUND_Y } from '../../../src/config.js';
import { surfaceAt } from '../../../src/data/missions/floods.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { gridOf } from '../../../src/data/missions/specs/21-phnom-da-grid.js';
import { settleFloods } from '../../../src/sim/hazards/flood-rise.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import {
  hop,
  riseAt,
  riseOf,
  routeGame,
  startAt,
  step,
  walkTo,
} from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, press, release, runTicks, tap } from '../../support/test-game.js';

const MISSION = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE = MISSION.zones.findIndex((zone) => zone.scene === 'village');
const { at: block } = gridOf(12);
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
const REACH = 72;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);
const originalRandom = Math.random;

// the hero goes right with a walk and a jump alone, jumping only up, and says every height he
// stood on: a gap he can walk off into is walked off into
function crossTo(game, to) {
  const hero = game.player;
  const stood = new Set();
  press(game, 'right');
  for (let i = 0; i < 6000 && hero.x < to; i++) {
    const ahead = floorBelow(game.terrain, hero.x + LOOK_AHEAD, hero.y - JUMP_UP);
    if (hero.y - ahead > STEP_UP && !hero.airborne) {
      tap(game, 'jump');
    }

    step(game);
    if (!hero.airborne) {
      stood.add(riseOf(hero));
    }
  }

  release(game, 'right');

  return stood;
}

describe('the way through the Stilt Village', () => {
  it('goes from the landing to the bridge by the floors, over the raft, unhurt', () => {
    const { game, zone, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(-200));

    const stood = crossTo(game, zone.right - 20);

    expect(game.player.x).toBeGreaterThanOrEqual(zone.right - 20);
    expect(game.player.hp).toBe(game.player.maxHp);
    // the landing, the stage, the cook's deck, the veranda, the market, the headman's
    for (const rise of [0, 16, 32, 48, 64, 80]) {
      expect(stood, `rise ${rise}`).toContain(rise);
    }
  });

  it('drops from the broken walkway onto the duck house, and goes on to the veranda', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(310));
    tap(game, 'jump');
    step(game, 60);
    expect(riseOf(game.player)).toBe(96);

    walkTo(game, at(340));
    press(game, 'down');
    tap(game, 'jump');
    step(game, 40);
    release(game, 'down');
    expect(riseOf(game.player)).toBe(40);

    walkTo(game, at(420), { jumps: [at(362)] });
    expect(riseOf(game.player)).toBe(48);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes by the roofs too: the broken walkway, the long roof, and down onto the porch', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(310));
    tap(game, 'jump');
    step(game, 60);
    expect(riseOf(game.player)).toBe(96);

    walkTo(game, at(460), { jumps: [at(342)] });
    expect(riseOf(game.player)).toBe(112);

    walkTo(game, at(600));
    expect(riseOf(game.player)).toBe(64);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('lets him up onto the awning from the market, and onto the long roof from the porch', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(190));
    tap(game, 'jump');
    step(game, 60);
    expect(riseOf(game.player)).toBe(112);

    startAt(game, at(564));
    hop(game, { to: at(520) });
    expect(riseOf(game.player)).toBe(112);
  });

  it("goes from the headman's deck onto the crane's stage, and up and down his stair on foot", () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(990));
    hop(game, { to: at(1040) });
    expect(riseOf(game.player)).toBe(112);

    startAt(game, at(1006));
    walkTo(game, at(1080));
    expect(riseOf(game.player)).toBe(32);

    walkTo(game, at(1006));
    expect(riseOf(game.player)).toBe(80);
  });

  it('crosses the bridge to the hill over one water, whose level the last wave leaves', () => {
    const { game, zone } = routeGame('phnomDa', ZONE);
    const rowsOver = () =>
      new Set(Array.from({ length: 300 }, (_, i) => surfaceAt(game.terrain, zone.right + i)));

    settleFloods(game, zone.left + 60);
    expect([...rowsOver()]).toEqual([GROUND_Y + 8]);

    settleFloods(game, zone.right);
    expect([...rowsOver()]).toEqual([GROUND_Y - 8]);
  });

  it('is never a flat walk, nor a level run longer than thirteen blocks', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    const rises = Array.from({ length: 72 }, (_, i) => riseAt(game, at(block(i) + 8)));
    const runs = rises.reduce((found, rise, i) => {
      found.push(rise === rises[i - 1] ? found[i - 1] + 1 : 1);

      return found;
    }, []);

    expect(Math.max(...runs)).toBeLessThanOrEqual(13);
    for (const first of [0, 24, 48]) {
      const heights = new Set(rises.slice(first, first + 24).filter((rise) => rise >= 0));
      expect(heights.size, `from block ${first}`).toBeGreaterThanOrEqual(4);
    }
  });
});

// the hero is held unhurt and still where the wave starts, so only the raiders' own paths can
// bring them near him
function closestApproach(zone, waveIndex, standAt) {
  const game = createTestGame();
  selectMission(game, MISSION.index);
  startPlay(game);
  game.gateRun = null;

  Object.assign(game.stage, {
    zoneIndex: ZONE,
    waveIndex: waveIndex - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: zone.left,
  });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = { left: zone.left, right: zone.right };
  stand(game, game.player, standAt.x);
  game.player.y = standAt.y ?? game.player.y;
  game.camera.x = Math.max(zone.left, Math.min(zone.right - 384, standAt.x - 160));
  settleFloods(game, standAt.x);

  const closest = new Map();
  for (let tick = 0; tick < 1200; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    for (const raider of game.fighters.filter((fighter) => fighter.side === 'enemy')) {
      const gap = Math.hypot(raider.x - game.player.x, raider.y - game.player.y);
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gap));
    }
  }

  return [...closest.entries()].map(([raider, gap]) => ({ kind: raider.kind, gap }));
}

describe('the waves of the Stilt Village', () => {
  const zone = MISSION.zones[ZONE];

  beforeEach(() => {
    Math.random = seededRandom(2103);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([0, 1, 2])('bring every raider to the hero, wave %i', (waveIndex) => {
    const approaches = closestApproach(zone, waveIndex, { x: zone.waves[waveIndex].at });

    expect(approaches.length).toBeGreaterThanOrEqual(zone.waves[waveIndex].kinds.length);
    for (const { kind, gap } of approaches) {
      expect(gap, kind).toBeLessThan(reachOf(kind));
    }
  });

  it('brings the second one up onto the long roof to a hero who waits there', () => {
    const x = zone.left + 460;
    const y = floorBelow(MISSION.terrain, x, -Infinity);
    const approaches = closestApproach(zone, 1, { x, y });

    for (const { kind, gap } of approaches) {
      expect(gap, kind).toBeLessThan(reachOf(kind));
    }
  });
});
