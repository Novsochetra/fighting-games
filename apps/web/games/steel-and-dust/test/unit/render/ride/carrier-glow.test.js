import { describe, expect, it } from 'vitest';
import { drawCarrier } from '../../../../src/render/ride/carrier.js';

const image = { width: 88, height: 84 };
const lamp = { ready: true, image: { width: 31, height: 31 } };

function glowsDrawn(carrier, look) {
  const drawn = [];
  const context = {
    save: () => {},
    restore: () => {},
    drawImage: (piece, ...args) => drawn.push([piece === image ? 'carrier' : 'glow', ...args]),
  };
  const painter = { context, alpha: () => painter, use: () => painter, rect: () => painter };
  const spot = { x: 100, width: 96, floor: 150 };

  drawCarrier(painter, { carrier, spot, look: { tick: 0, ...look }, colors: {} });

  return drawn.filter(([kind]) => kind === 'glow');
}

describe("a carrier's own lamp", () => {
  const carrier = {
    picture: { ready: true, image },
    frames: [],
    top: 63,
    glows: [{ name: 'lamp', at: [45, 30], size: [44, 44], alpha: 0.5 }],
  };

  it('glows in the road’s painted light round the lamp, riding or waiting', () => {
    const left = 100 + (96 - 88) / 2;
    const top = 150 - 63;

    expect(glowsDrawn(carrier, { fx: { lamp }, lit: true })).toEqual([
      ['glow', 0, 0, 31, 31, left + 45 - 22, top + 30 - 22, 44, 44],
    ]);
  });

  it('is dark until its zone is cleared and it waits for the heroes', () => {
    expect(glowsDrawn(carrier, { fx: { lamp }, lit: false })).toEqual([]);
  });

  it('draws nothing while the light is not loaded', () => {
    expect(glowsDrawn(carrier, { fx: {}, lit: true })).toEqual([]);
  });
});
