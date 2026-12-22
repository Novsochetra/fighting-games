import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { stand } from '../../support/ride-game.js';
import { hop, riseAt, riseOf, routeGame, startAt, walkTo } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomDa');
const zoneIndex = mission.zones.findIndex((zone) => zone.scene === 'cut');
const CUT = mission.zones[zoneIndex];
const VIEW = 384;

const TRUNK = 64;
const TORRENT = 0;
const SPUR = 112;
const YARD = 32;
const CAMP = 64;
const TRENCH = 16;
const LOW_BLOCK = 48;
const SADDLE = 48;
const PLANKS = 96;
const COVER = 1080;
const PLANKS_THICK = 5;
const HALF_A_MAN = 14;

function onTheRoad(offset, rise) {
  const { game, at } = routeGame('phnomDa', zoneIndex);
  startAt(game, at(offset));
  expect(riseOf(game.player)).toBe(rise);

  return { game, at };
}

describe('the two ways through the Laterite Cut', () => {
  it('goes over the torrent on the fallen trunk, up onto the knoll', () => {
    const { game, at } = onTheRoad(260, 80);

    walkTo(game, at(330));
    expect(riseOf(game.player)).toBe(TRUNK);

    hop(game, { from: at(352), to: at(392) });
    expect(riseOf(game.player)).toBe(80);
  });

  it('or through the torrent under it, and out of it by the steps at either end', () => {
    const { game, at } = onTheRoad(300, TORRENT);

    walkTo(game, at(404), { jumps: [at(338), at(358), at(373)] });
    expect(riseOf(game.player)).toBe(80);

    startAt(game, at(320));
    walkTo(game, at(260), { jumps: [at(298), at(281)] });
    expect(riseOf(game.player)).toBe(80);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it('goes down the cart ramp under the uncut spur into the yard', () => {
    const { game, at } = onTheRoad(560, SADDLE);

    walkTo(game, at(720), { jumps: [at(564)] });

    expect(riseOf(game.player)).toBe(YARD);
  });

  it('or up onto the spur and over it, down into the yard from its end', () => {
    const { game, at } = onTheRoad(586, 80);

    hop(game, { to: at(626) });
    expect(riseOf(game.player)).toBe(SPUR);

    walkTo(game, at(724));
    expect(riseOf(game.player)).toBe(SPUR);

    walkTo(game, at(790));
    expect(riseOf(game.player)).toBe(CAMP);
  });

  it('crosses the yard: down into the trench, onto the low block, down to the plank cover', () => {
    const { game, at } = onTheRoad(920, CAMP);

    walkTo(game, at(958));
    expect(riseOf(game.player)).toBe(TRENCH);

    walkTo(game, at(990), { jumps: [at(966)] });
    expect(riseOf(game.player)).toBe(LOW_BLOCK);

    walkTo(game, at(COVER));
    expect(riseOf(game.player)).toBe(YARD);
  });

  it("or over the trench on the raiders' planks, from the camp to the yard past their stack", () => {
    const { game, at } = onTheRoad(900, CAMP);

    hop(game, { from: at(926), to: at(956) });
    expect(riseOf(game.player)).toBe(PLANKS);

    walkTo(game, at(1032));
    expect(riseOf(game.player)).toBe(PLANKS);

    walkTo(game, at(COVER));
    expect(riseOf(game.player)).toBe(YARD);
  });

  it('climbs from the yard onto the planks as well', () => {
    const { game, at } = onTheRoad(1012, LOW_BLOCK);

    hop(game, { from: at(1012), to: at(990) });
    expect(riseOf(game.player)).toBe(PLANKS);

    walkTo(game, at(926));
    expect(riseOf(game.player)).toBe(CAMP);
  });

  it('is walked from the bank to the cover over the top: shelf, trunk, knoll and spur', () => {
    const { game, at } = onTheRoad(20, 48);

    walkTo(game, at(COVER), {
      jumps: [at(58), at(214), at(258), at(352), at(528), at(590), at(966)],
      limit: 2400,
    });
    expect(game.player.x).toBeGreaterThanOrEqual(at(COVER));
    expect(riseOf(game.player)).toBe(YARD);
  });

  it('and back from the cover to the bank up the cart ramp, over the knoll and the trunk', () => {
    const { game, at } = onTheRoad(COVER, YARD);

    walkTo(game, at(20), {
      jumps: [at(1034), at(956), at(618), at(462), at(282)],
      limit: 2400,
    });
    expect(game.player.x).toBeLessThanOrEqual(at(20));
    expect(riseOf(game.player)).toBe(48);
  });

  it('has a cut shelf over the first bench that a jump reaches, out to the stub it grows from', () => {
    const { game, at } = onTheRoad(150, 64);

    hop(game, { from: at(166), to: at(176) });
    expect(riseOf(game.player)).toBe(SPUR);

    walkTo(game, at(234));
    expect(riseOf(game.player)).toBe(SPUR);
  });
});

// near enough to strike or be struck; one who throws comes within the reach he throws from
const REACH = 72;
const reachOf = (kind) => (ENEMY_TYPES[kind].ranged ? ENEMY_TYPES[kind].range + 40 : REACH);

// a step past the wave's own place, where the raider behind its cover sees him too
const PAST = 4;

function waitingAt(wave, waveIndex) {
  const game = createTestGame();
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  Object.assign(game.stage, {
    zoneIndex,
    waveIndex: waveIndex - 1,
    waveDelay: 0,
    spawnQueue: [],
    roadFrom: CUT.left,
  });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  // whoever hid on the way here has been met
  game.covers
    .filter((cover) => cover.x < wave.at - VIEW / 2)
    .forEach((cover) => Object.assign(cover, { hider: null }));
  game.arena = { left: CUT.left, right: CUT.right };
  stand(game, game.player, wave.at + PAST);
  game.camera.x = Math.max(CUT.left, Math.min(CUT.right - VIEW, wave.at - 160));

  return game;
}

// the hero is held unhurt and still where the wave starts, so only the raiders' own paths can
// bring them near him
function closestApproach(wave, waveIndex) {
  const game = waitingAt(wave, waveIndex);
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

describe('the waves of the Laterite Cut', () => {
  const originalRandom = Math.random;
  beforeEach(() => {
    Math.random = seededRandom(2104);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(CUT.waves.map((wave, i) => [i + 1, wave]))(
    'bring every raider of wave %i to the hero, from where he comes in',
    (number, wave) => {
      const approaches = closestApproach(wave, number - 1);

      expect(approaches.length).toBeGreaterThanOrEqual(wave.kinds.length);
      for (const { kind, gap } of approaches) {
        expect(gap, kind).toBeLessThan(reachOf(kind));
      }
    },
  );
});

describe("the last wave's screen", () => {
  const last = CUT.waves.length - 1;
  const locked = CUT.right - VIEW;

  it('opens on the camp, with no strip of the yard below it at its left edge', () => {
    const { game } = onTheRoad(900, CAMP);
    const rises = [-HALF_A_MAN, 0, 4, 8, 12, 16].map((step) => riseAt(game, locked + step));

    expect(Math.min(...rises)).toBe(CAMP);
  });

  it('brings its raiders in on the camp, none of them under its wall', () => {
    const wave = CUT.waves[last];
    const game = waitingAt(wave, last);

    for (let tick = 0; tick < 400; tick++) {
      Object.assign(game.player, { invincible: 99, hp: game.player.maxHp });
      runTicks(game, 1);
      for (const raider of game.fighters.filter(({ side }) => side === 'enemy')) {
        if (raider.x < locked + 24 && raider.x > locked - HALF_A_MAN) {
          expect(riseOf(raider), raider.kind).toBeGreaterThanOrEqual(CAMP);
        }
      }
    }
  });

  it("keeps the plank cover's boards out of the water at the last flood", () => {
    expect(GROUND_Y - Math.min(...CUT.flood.levels)).toBeLessThan(YARD - PLANKS_THICK);
  });
});
