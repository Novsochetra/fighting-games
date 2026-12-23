import { describe, expect, it } from 'vitest';
import { drawCarrier } from '../../../../src/render/ride/carrier.js';

const image = { width: 88, height: 84 };
const lamp = { ready: true, image: { width: 31, height: 31 } };

function picturesDrawn(carrier, look) {
  const drawn = [];
  const context = {
    save: () => {},
    restore: () => {},

    drawImage(piece, ...args) {
      drawn.push({ glow: piece !== image, args, alpha: this.globalAlpha });
    },
  };
  const painter = { context, alpha: () => painter, use: () => painter, rect: () => painter };
  const spot = { x: 100, width: 96, floor: 150 };

  drawCarrier(painter, { carrier, spot, look: { tick: 0, ...look }, colors: {} });

  return drawn.filter(({ glow }) => glow);
}

const glowsDrawn = (carrier, look) =>
  picturesDrawn(carrier, look).map(({ args }) => ['glow', ...args]);

const glowStrength = (carrier, look) => picturesDrawn(carrier, look)[0].alpha;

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

  it('or burns low from the start, where the ride says so', () => {
    const low = { ...carrier, alight: 0.5 };

    expect(glowsDrawn(low, { fx: { lamp }, lit: false })).toHaveLength(1);
  });

  it('pales on its way up into the open day (`daylight`), and is out once it has arrived', () => {
    const climbing = { ...carrier, daylight: [0.6, 0.8] };
    const strengthAt = (progress) => glowStrength(climbing, { fx: { lamp }, lit: true, progress });

    expect(strengthAt(0.5)).toBeCloseTo(0.45);
    expect(strengthAt(0.7)).toBeCloseTo(0.225);
    expect(glowsDrawn(climbing, { fx: { lamp }, lamp: true, arrived: true })).toEqual([]);
  });

  it('draws nothing while the light is not loaded', () => {
    expect(glowsDrawn(carrier, { fx: {}, lit: true })).toEqual([]);
  });
});

describe('the picture a carrier shows', () => {
  const piece = (name) => ({ ready: true, image: { ...image, name } });
  const carrier = {
    picture: piece('whole'),
    lit: piece('wet'),
    braced: piece('sagging'),
    frames: [{ at: 0.01, picture: piece('gone') }],
  };

  function shown(look, own = {}) {
    const drawn = [];
    const painter = { context: { drawImage: (picture) => drawn.push(picture.name) } };
    const spot = { x: 0, width: 88, floor: 100 };
    const wears = { ...carrier, ...own };
    drawCarrier(painter, { carrier: wears, spot, look: { progress: 0, ...look }, colors: {} });

    return drawn;
  }

  it('is a cover whole on the road, wet as it waits, sagging as it braces, and gone', () => {
    expect(shown({ lit: false })).toEqual(['whole']);
    expect(shown({ lit: true })).toEqual(['wet']);
    expect(shown({ lit: true, bracing: true })).toEqual(['sagging']);
    expect(shown({ lit: true, progress: 0.02 })).toEqual(['gone']);
  });

  it('is one of its own where it set the heroes down, if it has one', () => {
    const own = { rested: piece('at rest') };

    expect(shown({ arrived: true }, own)).toEqual(['at rest']);
    expect(shown({}, own)).toEqual(['whole']);
    expect(shown({ arrived: true })).toEqual(['whole']);
  });
});
