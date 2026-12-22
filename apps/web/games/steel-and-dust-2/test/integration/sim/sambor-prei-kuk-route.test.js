import { describe, expect, it } from 'vitest';
import { openExit } from '../../../src/sim/stage/exits.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { runTicks } from '../../support/test-game.js';
import { SAMBOR, clearedZone, walkZone, zoneOf } from '../../support/sambor-route.js';
import { stand } from '../../support/ride-game.js';

const DOOR_RUN = 120;
const WALKS = [
  ['the Dry Forest', 'forest', 1140],
  ['the Moat and Causeway', 'moat', 1140],
  ['the Ravine', 'ravine', 1140],
  ['the Fig Ruin', 'fig', 1050],
  ['the Dig', 'dig', 840],
  ['the Gallery', 'gallery', 300],
];

function ride(index) {
  const { game, zone } = clearedZone(index);
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x + zone.exit.width / 2);
  const { hp } = game.player;

  runTicks(game, zone.exit.brace + zone.exit.ride + 4);

  return { game, zone, hp };
}

describe('Sambor Prei Kuk', () => {
  it.each(WALKS)('is walked across %s by its upper path, unhurt', (_, scene, to) => {
    const { game, reached } = walkZone(zoneOf(scene), { from: 20, to });

    expect(reached).toBeGreaterThanOrEqual(to);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  // nothing felled and no deck used: whoever never strikes a shore still gets on
  it.each(WALKS)('is walked across %s by its low way too', (_, scene, to) => {
    const { game, reached } = walkZone(zoneOf(scene), { from: 20, to, low: true });

    expect(reached).toBeGreaterThanOrEqual(to);
    expect(game.player.hp).toBe(game.player.maxHp);
  });

  it.each([
    ['the hollow floor down into the dig', 'fig'],
    ['the brick hoist up to the gallery', 'dig'],
    ['the brick hoist on up to the terrace', 'gallery'],
  ])('carries the heroes on %s, nobody hurt on the way', (_, scene) => {
    const index = zoneOf(scene);
    const { game, zone, hp } = ride(index);

    expect(game.stage.zoneIndex).toBe(index + 1);
    expect(game.player.hp).toBe(hp);
    expect(game.player.y).toBe(groundAt(game.terrain, game.player.x));
    expect(game.player.x).toBeGreaterThan(zone.right + 300);
  });

  it('is never a flat walk: every zone but the ferry, the gallery and the terrace has four heights', () => {
    for (const scene of ['forest', 'moat', 'ravine', 'fig', 'dig']) {
      const zone = SAMBOR.zones[zoneOf(scene)];
      const heights = new Set();
      for (let x = zone.left; x < zone.right; x += 8) {
        heights.add(groundAt(SAMBOR.terrain, x));
      }

      expect(heights.size, zone.label).toBeGreaterThanOrEqual(4);
    }
  });

  // a tile's column starts on the world's grid, so a step off it is drawn beside where it stands
  it('sets every deck of tiles and every block on the grid its ground is drawn on', () => {
    for (const deck of SAMBOR.terrain.platforms.filter(({ kind }) => kind === 'tile')) {
      expect(deck.x % 16, `deck at ${deck.x}`).toBe(0);
    }

    for (const { from, to } of SAMBOR.zones.flatMap((zone) => zone.tiles.blocks)) {
      expect([from % 16, to % 16], `block at ${from}`).toEqual([0, 0]);
    }
  });

  it('ends on the terrace with the lions, its door on one flat line', () => {
    const doorGround = new Set();
    for (let x = SAMBOR.length - DOOR_RUN; x <= SAMBOR.length; x++) {
      doorGround.add(groundAt(SAMBOR.terrain, x));
    }

    expect(SAMBOR.zones.at(-1).boss).toBe(SAMBOR.boss);
    expect(doorGround.size).toBe(1);
    expect(SAMBOR.props.at(-1).kind).toBe(SAMBOR.endWall);
  });
});
