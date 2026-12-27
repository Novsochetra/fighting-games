import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { openExit } from '../../../src/sim/stage/exits.js';
import { groundAt, platformUnder } from '../../../src/sim/stage/terrain.js';
import {
  PREAH_KHAN,
  clearedZone,
  riseAt,
  walk,
  walkZone,
  zoneOf,
} from '../../support/preah-khan-route.js';
import { stand } from '../../support/ride-game.js';
import { press, release, runTicks } from '../../support/test-game.js';

const DOOR_RUN = 120;
const WALKS = [
  ['the Laterite Road', 'road', 1140],
  ['the Outer Wall', 'wall', 1100],
  ['the Fallen Galleries', 'gallery', 950],
];
const riseOf = (hero) => GROUND_Y - hero.y;

describe('the road to Preah Khan', () => {
  it.each(WALKS)('is walked across %s by its high way, unhurt', (_, scene, to) => {
    const { game, reached } = walkZone(zoneOf(scene), { from: 24, to });

    expect(reached).toBeGreaterThanOrEqual(to);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each(WALKS)('is walked across %s by its low way too', (_, scene, to) => {
    const { game, reached } = walkZone(zoneOf(scene), { from: 24, to, low: true });

    expect(reached).toBeGreaterThanOrEqual(to);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each([
    ['the break in the bridge', 'road', 668, [48, -16]],
    ["the wall's top and its tunnel", 'wall', 680, [72, -8]],
    ["the galleries' first roof and the hall under it", 'gallery', 440, [80, -8]],
  ])('has a road over a road at %s', (_, scene, spot, [high, low]) => {
    expect(riseAt(zoneOf(scene), spot)).toBe(high);
    expect(riseAt(zoneOf(scene), spot, { low: true })).toBe(low);
  });

  it("lets him in under the bridge to the candles, and out again by the bridge's broken end", () => {
    const { game, zone, reached } = walkZone(zoneOf('road'), { from: 612, to: 324, low: true });
    expect(reached).toBeLessThanOrEqual(324);
    expect(riseOf(game.player)).toBe(0);

    walk(game, zone.left + 612, { low: true });
    expect(walk(game, zone.left + 740)).toBeGreaterThanOrEqual(zone.left + 740);
    expect(riseOf(game.player)).toBe(40);
  });

  it('lets him into the water gate, and up through its planks onto the dike', () => {
    const { game, zone } = walkZone(zoneOf('road'), { from: 880, to: 1052, low: true });
    expect(riseOf(game.player)).toBe(24);

    press(game, 'jump');
    runTicks(game, 50);
    release(game, 'jump');

    expect(riseOf(game.player)).toBe(72);
    expect(walk(game, zone.left + 1140)).toBeGreaterThanOrEqual(zone.left + 1140);
  });

  it("goes on from zone to zone at one height: the elephant's deck, the landing, the quays", () => {
    const at = (scene, offset) =>
      GROUND_Y - groundAt(PREAH_KHAN.terrain, PREAH_KHAN.zones[zoneOf(scene)].left + offset);

    expect([at('road', 1150), at('baray', -299), at('baray', -30), at('baray', 1450)]).toEqual([
      72, 72, 72, 72,
    ]);
    expect([at('baray', 1530), at('wall', -299)]).toEqual([72, 72]);
    expect([at('gallery', 958), at('moat', -299), at('moat', 80), at('moat', 508)]).toEqual([
      0, 0, 0, 0,
    ]);
    expect([at('moat', 570), at('court', -299)]).toEqual([0, 0]);
  });

  it("drops the heroes through the gate's roof onto the galleries' heap, nobody hurt", () => {
    const index = zoneOf('wall');
    const { game, zone } = clearedZone(index);
    openExit(game, zone);
    game.camera.x = zone.exit.fromCameraX;
    stand(game, game.player, zone.exit.x + zone.exit.width / 2);
    const { hp } = game.player;
    runTicks(game, zone.exit.brace + zone.exit.ride + 4);

    expect(game.stage.zoneIndex).toBe(index + 1);
    expect(game.player.hp).toBe(hp);
    expect(riseOf(game.player)).toBe(64);
  });

  it('stands a roof over the tunnel, high enough to walk into, and a road on it', () => {
    const wall = PREAH_KHAN.zones[zoneOf('wall')];
    const roof = platformUnder(PREAH_KHAN.terrain, wall.left + 660, GROUND_Y - 72);

    expect(roof?.roof).toBe(true);
    expect(groundAt(PREAH_KHAN.terrain, wall.left + 660) - roof.y).toBeGreaterThanOrEqual(64);
  });

  it('ends in the court with Krut and the door on one flat line, nothing under its steps', () => {
    const doorGround = new Set();
    for (let x = PREAH_KHAN.length - DOOR_RUN; x <= PREAH_KHAN.length; x++) {
      doorGround.add(groundAt(PREAH_KHAN.terrain, x));
    }

    expect(PREAH_KHAN.zones.at(-1).boss).toBe(PREAH_KHAN.boss);
    expect(doorGround.size).toBe(1);
    expect(PREAH_KHAN.props.at(-1).kind).toBe(PREAH_KHAN.endWall);
  });
});
