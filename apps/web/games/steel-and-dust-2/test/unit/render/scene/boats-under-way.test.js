import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, BOAT_KINDS, RAIDER_LANE } from '../../../../src/data/boats.js';
import { boatsUnderWay, boatsWithWakes } from '../../../../src/render/scene/boats-under-way.js';

const ferry = {
  kind: 'pdFerry',
  x: 300,
  y: BOAT_DECK_Y,
  width: BOAT_KINDS.pdFerry.width,
  sailing: true,
  mooring: 900,
};
const alongside = {
  kind: 'pdPunt',
  x: 208,
  y: BOAT_DECK_Y - RAIDER_LANE,
  width: BOAT_KINDS.pdPunt.width,
  side: -1,
  state: 'docked',
  raiders: [],
  target: ferry,
};

const hasWake = (changes = {}, cameraX = 100) =>
  boatsWithWakes({ boats: [{ ...alongside, ...changes }], cameraX }).length === 1;

describe('a poled boat lying astern of the ferry she came for', () => {
  it('keeps her wake while the ferry draws her along, with no way of her own', () => {
    expect(hasWake()).toBe(true);
    expect(boatsUnderWay({ boats: [alongside], cameraX: 100 })).toEqual([]);
  });

  it('has none once the ferry stops, held up or at her mooring', () => {
    expect(hasWake({ target: { ...ferry, sailing: false } })).toBe(false);
    expect(hasWake({ target: { ...ferry, x: ferry.mooring } })).toBe(false);
  });

  it('has none out of sight', () => {
    expect(hasWake({}, 2000)).toBe(false);
  });
});

describe('the stone boats, which lay water of their own', () => {
  it.each(['bcWarBoat', 'bcSoldierBoat'])('get no wake under a sailing %s', (kind) => {
    const underWay = { kind, x: 208, y: BOAT_DECK_Y, width: BOAT_KINDS[kind].width, sailing: true };
    const boats = [{ ...underWay, mooring: 900 }];

    expect(boatsUnderWay({ boats, cameraX: 100 })).toEqual(boats);
    expect(boatsWithWakes({ boats, cameraX: 100 })).toEqual([]);
  });
});

describe('any other boat alongside', () => {
  it('has no wake, ahead of the ferry or with an engine of her own', () => {
    expect(hasWake({ side: 1 })).toBe(false);
    expect(hasWake({ kind: 'speedboat' })).toBe(false);
  });
});
