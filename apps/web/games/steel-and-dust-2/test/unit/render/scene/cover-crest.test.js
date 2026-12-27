import { describe, expect, it } from 'vitest';
import { drawLeapsBehind, isBehindCrest } from '../../../../src/render/scene/cover-crest.js';
import { drawCoversOver } from '../../../../src/render/scene/cover-stir.js';

const cart = { ready: true, image: { width: 92, height: 87 } };
const tiles = { dress: { cart } };
const mission = { covers: [{ piece: 'cart', stir: true }] };

const raider = {};
const gameWith = (leaper, own = { crest: 80 }) => ({
  tickCount: 12,
  covers: [{ x: 512, y: 192, halfWidth: 29, leaper, leapt: { tick: 10 }, ...own }],
});
const PLAIN = gameWith(raider, {});

// what is drawn in its order, and the open parts of the clip it is drawn through
function recorder() {
  const drawn = [];
  const open = [];
  const context = {
    ...{ save: () => {}, restore: () => drawn.push('whole again'), beginPath: () => {} },
    rect: (left, top, width, height) => open.push({ left, top, width, height }),
    clip: () => drawn.push('clipped'),
    drawImage: () => drawn.push('cart'),
  };
  const isSeen = (x, y) =>
    open.some(
      ({ left, top, width, height }) =>
        x >= left && x < left + width && y >= top && y < top + height,
    );

  return { painter: { context }, drawn, isSeen };
}

function leapBehind(game) {
  const { painter, drawn, isSeen } = recorder();
  const drawRaider = (fighter) => drawn.push(fighter);
  drawLeapsBehind(painter, { game, tiles, mission, drawRaider });

  return { drawn, isSeen };
}

describe('a raider leaping from behind a cover open under its load', () => {
  it('is drawn behind it and not again among those before it, until he is down', () => {
    expect(leapBehind(gameWith(raider)).drawn).toEqual(['clipped', raider, 'whole again', 'cart']);
    expect(isBehindCrest(gameWith(raider), raider)).toBe(true);
    expect(isBehindCrest(gameWith(raider), {})).toBe(false);

    expect(leapBehind(gameWith(null)).drawn).toEqual([]);
    expect(isBehindCrest(gameWith(null), raider)).toBe(false);
  });

  it('is seen over its load and past its ends, never through its wheel', () => {
    const { isSeen } = leapBehind(gameWith(raider));

    expect(isSeen(512, 111)).toBe(true);
    expect(isSeen(512, 113)).toBe(false);
    expect(isSeen(540, 170)).toBe(false);
    expect(isSeen(480, 170)).toBe(true);
    expect(isSeen(545, 170)).toBe(true);
  });

  it('has the cover laid over him once, not over the heroes too', () => {
    const { painter, drawn } = recorder();

    expect(drawCoversOver(painter, { game: gameWith(raider), tiles, mission })).toBe(false);
    expect(drawn).toEqual([]);
  });

  it('leaves every other cover as it was', () => {
    const { painter } = recorder();

    expect(leapBehind(PLAIN).drawn).toEqual([]);
    expect(isBehindCrest(PLAIN, raider)).toBe(false);
    expect(drawCoversOver(painter, { game: PLAIN, tiles, mission })).toBe(true);
  });
});
