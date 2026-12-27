import { describe, expect, it } from 'vitest';
import { HIDE } from '../../../../src/data/ambush.js';
import { drawHideTell } from '../../../../src/render/scene/ambient/hide-tell.js';

const colors = { bird: 'b', hat: ['straw', 'shade', 'edge'] };

function recorder() {
  const calls = [];
  let colour = null;
  const context = {
    save: () => calls.push(['save']),
    restore: () => calls.push(['restore']),
    beginPath: () => {},
    rect: (...args) => calls.push(['clip', ...args]),
    clip: () => {},
    drawImage: () => calls.push(['puff']),
    translate: () => {},
    scale: () => {},
  };
  const painter = {
    context,

    use: (next) => {
      colour = next;

      return painter;
    },

    alpha: () => painter,
    rect: (...args) => calls.push(['rect', colour, ...args]) && painter,
  };

  return { painter, calls };
}

const cover = (extra) => ({
  x: 100,
  y: 184,
  halfWidth: 30,
  height: 36,
  hider: null,
  leaper: null,
  flushed: null,
  ...extra,
});
const sprites = { 'tide-part-3': { ready: true, image: { width: 20, height: 20 } } };

describe('a raider hiding behind his cover', () => {
  it('shows only the straw hat over the cover while he gathers himself, clipped at its top', () => {
    const { painter, calls } = recorder();
    const game = { camera: { x: 0 }, tickCount: 0, covers: [cover({ hider: { ready: 4 } })] };
    drawHideTell(painter, { tick: 0, colors, game, sprites });

    expect(calls).toContainEqual(['clip', 0, 0, 384, 148]);
    expect(calls.filter((call) => call[1] === 'straw').length).toBe(4);
    expect(calls.some((call) => call[1] === 'shade' && call[4] === 1 && call[5] === 1)).toBe(false);
  });

  it('rises with his head and shoulders under the hat in his last ticks', () => {
    const { painter, calls } = recorder();
    const game = {
      camera: { x: 0 },
      tickCount: 0,
      covers: [cover({ hider: { ready: HIDE.ready } })],
    };
    drawHideTell(painter, { tick: 0, colors, game, sprites });

    expect(calls.filter((call) => call[1] === 'edge').length).toBeGreaterThan(5);
  });

  it('stands behind a cover that comes to a point, his straw falling on a plane of its own', () => {
    const drawn = (part, ready) => {
      const { painter, calls } = recorder();
      const game = { camera: { x: 0 }, tickCount: 0, covers: [cover({ hider: { ready } })] };
      drawHideTell(painter, { tick: 0, colors, game, sprites, effect: { part } });

      return calls;
    };
    const man = drawn('man', HIDE.ready);
    const rowsOf = (calls, colour) =>
      calls.filter((call) => call[1] === colour).map(([, , , y]) => y);

    expect(man.some(([kind]) => kind === 'clip')).toBe(false);
    // the hat's first row to his last one, with no row of air under him down past the cover's top
    expect(Math.max(...rowsOf(man, 'edge'))).toBeGreaterThan(148 + 8);
    expect(rowsOf(man, 'b')).toEqual([]);
    expect(rowsOf(drawn('straw', HIDE.ready), 'straw')).toEqual([]);
    expect(rowsOf(drawn('straw', HIDE.ready), 'b').length).toBe(3);
  });

  it('draws no figure where the scene gives no hat, only the drops that fall as he stirs', () => {
    const { painter, calls } = recorder();
    const game = {
      camera: { x: 0 },
      tickCount: 0,
      covers: [cover({ hider: { ready: HIDE.ready } })],
    };
    drawHideTell(painter, { tick: 0, colors: { bird: 'b' }, game, sprites });

    const drawn = calls.filter(([kind]) => kind === 'rect');

    expect(drawn.length).toBe(3);
    expect(
      drawn.every(([, colour, , , width, height]) => `${colour}${width}${height}` === 'b11'),
    ).toBe(true);
  });

  it('bursts the cover as he leaps, not when the crow fled', () => {
    const fled = { tell: { flees: true }, tick: 0 };
    const quiet = recorder();
    drawHideTell(quiet.painter, {
      tick: 30,
      colors,
      game: { camera: { x: 0 }, tickCount: 30, covers: [cover({ flushed: fled })] },
      sprites,
    });
    const leaping = recorder();
    const leaper = {};
    drawHideTell(leaping.painter, {
      tick: 30,
      colors,
      game: { camera: { x: 0 }, tickCount: 30, covers: [cover({ flushed: fled, leaper })] },
      sprites,
    });

    expect(quiet.calls.some((call) => call[0] === 'puff')).toBe(false);
    expect(leaping.calls.some((call) => call[0] === 'puff')).toBe(true);
  });

  it("stands a road's own burst so many rows down over the cover's rim (`burstFoot`)", () => {
    const image = { width: 60, height: 50 };
    const own = { 'jar-0': { ready: true, image } };
    const topOf = (effect) => {
      const { painter } = recorder();
      const drawn = [];
      painter.context.drawImage = (_image, ...args) =>
        drawn.push(args.length > 4 ? args[5] : args[1]);
      const covers = [cover({ flushed: { tell: {}, tick: 30 }, leaper: {} })];
      const game = { camera: { x: 0 }, tickCount: 30, covers };
      const burst = { burst: 'jar', burstFrames: 1, ...effect };
      drawHideTell(painter, { tick: 30, colors, game, sprites: own, effect: burst });

      return drawn[0];
    };

    expect(topOf({})).toBe(148 + 8 - 50);
    expect(topOf({ burstFoot: 26 })).toBe(148 + 26 - 50);
  });

  // Bug: the cloud was gone from one picture to the next when the leaper was struck down in it.
  it("plays a road's own burst to its end, whatever becomes of him", () => {
    const own = { ready: true, image: { width: 92, height: 76 } };
    const effect = { burst: 'own', burstFrames: 2, burstTicks: 20 };
    const place = cover({ leaper: {} });
    const puffsAt = (tickCount) => {
      const { painter, calls } = recorder();
      const game = { camera: { x: 0 }, tickCount, covers: [place] };
      const pictures = { 'own-0': own, 'own-1': own };
      drawHideTell(painter, { tick: tickCount, colors, game, sprites: pictures, effect });

      return calls.filter(([kind]) => kind === 'puff').length;
    };

    expect(puffsAt(30)).toBe(1);
    place.leaper = null;
    expect(puffsAt(40)).toBe(1);
    expect(puffsAt(50)).toBe(0);
  });
});
