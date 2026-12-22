import { describe, expect, it } from 'vitest';
import { HOP_REACH } from '../../../src/sim/brains/enemy/hop.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { stand } from '../../support/ride-game.js';
import { SAMBOR, clearedZone, walk, zoneOf } from '../../support/sambor-route.js';
import { runTicks } from '../../support/test-game.js';

const RAVINE = zoneOf('ravine');
const ARCH_WAVE = 3;
const RIM_END = 800;
const isRaider = (fighter) => fighter.side === 'enemy';

// where each raider of the fourth wave is first seen, for a hero who waits under the arch
function arrivals() {
  const { game, zone } = clearedZone(RAVINE);
  game.arena = { left: zone.left, right: zone.right };
  Object.assign(game.stage, { waveIndex: ARCH_WAVE - 1, waveDelay: 0 });
  stand(game, game.player, zone.waves[ARCH_WAVE].at + 4);
  game.camera.x = game.player.x - 192;

  const seen = new Map();
  for (let i = 0; i < 600; i++) {
    runTicks(game, 1);
    game.player.hp = game.player.maxHp;
    // the raiders at their posts belong to the waves before, which are beaten
    const posted = game.stage.waveIndex < ARCH_WAVE;
    game.fighters = game.fighters.filter((fighter) => !posted || !isRaider(fighter));
    game.fighters
      .filter((fighter) => isRaider(fighter) && !seen.has(fighter))
      .forEach((raider) => seen.set(raider, raider.x - zone.left));
  }

  return { wave: zone.waves[ARCH_WAVE], places: [...seen.values()] };
}

describe("the Ravine's lips, which a raider may stand on over the hero's head", () => {
  it.each([
    ["the arch's floor", 804, 796],
    ['the bed by the rock stack', 484, 476],
  ])('lie no higher over %s than a raider hops', (_, foot, lip) => {
    const { left } = SAMBOR.zones[RAVINE];
    const [low, high] = [foot, lip].map((x) => groundAt(SAMBOR.terrain, left + x));

    expect(low - high).toBeLessThanOrEqual(HOP_REACH);
  });

  it.each([
    ["the arch's floor to the east rim", 822, 780],
    ['the bed to the rock stack', 500, 470],
  ])('are climbed from %s', (_, from, to) => {
    const { game, zone } = clearedZone(RAVINE);
    stand(game, game.player, zone.left + from);
    Object.assign(game, { arena: null, camera: { ...game.camera, x: game.player.x - 192 } });

    expect(walk(game, zone.left + to, { limit: 600 })).toBeLessThanOrEqual(zone.left + to);
  });

  it('are left alone by the wave at the arch: all of it comes down the scaffold', () => {
    const { wave, places } = arrivals();

    expect(places).toHaveLength(wave.kinds.length);
    expect(Math.min(...places)).toBeGreaterThan(RIM_END);
  });
});
