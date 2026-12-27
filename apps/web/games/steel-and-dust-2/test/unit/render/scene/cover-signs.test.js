import { describe, expect, it } from 'vitest';
import { flownBy } from '../../../../src/render/scene/cover-flight.js';
import { drawCoverTells } from '../../../../src/render/scene/cover-tells.js';
import { gameWith, picture, recorder, TELL, TILES } from '../../../support/cover-tells.js';

describe('a sign from behind the cover', () => {
  const PEEKING = { ...TELL, peeks: true, fliesOff: true, flushRise: 0 };
  const mission = { covers: [{ piece: 'cart' }] };
  const tiles = {
    dress: {
      tuft: { ...picture('hook', 12, 17), frames: [] },
      bird: TILES.dress.bird,
      cart: picture('cart', 40, 60),
    },
  };
  const shown = (hider, tick) => {
    const { painter, drawn } = recorder();
    drawCoverTells(painter, {
      game: gameWith({ hider, tuft: [4, -10] }, { tick }),
      tiles,
      mission,
    });

    return drawn;
  };

  it('has the cover laid over it, so only what is over its edge shows, and bobs', () => {
    const [sign, cart] = shown({ tell: PEEKING, ready: 0 }, 0);

    expect([sign[0], sign[1]]).toEqual(['hook', 238]);
    expect(cart).toEqual(['cart', 220, 124]);
    const tops = Array.from(
      { length: 90 },
      (_, tick) => shown({ tell: PEEKING, ready: 0 }, tick)[0][2],
    );
    expect(new Set(tops).size).toBeGreaterThan(2);
    expect(Math.min(...tops)).toBeGreaterThanOrEqual(134 - 10);
    expect(Math.max(...tops)).toBeLessThan(134);
  });

  it('is drawn as fine as it is made, its middle where a coarse one has its own', () => {
    const widths = [];
    const { painter } = recorder();
    painter.context.drawImage = (image, x, _y, width) => widths.push([image.name, x, width]);
    const fine = { ...picture('hook', 24, 34), frames: [], density: 2 };
    drawCoverTells(painter, {
      game: gameWith({ hider: { tell: PEEKING, ready: 0 }, tuft: [4, -10] }),
      tiles: { dress: { ...tiles.dress, tuft: fine } },
      mission,
    });

    expect(widths[0]).toEqual(['hook', 238, 12]);
  });

  it('stays up while the bird it frightened flies off', () => {
    const flushed = { tell: PEEKING, tick: 0 };
    const { painter, drawn } = recorder();
    const hider = { tell: PEEKING, ready: 3, fled: true };
    drawCoverTells(painter, { game: gameWith({ hider, flushed }, { tick: 2 }), tiles, mission });

    expect(drawn.map(([name]) => name)).toEqual(['hook', 'cart', 'bird-0']);
  });

  it('goes up as he gathers himself, and the cover shakes over it', () => {
    const [resting] = shown({ tell: PEEKING, ready: 0 }, 0);
    const [raised, cart] = shown({ tell: PEEKING, ready: 14 }, 0);

    expect(raised[2]).toBeLessThan(resting[2]);
    expect(cart[1]).not.toBe(220);
  });

  it('lets the bird go along the road, ever faster, and up, never straight up', () => {
    for (const age of [10, 40, 80]) {
      const { along, up } = flownBy(age);

      expect(along).toBeGreaterThan(up);
      expect(up).toBeGreaterThan(0);
    }

    expect(flownBy(90).along - flownBy(80).along).toBeGreaterThan(flownBy(10).along);
  });
});
