import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const mission = MISSIONS.find((one) => one.theme === 'tonleSap');
const LAID = mission.zones.filter((zone) => zone.tiles);
// near enough to strike or be struck; one who throws comes within the reach it throws from
const REACH = 76;
// so far over the road a raider stands on a floor of its own
const HIGH = 60;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);

// the hero is held unhurt and still, on the lowest or the highest floor of where the wave starts, so
// only the raiders' own ways can bring them near him; those at a post wait for a later wave
function closestApproach(zone, wave, { onTop }) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;
  Object.assign(game.stage, {
    zoneIndex: mission.zones.indexOf(zone),
    waveIndex: zone.waves.indexOf(wave) - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: zone.left,
  });
  game.fighters = [game.player];
  game.arena = { left: zone.left, right: zone.right };
  stand(game, game.player, wave.at);
  if (onTop) {
    game.player.y = floorBelow(game.terrain, wave.at, -Infinity);
  }

  game.camera.x = Math.max(zone.left, Math.min(zone.right - 384, wave.at - 160));

  sendAwayEarlier(game, zone.waves.slice(0, zone.waves.indexOf(wave)));

  return gapsTo(game, zone.waves.indexOf(wave));
}

// the raiders at the posts of the waves before this one are beaten by the time it comes
function sendAwayEarlier(game, waves) {
  const posts = waves.flatMap(({ standing = [] }) => standing.map(({ x }) => x));
  runTicks(game, 1);
  game.fighters = game.fighters.filter(
    (fighter) => fighter === game.player || !posts.some((x) => Math.abs(x - fighter.x) < 4),
  );
}

// whoever has come near leaves the road, as if beaten, so that the next of the wave comes in
function gapsTo(game, waveIndex) {
  const closest = new Map();
  const gapOf = ({ x, y }) => Math.hypot(x - game.player.x, y - game.player.y);
  const { zoneIndex } = game.stage;
  const isOfWave = ({ posted }) =>
    !posted || (posted.zone === zoneIndex && posted.wave === waveIndex);
  for (let i = 0; i < 1500; i++) {
    Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
    runTicks(game, 1);

    const raiders = game.fighters.filter(({ side }) => side === 'enemy').filter(isOfWave);
    raiders.forEach((raider) =>
      closest.set(raider, Math.min(closest.get(raider) ?? Infinity, gapOf(raider))),
    );
    game.fighters = [
      game.player,
      ...raiders.filter((raider) => raider.posted || closest.get(raider) >= reachOf(raider.kind)),
    ];
  }

  return [...closest.entries()].map(([raider, gap]) => ({ kind: raider.kind, gap }));
}

describe('the waves of the tiled zones of the Tonle Sap', () => {
  beforeEach(() => {
    Math.random = seededRandom(1313);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  // the boss stands where he comes down, and is no wave of raiders
  const waves = LAID.filter(({ boss }) => !boss).flatMap((zone) =>
    zone.waves.map((wave, i) => ({ zone, wave, name: `${zone.label} wave ${i + 1}` })),
  );

  it.each(waves)('$name comes to a hero on the boats and the rafts', ({ zone, wave }) => {
    const approaches = closestApproach(zone, wave, { onTop: false });

    expect(approaches.length).toBeGreaterThanOrEqual(wave.kinds.length);
    for (const { kind, gap } of approaches) {
      expect(gap, kind).toBeLessThan(reachOf(kind));
    }
  });

  it.each(waves)('$name comes up to a hero on the high way', ({ zone, wave }) => {
    for (const { kind, gap } of closestApproach(zone, wave, { onTop: true })) {
      expect(gap, kind).toBeLessThan(reachOf(kind));
    }
  });

  it('holds both floors: some of its raiders wait over the road', () => {
    for (const zone of LAID.filter(({ boss }) => !boss)) {
      const waiting = zone.waves.flatMap((wave) => wave.standing ?? []);

      expect(waiting.length, zone.label).toBeGreaterThanOrEqual(3);
      expect(
        waiting.some(({ raise }) => raise >= HIGH),
        zone.label,
      ).toBe(true);
    }
  });
});
