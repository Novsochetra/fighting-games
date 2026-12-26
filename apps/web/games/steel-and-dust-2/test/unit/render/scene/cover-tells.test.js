import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { HIDE } from '../../../../src/data/ambush.js';
import { drawCoverTells } from '../../../../src/render/scene/cover-tells.js';

const picture = (name, width = 10, height = 8) => ({ ready: true, image: { name, width, height } });
const TILES = {
  dress: {
    tuft: Object.assign(picture('tuft-0'), {
      frames: [picture('tuft-0'), picture('tuft-1'), picture('tuft-2')],
    }),
    bird: Object.assign(picture('bird-0'), { frames: [picture('bird-0'), picture('bird-1')] }),
  },
};
const TELL = { sprite: 'tuft', period: 120, glintRange: 100, flush: 'bird', flushRise: 0.6 };

function recorder() {
  const drawn = [];
  const rects = [];
  const painter = {
    context: { drawImage: (image, x, y) => drawn.push([image.name, x, y]) },

    use(color) {
      this.color = color;

      return this;
    },

    rect(x, y, width, height) {
      rects.push([this.color, x, y, width, height]);

      return this;
    },
  };

  return { painter, drawn, rects };
}

// a cover at x 240 whose tell blinks its glints at tick 0 (240 is a whole number of blinks)
function gameWith(cover, { tick = 0, heroX = 40 } = {}) {
  return {
    tickCount: tick,
    player: { x: heroX, state: 'idle' },
    partner: null,
    covers: [{ x: 240, y: 184, halfWidth: 20, height: 40, hider: null, flushed: null, ...cover }],
  };
}

describe("a hidden raider's tell", () => {
  it("rests on the cover's top, peeking over it", () => {
    const { painter, drawn } = recorder();
    drawCoverTells(painter, {
      game: gameWith({ hider: { tell: TELL } }, { tick: 100 }),
      tiles: TILES,
    });

    expect(drawn).toEqual([['tuft-0', 235, 144 + 3 - 8]]);
  });

  it('sits where the cover puts it, off the middle of its top', () => {
    const { painter, drawn } = recorder();
    const game = gameWith({ hider: { tell: TELL }, tuft: [10, 4] }, { tick: 100 });
    drawCoverTells(painter, { game, tiles: TILES });

    expect(drawn).toEqual([['tuft-0', 245, 148 + 3 - 8]]);
  });

  it('hangs down over the edge as far as it says', () => {
    const { painter, drawn } = recorder();
    const game = gameWith({ hider: { tell: { ...TELL, sink: 7 } } }, { tick: 100 });
    drawCoverTells(painter, { game, tiles: TILES });

    expect(drawn).toEqual([['tuft-0', 235, 144 + 7 - 8]]);
  });

  it('holds each twitch frame as long as its tell says', () => {
    const { painter, drawn } = recorder();
    const game = gameWith(
      { hider: { tell: { ...TELL, twitch: 10 } } },
      { tick: 120 * 2 - 240 + 9 },
    );
    drawCoverTells(painter, { game, tiles: TILES });

    expect(drawn[0][0]).toBe('tuft-0');
  });

  it('twitches through its frames at the start of each period', () => {
    const { painter, drawn } = recorder();
    const game = gameWith({ hider: { tell: TELL } }, { tick: 120 * 3 - 240 + 7 });
    drawCoverTells(painter, { game, tiles: TILES });

    expect(drawn[0][0]).toBe('tuft-1');
  });

  it('shakes through its twitch while he gathers himself to leap', () => {
    const frames = [0, 1, 2, 3].map((ready) => {
      const { painter, drawn } = recorder();
      drawCoverTells(painter, { game: gameWith({ hider: { tell: TELL, ready } }), tiles: TILES });

      return drawn[0][0];
    });

    expect(frames).toEqual(['tuft-0', 'tuft-1', 'tuft-2', 'tuft-2']);
  });

  it('blinks two glints beside it while a hero is within its range, and none further off', () => {
    const near = recorder();
    drawCoverTells(near.painter, {
      game: gameWith({ hider: { tell: TELL } }, { heroX: 150 }),
      tiles: TILES,
    });
    const far = recorder();
    drawCoverTells(far.painter, {
      game: gameWith({ hider: { tell: TELL } }, { heroX: 120 }),
      tiles: TILES,
    });

    expect(near.rects).toEqual([
      [FX_COLORS.coverGlint, 237, 146, 1, 1],
      [FX_COLORS.coverGlint, 242, 146, 1, 1],
    ]);
    expect(far.rects).toEqual([]);
  });

  it('keeps its glints dark between blinks', () => {
    const { painter, rects } = recorder();
    const game = gameWith({ hider: { tell: TELL } }, { heroX: 200, tick: HIDE.glintEvery - 1 });
    drawCoverTells(painter, { game, tiles: TILES });

    expect(rects).toEqual([]);
  });

  it('shows nothing over a cover nobody hides behind', () => {
    const { painter, drawn, rects } = recorder();
    drawCoverTells(painter, { game: gameWith({}, { heroX: 230 }), tiles: TILES });

    expect([...drawn, ...rects]).toEqual([]);
  });
});

describe('a cover a raider has left', () => {
  it('lets the bird he startled climb out of it, its frames once', () => {
    const flushed = { tell: TELL, tick: 50 };
    const shown = (tick) => {
      const { painter, drawn } = recorder();
      drawCoverTells(painter, { game: gameWith({ flushed }, { tick }), tiles: TILES });

      return drawn;
    };

    expect(shown(50)).toEqual([['bird-0', 235, 144 - 8]]);
    expect(shown(58)[0][0]).toBe('bird-1');
    expect(shown(58)[0][2]).toBeLessThan(144 - 8);
    expect(shown(66)).toEqual([]);
  });

  it('shows the bird flying off, not the tell, while a raider whose tell fled still gathers himself', () => {
    const flushed = { tell: TELL, tick: 50 };
    const hider = { kind: 'assassin', tell: TELL, ready: 3, fled: true };
    const { painter, drawn } = recorder();
    drawCoverTells(painter, { game: gameWith({ hider, flushed }, { tick: 50 }), tiles: TILES });

    expect(drawn).toEqual([['bird-0', 235, 144 - 8]]);
  });

  it('lets two dry leaves fall from a tell that sheds, at the start of each twitch only', () => {
    const shedding = { ...TELL, drops: true };
    const hider = { kind: 'assassin', tell: shedding, ready: 0 };
    const leaves = (tick) => {
      const { painter, rects } = recorder();
      drawCoverTells(painter, { game: gameWith({ hider }, { tick }), tiles: TILES });

      return rects.filter(([color]) => color === FX_COLORS.coverLeaf);
    };

    expect(leaves(0)).toHaveLength(2);
    expect(leaves(60)).toEqual([]);
  });

  it('carries a bird that flies away aside as well as up, so it leaves the picture', () => {
    const { painter, drawn } = recorder();
    const flushed = { tell: { ...TELL, flushAway: 2.5 }, tick: 50 };
    drawCoverTells(painter, { game: gameWith({ flushed }, { tick: 58 }), tiles: TILES });

    expect(drawn).toEqual([['bird-1', 235 + 20, 144 - 8 - 5]]);
  });

  it('holds still where it burst for a tell whose flush does not climb', () => {
    const { painter, drawn } = recorder();
    const flushed = { tell: { ...TELL, flushRise: undefined }, tick: 50 };
    drawCoverTells(painter, { game: gameWith({ flushed }, { tick: 58 }), tiles: TILES });

    expect(drawn).toEqual([['bird-1', 235, 144 - 8]]);
  });

  it('levels a bird off at its ceiling, so it leaves by the side and not behind the panels', () => {
    const { painter, drawn } = recorder();
    const flushed = { tell: { ...TELL, flushAway: 2, flushCeiling: 130 }, tick: 0 };
    drawCoverTells(painter, { game: gameWith({ flushed }, { tick: 15 }), tiles: TILES });

    // 9 rows up from a top of 136 without a ceiling
    expect(drawn[0][2]).toBe(130);
  });

  it('hops the way a flush that hops asks, and lands where it began', () => {
    const tell = { sprite: 'tuft', flush: 'bird', flushTicks: 8, flushHop: 10 };
    const topAt = (tick) => {
      const { painter, drawn } = recorder();
      drawCoverTells(painter, {
        game: gameWith({ flushed: { tell, tick: 0 } }, { tick }),
        tiles: TILES,
      });

      return drawn[0][2];
    };

    expect(topAt(0)).toBe(136);
    expect(topAt(8)).toBe(126);
  });

  it('takes its roofed tell under a ceiling, in hiding and in leaving', () => {
    const tell = { ...TELL, roofed: { sprite: 'bird', flush: 'tuft' } };
    const terrain = { ceilings: [{ from: 200, to: 300, bottom: 90 }] };
    const shown = (cover) => {
      const { painter, drawn } = recorder();
      drawCoverTells(painter, { game: { ...gameWith(cover, { tick: 0 }), terrain }, tiles: TILES });

      return drawn[0][0];
    };

    expect(shown({ hider: { tell } })).toBe('bird-0');
    expect(shown({ flushed: { tell, tick: 0 } })).toBe('tuft-0');
    expect(shown({ x: 400, hider: { tell } })).toBe('tuft-0');
  });

  it('shows nothing for a tell with no bird', () => {
    const { painter, drawn } = recorder();
    const game = gameWith({ flushed: { tell: { sprite: 'tuft' }, tick: 0 } });
    drawCoverTells(painter, { game, tiles: TILES });

    expect(drawn).toEqual([]);
  });
});
