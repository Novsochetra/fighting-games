import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { join } from 'node:path';
import { VIEW_WIDTH } from '../../../src/config.js';
import { BOAT, RAIDER_LANE, BOAT_DECK_Y } from '../../../src/data/boats.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { arenaBounds } from '../../../src/sim/fighters/arena-bounds.js';
import { createFighter } from '../../../src/sim/fighters/create-fighter.js';
import { dropThrough, placeOnGround } from '../../../src/sim/fighters/terrain-motion.js';
import { launchRaiderBoat } from '../../../src/sim/hazards/raider-boat-launch.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { waterAt } from '../../../src/sim/stage/terrain.js';
import { pngSize } from '../../support/png-size.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame, runTicks } from '../../support/test-game.js';

const TONLE_SAP = MISSIONS.findIndex((mission) => mission.theme === 'tonleSap');
const CHASE = MISSIONS[TONLE_SAP].zones.findIndex((zone) => zone.lake);
const GAME_ROOT = join(import.meta.dirname, '../../..');
const originalRandom = Math.random;

const convoyOf = (game) => game.boats.filter((boat) => !boat.raiders);

// the convoy already under way with the hero on its second boat, and no raider about
function sailingGame() {
  const game = createTestGame();
  selectMission(game, TONLE_SAP);
  startPlay(game);
  const zone = MISSIONS[TONLE_SAP].zones[CHASE];
  const [, ferry] = convoyOf(game);
  Object.assign(game.player, { x: ferry.x + 30, y: ferry.y, facing: 1 });
  Object.assign(game.stage, { zoneIndex: CHASE, waveIndex: 0, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = ferry.x - 150;
  game.fighters = [game.player];
  runTicks(game, 2);

  return { game, ferry };
}

function hold(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    game.stage.spawnQueue = [];
    each(i);
    runTicks(game, 1);
  }
}

describe('the boat chase, as play-tested', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it("never takes the hero away on a raiders' boat as it leaves", () => {
    const { game } = sailingGame();
    launchRaiderBoat(game, { kind: 'knife', side: 1 });
    const boat = game.boats.at(-1);
    game.fighters = [game.player];
    hold(game, 200);
    expect(boat.state).not.toBe('racing');

    // on the half of its deck that lies over the convoy's, a step above it
    Object.assign(game.player, { x: boat.x + 10, y: boat.y, vy: 0, airborne: false });
    game.camera.x = game.player.x - VIEW_WIDTH / 2;
    boat.state = 'leaving';
    const x = game.player.x;
    hold(game, 30);

    expect(Math.abs(game.player.x - x)).toBeLessThan(30 * BOAT.speed * 2);
    expect(game.player.y).toBe(BOAT_DECK_Y);
  });

  it('comes alongside in its own lane in a second or two, a step above the deck', () => {
    const { game } = sailingGame();
    launchRaiderBoat(game, { kind: 'knife', side: 1 });
    const boat = game.boats.at(-1);
    let docked = null;
    hold(game, 300, (tick) => {
      docked ??= boat.state === 'docked' ? tick : null;
    });

    expect(docked).not.toBeNull();
    expect(docked).toBeLessThan(150);
    expect(boat.y).toBe(BOAT_DECK_Y - RAIDER_LANE);
  });

  it('keeps every gap in the convoy between a close shave and a jump', () => {
    const { game } = sailingGame();
    let narrowest = Infinity;
    let widest = 0;
    hold(game, 2400, () => {
      const convoy = convoyOf(game);
      for (let i = 1; i < convoy.length; i++) {
        const gap = convoy[i].x - convoy[i - 1].x - convoy[i - 1].width;
        narrowest = Math.min(narrowest, gap);
        widest = Math.max(widest, gap);
      }
    });

    expect(narrowest).toBeGreaterThanOrEqual(BOAT.minGap - 1);
    expect(widest).toBeLessThanOrEqual(BOAT.maxGap + 1);
  });

  it('lets no hero step down off a deck into the lake', () => {
    const { game } = sailingGame();

    expect(dropThrough(game, game.player)).toBe(false);
    expect(game.player.airborne).toBe(false);
  });

  it('sets a raider that blinks out over the water down on the nearest deck', () => {
    const { game, ferry } = sailingGame();
    const raider = createFighter('enemy', 'assassin', ferry.x - 8, ferry.y);
    placeOnGround(game.terrain, raider);

    expect(raider.y).toBe(BOAT_DECK_Y);
    expect(raider.x).toBeGreaterThanOrEqual(ferry.x);
    expect(raider.x).toBeLessThanOrEqual(ferry.x + ferry.width);
  });

  it('holds a raider on a lake to the zone, not the scrolling edge of the screen', () => {
    const { game, ferry } = sailingGame();
    const raider = createFighter('enemy', 'knife', ferry.x + 4, ferry.y);
    game.camera.x = ferry.x + 20;
    const bounds = arenaBounds(game, raider);

    expect(bounds.min).toBeLessThan(raider.x);
    expect(bounds.max).toBeGreaterThan(game.camera.x + VIEW_WIDTH);
  });

  it('carries the loot lying on a deck along with it', () => {
    const { game, ferry } = sailingGame();
    const piece = { kind: 'coin', x: ferry.x + 20, y: ferry.y, vx: 0, vy: 0, rolling: true };
    game.loot = [piece];
    const fromDeck = piece.x - ferry.x;
    hold(game, 60);

    expect(piece.x - ferry.x).toBeCloseTo(fromDeck, 5);
  });

  it('puts no crate out on the water', () => {
    for (const mission of MISSIONS) {
      for (const crate of mission.crates) {
        expect(waterAt(mission.terrain, crate.x), `${mission.name} ${crate.x}`).toBeNull();
      }
    }
  });

  it("never wraps the lake's sky at a seam", () => {
    const mission = MISSIONS[TONLE_SAP];
    const { folder, layers } = PAINTED_BACKDROPS[mission.theme];
    const back = layers.find((layer) => layer.name === 'back');
    const { width } = pngSize(join(GAME_ROOT, `assets/backdrops/${folder}/back.png`));

    expect((mission.length - VIEW_WIDTH) * back.parallax + VIEW_WIDTH).toBeLessThanOrEqual(width);
  });
});
