import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { FX_SCALE, FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { KEG } from '../../../src/data/kegs.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { OUTER_WALL } from '../../../src/data/missions/specs/23-preah-khan-wall.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = new URL('../../../assets/', import.meta.url);
const pictureUrl = (name) => new URL(`backdrops/preah-khan/${name}.png`, ASSETS);
const sizeOf = (name) => readPngAlpha(pictureUrl(name));
const { pkFall } = PREAH_KHAN.rides;

describe('the Outer Wall, as its numbers and its pictures say', () => {
  it('has every picture of the fall through the roof', () => {
    const { frames, ends, lip, birds, burst, stones } = pkFall.breaks;
    const pieces = [lip, burst, stones, ...pkFall.shaft.layers].map(({ name }) => name);
    const names = [...frames, ...birds.frames, ends, ...pieces];

    names.forEach((name) => expect(existsSync(fileURLToPath(pictureUrl(name))), name).toBe(true));
  });

  it('hangs the broken foot of the hall over the top of the road he falls onto', () => {
    expect(sizeOf('wall/fall-shaft').height).toBeGreaterThan(pkFall.shaft.height);
  });

  it("throws the raider's shadow on the hide's own skin", () => {
    const hide = sizeOf('wall/hide-windbreak');

    PREAH_KHAN.dress['tell-shadow'].frames.forEach((name) => {
      const { width, height } = sizeOf(name);
      expect([width, height]).toEqual([hide.width, hide.height]);
    });
  });

  // Bug: two of the three were cut from one and the same frame, so his first stir showed nothing.
  it('moves that shadow in each of its beats', () => {
    const { frames } = PREAH_KHAN.dress['tell-shadow'];
    const drawn = frames.map((name) => readFileSync(pictureUrl(name)).toString('base64'));

    expect(new Set(drawn).size).toBe(frames.length);
  });

  it('swells the hide in its frame while a gust blows, its frame where it was', () => {
    const { frames, wind } = PREAH_KHAN.dress['hide-windbreak'];
    const { width, height } = sizeOf('wall/hide-windbreak');
    const half = frames.length / 2;

    expect(wind).toBe(true);
    expect(frames.slice(half).some((name) => frames.slice(0, half).includes(name))).toBe(false);
    frames.map(sizeOf).forEach((frame) => {
      expect([frame.width, frame.height]).toEqual([width, height]);
    });
  });

  it("ends the barricade against the step of the gate's roof, not over it", () => {
    const [line] = OUTER_WALL.fences;
    const { frameWidth, anchorX } = LAKE_SPRITES[LAKE_PROP_SETS.preahKhan.fence];

    expect(line - anchorX + frameWidth).toBeLessThanOrEqual(OUTER_WALL.exit.at);
  });

  it('has a keg of its own at the size of the scene’s pixels, its foot on the stone', () => {
    const { keg } = LAKE_PROP_SETS.preahKhan;
    const { frameWidth, frameHeight, frames, anchorX, anchorY } = FX_SPRITES[keg];
    const picture = readPngAlpha(new URL(`sprites/fx/${keg}.png`, ASSETS));
    const { width, height, colorKey } = picture;

    expect([width, height]).toEqual([frameWidth * frames, frameHeight]);
    expect([anchorX % 2, anchorY % 2]).toEqual([0, 0]);
    for (let y = 0; y < height; y += 2) {
      for (let x = 0; x < width; x += 2) {
        const square = [
          colorKey(x, y),
          colorKey(x + 1, y),
          colorKey(x, y + 1),
          colorKey(x + 1, y + 1),
        ];
        expect(new Set(square).size, `${x}, ${y}`).toBe(1);
      }
    }

    // its last row is the first of the stone it stands on
    expect(KEG.setIn + (frameHeight - anchorY) * FX_SCALE).toBe(1);
  });
});
