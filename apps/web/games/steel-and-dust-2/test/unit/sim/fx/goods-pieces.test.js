import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import {
  GOODS_PIECES_SPRITE,
  PIECE_CRUMBS,
  pieceFrame,
  wareOf,
} from '../../../../src/data/goods-pieces.js';
import { LAKE_PROP_SETS } from '../../../../src/data/lake-prop-sets.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { POOL_LEVEL } from '../../../../src/data/missions/moats.js';
import { RUBBLE_MOVERS } from '../../../../src/sim/fx/rubble.js';
import { createBreakables, strikeBreakable } from '../../../../src/sim/hazards/breakables.js';
import { breakCrate, createCrates } from '../../../../src/sim/items/crates.js';
import { createLootGame } from '../../../support/loot-game.js';

const OWN = MISSIONS.findIndex((mission) => mission.goodsPieces);

function smashed(missionIndex) {
  const { game } = createLootGame();
  Object.assign(game, { missionIndex });
  game.breakables = createBreakables([{ x: 200, y: game.player.y, kind: 'jar' }]);
  const [thing] = game.breakables;
  strikeBreakable(game, thing);

  return { game, thing };
}

const kinds = ({ game }) => new Set(game.particles.map(({ kind }) => kind));

describe('the goods of Preah Khan', () => {
  it('break in pieces of their own ware, in the dust of their floor', () => {
    const { game, thing } = smashed(OWN);
    const pieces = game.particles.filter(({ kind }) => kind === 'piece');

    expect(thing.broken).toBe(true);
    expect(pieces.length).toBeGreaterThan(6);
    expect(new Set(pieces.map(({ ware }) => ware)).size).toBe(1);
    expect(kinds({ game }).has('chunk')).toBe(false);
    expect(game.summons.at(-1)).toMatchObject({ x: thing.x, behind: true });
  });

  it('are each of a ware that has pieces drawn', () => {
    const { wholes, crate } = LAKE_PROP_SETS.preahKhan;
    const looks = Object.values(wholes).flatMap((some) => some.map((look) => [look].flat()[0]));

    for (const look of [...looks, crate[0]]) {
      expect(pieceFrame({ ware: wareOf(look), shape: 2, turn: 8 })).toBeLessThan(
        GOODS_PIECES_SPRITE.frames,
      );
      expect(wareOf(look)).toBeTruthy();
    }
  });

  it('are of a known ware where a zone picks their look itself', () => {
    const looks = MISSIONS[OWN].breakables.flatMap(({ look }) => (look ? [look[0]] : []));

    expect(looks.length).toBeGreaterThan(0);
    expect(looks.filter((look) => !wareOf(look))).toEqual([]);
  });
});

describe('a ration of Preah Khan', () => {
  function opened(low) {
    const { game } = createLootGame();
    const [crate] = createCrates([{ x: 200, y: game.player.y, item: 'food', low }]);
    Object.assign(game, { missionIndex: OWN, crates: [crate] });
    breakCrate(game, crate);

    return { floor: crate.y, pieces: game.particles.filter(({ kind }) => kind === 'piece'), game };
  }

  // Bug: the clay bowl before the great face broke in wicker, whose large pieces lay on the sparrows of the wall below it.
  it('is a clay bowl where it is low: a few small shards, and rice', () => {
    const { pieces, game } = opened(true);
    const grains = game.particles.filter(({ kind }) => kind === 'grit');

    expect(pieces.length).toBeGreaterThanOrEqual(4);
    expect(pieces.length).toBeLessThanOrEqual(6);
    expect(new Set(pieces.map(({ ware }) => ware))).toEqual(new Set(['clay']));
    expect(Math.min(...pieces.map(({ shape }) => shape))).toBeGreaterThan(0);
    expect(grains.every(({ color }) => color === FX_COLORS.wareGrains.rice)).toBe(true);
  });

  it('has shards that go in crumbs as they come down past its stone', () => {
    const { floor, pieces } = opened(true);
    const [shard] = pieces;
    Object.assign(shard, { y: floor - 1, vy: 3 });
    RUBBLE_MOVERS.piece(shard, { heights: Array(80).fill(floor + 60), platforms: [] });

    expect(shard.life).toBe(PIECE_CRUMBS);
  });

  it('is a wooden crate everywhere else, whose boards lie where they fall', () => {
    const { pieces } = opened(false);

    expect(new Set(pieces.map(({ ware }) => ware))).toEqual(new Set(['wood']));
    expect(pieces.every(({ goesAt }) => goesAt === undefined)).toBe(true);
  });
});

describe('the goods of an older road', () => {
  it('break as they always did', () => {
    expect(kinds(smashed(0)).has('piece')).toBe(false);
  });
});

describe('a piece over water', () => {
  const falling = (more) => ({ kind: 'piece', x: 40, y: 194, vx: 0, vy: 3, life: 50, ...more });
  const bed = { heights: Array(80).fill(200), platforms: [] };

  it('goes under in the shallows it drifts out over, and a drop leaps where it did', () => {
    const piece = falling({ shallows: [{ from: 30, to: 60 }] });
    RUBBLE_MOVERS.piece(piece, bed);

    expect(piece).toMatchObject({ kind: 'drop', level: POOL_LEVEL });
    expect(piece.vy).toBeLessThan(0);
  });

  it('goes under in a pool cut through the road', () => {
    const piece = falling({ shallows: [] });
    RUBBLE_MOVERS.piece(piece, { ...bed, water: [{ from: 30, to: 60, level: POOL_LEVEL }] });

    expect(piece.kind).toBe('drop');
  });

  it('lies on dry ground at the same height', () => {
    const piece = falling({ shallows: [{ from: 60, to: 70 }] });
    RUBBLE_MOVERS.piece(piece, bed);

    expect(piece.kind).toBe('piece');
  });

  it('knows the shallows of its road however dry the place it broke at', () => {
    const { game } = smashed(OWN);
    const pieces = game.particles.filter(({ kind }) => kind === 'piece');

    expect(pieces.every(({ shallows }) => shallows === MISSIONS[OWN].shallows)).toBe(true);
    expect(MISSIONS[OWN].shallows.length).toBeGreaterThan(0);
  });
});
