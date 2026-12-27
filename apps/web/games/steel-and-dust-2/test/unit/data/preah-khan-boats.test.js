import { describe, expect, it } from 'vitest';
import { PREAH_KHAN_BOATS } from '../../../src/data/preah-khan-boats.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const BOATS = new URL('../../../assets/sprites/boats/', import.meta.url);
const { elephant, oxCart, oxCartSacks, oxCartWreck } = PREAH_KHAN_BOATS;
// his hind leg stands this far in from his deck's end
const ELEPHANT_HIPS = 9;
const sheets = new Map();

function sheetOf({ file }) {
  if (!sheets.has(file)) {
    sheets.set(file, readPngAlpha(new URL(file, BOATS)));
  }

  return sheets.get(file);
}

const picturesOf = ({ under = [], ...kind }) =>
  [kind, ...under].map((picture) => ({ ...picture, density: kind.density ?? 1 }));
const PICTURES = Object.values(PREAH_KHAN_BOATS).flatMap(picturesOf);

function framesAsked({ walks, ...plays }, gait) {
  const { stands, loops, raises, drinks, sprays, topples, flees } = plays;
  const ends = [stands, loops, raises, drinks, sprays, topples, flees]
    .filter(Boolean)
    .map(({ from = 0, frames }) => from + frames);

  return Math.max(1, ...ends, walks === undefined ? 0 : walks + gait.frames);
}

// the runs of painted pixels on one row of a frame, as [first, last] columns
function runsOn(picture, frame, row) {
  const { alpha } = sheetOf(picture);
  const runs = [];
  for (let x = 0; x < picture.frameWidth; x++) {
    if (alpha(frame * picture.frameWidth + x, row) === 0) {
      continue;
    }

    const last = runs[runs.length - 1];
    if (last?.[1] === x - 1) {
      last[1] = x;
    } else {
      runs.push([x, x]);
    }
  }

  return runs;
}

// how many feet on this frame are on the next one too, just as far back as the ground goes by
function feetHeld(picture, { frames, row, step }) {
  return Array.from({ length: frames }, (_, frame) => {
    const next = runsOn(picture, (frame + 1) % frames, row).map(String);

    return runsOn(picture, frame, row).filter(([first, last]) =>
      next.includes(String([first - step, last - step])),
    ).length;
  });
}

describe("the pictures of Preah Khan's rides", () => {
  it('hold every frame their data asks for, and nothing over', () => {
    for (const kind of Object.values(PREAH_KHAN_BOATS)) {
      for (const picture of picturesOf(kind)) {
        const { width } = sheetOf(picture);
        const frames = width / (picture.frameWidth ?? width);

        expect([picture.file, frames]).toEqual([picture.file, framesAsked(picture, kind.gait)]);
      }
    }
  });

  it('lie on whole world pixels', () => {
    for (const { file, deckLeft, topY, density } of PICTURES) {
      expect([file, Math.abs(deckLeft % density), Math.abs(topY % density)]).toEqual([file, 0, 0]);
    }
  });

  it('stand on the ground their gait names', () => {
    const soles = (picture, kind) =>
      (sheetOf(picture).height - picture.topY) / (kind.density ?? 1) - kind.gait.feet;

    expect(soles(elephant.under[0], elephant)).toBe(0);
    expect(soles(oxCart, oxCart)).toBe(0);
    // the wreck lies where the cart stood
    expect(soles(oxCartWreck, { ...oxCart })).toBe(0);
  });

  it("keep an ox's nose off the beast in front, and the oxen of two carts out of step", () => {
    const { apart, leads } = oxCart;

    expect(apart.behind).toBeGreaterThanOrEqual(leads - ELEPHANT_HIPS);
    expect(oxCartSacks.gait.starts).not.toBe(oxCart.gait.starts ?? 0);
    expect(oxCartSacks.stands.period).not.toBe(oxCart.stands.period);
  });

  it('keep each foot where it came down while the beast walks over it', () => {
    const [body] = elephant.under;
    const [ox] = oxCartWreck.under;
    const { frames, stride } = elephant.gait;
    const { height } = sheetOf(ox);
    const walk = feetHeld(body, { frames, row: sheetOf(body).height - 1, step: stride * 2 });
    const { flees } = ox;
    const trot = feetHeld(ox, { frames: flees.frames, row: height - 3, step: flees.stride * 2 });

    expect(Math.min(...walk)).toBeGreaterThanOrEqual(2);
    // a trot has every foot in the air twice a stride
    expect(trot.filter((held) => held === 0)).toHaveLength(2);
  });
});
