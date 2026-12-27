import { describe, expect, it } from 'vitest';
import { framedBox } from '../../../src/render/hud/boss-bar.js';
import { freeSide, isCrossed } from '../../../src/render/hud/boss-words.js';
import { tagLift } from '../../../src/render/fighters/player-tags.js';

describe("a flying boss's name", () => {
  it('stands on the side of the screen he is not on', () => {
    expect(freeSide(330)).toBe('left');
    expect(freeSide(60)).toBe('right');
  });

  it('is gone before his wings come over it', () => {
    const words = { side: 'left', name: 'Krut' };
    expect(isCrossed({ ...words, bossX: 240 })).toBe(false);
    expect(isCrossed({ ...words, bossX: 200 })).toBe(true);
  });
});

describe("a boss's bar", () => {
  it('ends before the buttons of a phone, and only there', () => {
    const onDesk = framedBox({ touchUsed: false, coarsePointer: false });
    const onPhone = framedBox({ touchUsed: true, coarsePointer: false });
    expect(onDesk.x + onDesk.width).toBe(348);
    expect(onPhone.x + onPhone.width).toBe(285);
  });
});

describe("two players' tags", () => {
  it('put P2 over P1 when the two stand together, on one floor or a little apart', () => {
    expect(
      tagLift([
        { x: 100, y: 180 },
        { x: 108, y: 180 },
      ]),
    ).toBe(7);
    expect(
      tagLift([
        { x: 100, y: 180 },
        { x: 108, y: 184 },
      ]),
    ).toBe(11);
    expect(
      tagLift([
        { x: 100, y: 180 },
        { x: 130, y: 180 },
      ]),
    ).toBe(0);
    expect(
      tagLift([
        { x: 100, y: 180 },
        { x: 108, y: 150 },
      ]),
    ).toBe(0);
  });
});
