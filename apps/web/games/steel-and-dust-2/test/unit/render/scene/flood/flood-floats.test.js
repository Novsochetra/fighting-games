import { describe, expect, it } from 'vitest';
import {
  drawFloats,
  footOf,
  placeFloat,
} from '../../../../../src/render/scene/flood/flood-floats.js';
import { sketchContext } from '../../../../support/flood-art.js';
import { floodedTerrain, rowAt, standingFlood } from '../../../../support/flood-game.js';

// the breach's bed lies at -16 from 300 to 364, a dike at 16 after it, hollow from 500 to 560
const zone = { tiles: { hollows: [{ from: 500, to: 560, bottom: rowAt(8), floor: 240 }] } };
const float = (x, more = {}) => ({ x, piece: 'boat', sink: 1, bob: 0, ...more });
const foot = (rise, x, more) =>
  184 - footOf(float(x, more), { terrain: floodedTerrain(rise), zone, tick: 0 });

describe('what floats on the flood', () => {
  it('rides the level, a little sunk', () => {
    expect([0, 6, 12].map((rise) => foot(rise, 330))).toEqual([-1, 5, 11]);
  });

  it('lies aground until there is water enough, on the bottom or on the bank', () => {
    expect(foot(-30, 330)).toBe(-16);
    expect(foot(6, 400)).toBe(16);
  });

  it('rides under the road where that is hollow', () => {
    expect(foot(4, 530)).toBe(3);
  });

  it('goes behind the deck it is lifted against, and is gone once all but under it', () => {
    const boat = { name: 'boat', width: 60, height: 16 };
    const place = (rise) =>
      placeFloat(float(530), boat, { terrain: floodedTerrain(rise), zone, tick: 0 });
    expect(place(-8)).toMatchObject({ left: 500, hidden: 0 });
    expect(place(0).hidden).toBe(7);
    expect(place(4)).toBeNull();
  });

  it('is drawn with its foot there, in front of nothing off the screen', () => {
    const picture = { ready: true, image: { name: 'boat', width: 60, height: 20 } };
    const tiles = { dress: { boat: { ...picture, frames: [] } } };
    const flood = standingFlood(6, {
      floats: [float(330), float(900), float(340, { piece: 'x' })],
    });
    const context = sketchContext();
    const scene = { zone, terrain: floodedTerrain(6), tiles, tick: 0, cameraX: 100, halo: null };
    drawFloats(context, { flood, ...scene });
    expect(context.drawn).toHaveLength(1);
    expect(context.drawn[0].at).toEqual([0, 0, 60, 20, 300, rowAt(5) - 20, 60, 20]);
  });
});
