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
});
