import { describe, expect, it } from 'vitest';
import { PREAH_KHAN } from '../../../src/data/backdrops/preah-khan.js';
import { LAKE_PROP_SETS } from '../../../src/data/lake-prop-sets.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS, MISSION_SPECS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const isTheRoad = ({ theme }) => theme === 'preahKhan';
const { zones } = MISSION_SPECS.find(isTheRoad);
const starts = MISSIONS.find(isTheRoad).zones.map(({ left }) => left);
const { crate, lowCrate, wholes, breakables } = LAKE_PROP_SETS.preahKhan;
const framesOf = (kind) => wholes[kind].flat();

// so many pixels of a thing the eye knows again
const BIG = 900;
// how many rows of the great face's chin and neck may be hidden by what stands on the landing before it
const LOW = 11;

function heightOf(frame) {
  const { file, frameWidth, frameHeight } = LAKE_SPRITES[breakables];
  const sheet = readPngAlpha(new URL(`../../../assets/sprites/lake/${file}`, import.meta.url));
  const columns = Array.from({ length: frameWidth }, (_, i) => frame * frameWidth + i);
  const rows = Array.from({ length: frameHeight }, (_, row) => row);

  return frameHeight - rows.find((row) => columns.some((x) => sheet.alpha(x, row) > 0));
}

function isBig(piece) {
  const { file } = PREAH_KHAN.dress[piece];
  const { width, height } = readPngAlpha(
    new URL(`../../../assets/backdrops/preah-khan/${file}.png`, import.meta.url),
  );

  return width * height > BIG;
}

const LAID = zones.flatMap(({ dress = [] }, i) =>
  dress.map(([at, name]) => [name, starts[i] + at]),
);

describe('what stands about on the road to Preah Khan', () => {
  // what stands on a border is laid by the zones of both sides, at one spot
  it('has no big thing at two spots', () => {
    const names = [...new Set(LAID.map(([name]) => name))].filter(isBig);
    const spotsOf = (piece) => new Set(LAID.filter(([name]) => name === piece).map(([, x]) => x));

    expect(names.length).toBeGreaterThan(0);
    expect(names.filter((name) => spotsOf(name).size > 1)).toEqual([]);
  });

  it('packs nothing but food in the crate food comes in', () => {
    expect(framesOf('crate').filter((frame) => crate.includes(frame))).toEqual([]);
  });

  it('sets no crate before the great face', () => {
    expect(zones.filter(({ crateLow }) => crateLow).map(({ scene }) => scene)).toEqual(['wall']);
  });

  it('stands nothing tall on the landing before the great face', () => {
    const lake = zones.find(({ scene }) => scene === 'baray');
    const ware = lake.breakables.find(([at]) => at > 1448);

    expect(Math.max(...[...lowCrate, ...ware[4].look].map(heightOf))).toBeLessThanOrEqual(LOW);
  });

  it('has every look of a thing on its sheet, and no two kinds alike', () => {
    const { frames } = LAKE_SPRITES[breakables];
    const all = Object.keys(wholes).flatMap((kind) => [...new Set(framesOf(kind))]);

    expect(Math.max(...all, ...crate, ...lowCrate)).toBeLessThan(frames);
    expect(new Set(all).size).toBe(all.length);
  });

  it('gives a hero something to strike on the quiet stretch before the elephant', () => {
    const spots = zones[0].breakables.map(([at]) => 300 + at);

    expect(spots.filter((x) => x > 1480 && x < 1760).length).toBeGreaterThanOrEqual(2);
  });
});
