import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { SAMBOR_PREI_KUK } from '../../../src/data/missions/specs/22-sambor-prei-kuk.js';
import { lampOn, shadeOn } from '../../../src/data/missions/specs/22-sambor-prei-kuk-lights.js';
import { layoutZoneLights } from '../../../src/data/missions/zone-lights.js';

const place = (light) => layoutZoneLights([light], 1000)[0];

describe('the lamps and shades of Sambor Prei Kuk', () => {
  it('light the stone from their flame, with a pool on the floor they stand on', () => {
    expect(place(lampOn('candles', 138, -16))).toMatchObject({
      kind: 'lamp',
      x: 1138,
      floor: GROUND_Y + 16,
      y: GROUND_Y + 4,
      reach: 42,
      strength: 0.9,
    });
  });

  it('light no floor from a niche, unless one is named', () => {
    expect(place(lampOn('niche', 124, 14))).toMatchObject({ y: GROUND_Y - 20, floor: null });
    expect(place(lampOn('niche', 124, 14, { reach: 52, floorRise: -16 }))).toMatchObject({
      reach: 52,
      floor: GROUND_Y + 16,
    });
  });

  it('place a shade between its two rises, as a wash is', () => {
    expect(place(shadeOn([40, 90], [24, -16], 0.3, { foot: 6 }))).toMatchObject({
      kind: 'shade',
      from: 1040,
      to: 1090,
      top: GROUND_Y - 24,
      bottom: GROUND_Y + 16,
      alphas: [0.3],
      foot: 6,
    });
  });

  it('darken no zone with a ruled see-through box: a wash of shade spans its whole zone', () => {
    const washes = SAMBOR_PREI_KUK.zones.flatMap(({ lights = [] }) =>
      lights.filter(({ kind, blend }) => kind === 'wash' && blend === 'multiply'),
    );

    expect(washes.filter(({ from, topRise }) => from > -100 || topRise !== undefined)).toEqual([]);
  });
});
