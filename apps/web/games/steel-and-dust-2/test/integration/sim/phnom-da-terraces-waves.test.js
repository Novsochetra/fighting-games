import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { routeGame } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { stand } from '../../support/ride-game.js';
import { runTicks } from '../../support/test-game.js';

const MISSION = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const ZONE_INDEX = MISSION.zones.findIndex((zone) => zone.scene === 'terraces');
const TERRACES = MISSION.zones[ZONE_INDEX];
// the middle of the level floor past the breach
const FIRST_TERRACE = 336;
// down in the vault that has fallen in under the last terrace's end
const LOW_WAY = 1004;

// a whole wave played out, on a busy machine
const SLOW = 20000;

const originalRandom = Math.random;

// as near as a raider waits for its turn to strike, on the hero's level or a hop from it; one who
// throws comes within the reach it throws from
const REACH = 96;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);

// the hero is held unhurt and still where the wave starts, so only the raiders' own paths can bring
// them near him
function closestApproach(wave, { onDeck = false, from = wave.at } = {}) {
  const { game, zone } = routeGame('phnomDa', ZONE_INDEX);
  const waveIndex = zone.waves.indexOf(wave) - 1;
  Object.assign(game.stage, { waveIndex, waveDelay: 0, spawnQueue: [], roadFrom: zone.left });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = { left: zone.left, right: zone.right };
  stand(game, game.player, from);
  if (onDeck) {
    game.player.y = floorBelow(game.terrain, from, -Infinity);
  }

  game.camera.x = Math.max(zone.left, Math.min(zone.right - 384, wave.at - 160));

  const closest = new Map();
  for (let tick = 0; tick < 900; tick++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);
    for (const raider of game.fighters.filter((fighter) => fighter.side === 'enemy')) {
      const gap = Math.hypot(raider.x - game.player.x, raider.y - game.player.y);
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gap));
    }
  }

  return [...closest.entries()].map(([raider, gap]) => ({ kind: raider.kind, gap }));
}

describe('the waves of the Brick Terraces', () => {
  beforeEach(() => {
    Math.random = seededRandom(2121);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(TERRACES.waves.map((wave, i) => [i + 1, wave]))(
    'brings every raider of wave %i to the hero, from where it enters',
    (_, wave) => {
      const approaches = closestApproach(wave);

      expect(approaches.length).toBeGreaterThanOrEqual(wave.kinds.length);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
    SLOW,
  );

  it(
    'brings every raider of the first wave over the breach to a hero on the first terrace',
    () => {
      const [first] = TERRACES.waves;
      const approaches = closestApproach(first, { from: TERRACES.left + FIRST_TERRACE });

      expect(approaches.length).toBeGreaterThanOrEqual(first.kinds.length);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
    SLOW,
  );

  it(
    'sends the divers of the collapse up to a hero who stayed on the terrace over them',
    () => {
      const divers = TERRACES.waves.find((wave) => wave.ambush === 'surface');
      const approaches = closestApproach(divers, { onDeck: true });

      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
    SLOW,
  );

  it.each([
    ['on the wall of their camp', 878, { onDeck: true }],
    ['on the paving over the fallen vault', 988, { onDeck: true }],
    ['down in the fallen vault', LOW_WAY, {}],
  ])(
    'brings every raider of the last wave to a hero %s',
    (_, offset, look) => {
      const last = TERRACES.waves.at(-1);
      const from = MISSION.zones[ZONE_INDEX].left + offset;
      const approaches = closestApproach(last, { ...look, from });

      expect(approaches.length).toBeGreaterThanOrEqual(last.kinds.length);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
    SLOW,
  );
});
