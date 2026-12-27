import { describe, expect, it } from 'vitest';
import { DECK_DEVIL } from '../../../../src/data/deck-devils.js';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';
import {
  devilFrame,
  drawDeckDevils,
  drawDevilSkirts,
  isInDevil,
} from '../../../../src/render/scene/deck-devils.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';
import { readPngAlpha } from '../../../support/png-alpha.js';

const COLUMN_PICTURE = new URL('../../../../assets/sprites/fx/bedDevil.png', import.meta.url);
const SKIRT_PICTURE = new URL('../../../../assets/sprites/fx/bedDevilNear.png', import.meta.url);
const KNEE = 14;
const framesFrom = (first, count) => Array.from({ length: count }, (_, i) => first + i);
const [RISE, TURN, GONE] = [framesFrom(0, 8), framesFrom(8, 8), framesFrom(16, 8)];

function dustOf(alpha, { frame, frameWidth, frameHeight }) {
  const rows = Array.from({ length: frameHeight }, (_, y) => y);
  const inRow = (y) =>
    Array.from({ length: frameWidth }, (_, x) => alpha(frame * frameWidth + x, y) > 0);

  return rows.map((y) => inRow(y).filter(Boolean).length);
}

const framesOver = (from, to, spent = null) =>
  Array.from({ length: to - from }, (_, i) => devilFrame({ time: from + i, spent }));
const each = (frames) => [...new Set(frames)];

describe('the strip of a dust devil', () => {
  it('rises frame by frame as it comes, then turns through a loop of its own', () => {
    expect(each(framesOver(0, DECK_DEVIL.grow))).toEqual(RISE);
    expect(each(framesOver(DECK_DEVIL.grow, 200))).toEqual(TURN);
  });

  // Bug: its rows only swayed, so it stood and wobbled; now each frame of the turn is painted, and the first follows
  // the last of the rise
  it('turns once round in its own time, from the frame its rise leads into', () => {
    const { ticks } = FX_SPRITES.bedDevil;
    const turn = framesOver(DECK_DEVIL.grow, DECK_DEVIL.grow + TURN.length * ticks);

    expect(turn).toEqual(TURN.flatMap((frame) => Array(ticks).fill(frame)));
    expect(TURN.length * ticks).toBeGreaterThanOrEqual(40);
    expect(TURN.length * ticks).toBeLessThanOrEqual(60);
  });

  // Bug: it was blown away upwards as a thin coil of wire
  it('is let go in the last eight frames of its sheet: it sinks to the ground, lower in each, and lies there', () => {
    const gone = each(framesOver(90, 90 + DECK_DEVIL.grow + 1, 90));
    const { frameWidth, frameHeight, frames } = FX_SPRITES.bedDevil;
    const { alpha } = readPngAlpha(COLUMN_PICTURE);
    const left = gone.map((frame) => dustOf(alpha, { frame, frameWidth, frameHeight }));
    const footOf = (rows) => rows.findLastIndex((count) => count > 0);
    const heightOf = (rows) => footOf(rows) + 1 - rows.findIndex((count) => count > 0);
    const heights = left.map(heightOf);

    expect(gone).toEqual(GONE);
    expect(frames).toBe(24);
    expect(new Set(left.map(footOf))).toEqual(new Set([FX_SPRITES.bedDevil.anchorY]));
    expect(heights).toEqual(heights.toSorted((first, second) => second - first));
    expect(heights.at(-1)).toBeLessThan(KNEE);
  });

  // Bug: for most of its turn a flat lid closed it like a cup
  it('is open and torn at its top all the way round, never closed by a flat lid', () => {
    const { frameWidth, frameHeight } = FX_SPRITES.bedDevil;
    const { alpha } = readPngAlpha(COLUMN_PICTURE);
    for (const frame of TURN) {
      const rows = dustOf(alpha, { frame, frameWidth, frameHeight });
      const top = rows.findIndex((count) => count > 0);

      expect(Math.max(...rows.slice(top, top + 2)), `frame ${frame}`).toBeLessThan(24);
    }
  });
});

describe('a dust devil that has gone by', () => {
  const sheets = { ready: { bedDevil: true }, images: { bedDevil: {} }, tints: null };
  const behind = (reach) => ({
    x: 400 - DECK_DEVIL.pullReach - reach,
    boat: { x: 400 },
    time: 90,
    spent: null,
  });
  const isDrawn = (devil) => {
    const { painter, drawn } = pictureRecorder();
    drawDeckDevils(painter, { game: { lakeRaid: { devils: [devil] }, terrain: {} }, sheets });

    return drawn.length > 0;
  };

  it('blows itself out behind the boat, past where it draws anybody', () => {
    expect(TURN).toContain(devilFrame(behind(-1)));
    expect(GONE.map((_, i) => devilFrame(behind(1 + 6 * i)))).toEqual(GONE);
    expect([-1, 1, 48, 49].map((reach) => isDrawn(behind(reach)))).toEqual([
      true,
      true,
      true,
      false,
    ]);
  });
});

describe('one a dust devil goes over', () => {
  const game = { lakeRaid: { devils: [{ x: 300 }] } };

  it('stands in its dust, and so throws no shadow on it', () => {
    expect(isInDevil(game, { x: 306 })).toBe(true);
    expect(isInDevil(game, { x: 330 })).toBe(false);
  });

  it('is nobody on a road without them', () => {
    expect(isInDevil({}, { x: 306 })).toBe(false);
  });
});

describe('what of a dust devil goes before the beast it passes', () => {
  const sheets = { ready: { bedDevil: true, bedDevilNear: true }, images: {}, tints: null };
  Object.keys(sheets.ready).forEach((name) => {
    sheets.images[name] = { name };
  });
  const passing = { x: 300, y: 176, time: 60, spent: null };
  const drawnBy = (draw, { boats = [], ...over } = {}) => {
    const { painter, drawn } = pictureRecorder();
    const devils = [{ ...passing, ...over }];
    draw(painter, { game: { lakeRaid: { devils }, boats, terrain: {} }, sheets });

    return drawn.map(({ name }) => name);
  };

  it('is the skirt of dust alone, and over a pool nothing: there it throws up water', () => {
    const pool = { wallow: { from: 200, to: 400 } };

    expect(drawnBy(drawDeckDevils)).toEqual(['bedDevil']);
    expect(drawnBy(drawDevilSkirts)).toEqual(['bedDevilNear']);
    expect(drawnBy(drawDevilSkirts, { boats: [pool] })).toEqual([]);
  });

  it('is gone as soon as its foot leaves the ground', () => {
    expect(drawnBy(drawDevilSkirts, { spent: 58 })).toEqual([]);
    expect(drawnBy(drawDeckDevils, { spent: 58 })).toEqual(['bedDevil']);
  });

  it('is no higher than his knee, and leaves more air than dust before him', () => {
    const { frameWidth, frameHeight, frames } = FX_SPRITES.bedDevilNear;
    const { alpha } = readPngAlpha(SKIRT_PICTURE);
    const total = (counts) => counts.reduce((sum, count) => sum + count, 0);
    for (let frame = 0; frame < frames; frame++) {
      const dust = dustOf(alpha, { frame, frameWidth, frameHeight });

      expect(total(dust.slice(0, Math.max(0, frameHeight - KNEE)))).toBe(0);
      expect(total(dust)).toBeLessThan(0.4 * frameWidth * KNEE);
    }
  });
});
