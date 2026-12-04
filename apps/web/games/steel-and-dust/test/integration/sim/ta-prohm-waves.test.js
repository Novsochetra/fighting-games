import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { seededRandom } from '../../support/seeded-random.js';
import { stand } from '../../support/ride-game.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const TA_PROHM = MISSIONS.find((mission) => mission.theme === 'taProhm');
// near enough to strike or be struck; one who throws comes within the reach it throws from
// (slinger.js throws up to 40 past its range)
const REACH = 72;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);

// the hero is held unhurt and still where the wave starts, so only the raiders' own paths can
// bring them near him
function closestApproach(zoneIndex, wave) {
  const game = createTestGame();
  selectMission(game, TA_PROHM.index);
  startPlay(game);
  game.gateRun = null;

  const zone = TA_PROHM.zones[zoneIndex];
  Object.assign(game.stage, {
    zoneIndex,
    waveIndex: zone.waves.indexOf(wave) - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: zone.left,
  });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.arena = { left: zone.left, right: zone.right };
  // the hero has cut through the root curtain on his way to every wave after it
  game.fences.filter((fence) => fence.x < wave.at).forEach((fence) => (fence.hits = FENCE.hits));
  stand(game, game.player, wave.at);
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

describe('the waves of Ta Prohm', () => {
  beforeEach(() => {
    Math.random = seededRandom(1515);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  TA_PROHM.zones.forEach((zone, zoneIndex) => {
    zone.waves.forEach((wave, waveIndex) => {
      it(`brings every raider of ${zone.label} wave ${waveIndex + 1} to the hero, from where it enters`, () => {
        const approaches = closestApproach(zoneIndex, wave);

        expect(approaches.length).toBeGreaterThanOrEqual(wave.kinds.length);
        for (const { kind, gap } of approaches) {
          expect(gap, kind).toBeLessThan(reachOf(kind));
        }
      });
    });
  });
});
