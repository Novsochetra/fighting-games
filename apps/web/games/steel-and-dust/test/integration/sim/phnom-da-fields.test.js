import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { gridOf } from '../../../src/data/missions/specs/21-phnom-da-grid.js';
import { settleFloods } from '../../../src/sim/hazards/flood-rise.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import { riseAt, riseOf, routeGame, startAt, step, walkTo } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, press, release, runTicks, tap } from '../../support/test-game.js';

const MISSION = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE = MISSION.zones.findIndex((zone) => zone.scene === 'fields');
const { at: block } = gridOf(4);
const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
const REACH = 72;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);
// a wave is played out in full, which a busy machine takes its time over
const SLOW = 60_000;
const originalRandom = Math.random;

// the hero walks either way with a walk and a jump alone, and says every height he stood on
function crossTo(game, to) {
  const hero = game.player;
  const side = Math.sign(to - hero.x);
  const direction = side > 0 ? 'right' : 'left';
  const stood = new Set();
  press(game, direction);
  for (let i = 0; i < 6000 && side * (to - hero.x) > 0; i++) {
    const ahead = floorBelow(game.terrain, hero.x + side * LOOK_AHEAD, hero.y - JUMP_UP);
    if (Math.abs(hero.y - ahead) > STEP_UP && !hero.airborne) {
      tap(game, 'jump');
    }

    step(game);
    if (!hero.airborne) {
      stood.add(riseOf(hero));
    }
  }

  release(game, direction);

  return stood;
}

function dropThrough(game) {
  press(game, 'down');
  tap(game, 'jump');
  step(game, 4);
  release(game, 'down');
  step(game, 60);
}

describe('the way over the Drowned Fields', () => {
  it('goes from the landing to the ferry over the sluice, unhurt', () => {
    const { game, zone, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(-200));

    const stood = crossTo(game, zone.right - 20);

    expect(game.player.x).toBeGreaterThanOrEqual(zone.right - 20);
    expect(game.player.hp).toBe(game.player.maxHp);
    // the low bank, the dike, the road dike and the sluice's roof
    for (const rise of [0, 32, 48, 64, 80]) {
      expect(stood, `rise ${rise}`).toContain(rise);
    }
  });

  it('crosses the breach on foot up the leaning palm, and drops off its crown onto the far bank', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(block(18)));

    walkTo(game, at(block(24)) + 14);
    expect(riseOf(game.player)).toBe(86);

    walkTo(game, at(block(28)));
    expect(riseOf(game.player)).toBe(48);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('crosses it under the palm too, by the clod in its roots and the sunk cart', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(block(20)) + 8, { onDeck: true });
    dropThrough(game);
    expect(riseOf(game.player)).toBe(28);

    walkTo(game, at(block(24)));
    expect(riseOf(game.player)).toBe(20);

    walkTo(game, at(block(28)), { jumps: [at(block(24)) + 6] });
    expect(riseOf(game.player)).toBe(48);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes back from the ferry to the landing, over the breach and up onto the knoll, unhurt', () => {
    const { game, zone, at } = routeGame('phnomDa', ZONE);
    startAt(game, zone.right - 20);

    const stood = crossTo(game, at(-200));

    expect(game.player.x).toBeLessThanOrEqual(at(-200));
    expect(game.player.hp).toBe(game.player.maxHp);
    for (const rise of [0, 64, 80]) {
      expect(stood, `rise ${rise}`).toContain(rise);
    }
  });

  it('goes under the sluice too: down through its roof, past the gate and up its steps', () => {
    const { game, zone, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(block(42)), { onDeck: true });
    expect(riseOf(game.player)).toBe(80);

    dropThrough(game);
    expect(riseOf(game.player)).toBe(0);

    const under = crossTo(game, at(block(46)) + 8);
    expect(Math.max(...under)).toBeLessThanOrEqual(48);

    crossTo(game, zone.right - 20);
    expect(game.player.x).toBeGreaterThanOrEqual(zone.right - 20);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('may be walked back into the channel from the far side, and leapt out of onto its roof', () => {
    const { game, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(block(46)) + 8);

    walkTo(game, at(block(41)));
    expect(riseOf(game.player)).toBe(0);

    startAt(game, at(block(48)));
    walkTo(game, at(block(42)), { jumps: [at(block(47)) + 10] });
    expect(riseOf(game.player)).toBe(80);
  });

  it('goes in under the levee too, to the landing its boats are tied at, and out again', () => {
    const { game, zone, at } = routeGame('phnomDa', ZONE);
    startAt(game, at(block(64)), { onDeck: true });
    expect(riseOf(game.player)).toBe(64);

    dropThrough(game);
    expect(riseOf(game.player)).toBe(16);

    crossTo(game, zone.right - 20);
    expect(game.player.x).toBeGreaterThanOrEqual(zone.right - 20);

    walkTo(game, at(block(63)));
    expect(riseOf(game.player)).toBe(16);
    expect(game.player.hp).toBe(game.player.maxHp);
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
      expect(heights.size, `from block ${first}`).toBeGreaterThanOrEqual(3);
    }
  });
});

function gameAtWave(zone, waveIndex) {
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
  const wave = zone.waves[waveIndex];
  stand(game, game.player, wave.at);
  game.camera.x = Math.max(zone.left, Math.min(zone.right - 384, wave.at - 160));
  settleFloods(game, wave.at);

  return game;
}

// the hero is held unhurt and still where the wave starts, so only the raiders' own paths can
// bring them near him; `divers` are those who came up out of the water
function meetWave(zone, waveIndex) {
  const game = gameAtWave(zone, waveIndex);
  const closest = new Map();
  const divers = new Set();

  for (let tick = 0; tick < 1200; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    game.projectiles.filter((shot) => shot.rise).forEach((shot) => divers.add(shot));
    for (const raider of game.fighters.filter((fighter) => fighter.side === 'enemy')) {
      const gap = Math.hypot(raider.x - game.player.x, raider.y - game.player.y);
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gap));
    }
  }

  const approaches = [...closest.entries()].map(([raider, gap]) => ({ kind: raider.kind, gap }));

  return { approaches, divers: divers.size };
}

describe('the waves of the Drowned Fields', () => {
  beforeEach(() => {
    Math.random = seededRandom(2101);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([0, 1, 2])(
    'bring every raider to the hero, wave %i',
    (waveIndex) => {
      const zone = MISSION.zones[ZONE];
      const { kinds, ambush } = zone.waves[waveIndex];

      const { approaches, divers } = meetWave(zone, waveIndex);

      // one who hides waits for the hero to come by
      expect(approaches.length).toBeGreaterThanOrEqual(kinds.length - (ambush === 'hide' ? 1 : 0));
      expect(divers).toBe(ambush === 'surface' ? 1 : 0);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
    SLOW,
  );
});
