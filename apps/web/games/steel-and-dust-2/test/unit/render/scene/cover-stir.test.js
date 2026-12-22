import { describe, expect, it } from 'vitest';
import {
  drawCoverStir,
  drawCoversOver,
  flight,
  shakeOffset,
} from '../../../../src/render/scene/cover-stir.js';

const piece = (width, height) => ({ ready: true, image: { width, height } });
const tiles = { dress: { 'hide-hut': piece(48, 40), 'sprung-mat': piece(16, 10) } };
const mission = { covers: [{ piece: 'hide-hut', stir: true, sprung: 'sprung-mat' }] };
const TELL = {};

function recorder() {
  const drawn = [];
  const context = { drawImage: (image, x, y) => drawn.push([image.width, x, y]) };

  return { painter: { context }, drawn };
}

const gameWith = (cover, tickCount) => ({ covers: [cover], tickCount });

describe('a cover giving its raider up', () => {
  it('shakes a pixel each way while he gathers himself', () => {
    expect([1, 2, 3, 4, 5].map(shakeOffset)).toEqual([-1, 1, 1, -1, -1]);

    const { painter, drawn } = recorder();
    const cover = { x: 100, y: 184, hider: { ready: 2, tell: TELL } };

    drawCoverStir(painter, { game: gameWith(cover, 0), tiles, mission });

    expect(drawn).toEqual([[48, 101 - 24, 144]]);
  });

  it('is drawn at rest too when it stands in front of a deck, and in the one place', () => {
    const inFront = { covers: [{ piece: 'hide-hut', stir: true, front: true }] };
    const drawnFor = (cover, laid) => {
      const { painter, drawn } = recorder();
      drawCoverStir(painter, { game: gameWith(cover, 0), tiles, mission: laid });

      return drawn;
    };

    expect(drawnFor({ x: 100, y: 184 }, inFront)).toEqual([[48, 76, 144]]);
    expect(drawnFor({ x: 100, y: 184, hider: { ready: 0 } }, inFront)).toEqual([[48, 76, 144]]);
    expect(drawnFor({ x: 100, y: 184 }, mission)).toEqual([]);
  });

  it('is drawn over him for his first ticks out, so he rises from behind it', () => {
    const cover = { x: 100, y: 184, leaper: {}, leapt: { tell: TELL, tick: 10, side: 1 } };

    const early = recorder();
    drawCoversOver(early.painter, { game: gameWith(cover, 14), tiles, mission });

    const late = recorder();
    drawCoversOver(late.painter, { game: gameWith(cover, 30), tiles, mission });

    expect(early.drawn).toHaveLength(1);
    expect(late.drawn).toHaveLength(0);
  });

  it('says whether it was drawn over him, so the heroes can be drawn over it again', () => {
    const cover = { x: 100, y: 184, leaper: {}, leapt: { tell: TELL, tick: 10, side: 1 } };

    expect(drawCoversOver(recorder().painter, { game: gameWith(cover, 14), tiles, mission })).toBe(
      true,
    );
    expect(drawCoversOver(recorder().painter, { game: gameWith(cover, 30), tiles, mission })).toBe(
      false,
    );
  });

  it('throws its loose part up and away from the way he leaps, fading as it falls', () => {
    const start = flight({ x: 100, top: 160, side: 1 }, 0);
    const later = flight({ x: 100, top: 160, side: 1 }, 10);

    expect(start).toEqual({ x: 100, y: 160, alpha: 1 });
    expect(later.x).toBeLessThan(100);
    expect(later.y).toBeLessThan(160);
    expect(flight({ x: 100, top: 160, side: 1 }, 31).alpha).toBeLessThan(1);
  });

  it('does none of it for a cover that does not stir', () => {
    const { painter, drawn } = recorder();
    const cover = { x: 100, y: 184, hider: { ready: 2, tell: {} } };
    const still = { covers: [{ piece: 'hide-hut' }] };

    drawCoverStir(painter, { game: gameWith(cover, 0), tiles, mission: still });

    expect(drawn).toEqual([]);
  });
});

describe('a cover that stands without its loose part once it has flown', () => {
  it('is drawn bare over its raider as he rises from behind it', () => {
    const bare = { ready: true, image: { width: 47, height: 40 } };
    const hut = { ...piece(48, 40), wakes: 'sprung', awake: bare };
    const cover = { x: 100, y: 184, leaper: {}, leapt: { tell: TELL, tick: 10, side: 1 } };
    const { painter, drawn } = recorder();

    drawCoversOver(painter, {
      game: gameWith(cover, 12),
      tiles: { dress: { 'hide-hut': hut } },
      mission,
    });

    expect(drawn.map(([width]) => width)).toEqual([47]);
  });
});
